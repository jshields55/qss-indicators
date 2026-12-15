"""
Pivot Laboratory: 15m QSS + Pullback-in-Trend + Mean-Reversion / Fade Architectures.
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31 ONLY) -- NEVER touches 2026 holdout.

Evaluates across all 9 markets (US30, SPX500, NAS100, DAX, XAUUSD, XAGUSD, USDJPY, GBPUSD, BTCUSD):
1. 15m QSS (Refined & Ultimate, VIX off/on): next_open vs Golden Zone pullback limits,
   ATR stop/target grids, session/vol filters, and 1x/2x realistic round-trip costs.
2. Pullback-in-trend (5m & 15m): HTF trend + EMA alignment + pullback/reclaim triggers.
3. Mean-reversion / fade (5m & 15m): fading squeeze_fire, BB_breakout, and extreme EMA/VWAP extensions.
4. Matched random controls & full multiple-testing logging (pivot_results.csv, pivot_per_market_results.csv).
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE


def _in_window(idx: pd.DatetimeIndex, a: int, b: int) -> np.ndarray:
    ny = idx.tz_convert("America/New_York")
    hm = ny.hour * 100 + ny.minute
    return (hm >= a) & (hm < b)


@dataclass(frozen=True)
class PivotVariant:
    name: str
    tf: str                 # "5min" | "15min"
    signal_family: str      # e.g. "Refined", "Ultimate", "Random", or custom signal key
    use_vix: bool
    entry_mode: str         # "next_open" | "gz_inner" | "gz_fav" | "close"
    stop_mode: str          # "model" | "atr_1.0" | "atr_1.5" | "atr_2.0" | "atr_2.5" | "atr_3.0" | "model_cap_2.5"
    tp_rr: float            # 1.0, 1.5, 2.0, 2.5
    max_bars: int | None    # None, 12, 24, 48
    filter_mode: str = "all"        # "all" | "ny930" | "asia1900" | "vix_calm" | "vix_rising" | "adx_lo" | "adx_hi" | "high_vol"
    non_overlapping: bool = False   # sequential 1-trade-at-a-time lock for custom signals
    golden_bars: int = 8


def build_custom_signals(df: pd.DataFrame, tf: str, vx: dict) -> dict[str, np.ndarray]:
    """
    Build Pullback-in-Trend (pb_*) and Mean-Reversion/Fade (mr_*) signals on df (strictly TRAIN).
    All indicators use only current/past bars (htf_trend uses completed HTF bar via shift(1)).
    """
    c = df["close"]
    o = df["open"]
    h = df["high"]
    l = df["low"]

    ef = qb.ema(c, 10)
    es = qb.ema(c, 20)
    atr = qb.rma(qb.true_range(df), 14).clip(lower=qb.EPS)
    vw = qb.vwap_daily(df, (h + l + c) / 3)
    rng = (h - l).clip(lower=qb.EPS)
    cl = (c - l) / rng

    # HTF trend: 30m and 1h (completed bar only)
    hu30, hd30 = qb.htf_trend(df, "30min", 10, 20)
    hu60, hd60 = qb.htf_trend(df, "60min", 10, 20)
    htf_up = hu60 if tf == "15min" else hu30
    htf_dn = hd60 if tf == "15min" else hd30

    # Squeeze / BB parts
    basis, bb_up, bb_dn, kc_up, kc_dn = qb.squeeze_parts(df, 20)
    in_sq = (bb_up < kc_up) & (bb_dn > kc_dn)
    sq_recent = in_sq.shift(1).fillna(False).astype(float).rolling(8, min_periods=1).max() > 0
    lsf = sq_recent & qb.crossover(c, bb_up)
    ssf = sq_recent & qb.crossunder(c, bb_dn)
    x_up = c > bb_up
    x_dn = c < bb_dn

    dfast = (c - ef) / atr
    dvw = (c - vw) / atr

    # 1. Pullback-in-Trend candidates
    # PB1: HTF aligned + EMA10/20 aligned + dip into/below EMA10 + reclaim candle
    pb_ema10_l = htf_up & (ef > es) & (l <= ef) & (c > ef) & (c > o) & (cl >= 0.55)
    pb_ema10_s = htf_dn & (ef < es) & (h >= ef) & (c < ef) & (c < o) & (cl <= 0.45)

    # PB2: Deep pullback into EMA20 zone (close dipped below EMA10 or low <= EMA20) in HTF trend + bounce
    pb_deep_l = htf_up & (ef > es) & ((c.shift(1) < ef.shift(1)) | (l <= es)) & (c > o) & (c > es) & (cl >= 0.60)
    pb_deep_s = htf_dn & (ef < es) & ((c.shift(1) > ef.shift(1)) | (h >= es)) & (c < o) & (c < es) & (cl <= 0.40)

    # PB3: VWAP pullback reclaim inside HTF trend
    pb_vwap_l = htf_up & (ef > es) & (l <= vw) & (c > vw) & (c > o) & (cl >= 0.55)
    pb_vwap_s = htf_dn & (ef < es) & (h >= vw) & (c < vw) & (c < o) & (cl <= 0.45)

    # PB4: HTF 1h aligned + pullback below EMA10 (ExtEMA10 in [-2.5, 0)) + close > open
    pb_ext_l = hu60 & (ef > es) & (dfast < 0.0) & (dfast >= -2.5) & (c > o)
    pb_ext_s = hd60 & (ef < es) & (dfast > 0.0) & (dfast <= 2.5) & (c < o)

    # 2. Mean-Reversion / Fade candidates (motivated by feature_audit #12)
    # MR1: Fade squeeze_fire directly (short lsf, long ssf)
    mr_sq_fire = np.where(ssf, 1, np.where(lsf, -1, 0)).astype(np.int8)

    # MR2: Fade BB breakout (first bar outside BB after being inside)
    bb_enter_up = x_up & (~x_up.shift(1).fillna(False))
    bb_enter_dn = x_dn & (~x_dn.shift(1).fillna(False))
    mr_bb_bo = np.where(bb_enter_dn, 1, np.where(bb_enter_up, -1, 0)).astype(np.int8)

    # MR3: Fade extreme EMA10 extension (|close - EMA10| / ATR >= 2.0)
    mr_ext_ema20 = np.where(dfast <= -2.0, 1, np.where(dfast >= 2.0, -1, 0)).astype(np.int8)
    mr_ext_ema25 = np.where(dfast <= -2.5, 1, np.where(dfast >= 2.5, -1, 0)).astype(np.int8)

    # MR4: Fade extreme VWAP extension (|close - VWAP| / ATR >= 2.5)
    mr_ext_vwap25 = np.where(dvw <= -2.5, 1, np.where(dvw >= 2.5, -1, 0)).astype(np.int8)

    def _pair(lmask, smask):
        return np.where(lmask & (~smask), 1, np.where(smask & (~lmask), -1, 0)).astype(np.int8)

    sigs = {
        "pb_ema10": _pair(pb_ema10_l, pb_ema10_s),
        "pb_deep": _pair(pb_deep_l, pb_deep_s),
        "pb_vwap": _pair(pb_vwap_l, pb_vwap_s),
        "pb_ext": _pair(pb_ext_l, pb_ext_s),
        "mr_sq_fire": mr_sq_fire,
        "mr_bb_bo": mr_bb_bo,
        "mr_ext_ema20": mr_ext_ema20,
        "mr_ext_ema25": mr_ext_ema25,
        "mr_ext_vwap25": mr_ext_vwap25,
    }
    # Enforce warmup >= 120 bars
    for k in sigs:
        sigs[k][:120] = 0
    return sigs


def prepare_timeframe_data(market: str, tf: str, data_dir: Path, vix_path: Path) -> dict:
    df = qb.load_market(market, data_dir=data_dir, split="train", tf=tf)
    assert not df.empty, f"Empty train split for {market} ({tf})"
    assert df.index.max() < qb.HOLDOUT_START, "Holdout leakage!"

    vx = qb.vix_flags(df, str(vix_path))
    # Match Pine / qss_backtest default htf="30min" on both 5m and 15m; also test htf="60min" on 15m
    tR_novix, _ = qb.refined_signals(df, p={"htf": "30min"}, vix=None)
    tR_vix, _ = qb.refined_signals(df, p={"htf": "30min"}, vix=vx)
    tU_novix, _ = qb.ultimate_signals(df, p={"htf": "30min"}, vix=None)
    tU_vix, _ = qb.ultimate_signals(df, p={"htf": "30min"}, vix=vx)

    c = df["close"]
    h = df["high"]
    l = df["low"]
    e20 = qb.ema(c, 20).to_numpy()
    vw = qb.vwap_daily(df, (h + l + c) / 3).to_numpy()
    atr = tR_novix["atr"].clip(lower=qb.EPS).to_numpy()
    _, _, adx = qb.dmi(df)
    adx_arr = adx.to_numpy()
    atr_rank = qb.percentrank(pd.Series(atr, index=df.index), 100).to_numpy()

    ny930 = _in_window(df.index, 930, 1130)
    asia1900 = _in_window(df.index, 1900, 2100)

    c_arr = c.to_numpy()
    slL_model = np.minimum(c_arr - 2.0 * atr, np.minimum(e20, vw))
    slS_model = np.maximum(c_arr + 2.0 * atr, np.maximum(e20, vw))

    # Matched random controls (50/50 side AND long-only benchmark for long-biased Ultimate)
    rng = np.random.default_rng(42 if tf == "5min" else 142)
    n_sig = max(int((tR_novix["sig"] != 0).sum()), 200)
    n = len(df)
    cand = np.arange(120, max(121, n - 200))
    pick = np.sort(rng.choice(cand, min(n_sig, len(cand)), replace=False))
    sig_rand = np.zeros(n, dtype=np.int8)
    sig_rand[pick] = rng.choice(np.array([1, -1], dtype=np.int8), len(pick))
    sig_rand_long = np.zeros(n, dtype=np.int8)
    sig_rand_long[pick] = 1

    custom_sigs = build_custom_signals(df, tf, vx)

    signals = {
        ("Refined", False): tR_novix["sig"].to_numpy(),
        ("Refined", True): tR_vix["sig"].to_numpy(),
        ("Ultimate", False): tU_novix["sig"].to_numpy(),
        ("Ultimate", True): tU_vix["sig"].to_numpy(),
        ("Random", False): sig_rand,
        ("Random", True): sig_rand,
        ("RandomLong", False): sig_rand_long,
        ("RandomLong", True): sig_rand_long,
    }
    model_sls = {
        ("Refined", False): (tR_novix["sl_long"].to_numpy(), tR_novix["sl_short"].to_numpy()),
        ("Refined", True): (tR_vix["sl_long"].to_numpy(), tR_vix["sl_short"].to_numpy()),
        ("Ultimate", False): (tU_novix["sl_long"].to_numpy(), tU_novix["sl_short"].to_numpy()),
        ("Ultimate", True): (tU_vix["sl_long"].to_numpy(), tU_vix["sl_short"].to_numpy()),
        ("Random", False): (slL_model, slS_model),
        ("Random", True): (slL_model, slS_model),
        ("RandomLong", False): (slL_model, slS_model),
        ("RandomLong", True): (slL_model, slS_model),
    }
    for cname, carr in custom_sigs.items():
        signals[(cname, False)] = carr
        signals[(cname, True)] = carr
        model_sls[(cname, False)] = (slL_model, slS_model)
        model_sls[(cname, True)] = (slL_model, slS_model)

    return {
        "market": market,
        "tf": tf,
        "n_bars": n,
        "O": df["open"].to_numpy().tolist(),
        "H": h.to_numpy().tolist(),
        "L": l.to_numpy().tolist(),
        "C": c_arr.tolist(),
        "atr": atr.tolist(),
        "adx": adx_arr,
        "atr_rank": atr_rank,
        "ny930": ny930,
        "asia1900": asia1900,
        "vix_rising": vx["rising"],
        "vix_falling": vx["falling"],
        "signals": signals,
        "model_sls": model_sls,
    }


def _compute_sl(stop_mode: str, side: int, fill_px: float, sig_sl: float, atr_i: float) -> float:
    atr_safe = max(atr_i, qb.EPS)
    if stop_mode == "model":
        return sig_sl
    if stop_mode.startswith("atr_"):
        mult = float(stop_mode.split("_")[1])
        return fill_px - side * mult * atr_safe
    if stop_mode.startswith("model_cap_"):
        cap = float(stop_mode.split("_")[2])
        raw_dist = (fill_px - sig_sl) if side == 1 else (sig_sl - fill_px)
        clamped = float(np.clip(raw_dist, 0.6 * atr_safe, cap * atr_safe))
        return fill_px - side * clamped
    raise ValueError(f"Unknown stop_mode: {stop_mode}")


def simulate_pivot_variant(mkt_data: dict, v: PivotVariant, cost_pts: float) -> dict:
    O = mkt_data["O"]
    H = mkt_data["H"]
    L = mkt_data["L"]
    C = mkt_data["C"]
    atr = mkt_data["atr"]
    n = mkt_data["n_bars"]

    sig_arr = mkt_data["signals"][(v.signal_family, v.use_vix)].copy()
    if v.filter_mode == "ny930":
        sig_arr = np.where(mkt_data["ny930"], sig_arr, 0)
    elif v.filter_mode == "asia1900":
        sig_arr = np.where(mkt_data["asia1900"], sig_arr, 0)
    elif v.filter_mode == "vix_calm":
        sig_arr = np.where(~mkt_data["vix_rising"], sig_arr, 0)
    elif v.filter_mode == "vix_rising":
        sig_arr = np.where(mkt_data["vix_rising"], sig_arr, 0)
    elif v.filter_mode == "adx_lo":
        sig_arr = np.where(mkt_data["adx"] <= 18.0, sig_arr, 0)
    elif v.filter_mode == "adx_hi":
        sig_arr = np.where(mkt_data["adx"] >= 18.0, sig_arr, 0)
    elif v.filter_mode == "high_vol":
        sig_arr = np.where(mkt_data["atr_rank"] >= 85.0, sig_arr, 0)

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


def build_pivot_variants() -> list[PivotVariant]:
    vs = []

    # 1. 15m QSS Refined & Ultimate
    for model in ["Refined", "Ultimate"]:
        for use_vix in [False, True]:
            vtag = "vixOn" if use_vix else "vixOff"
            for em in ["next_open", "gz_inner", "gz_fav"]:
                for rr in [1.0, 1.5, 2.0, 2.5]:
                    vs.append(PivotVariant(
                        name=f"Q15_{model}_{vtag}_model_{em}_TP{rr}",
                        tf="15min", signal_family=model, use_vix=use_vix,
                        entry_mode=em, stop_mode="model", tp_rr=rr, max_bars=None,
                    ))

    # 15m QSS Refined ATR stop/target grid & sessions
    for sm in ["atr_1.0", "atr_1.5", "atr_2.0", "atr_2.5", "atr_3.0"]:
        for rr in [1.0, 1.5, 2.0, 2.5]:
            vs.append(PivotVariant(
                name=f"Q15_Ref_vixOff_{sm}_next_open_TP{rr}",
                tf="15min", signal_family="Refined", use_vix=False,
                entry_mode="next_open", stop_mode=sm, tp_rr=rr, max_bars=None,
            ))
    for fm in ["ny930", "asia1900", "high_vol"]:
        for rr in [1.5, 2.5]:
            vs.append(PivotVariant(
                name=f"Q15_Ref_vixOn_{fm}_next_open_TP{rr}",
                tf="15min", signal_family="Refined", use_vix=True,
                entry_mode="next_open", stop_mode="model", tp_rr=rr, max_bars=None,
                filter_mode=fm,
            ))

    # 2. Pullback-in-Trend (5m & 15m)
    for tf in ["5min", "15min"]:
        for fam in ["pb_ema10", "pb_deep", "pb_vwap", "pb_ext"]:
            for sm in ["atr_1.0", "atr_1.5", "atr_2.0", "atr_2.5"]:
                for rr in [1.0, 1.5, 2.0, 2.5]:
                    vs.append(PivotVariant(
                        name=f"PB_{tf}_{fam}_{sm}_TP{rr}",
                        tf=tf, signal_family=fam, use_vix=False,
                        entry_mode="next_open", stop_mode=sm, tp_rr=rr, max_bars=None,
                        non_overlapping=True,
                    ))
            for fm in ["ny930", "asia1900", "vix_calm", "adx_hi"]:
                for rr in [1.5, 2.5]:
                    vs.append(PivotVariant(
                        name=f"PB_{tf}_{fam}_{fm}_atr2.0_TP{rr}",
                        tf=tf, signal_family=fam, use_vix=False,
                        entry_mode="next_open", stop_mode="atr_2.0", tp_rr=rr, max_bars=None,
                        filter_mode=fm, non_overlapping=True,
                    ))
            for mb in [12, 24, 48]:
                vs.append(PivotVariant(
                    name=f"PB_{tf}_{fam}_atr2.0_TP2.0_max{mb}",
                    tf=tf, signal_family=fam, use_vix=False,
                    entry_mode="next_open", stop_mode="atr_2.0", tp_rr=2.0, max_bars=mb,
                    non_overlapping=True,
                ))

    # 3. Mean-Reversion / Fade (5m & 15m)
    for tf in ["5min", "15min"]:
        for fam in ["mr_sq_fire", "mr_bb_bo", "mr_ext_ema20", "mr_ext_ema25", "mr_ext_vwap25"]:
            for sm in ["atr_1.0", "atr_1.5", "atr_2.0", "atr_2.5", "atr_3.0"]:
                for rr in [1.0, 1.5, 2.0, 2.5]:
                    vs.append(PivotVariant(
                        name=f"MR_{tf}_{fam}_{sm}_TP{rr}",
                        tf=tf, signal_family=fam, use_vix=False,
                        entry_mode="next_open", stop_mode=sm, tp_rr=rr, max_bars=None,
                        non_overlapping=True,
                    ))
            for fm in ["ny930", "asia1900", "vix_calm", "adx_lo"]:
                for rr in [1.0, 1.5, 2.0, 2.5]:
                    vs.append(PivotVariant(
                        name=f"MR_{tf}_{fam}_{fm}_atr2.0_TP{rr}",
                        tf=tf, signal_family=fam, use_vix=False,
                        entry_mode="next_open", stop_mode="atr_2.0", tp_rr=rr, max_bars=None,
                        filter_mode=fm, non_overlapping=True,
                    ))
            for mb in [12, 24, 48]:
                vs.append(PivotVariant(
                    name=f"MR_{tf}_{fam}_atr2.0_TP1.5_max{mb}",
                    tf=tf, signal_family=fam, use_vix=False,
                    entry_mode="next_open", stop_mode="atr_2.0", tp_rr=1.5, max_bars=mb,
                    non_overlapping=True,
                ))

    # 4. Matched Random Controls (5m & 15m, plus RandomLong for bull-drift check)
    for tf in ["5min", "15min"]:
        for fam in ["Random", "RandomLong"]:
            for fm in ["all", "ny930", "asia1900", "adx_lo"]:
                for rr in [1.0, 1.5, 2.0, 2.5]:
                    vs.append(PivotVariant(
                        name=f"C_{fam}_{tf}_{fm}_atr2.0_TP{rr}",
                        tf=tf, signal_family=fam, use_vix=False,
                        entry_mode="next_open", stop_mode="atr_2.0", tp_rr=rr, max_bars=None,
                        filter_mode=fm, non_overlapping=True,
                    ))
    for rr in [1.0, 1.5, 2.0, 2.5]:
        vs.append(PivotVariant(
            name=f"C_RandomLong_15min_model_TP{rr}",
            tf="15min", signal_family="RandomLong", use_vix=False,
            entry_mode="next_open", stop_mode="model", tp_rr=rr, max_bars=None,
            filter_mode="all", non_overlapping=False,
        ))

    seen = set()
    uniq = []
    for v in vs:
        if v.name not in seen:
            seen.add(v.name)
            uniq.append(v)
    return uniq


def summarize_pooled(variant: PivotVariant, per_mkt: list[dict]) -> dict:
    n_sig = sum(x["n_signals"] for x in per_mkt)
    n_fill = sum(x["n_filled"] for x in per_mkt)
    n_res = sum(x["n_resolved"] for x in per_mkt)
    wins = sum(x["wins"] for x in per_mkt)
    if n_res == 0:
        return dict(variant=variant.name, tf=variant.tf, n_sig=n_sig, n_fill=n_fill, n=0,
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
        variant=variant.name,
        tf=variant.tf,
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
    ap = argparse.ArgumentParser(description="QSS Pivot Lab: 15m QSS, Pullbacks, Mean-Reversion (TRAIN ONLY)")
    ap.add_argument("--data-dir", type=Path, default=qb.DEFAULT_DATA_DIR)
    ap.add_argument("--vix-path", type=Path, default=None)
    ap.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS))
    ap.add_argument("--out-csv", type=Path, default=repo_dir / "pivot_results.csv")
    ap.add_argument("--per-mkt-csv", type=Path, default=repo_dir / "pivot_per_market_results.csv")
    args = ap.parse_args()

    vix_path = qb.resolve_vix(data_dir=args.data_dir, vix_path=args.vix_path)
    print("=== QSS Pivot Lab | STRICT TRAIN SPLIT (2024-01-01 .. < 2026-01-01) ===")

    cache = {"5min": {}, "15min": {}}
    for tf in ["5min", "15min"]:
        print(f"\nPreparing {tf} data across {len(args.markets)} markets...")
        for mk in args.markets:
            md = prepare_timeframe_data(mk, tf, args.data_dir, vix_path)
            cache[tf][mk] = md
            med_atr = float(np.nanmedian(md["atr"]))
            print(f"  {mk:7s} ({tf}): {md['n_bars']:>7d} bars, med_ATR={med_atr:.5g}, "
                  f"1x_cost={COST_PTS_BASE[mk]/max(med_atr,1e-9):.3f} ATR, "
                  f"Ref_sigs={int((md['signals'][('Refined', False)] != 0).sum())}")

    variants = build_pivot_variants()
    print(f"\nRunning {len(variants)} variants across {len(args.markets)} markets...")

    pooled_rows = []
    per_mkt_rows = []

    for v in variants:
        per_mkt_out = []
        for mk in args.markets:
            res = simulate_pivot_variant(cache[v.tf][mk], v, COST_PTS_BASE[mk])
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
                variant=v.name, tf=v.tf, market=mk,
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
    print("\n--- TOP 20 BY NET 1x AVG_R (POOLED) ---")
    print(df_pool.sort_values("net_1x_R", ascending=False).head(20).to_string(index=False))
    print("\n--- TOP 15 BY GROSS AVG_R (POOLED) ---")
    print(df_pool.sort_values("gross_avg_R", ascending=False).head(15).to_string(index=False))
    print("\n--- 15m QSS (Refined & Ultimate) ---")
    print(df_pool[df_pool.variant.str.startswith("Q15_")].head(30).to_string(index=False))
    print("\n--- RANDOM CONTROLS ---")
    print(df_pool[df_pool.variant.str.startswith("C_Random_")].to_string(index=False))


if __name__ == "__main__":
    main()
