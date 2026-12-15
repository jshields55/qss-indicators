"""
Entry & Exit Laboratory for QSS Algo (STRICTLY TRAIN SPLIT: 2024-01-01 to 2025-12-31).
NEVER loads or evaluates 2026 holdout data.

Tests:
1. Entry timing: signal-bar close vs next-bar open vs Golden Zone pullback limits
   (zone top/mid/bottom/inner within golden_bars_forward=8 bars, zero intra-bar look-ahead).
2. Stop geometry: fixed 1.0..3.0 ATR vs structural EMA20/VWAP stops (uncapped & capped).
3. Exit logic: 1.5R..3.0R targets, partials + move SL to break-even at TP1, and max holding time stops.
4. Per-instrument realistic spread/slippage sensitivity across all 9 markets.
5. Multiple-testing logging: every variant logged with n, fill_rate, win_rate, SE, gross/net avg_R.
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

import qss_backtest as qb

TRAIN_START = "2024-01-01"
TRAIN_END_EXCL = "2026-01-01"  # Strict cutoff: 2024-01-01 <= t < 2026-01-01

# Fallback dataset map in case qss_backtest isn't queried directly, synced with data/
FALLBACK_DATASETS = {
    "US30": "usa30idxusd-m5-bid-2024-01-01-2026-12-14.csv",
    "SPX500": "usa500idxusd-m5-bid-2024-01-01-2026-12-14.csv",
    "NAS100": "usatechidxusd-m5-bid-2024-01-01-2026-12-14.csv",
    "DAX": "deuidxeur-m5-bid-2024-01-01-2026-12-14.csv",
    "XAUUSD": "xauusd-m5-bid-2024-01-01-2026-12-14.csv",
    "XAGUSD": "xagusd-m5-bid-2024-01-01-2026-12-14.csv",
    "USDJPY": "usdjpy-m5-bid-2024-01-01-2026-12-14.csv",
    "GBPUSD": "gbpusd-m5-bid-2024-01-01-2026-12-14.csv",
    "BTCUSD": "btcusd-m5-bid-2024-01-01-2026-12-14.csv",
}

# Realistic retail CFD / Dukascopy round-trip spread + slippage (in price units).
# Base (1x) = typical spread + minor 2-side slippage; Stress (2x) = wide/volatile spread+slippage.
COST_PTS_BASE = {
    "US30": 3.5,       # ~2.5 pt spread + 1.0 pt slip (~0.19 ATR)
    "SPX500": 0.7,     # ~0.5 pt spread + 0.2 pt slip (~0.25 ATR)
    "NAS100": 2.5,     # ~1.7 pt spread + 0.8 pt slip (~0.18 ATR)
    "DAX": 2.5,        # ~1.7 pt spread + 0.8 pt slip (~0.21 ATR)
    "XAUUSD": 0.50,    # ~$0.35 spread + $0.15 slip (~0.26 ATR)
    "XAGUSD": 0.025,   # ~$0.020 spread + $0.005 slip (~0.56 ATR)
    "USDJPY": 0.012,   # ~0.8 pip spread + 0.4 pip slip (~0.20 ATR)
    "GBPUSD": 0.00012, # ~0.8 pip spread + 0.4 pip slip (~0.31 ATR)
    "BTCUSD": 50.0,    # ~$35 spread + $15 slip (~0.39 ATR)
}


def load_train(market: str, data_dir: Path) -> pd.DataFrame:
    df_train = qb.load_market(market, data_dir=data_dir, split="train")
    assert not df_train.empty, f"Empty train split for {market}"
    assert df_train.index.max() < qb.HOLDOUT_START, "Holdout leakage!"
    return df_train


@dataclass(frozen=True)
class Variant:
    name: str
    model: str              # "Refined" | "Ultimate" | "Random"
    use_vix: bool
    entry_mode: str         # "close" | "next_open" | "gz_fav" | "gz_inner" | "gz_mid" | "gz_shallow"
    stop_mode: str          # "model" | "atr_1.0" | "atr_1.5" | "atr_2.0" | "atr_2.5" | "atr_3.0" | "model_cap_2.5" | "model_cap_2.0"
    tp1_rr: float
    tp2_rr: float
    partial_frac: float     # 0.0 = all-out at tp1_rr; 0.5 = 50% at tp1_rr + 50% at tp2_rr
    move_be: bool           # move remaining SL to break-even after tp1 hit
    max_bars: int | None    # time stop in bars from fill bar; None = no time stop
    golden_bars: int = 8
    cancel_at_tp1: bool = False
    keep_ref_targets: bool = False  # True = keep signal's SL & TP prices on pullback fill
    filter_mode: str = "all"        # "all" | "first2h_rvol" | "first2h" | "ny930" | "high_vol" | "ny930_high_vol" | "no_sq_fire"


def _in_window(idx: pd.DatetimeIndex, a: int, b: int) -> np.ndarray:
    ny = idx.tz_convert("America/New_York")
    hm = ny.hour * 100 + ny.minute
    return (hm >= a) & (hm < b)


def prepare_market(market: str, data_dir: Path, vix_path: Path):
    df = load_train(market, data_dir)
    vx = qb.vix_flags(df, str(vix_path))

    # Precompute signals on strictly TRAIN data
    tR_novix, _ = qb.refined_signals(df, vix=None)
    tR_vix, _ = qb.refined_signals(df, vix=vx)
    tU_novix, _ = qb.ultimate_signals(df, vix=None)
    tU_vix, _ = qb.ultimate_signals(df, vix=vx)

    # Extra context arrays for stop/filter experiments
    c = df["close"]
    h = df["high"]
    l = df["low"]
    e20 = qb.ema(c, 20).to_numpy()
    vw = qb.vwap_daily(df, (h + l + c) / 3).to_numpy()
    atr = tR_novix["atr"].to_numpy()

    avg_vol = df["volume"].rolling(20).mean()
    rvol = (df["volume"] / avg_vol).where(avg_vol > 0, 0.0).to_numpy()
    ny930 = _in_window(df.index, 930, 1130)
    first2h = ny930 | _in_window(df.index, 1900, 2100)
    atr_rank = qb.percentrank(pd.Series(atr, index=df.index), 100).to_numpy()
    high_vol = atr_rank >= 85.0
    _, bb_up, bb_dn, kc_up, kc_dn = qb.squeeze_parts(df, 20)
    in_sq = (bb_up < kc_up) & (bb_dn > kc_dn)
    sq_recent = in_sq.shift(1).fillna(False).astype(float).rolling(8, min_periods=1).max() > 0
    lsf = (sq_recent & qb.crossover(c, bb_up)).to_numpy()
    ssf = (sq_recent & qb.crossunder(c, bb_dn)).to_numpy()
    sq_fire = lsf | ssf

    # Matched random control (same signal count as Refined VIX-off, 50/50 side, same ATR stops)
    rng = np.random.default_rng(42)
    n_sig = int((tR_novix["sig"] != 0).sum())
    n = len(df)
    cand = np.arange(200, n - 500)
    pick = np.sort(rng.choice(cand, min(n_sig, len(cand)), replace=False))
    sig_rand = np.zeros(n, dtype=np.int8)
    sig_rand[pick] = rng.choice(np.array([1, -1], dtype=np.int8), len(pick))
    c_arr = c.to_numpy()
    tRand = pd.DataFrame({
        "sig": sig_rand,
        "sl_long": np.minimum(c_arr - 2.0 * atr, np.minimum(e20, vw)),
        "sl_short": np.maximum(c_arr + 2.0 * atr, np.maximum(e20, vw)),
        "atr": atr,
    }, index=df.index)

    c_list = c_arr.tolist()
    return {
        "market": market,
        "df": df,
        "O": df["open"].to_numpy().tolist(),
        "H": h.to_numpy().tolist(),
        "L": l.to_numpy().tolist(),
        "C": c_list,
        "e20": e20,
        "vw": vw,
        "atr": atr.tolist(),
        "rvol": rvol,
        "ny930": ny930,
        "first2h": first2h,
        "high_vol": high_vol,
        "sq_fire": sq_fire,
        "signals": {
            ("Refined", False): tR_novix,
            ("Refined", True): tR_vix,
            ("Ultimate", False): tU_novix,
            ("Ultimate", True): tU_vix,
            ("Random", False): tRand,
            ("Random", True): tRand,
        },
    }


def _compute_sl(stop_mode: str, side: int, fill_px: float, sig_sl: float, atr_i: float) -> float:
    atr_safe = max(atr_i, 1e-9)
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


def simulate_variant(mkt_data: dict, v: Variant, cost_pts: float):
    """
    Simulate a single entry/exit variant on one market's TRAIN data.
    Returns dict of trade-level arrays/metrics.
    """
    O = mkt_data["O"]
    H = mkt_data["H"]
    L = mkt_data["L"]
    C = mkt_data["C"]
    atr = mkt_data["atr"]
    n = len(C)

    t = mkt_data["signals"][(v.model, v.use_vix)]
    sig_arr = t["sig"].to_numpy().copy()
    if v.filter_mode == "first2h":
        sig_arr = np.where(mkt_data["first2h"], sig_arr, 0)
    elif v.filter_mode == "first2h_rvol":
        sig_arr = np.where(mkt_data["first2h"] & (mkt_data["rvol"] >= 1.5), sig_arr, 0)
    elif v.filter_mode == "ny930":
        sig_arr = np.where(mkt_data["ny930"], sig_arr, 0)
    elif v.filter_mode == "high_vol":
        sig_arr = np.where(mkt_data["high_vol"], sig_arr, 0)
    elif v.filter_mode == "ny930_high_vol":
        sig_arr = np.where(mkt_data["ny930"] & mkt_data["high_vol"], sig_arr, 0)
    elif v.filter_mode == "no_sq_fire":
        sig_arr = np.where(~mkt_data["sq_fire"], sig_arr, 0)

    slL_arr = t["sl_long"].to_numpy()
    slS_arr = t["sl_short"].to_numpy()

    sig_indices = np.flatnonzero(sig_arr != 0)
    n_signals = len(sig_indices)
    if n_signals == 0:
        return dict(n_signals=0, n_filled=0, n_resolved=0, wins=0.0,
                    gross_R=np.array([]), net_R_1x=np.array([]), net_R_2x=np.array([]),
                    risk_atr=np.array([]), hold_bars=np.array([]))

    gross_R_list = []
    net1_list = []
    net2_list = []
    win_list = []
    risk_atr_list = []
    hold_bars_list = []
    n_filled = 0

    gz_offsets = {
        "gz_fav": -0.30,
        "gz_inner": -0.18,
        "gz_mid": 0.00,
        "gz_shallow": +0.30,
    }

    for i in sig_indices:
        if i + 2 >= n:
            continue
        side = int(sig_arr[i])
        c_i = C[i]
        atr_i = max(float(atr[i]), 1e-9)
        sig_sl = float(slL_arr[i] if side == 1 else slS_arr[i])
        R_ref = (c_i - sig_sl) if side == 1 else (sig_sl - c_i)
        if R_ref <= 0:
            continue

        # --- Step 1: Determine entry bar & fill price (ZERO look-ahead) ---
        if v.entry_mode == "close":
            entry_bar = i
            fill_px = float(c_i)
            sl_check_start = i + 1
            tp_check_start = i + 1
        elif v.entry_mode == "next_open":
            entry_bar = i + 1
            fill_px = float(O[i + 1])
            # Filled at exact open of bar i+1 -> full bar i+1 happens after entry
            sl_check_start = i + 1
            tp_check_start = i + 1
        elif v.entry_mode in gz_offsets:
            off = gz_offsets[v.entry_mode]
            # For Long: off=-0.30 => limit below close (pullback). off=+0.30 => above close.
            # For Short: off=-0.30 => limit above close (pullback).
            limit_px = c_i + side * off * R_ref
            tp1_ref = c_i + side * 1.5 * R_ref
            tp2_ref = c_i + side * 2.5 * R_ref
            cancel_tp = tp1_ref if v.cancel_at_tp1 else tp2_ref

            filled = False
            fill_bar = -1
            fill_px = np.nan
            gapped_open_fill = False

            max_j = min(i + v.golden_bars, n - 2)
            for j in range(i + 1, max_j + 1):
                # Check if open already invalidated setup before fill
                if side == 1:
                    if O[j] <= sig_sl or O[j] >= cancel_tp:
                        break
                    if O[j] <= limit_px:
                        filled = True
                        fill_bar = j
                        fill_px = float(O[j])
                        gapped_open_fill = True
                        break
                    if L[j] <= limit_px:
                        filled = True
                        fill_bar = j
                        fill_px = float(limit_px)
                        gapped_open_fill = False
                        break
                    # If not filled on bar j, check invalidation during bar j
                    if L[j] <= sig_sl or H[j] >= cancel_tp:
                        break
                else:
                    if O[j] >= sig_sl or O[j] <= cancel_tp:
                        break
                    if O[j] >= limit_px:
                        filled = True
                        fill_bar = j
                        fill_px = float(O[j])
                        gapped_open_fill = True
                        break
                    if H[j] >= limit_px:
                        filled = True
                        fill_bar = j
                        fill_px = float(limit_px)
                        gapped_open_fill = False
                        break
                    if H[j] >= sig_sl or L[j] <= cancel_tp:
                        break

            if not filled:
                continue

            entry_bar = fill_bar
            # Zero intra-bar look-ahead:
            # - SL is checked starting on fill_bar (price had to pass limit_px to reach SL)
            # - TP is NEVER awarded on fill_bar (checked strictly from fill_bar + 1)
            sl_check_start = fill_bar
            tp_check_start = fill_bar + 1
        else:
            raise ValueError(f"Unknown entry_mode: {v.entry_mode}")

        # --- Step 2: Determine SL & TP levels ---
        if v.keep_ref_targets and v.entry_mode in gz_offsets:
            sl_px = sig_sl
            risk_pts = (fill_px - sl_px) if side == 1 else (sl_px - fill_px)
            if risk_pts <= 0:
                continue
            tp1_px = c_i + side * v.tp1_rr * R_ref
            tp2_px = c_i + side * v.tp2_rr * R_ref
            tp1_R_actual = side * (tp1_px - fill_px) / risk_pts
            tp2_R_actual = side * (tp2_px - fill_px) / risk_pts
        else:
            sl_px = _compute_sl(v.stop_mode, side, fill_px, sig_sl, atr_i)
            risk_pts = (fill_px - sl_px) if side == 1 else (sl_px - fill_px)
            if risk_pts <= 0:
                continue
            tp1_px = fill_px + side * v.tp1_rr * risk_pts
            tp2_px = fill_px + side * v.tp2_rr * risk_pts
            tp1_R_actual = v.tp1_rr
            tp2_R_actual = v.tp2_rr

        n_filled += 1

        # --- Step 3: Walk forward to resolve trade ---
        end_bar = n - 1 if v.max_bars is None else min(entry_bar + v.max_bars, n - 1)
        tp1_hit = False
        cur_sl = sl_px
        realized_R = None
        exit_bar = end_bar

        for k in range(sl_check_start, end_bar + 1):
            can_tp = k >= tp_check_start
            if side == 1:
                sl_touched = L[k] <= cur_sl
                tp1_touched = can_tp and (not tp1_hit) and (H[k] >= tp1_px)
                tp2_touched = can_tp and (H[k] >= tp2_px)
            else:
                sl_touched = H[k] >= cur_sl
                tp1_touched = can_tp and (not tp1_hit) and (L[k] <= tp1_px)
                tp2_touched = can_tp and (L[k] <= tp2_px)

            # Conservative intra-bar ordering: active SL always checked BEFORE TP
            if sl_touched:
                if not tp1_hit:
                    realized_R = -1.0
                else:
                    # Partial already closed at TP1; remaining (1 - partial_frac) hits BE or original SL
                    rem_R = 0.0 if v.move_be else -1.0
                    realized_R = v.partial_frac * tp1_R_actual + (1.0 - v.partial_frac) * rem_R
                exit_bar = k
                break

            if v.partial_frac <= 0.0:
                # All-out at TP1
                if tp1_touched:
                    realized_R = tp1_R_actual
                    exit_bar = k
                    break
            else:
                if not tp1_hit:
                    if tp1_touched:
                        tp1_hit = True
                        if v.move_be:
                            # If TP2 also touched on same bar, only award if bar did not pull back through fill_px
                            adverse_touch = (L[k] <= fill_px) if side == 1 else (H[k] >= fill_px)
                            if tp2_touched and not adverse_touch:
                                realized_R = v.partial_frac * tp1_R_actual + (1.0 - v.partial_frac) * tp2_R_actual
                                exit_bar = k
                                break
                            cur_sl = fill_px  # Move SL to break-even for bar k+1 onward
                        else:
                            if tp2_touched:
                                realized_R = v.partial_frac * tp1_R_actual + (1.0 - v.partial_frac) * tp2_R_actual
                                exit_bar = k
                                break
                else:
                    # Already hit TP1 on earlier bar, now checking cur_sl (already checked above) vs TP2
                    if tp2_touched:
                        realized_R = v.partial_frac * tp1_R_actual + (1.0 - v.partial_frac) * tp2_R_actual
                        exit_bar = k
                        break

        # Time stop or end-of-train resolution
        if realized_R is None:
            if v.max_bars is None:
                # Unresolved at end of 2025 train data -> exclude (consistent with build_trades)
                continue
            if entry_bar + v.max_bars >= n:
                continue
            exit_bar = entry_bar + v.max_bars
            exit_px = float(C[exit_bar])
            rem_R = side * (exit_px - fill_px) / risk_pts
            if tp1_hit:
                realized_R = v.partial_frac * tp1_R_actual + (1.0 - v.partial_frac) * rem_R
            else:
                realized_R = rem_R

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


def build_variants() -> list[Variant]:
    vs = []

    # 1. Baseline & Entry Timing Comparison (Refined, VIX off & on, TP=1.5R and TP=2.5R)
    for use_vix in [False, True]:
        vtag = "vixOn" if use_vix else "vixOff"
        for em in ["close", "next_open", "gz_shallow", "gz_mid", "gz_inner", "gz_fav"]:
            for rr in [1.5, 2.5]:
                vs.append(Variant(
                    name=f"E1_Ref_{vtag}_{em}_TP{rr}",
                    model="Refined", use_vix=use_vix, entry_mode=em,
                    stop_mode="model", tp1_rr=rr, tp2_rr=rr,
                    partial_frac=0.0, move_be=False, max_bars=None,
                ))

    # 1b. Golden Zone keeping original Signal SL & Signal TP prices (expanded R:R on pullback)
    for em in ["gz_mid", "gz_inner", "gz_fav"]:
        for rr in [1.5, 2.5]:
            vs.append(Variant(
                name=f"E2_Ref_vixOff_{em}_keepRefTP{rr}",
                model="Refined", use_vix=False, entry_mode=em,
                stop_mode="model", tp1_rr=rr, tp2_rr=rr,
                partial_frac=0.0, move_be=False, max_bars=None,
                keep_ref_targets=True,
            ))

    # 1c. Golden Zone with TP1 early-cancel sensitivity
    for em in ["gz_inner", "gz_fav"]:
        vs.append(Variant(
            name=f"E3_Ref_vixOff_{em}_cancelTP1_TP1.5",
            model="Refined", use_vix=False, entry_mode=em,
            stop_mode="model", tp1_rr=1.5, tp2_rr=1.5,
            partial_frac=0.0, move_be=False, max_bars=None,
            cancel_at_tp1=True,
        ))

    # 1d. Ultimate baseline & Golden Zone (uncapped vs capped stop)
    for sm in ["model", "model_cap_2.5", "atr_2.0"]:
        for em in ["close", "next_open", "gz_inner", "gz_fav"]:
            for rr in [1.5, 2.5]:
                vs.append(Variant(
                    name=f"E4_Ult_vixOff_{sm}_{em}_TP{rr}",
                    model="Ultimate", use_vix=False, entry_mode=em,
                    stop_mode=sm, tp1_rr=rr, tp2_rr=rr,
                    partial_frac=0.0, move_be=False, max_bars=None,
                ))

    # 2. Stop Multiplier Grid (Next-Bar Open & Pullback Inner, Refined VIX-off)
    for sm in ["atr_1.0", "atr_1.5", "atr_2.0", "atr_2.5", "atr_3.0", "model", "model_cap_2.0", "model_cap_2.5"]:
        for em in ["next_open", "gz_inner"]:
            for rr in [1.5, 2.0, 2.5, 3.0]:
                vs.append(Variant(
                    name=f"S1_Ref_vixOff_{sm}_{em}_TP{rr}",
                    model="Refined", use_vix=False, entry_mode=em,
                    stop_mode=sm, tp1_rr=rr, tp2_rr=rr,
                    partial_frac=0.0, move_be=False, max_bars=None,
                ))

    # 3. Partials + Move SL to Break-Even at TP1
    for em in ["next_open", "gz_inner", "gz_fav"]:
        for tp1, tp2 in [(1.0, 2.0), (1.0, 2.5), (1.5, 2.5), (1.5, 3.0)]:
            for be in [False, True]:
                btag = "BE" if be else "noBE"
                vs.append(Variant(
                    name=f"P1_Ref_vixOff_{em}_split_{tp1}_{tp2}_{btag}",
                    model="Refined", use_vix=False, entry_mode=em,
                    stop_mode="model", tp1_rr=tp1, tp2_rr=tp2,
                    partial_frac=0.5, move_be=be, max_bars=None,
                ))

    # 4. Max Holding Time Stops
    for em in ["next_open", "gz_inner"]:
        for mb in [12, 24, 48, 96]:
            for rr in [1.5, 2.5]:
                vs.append(Variant(
                    name=f"T1_Ref_vixOff_{em}_max{mb}_TP{rr}",
                    model="Refined", use_vix=False, entry_mode=em,
                    stop_mode="model", tp1_rr=rr, tp2_rr=rr,
                    partial_frac=0.0, move_be=False, max_bars=mb,
                ))

    # 5. Session + RVOL filter with Golden Zone / Next-bar open
    for fm in ["first2h", "first2h_rvol"]:
        for em in ["next_open", "gz_inner", "gz_fav"]:
            for rr in [1.5, 2.5]:
                vs.append(Variant(
                    name=f"F1_Ref_vixOn_{fm}_{em}_TP{rr}",
                    model="Refined", use_vix=True, entry_mode=em,
                    stop_mode="model", tp1_rr=rr, tp2_rr=rr,
                    partial_frac=0.0, move_be=False, max_bars=None,
                    filter_mode=fm,
                ))

    # 5b. Feature-auditor driven filters (NY 9:30-11:30, high_vol>=85%, no_sq_fire)
    for fm in ["ny930", "high_vol", "ny930_high_vol", "no_sq_fire"]:
        for em in ["next_open", "gz_inner"]:
            for rr in [1.5, 2.5]:
                vs.append(Variant(
                    name=f"F2_Ref_vixOn_{fm}_{em}_TP{rr}",
                    model="Refined", use_vix=True, entry_mode=em,
                    stop_mode="model", tp1_rr=rr, tp2_rr=rr,
                    partial_frac=0.0, move_be=False, max_bars=None,
                    filter_mode=fm,
                ))

    # 6. Random Entry Control (benchmark)
    for em in ["close", "next_open", "gz_inner", "gz_fav"]:
        for rr in [1.5, 2.5]:
            vs.append(Variant(
                name=f"C1_Random_{em}_TP{rr}",
                model="Random", use_vix=False, entry_mode=em,
                stop_mode="model", tp1_rr=rr, tp2_rr=rr,
                partial_frac=0.0, move_be=False, max_bars=None,
            ))
    for rr in [1.5, 2.5]:
        vs.append(Variant(
            name=f"C1_Random_ny930_next_open_TP{rr}",
            model="Random", use_vix=False, entry_mode="next_open",
            stop_mode="model", tp1_rr=rr, tp2_rr=rr,
            partial_frac=0.0, move_be=False, max_bars=None,
            filter_mode="ny930",
        ))

    # Deduplicate by name just in case
    seen = set()
    uniq = []
    for v in vs:
        if v.name not in seen:
            seen.add(v.name)
            uniq.append(v)
    return uniq


def summarize_pooled(variant_name: str, per_mkt: list[dict]) -> dict:
    n_sig = sum(x["n_signals"] for x in per_mkt)
    n_fill = sum(x["n_filled"] for x in per_mkt)
    n_res = sum(x["n_resolved"] for x in per_mkt)
    wins = sum(x["wins"] for x in per_mkt)
    if n_res == 0:
        return dict(variant=variant_name, n_sig=n_sig, n_fill=n_fill, n=0,
                    fill_rate=0.0, win_rate=np.nan, se_win=np.nan,
                    gross_avg_R=np.nan, se_R=np.nan, net_1x_R=np.nan, net_2x_R=np.nan,
                    med_risk_atr=np.nan, med_hold=np.nan)
    gR = np.concatenate([x["gross_R"] for x in per_mkt if len(x["gross_R"]) > 0])
    n1 = np.concatenate([x["net_R_1x"] for x in per_mkt if len(x["net_R_1x"]) > 0])
    n2 = np.concatenate([x["net_R_2x"] for x in per_mkt if len(x["net_R_2x"]) > 0])
    ra = np.concatenate([x["risk_atr"] for x in per_mkt if len(x["risk_atr"]) > 0])
    hb = np.concatenate([x["hold_bars"] for x in per_mkt if len(x["hold_bars"]) > 0])

    wr = wins / n_res
    se_win = 100.0 * np.sqrt(wr * (1.0 - wr) / n_res)
    se_r = float(np.std(gR, ddof=1) / np.sqrt(n_res)) if n_res > 1 else np.nan
    return dict(
        variant=variant_name,
        n_sig=n_sig,
        n_fill=n_fill,
        n=n_res,
        fill_rate=round(100.0 * n_fill / n_sig, 1) if n_sig > 0 else 0.0,
        win_rate=round(100.0 * wr, 2),
        se_win=round(se_win, 2),
        gross_avg_R=round(float(np.mean(gR)), 4),
        se_R=round(se_r, 4),
        net_1x_R=round(float(np.mean(n1)), 4),
        net_2x_R=round(float(np.mean(n2)), 4),
        med_risk_atr=round(float(np.median(ra)), 2),
        med_hold=round(float(np.median(hb)), 1),
    )


def main():
    ap = argparse.ArgumentParser(description="QSS Entry & Exit Lab (TRAIN 2024-2025 ONLY)")
    repo_dir = Path(__file__).resolve().parent
    ap.add_argument("--data-dir", type=Path, default=qb.DEFAULT_DATA_DIR)
    ap.add_argument("--vix-path", type=Path, default=None)
    ap.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS))
    ap.add_argument("--out-csv", type=Path, default=repo_dir / "entry_exit_results.csv")
    ap.add_argument("--per-mkt-csv", type=Path, default=repo_dir / "entry_exit_per_market_results.csv")
    args = ap.parse_args()

    vix_path = qb.resolve_vix(data_dir=args.data_dir, vix_path=args.vix_path)
    print(f"=== QSS Entry & Exit Lab | STRICT TRAIN SPLIT ({TRAIN_START} .. < {TRAIN_END_EXCL}) ===")
    print(f"Markets ({len(args.markets)}): {', '.join(args.markets)}")

    mkt_cache = {}
    for mk in args.markets:
        md = prepare_market(mk, args.data_dir, vix_path)
        mkt_cache[mk] = md
        med_atr = float(np.nanmedian(md["atr"]))
        cost_atr = COST_PTS_BASE[mk] / max(med_atr, 1e-9)
        print(f"  Loaded {mk:7s}: {len(md['df']):>7d} bars "
              f"({md['df'].index[0].strftime('%Y-%m-%d')} -> {md['df'].index[-1].strftime('%Y-%m-%d')}), "
              f"med_ATR={med_atr:.5g}, 1x_cost={COST_PTS_BASE[mk]:.5g} ({cost_atr:.3f} ATR), "
              f"Ref_sigs={int((md['signals'][('Refined', False)]['sig'] != 0).sum())}")

    variants = build_variants()
    print(f"\nRunning {len(variants)} variants across {len(args.markets)} markets (total {len(variants)*len(args.markets)} runs)...")

    pooled_rows = []
    per_mkt_rows = []

    for v in variants:
        per_mkt_out = []
        for mk in args.markets:
            res = simulate_variant(mkt_cache[mk], v, COST_PTS_BASE[mk])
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
                variant=v.name, market=mk,
                n_sig=res["n_signals"], n_fill=res["n_filled"], n=n_r,
                fill_rate=round(100.0 * res["n_filled"] / res["n_signals"], 1) if res["n_signals"] > 0 else 0.0,
                win_rate=round(100.0 * wr, 2) if n_r > 0 else np.nan,
                se_win=round(se_w, 2) if n_r > 0 else np.nan,
                gross_avg_R=round(g_mean, 4) if n_r > 0 else np.nan,
                se_R=round(se_r, 4) if n_r > 0 else np.nan,
                net_1x_R=round(n1_mean, 4) if n_r > 0 else np.nan,
                net_2x_R=round(n2_mean, 4) if n_r > 0 else np.nan,
            ))
        pooled_rows.append(summarize_pooled(v.name, per_mkt_out))

    df_pool = pd.DataFrame(pooled_rows)
    df_pm = pd.DataFrame(per_mkt_rows)
    df_pool.to_csv(args.out_csv, index=False)
    df_pm.to_csv(args.per_mkt_csv, index=False)

    print(f"\nLogged ALL {len(df_pool)} variants to {args.out_csv} and per-market rows to {args.per_mkt_csv}")

    print("\n--- TOP 15 BY NET 1x AVG_R (POOLED) ---")
    print(df_pool.sort_values("net_1x_R", ascending=False).head(15).to_string(index=False))

    print("\n--- TOP 15 BY GROSS AVG_R (POOLED) ---")
    print(df_pool.sort_values("gross_avg_R", ascending=False).head(15).to_string(index=False))

    print("\n--- ENTRY TIMING COMPARISON (E1/E2 Refined VIX-off) ---")
    sub_e = df_pool[df_pool["variant"].str.startswith(("E1_Ref_vixOff", "E2_Ref_vixOff", "E3_Ref_vixOff", "C1_Random"))]
    print(sub_e.to_string(index=False))

    print("\n--- STOP GRID COMPARISON (S1 Refined VIX-off, TP=1.5R & 2.5R) ---")
    sub_s = df_pool[df_pool["variant"].str.startswith("S1_") & df_pool["variant"].str.endswith(("TP1.5", "TP2.5"))]
    print(sub_s.to_string(index=False))

    print("\n--- PARTIALS + BE (P1) & TIME STOPS (T1) ---")
    sub_pt = df_pool[df_pool["variant"].str.startswith(("P1_", "T1_"))]
    print(sub_pt.to_string(index=False))


if __name__ == "__main__":
    main()
