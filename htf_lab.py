"""
Higher Timeframes (1h / 4h) & Multi-Timeframe Alignment Lab (Rework 3).
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31 ONLY) -- NEVER touches 2026 holdout.

Tests across all 9 markets (US30, SPX500, NAS100, DAX, XAUUSD, XAGUSD, USDJPY, GBPUSD, BTCUSD):
(a) QSS Refined & Ultimate directly on 1h (htf=4h, 1D) and 4h (htf=1D) bars:
    next_open vs Golden Zone pullback limits (entry +- 0.18R / 0.30R), ATR stop/target grids,
    and 1x/2x realistic round-trip costs (COST_PTS_BASE from entry_exit_lab.py).
(b) 1h/4h trend + Donchian / Swing-S&R / EMA pullback-continuation & breakout entries
    executed on 4h, 1h, and multi-timeframe (4h->1h, 4h->15m, 1h->15m) with strict shift(1)
    completed-bar mapping (zero look-ahead).
(c) Matched 50/50 Random and 100%-Long Random controls on 4h, 1h, and 15m to isolate true alpha
    from 2024-2025 secular bull drift and spread-to-ATR dilution.

Logs EVERY variant to htf_lab_results.csv and htf_lab_per_market_results.csv.
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE


@dataclass(frozen=True)
class HTFVariant:
    name: str
    exec_tf: str            # "4h" | "1h" | "15min"
    signal_family: str      # signal key in mkt_data["signals"]
    use_vix: bool
    entry_mode: str         # "next_open" | "gz_inner" | "gz_fav" | "close"
    stop_mode: str          # "model" | "atr_1.5" | "atr_2.0" | "atr_2.5" | "atr_3.0"
    tp_rr: float            # 1.5, 2.0, 2.5
    max_bars: int | None = None
    filter_mode: str = "all"        # "all" | "vix_calm" | "htf_adx"
    non_overlapping: bool = False
    golden_bars: int = 8


def _confirmed_swing_levels(df: pd.DataFrame, left: int = 5, right: int = 5):
    """
    Zero-look-ahead confirmed swing highs/lows.
    A pivot at index p is ONLY known once bar p + right closes, so forward-filled
    levels become active starting at p + right.
    """
    h = df["high"].to_numpy()
    l = df["low"].to_numpy()
    n = len(df)
    last_sh = np.full(n, np.nan)
    last_sl = np.full(n, np.nan)
    cur_sh = np.nan
    cur_sl = np.nan
    for idx in range(left + right, n):
        p = idx - right
        win_h = h[p - left: p + right + 1]
        win_l = l[p - left: p + right + 1]
        if h[p] == np.max(win_h) and np.sum(win_h == h[p]) == 1:
            cur_sh = h[p]
        if l[p] == np.min(win_l) and np.sum(win_l == l[p]) == 1:
            cur_sl = l[p]
        last_sh[idx] = cur_sh
        last_sl[idx] = cur_sl
    return pd.Series(last_sh, index=df.index), pd.Series(last_sl, index=df.index)


def _map_completed_htf(series_htf: pd.Series, target_index: pd.DatetimeIndex) -> pd.Series:
    """Strictly map COMPLETED HTF bar values onto target_index via shift(1) + ffill."""
    return series_htf.shift(1).reindex(target_index, method="ffill")


def _compute_tf_features(df: pd.DataFrame) -> dict:
    c = df["close"]
    o = df["open"]
    h = df["high"]
    l = df["low"]
    ef = qb.ema(c, 10)
    es = qb.ema(c, 20)
    e50 = qb.ema(c, 50)
    atr = qb.rma(qb.true_range(df), 14).clip(lower=qb.EPS)
    vw = qb.vwap_daily(df, (h + l + c) / 3)
    _, _, adx = qb.dmi(df)
    rng = (h - l).clip(lower=qb.EPS)
    cl = (c - l) / rng
    sh, sl = _confirmed_swing_levels(df, left=5, right=5)
    return {
        "c": c, "o": o, "h": h, "l": l,
        "ef": ef, "es": es, "e50": e50,
        "atr": atr, "vw": vw, "adx": adx, "cl": cl,
        "sh": sh, "sl": sl,
    }


def _pair_sig(lmask: pd.Series, smask: pd.Series, warmup: int = 60) -> np.ndarray:
    arr = np.where(lmask.fillna(False) & (~smask.fillna(False)), 1,
                   np.where(smask.fillna(False) & (~lmask.fillna(False)), -1, 0)).astype(np.int8)
    arr[:min(warmup, len(arr))] = 0
    return arr


def prepare_market_htf(market: str, data_dir: Path, vix_path: Path) -> dict[str, dict]:
    df_5m = qb.load_market(market, data_dir=data_dir, split="train", tf="5min")
    assert not df_5m.empty, f"Empty train split for {market}"
    assert df_5m.index.max() < qb.HOLDOUT_START, "Holdout leakage!"

    dfs = {
        "15min": qb.resample_ohlcv(df_5m, "15min"),
        "1h": qb.resample_ohlcv(df_5m, "1h"),
        "4h": qb.resample_ohlcv(df_5m, "4h"),
    }
    for tf, d in dfs.items():
        assert d.index.max() < qb.HOLDOUT_START, f"Holdout leakage on {tf}!"

    feats = {tf: _compute_tf_features(d) for tf, d in dfs.items()}
    vxs = {tf: qb.vix_flags(d, str(vix_path)) for tf, d in dfs.items()}

    # Completed HTF trend flags (1D completed bar mapped onto 1h and 4h; 4h completed onto 1h and 15m; 1h completed onto 15m)
    hu_1d_on_4h, hd_1d_on_4h = qb.htf_trend(dfs["4h"], "1D", 10, 20)
    hu_4h_on_1h, hd_4h_on_1h = qb.htf_trend(dfs["1h"], "4h", 10, 20)
    hu_1d_on_1h, hd_1d_on_1h = qb.htf_trend(dfs["1h"], "1D", 10, 20)

    # Strict shift(1) completed 4h & 1h trends onto 15m (and 4h onto 1h)
    f4, f1, f15 = feats["4h"], feats["1h"], feats["15min"]
    t4_up = _map_completed_htf((f4["ef"] > f4["es"]).astype(float), dfs["15min"].index).fillna(0).astype(bool)
    t4_dn = _map_completed_htf((f4["ef"] < f4["es"]).astype(float), dfs["15min"].index).fillna(0).astype(bool)
    t4_adx = _map_completed_htf(f4["adx"], dfs["15min"].index).fillna(0.0)

    t1_up = _map_completed_htf((f1["ef"] > f1["es"]).astype(float), dfs["15min"].index).fillna(0).astype(bool)
    t1_dn = _map_completed_htf((f1["ef"] < f1["es"]).astype(float), dfs["15min"].index).fillna(0).astype(bool)
    t1_adx = _map_completed_htf(f1["adx"], dfs["15min"].index).fillna(0.0)

    out_by_tf = {}

    for tf in ["4h", "1h", "15min"]:
        df = dfs[tf]
        f = feats[tf]
        vx = vxs[tf]
        n = len(df)
        c_arr = f["c"].to_numpy()
        atr_arr = f["atr"].to_numpy()
        e20_arr = f["es"].to_numpy()
        vw_arr = f["vw"].to_numpy()
        slL_model = np.minimum(c_arr - 2.0 * atr_arr, np.minimum(e20_arr, vw_arr))
        slS_model = np.maximum(c_arr + 2.0 * atr_arr, np.maximum(e20_arr, vw_arr))

        signals = {}
        model_sls = {}

        if tf in ("4h", "1h"):
            htf_configs = [("4h", "4h")] if tf == "1h" else [("1D", "1D")]
            if tf == "1h":
                htf_configs.append(("1D", "1D"))
            for h_lbl, h_rule in htf_configs:
                for cd in ([5] if tf == "1h" else [5, 2]):
                    tR_nv, _ = qb.refined_signals(df, p={"htf": h_rule, "cooldown": cd}, vix=None)
                    tR_vx, _ = qb.refined_signals(df, p={"htf": h_rule, "cooldown": cd}, vix=vx)
                    key_nv = f"Refined_{h_lbl}_cd{cd}"
                    signals[(key_nv, False)] = tR_nv["sig"].to_numpy()
                    signals[(key_nv, True)] = tR_vx["sig"].to_numpy()
                    model_sls[(key_nv, False)] = (tR_nv["sl_long"].to_numpy(), tR_nv["sl_short"].to_numpy())
                    model_sls[(key_nv, True)] = (tR_vx["sl_long"].to_numpy(), tR_vx["sl_short"].to_numpy())

                tU_nv, _ = qb.ultimate_signals(df, p={"htf": h_rule}, vix=None)
                tU_vx, _ = qb.ultimate_signals(df, p={"htf": h_rule}, vix=vx)
                key_u = f"Ultimate_{h_lbl}"
                signals[(key_u, False)] = tU_nv["sig"].to_numpy()
                signals[(key_u, True)] = tU_vx["sig"].to_numpy()
                model_sls[(key_u, False)] = (tU_nv["sl_long"].to_numpy(), tU_nv["sl_short"].to_numpy())
                model_sls[(key_u, True)] = (tU_vx["sl_long"].to_numpy(), tU_vx["sl_short"].to_numpy())

            # Donchian 20 & 10 breakouts (with/without HTF trend)
            dc20_hi = f["h"].shift(1).rolling(20).max()
            dc20_lo = f["l"].shift(1).rolling(20).min()
            dc10_hi = f["h"].shift(1).rolling(10).max()
            dc10_lo = f["l"].shift(1).rolling(10).min()
            hu = hu_4h_on_1h if tf == "1h" else hu_1d_on_4h
            hd = hd_4h_on_1h if tf == "1h" else hd_1d_on_4h

            custom = {
                "dc20_raw": _pair_sig(f["c"] > dc20_hi, f["c"] < dc20_lo),
                "dc20_htf": _pair_sig((f["c"] > dc20_hi) & hu, (f["c"] < dc20_lo) & hd),
                "dc10_htf": _pair_sig((f["c"] > dc10_hi) & hu & (f["ef"] > f["es"]),
                                      (f["c"] < dc10_lo) & hd & (f["ef"] < f["es"])),
                "ema_pb_htf": _pair_sig(
                    hu & (f["ef"] > f["es"]) & (f["l"] <= f["ef"]) & (f["c"] > f["ef"]) & (f["c"] > f["o"]),
                    hd & (f["ef"] < f["es"]) & (f["h"] >= f["ef"]) & (f["c"] < f["ef"]) & (f["c"] < f["o"]),
                ),
                "sr_bo_htf": _pair_sig(
                    hu & (f["c"] > f["sh"]) & (f["c"].shift(1) <= f["sh"].shift(1)),
                    hd & (f["c"] < f["sl"]) & (f["c"].shift(1) >= f["sl"].shift(1)),
                ),
            }
        else:
            # 15min execution driven by completed 4h / 1h higher-timeframe alignment
            dc20_hi = f["h"].shift(1).rolling(20).max()
            dc20_lo = f["l"].shift(1).rolling(20).min()
            custom = {
                "mtf_4h_pb15": _pair_sig(
                    t4_up & (f["ef"] > f["es"]) & (f["l"] <= f["ef"]) & (f["c"] > f["ef"]) & (f["c"] > f["o"]) & (f["cl"] >= 0.55),
                    t4_dn & (f["ef"] < f["es"]) & (f["h"] >= f["ef"]) & (f["c"] < f["ef"]) & (f["c"] < f["o"]) & (f["cl"] <= 0.45),
                    warmup=120,
                ),
                "mtf_1h_pb15": _pair_sig(
                    t1_up & (f["ef"] > f["es"]) & (f["l"] <= f["ef"]) & (f["c"] > f["ef"]) & (f["c"] > f["o"]) & (f["cl"] >= 0.55),
                    t1_dn & (f["ef"] < f["es"]) & (f["h"] >= f["ef"]) & (f["c"] < f["ef"]) & (f["c"] < f["o"]) & (f["cl"] <= 0.45),
                    warmup=120,
                ),
                "mtf_4h1h_pb15": _pair_sig(
                    t4_up & t1_up & (f["ef"] > f["es"]) & (f["l"] <= f["ef"]) & (f["c"] > f["ef"]) & (f["c"] > f["o"]) & (f["cl"] >= 0.55),
                    t4_dn & t1_dn & (f["ef"] < f["es"]) & (f["h"] >= f["ef"]) & (f["c"] < f["ef"]) & (f["c"] < f["o"]) & (f["cl"] <= 0.45),
                    warmup=120,
                ),
                "mtf_4h_dc20_15": _pair_sig(
                    t4_up & (f["c"] > dc20_hi),
                    t4_dn & (f["c"] < dc20_lo),
                    warmup=120,
                ),
                "mtf_1h_dc20_15": _pair_sig(
                    t1_up & (f["c"] > dc20_hi),
                    t1_dn & (f["c"] < dc20_lo),
                    warmup=120,
                ),
                "mtf_4h_sr15": _pair_sig(
                    t4_up & (f["c"] > f["sh"]) & (f["c"].shift(1) <= f["sh"].shift(1)),
                    t4_dn & (f["c"] < f["sl"]) & (f["c"].shift(1) >= f["sl"].shift(1)),
                    warmup=120,
                ),
            }

        for cname, carr in custom.items():
            signals[(cname, False)] = carr
            signals[(cname, True)] = carr
            model_sls[(cname, False)] = (slL_model, slS_model)
            model_sls[(cname, True)] = (slL_model, slS_model)

        # Matched Random & RandomLong controls on this TF
        seed = {"4h": 401, "1h": 101, "15min": 142}[tf]
        rng = np.random.default_rng(seed)
        warm = 120 if tf != "4h" else 60
        target_n = {"4h": 400, "1h": 1000, "15min": 3000}[tf]
        cand = np.arange(warm, max(warm + 1, n - 50))
        pick = np.sort(rng.choice(cand, min(target_n, len(cand)), replace=False))
        sig_rand = np.zeros(n, dtype=np.int8)
        sig_rand[pick] = rng.choice(np.array([1, -1], dtype=np.int8), len(pick))
        sig_rand_long = np.zeros(n, dtype=np.int8)
        sig_rand_long[pick] = 1
        for rname, rarr in [("Random", sig_rand), ("RandomLong", sig_rand_long)]:
            signals[(rname, False)] = rarr
            signals[(rname, True)] = rarr
            model_sls[(rname, False)] = (slL_model, slS_model)
            model_sls[(rname, True)] = (slL_model, slS_model)

        htf_adx_arr = f["adx"].to_numpy()
        if tf == "15min":
            htf_adx_arr = t4_adx.to_numpy()

        out_by_tf[tf] = {
            "market": market,
            "tf": tf,
            "n_bars": n,
            "O": df["open"].to_numpy().tolist(),
            "H": f["h"].to_numpy().tolist(),
            "L": f["l"].to_numpy().tolist(),
            "C": c_arr.tolist(),
            "atr": atr_arr.tolist(),
            "vix_rising": vx["rising"],
            "htf_adx": htf_adx_arr,
            "signals": signals,
            "model_sls": model_sls,
        }

    return out_by_tf


def _compute_sl(stop_mode: str, side: int, fill_px: float, sig_sl: float, atr_i: float) -> float:
    atr_safe = max(atr_i, qb.EPS)
    if stop_mode == "model":
        return sig_sl
    if stop_mode.startswith("atr_"):
        mult = float(stop_mode.split("_")[1])
        return fill_px - side * mult * atr_safe
    raise ValueError(f"Unknown stop_mode: {stop_mode}")


def simulate_htf_variant(mkt_data: dict, v: HTFVariant, cost_pts: float) -> dict:
    O = mkt_data["O"]
    H = mkt_data["H"]
    L = mkt_data["L"]
    C = mkt_data["C"]
    atr = mkt_data["atr"]
    n = mkt_data["n_bars"]

    sig_arr = mkt_data["signals"][(v.signal_family, v.use_vix)].copy()
    if v.filter_mode == "vix_calm":
        sig_arr = np.where(~mkt_data["vix_rising"], sig_arr, 0)
    elif v.filter_mode == "htf_adx":
        sig_arr = np.where(mkt_data["htf_adx"] >= 18.0, sig_arr, 0)

    slL_arr, slS_arr = mkt_data["model_sls"][(v.signal_family, v.use_vix)]
    sig_indices = np.flatnonzero(sig_arr != 0)
    if len(sig_indices) == 0:
        return dict(n_signals=0, n_filled=0, n_resolved=0, wins=0.0,
                    gross_R=np.array([]), net_R_1x=np.array([]), net_R_2x=np.array([]),
                    risk_atr=np.array([]), hold_bars=np.array([]))

    gross_R_list = []
    net1_list = []
    net2_list = []
    win_list = []
    risk_atr_list = []
    hold_bars_list = []
    n_signals = 0
    n_filled = 0
    busy_until = -1

    gz_offsets = {"gz_inner": -0.18, "gz_fav": -0.30}

    for i in sig_indices:
        if i + 2 >= n:
            continue
        if v.non_overlapping and i <= busy_until:
            continue

        n_signals += 1
        side = int(sig_arr[i])
        c_i = C[i]
        atr_i = max(float(atr[i]), qb.EPS)
        sig_sl = float(slL_arr[i] if side == 1 else slS_arr[i])
        R_ref = (c_i - sig_sl) if side == 1 else (sig_sl - c_i)
        if R_ref <= 0:
            R_ref = 2.0 * atr_i
            sig_sl = c_i - side * R_ref

        if v.entry_mode == "close":
            entry_bar = i
            fill_px = float(c_i)
            sl_check_start = i + 1
            tp_check_start = i + 1
        elif v.entry_mode == "next_open":
            entry_bar = i + 1
            fill_px = float(O[i + 1])
            sl_check_start = i + 1
            tp_check_start = i + 1
        elif v.entry_mode in gz_offsets:
            off = gz_offsets[v.entry_mode]
            limit_px = c_i + side * off * R_ref
            tp2_ref = c_i + side * 2.5 * R_ref
            filled = False
            fill_bar = -1
            fill_px = np.nan
            max_j = min(i + v.golden_bars, n - 2)
            for j in range(i + 1, max_j + 1):
                if side == 1:
                    if O[j] <= sig_sl or O[j] >= tp2_ref:
                        break
                    if O[j] <= limit_px:
                        filled, fill_bar, fill_px = True, j, float(O[j])
                        break
                    if L[j] <= limit_px:
                        filled, fill_bar, fill_px = True, j, float(limit_px)
                        break
                    if L[j] <= sig_sl or H[j] >= tp2_ref:
                        break
                else:
                    if O[j] >= sig_sl or O[j] <= tp2_ref:
                        break
                    if O[j] >= limit_px:
                        filled, fill_bar, fill_px = True, j, float(O[j])
                        break
                    if H[j] >= limit_px:
                        filled, fill_bar, fill_px = True, j, float(limit_px)
                        break
                    if H[j] >= sig_sl or L[j] <= tp2_ref:
                        break
            if not filled:
                continue
            entry_bar = fill_bar
            sl_check_start = fill_bar
            tp_check_start = fill_bar + 1
        else:
            raise ValueError(f"Unknown entry_mode: {v.entry_mode}")

        sl_px = _compute_sl(v.stop_mode, side, fill_px, sig_sl, atr_i)
        risk_pts = (fill_px - sl_px) if side == 1 else (sl_px - fill_px)
        if risk_pts <= 0:
            continue

        tp_px = fill_px + side * v.tp_rr * risk_pts
        n_filled += 1

        end_bar = n - 1 if v.max_bars is None else min(entry_bar + v.max_bars, n - 1)
        realized_R = None
        exit_bar = end_bar

        for k in range(sl_check_start, end_bar + 1):
            can_tp = k >= tp_check_start
            if side == 1:
                if L[k] <= sl_px:
                    realized_R = -1.0
                    exit_bar = k
                    break
                if can_tp and H[k] >= tp_px:
                    realized_R = v.tp_rr
                    exit_bar = k
                    break
            else:
                if H[k] >= sl_px:
                    realized_R = -1.0
                    exit_bar = k
                    break
                if can_tp and L[k] <= tp_px:
                    realized_R = v.tp_rr
                    exit_bar = k
                    break

        if realized_R is None:
            if v.max_bars is None or (entry_bar + v.max_bars >= n):
                continue
            exit_bar = entry_bar + v.max_bars
            realized_R = side * (float(C[exit_bar]) - fill_px) / risk_pts

        if v.non_overlapping:
            busy_until = exit_bar

        cost_R = cost_pts / risk_pts
        gross_R_list.append(realized_R)
        net1_list.append(realized_R - cost_R)
        net2_list.append(realized_R - 2.0 * cost_R)
        win_list.append(1.0 if realized_R > 0 else 0.0)
        risk_atr_list.append(risk_pts / atr_i)
        hold_bars_list.append(exit_bar - entry_bar)

    return dict(
        n_signals=n_signals,
        n_filled=n_filled,
        n_resolved=len(gross_R_list),
        wins=float(np.sum(win_list)),
        gross_R=np.array(gross_R_list, dtype=float),
        net_R_1x=np.array(net1_list, dtype=float),
        net_R_2x=np.array(net2_list, dtype=float),
        risk_atr=np.array(risk_atr_list, dtype=float),
        hold_bars=np.array(hold_bars_list, dtype=float),
    )


def build_htf_variants() -> list[HTFVariant]:
    vs = []

    # (a) QSS Refined & Ultimate directly on 1h (htf=4h, 1D) and 4h (htf=1D)
    for fam in ["Refined_4h_cd5", "Refined_1D_cd5", "Ultimate_4h", "Ultimate_1D"]:
        for use_vix in [False, True]:
            vtag = "vixOn" if use_vix else "vixOff"
            for em in ["next_open", "gz_inner", "gz_fav"]:
                for rr in [1.5, 2.0, 2.5]:
                    vs.append(HTFVariant(
                        name=f"Q1h_{fam}_{vtag}_model_{em}_TP{rr}",
                        exec_tf="1h", signal_family=fam, use_vix=use_vix,
                        entry_mode=em, stop_mode="model", tp_rr=rr,
                    ))
    for sm in ["atr_1.5", "atr_2.0", "atr_2.5", "atr_3.0"]:
        for rr in [1.5, 2.0, 2.5]:
            vs.append(HTFVariant(
                name=f"Q1h_Refined_4h_vixOff_{sm}_next_open_TP{rr}",
                exec_tf="1h", signal_family="Refined_4h_cd5", use_vix=False,
                entry_mode="next_open", stop_mode=sm, tp_rr=rr,
            ))

    for fam in ["Refined_1D_cd5", "Refined_1D_cd2", "Ultimate_1D"]:
        for use_vix in [False, True]:
            vtag = "vixOn" if use_vix else "vixOff"
            for em in ["next_open", "gz_inner", "gz_fav"]:
                for rr in [1.5, 2.0, 2.5]:
                    vs.append(HTFVariant(
                        name=f"Q4h_{fam}_{vtag}_model_{em}_TP{rr}",
                        exec_tf="4h", signal_family=fam, use_vix=use_vix,
                        entry_mode=em, stop_mode="model", tp_rr=rr,
                    ))
    for sm in ["atr_1.5", "atr_2.0", "atr_2.5"]:
        for rr in [1.5, 2.0, 2.5]:
            vs.append(HTFVariant(
                name=f"Q4h_Refined_1D_cd2_vixOff_{sm}_next_open_TP{rr}",
                exec_tf="4h", signal_family="Refined_1D_cd2", use_vix=False,
                entry_mode="next_open", stop_mode=sm, tp_rr=rr,
            ))

    # (b) 1h & 4h Donchian / Swing S&R / EMA pullback-continuation
    for tf in ["1h", "4h"]:
        for fam in ["dc20_raw", "dc20_htf", "dc10_htf", "ema_pb_htf", "sr_bo_htf"]:
            for em in ["next_open", "gz_inner"]:
                for sm in ["atr_1.5", "atr_2.0", "atr_2.5"]:
                    for rr in [1.5, 2.0, 2.5]:
                        vs.append(HTFVariant(
                            name=f"HTF_{tf}_{fam}_{em}_{sm}_TP{rr}",
                            exec_tf=tf, signal_family=fam, use_vix=False,
                            entry_mode=em, stop_mode=sm, tp_rr=rr,
                            non_overlapping=True,
                        ))
            for fm in ["vix_calm", "htf_adx"]:
                for rr in [1.5, 2.5]:
                    vs.append(HTFVariant(
                        name=f"HTF_{tf}_{fam}_{fm}_atr2.0_TP{rr}",
                        exec_tf=tf, signal_family=fam, use_vix=False,
                        entry_mode="next_open", stop_mode="atr_2.0", tp_rr=rr,
                        filter_mode=fm, non_overlapping=True,
                    ))

    # (b2) Multi-timeframe alignment: 4h/1h completed trend -> 15m entries
    for fam in ["mtf_4h_pb15", "mtf_1h_pb15", "mtf_4h1h_pb15", "mtf_4h_dc20_15", "mtf_1h_dc20_15", "mtf_4h_sr15"]:
        for em in ["next_open", "gz_inner"]:
            for sm in ["atr_1.5", "atr_2.0", "atr_2.5"]:
                for rr in [1.5, 2.0, 2.5]:
                    vs.append(HTFVariant(
                        name=f"MTF_15m_{fam}_{em}_{sm}_TP{rr}",
                        exec_tf="15min", signal_family=fam, use_vix=False,
                        entry_mode=em, stop_mode=sm, tp_rr=rr,
                        non_overlapping=True,
                    ))
        for fm in ["vix_calm", "htf_adx"]:
            for rr in [1.5, 2.5]:
                vs.append(HTFVariant(
                    name=f"MTF_15m_{fam}_{fm}_atr2.0_TP{rr}",
                    exec_tf="15min", signal_family=fam, use_vix=False,
                    entry_mode="next_open", stop_mode="atr_2.0", tp_rr=rr,
                    filter_mode=fm, non_overlapping=True,
                ))

    # (c) Matched Random & RandomLong controls on 4h, 1h, 15min
    for tf in ["4h", "1h", "15min"]:
        for fam in ["Random", "RandomLong"]:
            for sm in ["atr_2.0", "model"]:
                for rr in [1.5, 2.0, 2.5]:
                    vs.append(HTFVariant(
                        name=f"C_{fam}_{tf}_{sm}_TP{rr}",
                        exec_tf=tf, signal_family=fam, use_vix=False,
                        entry_mode="next_open", stop_mode=sm, tp_rr=rr,
                        non_overlapping=True,
                    ))

    seen = set()
    uniq = []
    for v in vs:
        if v.name not in seen:
            seen.add(v.name)
            uniq.append(v)
    return uniq


def summarize_pooled(v: HTFVariant, per_mkt: list[dict]) -> dict:
    n_sig = sum(x["n_signals"] for x in per_mkt)
    n_fill = sum(x["n_filled"] for x in per_mkt)
    n_res = sum(x["n_resolved"] for x in per_mkt)
    wins = sum(x["wins"] for x in per_mkt)
    if n_res == 0:
        return dict(variant=v.name, exec_tf=v.exec_tf, n_sig=n_sig, n_fill=n_fill, n=0,
                    fill_rate=0.0, win_rate=np.nan, se_win=np.nan,
                    gross_avg_R=np.nan, se_R=np.nan, net_1x_R=np.nan, net_2x_R=np.nan,
                    med_risk_atr=np.nan, med_hold=np.nan)
    gR = np.concatenate([x["gross_R"] for x in per_mkt if len(x["gross_R"]) > 0])
    n1 = np.concatenate([x["net_R_1x"] for x in per_mkt if len(x["net_R_1x"]) > 0])
    n2 = np.concatenate([x["net_R_2x"] for x in per_mkt if len(x["net_R_2x"]) > 0])
    ra = np.concatenate([x["risk_atr"] for x in per_mkt if len(x["risk_atr"]) > 0])
    hb = np.concatenate([x["hold_bars"] for x in per_mkt if len(x["hold_bars"]) > 0])
    wr = wins / n_res
    return dict(
        variant=v.name,
        exec_tf=v.exec_tf,
        n_sig=n_sig,
        n_fill=n_fill,
        n=n_res,
        fill_rate=round(100.0 * n_fill / n_sig, 1) if n_sig > 0 else 0.0,
        win_rate=round(100.0 * wr, 2),
        se_win=round(100.0 * np.sqrt(wr * (1.0 - wr) / n_res), 2),
        gross_avg_R=round(float(np.mean(gR)), 4),
        se_R=round(float(np.std(gR, ddof=1) / np.sqrt(n_res)) if n_res > 1 else np.nan, 4),
        net_1x_R=round(float(np.mean(n1)), 4),
        net_2x_R=round(float(np.mean(n2)), 4),
        med_risk_atr=round(float(np.median(ra)), 2),
        med_hold=round(float(np.median(hb)), 1),
    )


def main():
    repo_dir = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="QSS HTF (1h/4h) & Multi-Timeframe Lab (TRAIN ONLY)")
    ap.add_argument("--data-dir", type=Path, default=qb.DEFAULT_DATA_DIR)
    ap.add_argument("--vix-path", type=Path, default=None)
    ap.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS))
    ap.add_argument("--out-csv", type=Path, default=repo_dir / "htf_lab_results.csv")
    ap.add_argument("--per-mkt-csv", type=Path, default=repo_dir / "htf_lab_per_market_results.csv")
    args = ap.parse_args()

    vix_path = qb.resolve_vix(data_dir=args.data_dir, vix_path=args.vix_path)
    print("=== QSS HTF (1h/4h) & MTF Lab | STRICT TRAIN SPLIT (2024-01-01 .. < 2026-01-01) ===")

    cache = {"4h": {}, "1h": {}, "15min": {}}
    for mk in args.markets:
        res_mk = prepare_market_htf(mk, args.data_dir, vix_path)
        for tf in ["4h", "1h", "15min"]:
            cache[tf][mk] = res_mk[tf]
        a4 = float(np.nanmedian(res_mk["4h"]["atr"]))
        a1 = float(np.nanmedian(res_mk["1h"]["atr"]))
        a15 = float(np.nanmedian(res_mk["15min"]["atr"]))
        print(f"  {mk:7s}: bars(4h/1h/15m)={res_mk['4h']['n_bars']}/{res_mk['1h']['n_bars']}/{res_mk['15min']['n_bars']} | "
              f"1x_cost_ATR(4h/1h/15m)={COST_PTS_BASE[mk]/a4:.3f}/{COST_PTS_BASE[mk]/a1:.3f}/{COST_PTS_BASE[mk]/a15:.3f}")

    variants = build_htf_variants()
    print(f"\nRunning {len(variants)} variants across {len(args.markets)} markets...")

    pooled_rows = []
    per_mkt_rows = []

    for v in variants:
        per_mkt_out = []
        for mk in args.markets:
            res = simulate_htf_variant(cache[v.exec_tf][mk], v, COST_PTS_BASE[mk])
            per_mkt_out.append(res)
            n_r = res["n_resolved"]
            if n_r > 0:
                wr = res["wins"] / n_r
                se_w = 100.0 * np.sqrt(wr * (1.0 - wr) / n_r)
                g_mean = float(np.mean(res["gross_R"]))
                se_r = float(np.std(res["gross_R"], ddof=1) / np.sqrt(n_r)) if n_r > 1 else np.nan
                n1_mean = float(np.mean(res["net_R_1x"]))
                n2_mean = float(np.mean(res["net_R_2x"]))
            else:
                wr = se_w = g_mean = se_r = n1_mean = n2_mean = np.nan
            per_mkt_rows.append(dict(
                variant=v.name, exec_tf=v.exec_tf, market=mk,
                n_sig=res["n_signals"], n_fill=res["n_filled"], n=n_r,
                fill_rate=round(100.0 * res["n_filled"] / res["n_signals"], 1) if res["n_signals"] > 0 else 0.0,
                win_rate=round(100.0 * wr, 2) if n_r > 0 else np.nan,
                se_win=round(se_w, 2) if n_r > 0 else np.nan,
                gross_avg_R=round(g_mean, 4) if n_r > 0 else np.nan,
                se_R=round(se_r, 4) if n_r > 0 else np.nan,
                net_1x_R=round(n1_mean, 4) if n_r > 0 else np.nan,
                net_2x_R=round(n2_mean, 4) if n_r > 0 else np.nan,
            ))
        pooled_rows.append(summarize_pooled(v, per_mkt_out))

    df_pool = pd.DataFrame(pooled_rows)
    df_pm = pd.DataFrame(per_mkt_rows)
    df_pool.to_csv(args.out_csv, index=False)
    df_pm.to_csv(args.per_mkt_csv, index=False)

    print(f"\nLogged ALL {len(df_pool)} variants to {args.out_csv} and per-market rows to {args.per_mkt_csv}")
    print(f"net_1x_R > 0: {(df_pool.net_1x_R > 0).sum()} / {len(df_pool)} | net_2x_R > 0: {(df_pool.net_2x_R > 0).sum()} / {len(df_pool)}")

    print("\n--- TOP 20 BY NET 1x AVG_R (POOLED) ---")
    print(df_pool.sort_values("net_1x_R", ascending=False).head(20).to_string(index=False))

    print("\n--- TOP 15 BY NET 2x AVG_R (POOLED) ---")
    print(df_pool.sort_values("net_2x_R", ascending=False).head(15).to_string(index=False))

    print("\n--- RANDOM & RANDOM-LONG CONTROLS ---")
    print(df_pool[df_pool.variant.str.startswith("C_")].to_string(index=False))


if __name__ == "__main__":
    main()
