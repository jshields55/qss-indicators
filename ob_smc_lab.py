"""
Rework 2: Order Blocks, Fair Value Gaps (FVG) & Liquidity Sweeps Lab
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31) across all 9 markets.
NEVER loads, tunes on, or evaluates 2026 holdout data.

Strict Zero-Look-Ahead Guarantees:
1. Confirmed swing pivots (left, right): pivot at `p` is ONLY visible at bar `t >= p + right`.
2. Order Blocks (OB): last opposite candle before a Break of Structure (close > confirmed
   swing high or close < confirmed swing low) ONLY becomes active at bar `t_bos + 1`
   (after the confirming BOS bar closes).
3. Fair Value Gaps (FVG): 3-candle imbalance [i-2, i-1, i] ONLY becomes active at bar `i + 1`
   (after candle `i` closes).
4. Liquidity Sweeps: wick beyond a confirmed un-swept swing H/L (`p + right < t`) with close
   back inside on bar `t`; entry starts at `t + 1` open (or pullback limit from `t + 1`).
5. Limit fills & intra-bar tie-breaking: matches `entry_exit_lab.py` — on limit fill bar `j`,
   SL is checked from `j` onward while TP is NEVER awarded on `j` (`tp_check_start = j + 1`).
6. Sequential non-overlapping trade locking (`next_free = exit_bar + 1`) per variant so `n`
   and `SE` are never inflated by overlapping positions.
7. Matched random controls: matched by timeframe, filter mask (e.g. NY 9:30, HTF 1h), and
   empirical Long/Short direction ratio to isolate true signal edge from 2024-2025 bull drift.

Usage:
    /Users/jayshields/qss-algo/.venv/bin/python /Users/jayshields/qss-algo/ob_smc_lab.py
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE

WARMUP_BARS = 120


def in_ny_window(idx: pd.DatetimeIndex, start_hhmm: int, end_hhmm: int) -> np.ndarray:
    ny = idx.tz_convert("America/New_York")
    hm = ny.hour * 100 + ny.minute
    return np.asarray((hm >= start_hhmm) & (hm < end_hhmm), dtype=bool)


def confirmed_swing_pivots(high: np.ndarray, low: np.ndarray, left: int, right: int) -> tuple[np.ndarray, np.ndarray]:
    """
    Detect swing highs and swing lows with zero look-ahead.
    Returns (sh_confirm_bar, sl_confirm_bar) boolean arrays and pivot values are at `t - right`.
    Specifically, `is_sh[t]` is True iff bar `p = t - right` is a swing high over `[p-left, p+right]`.
    """
    n = len(high)
    is_sh = np.zeros(n, dtype=bool)
    is_sl = np.zeros(n, dtype=bool)
    win = left + right + 1
    if n < win:
        return is_sh, is_sl

    wh = sliding_window_view(high, win)
    wl = sliding_window_view(low, win)
    mid_h = wh[:, left]
    mid_l = wl[:, left]

    # Strictly greater than left bars, >= right bars (unique tie-break on earliest/latest)
    left_h_max = wh[:, :left].max(axis=1)
    right_h_max = wh[:, left + 1 :].max(axis=1)
    sh_p = (mid_h > left_h_max) & (mid_h >= right_h_max)

    left_l_min = wl[:, :left].min(axis=1)
    right_l_min = wl[:, left + 1 :].min(axis=1)
    sl_p = (mid_l < left_l_min) & (mid_l <= right_l_min)

    # Confirm bar is p + right -> index in [left + right, n - 1]
    confirm_idx = np.arange(left + right, n)
    is_sh[confirm_idx[sh_p]] = True
    is_sl[confirm_idx[sl_p]] = True
    return is_sh, is_sl


def detect_smc_signals(
    df: pd.DataFrame,
    left: int = 5,
    right: int = 5,
    ob_lookback: int = 12,
    fvg_min_atr: float = 0.30,
    max_pivot_age: int = 96,
    max_mit_bars: int = 16,
) -> dict[str, dict[str, np.ndarray]]:
    """
    Compute causal SMC signals and structural zone levels on OHLCV DataFrame.
    Every signal at bar `t` uses strictly data <= `t`.
    """
    o = df["open"].to_numpy(dtype=float)
    h = df["high"].to_numpy(dtype=float)
    l = df["low"].to_numpy(dtype=float)
    c = df["close"].to_numpy(dtype=float)
    n = len(c)

    eps = max(float(np.median(c)) * 1e-7, 1e-9)
    atr = qb.rma(qb.true_range(df), 14).clip(lower=eps).to_numpy(dtype=float)
    rng = np.maximum(h - l, eps)
    body = np.abs(c - o)
    uw = (h - np.maximum(o, c)) / rng
    lw = (np.minimum(o, c) - l) / rng

    is_sh, is_sl = confirmed_swing_pivots(h, l, left, right)

    # Output arrays per setup family
    def empty_pack():
        return dict(
            sig=np.zeros(n, dtype=np.int8),
            zone_top=np.full(n, np.nan),
            zone_bot=np.full(n, np.nan),
            struct_sl=np.full(n, np.nan),
        )

    bos = empty_pack()       # BOS confirmation bar (with OB structural SL)
    ob_mit = empty_pack()    # OB limit mitigation starting t_bos + 1
    ob_bnc = empty_pack()    # OB mitigation + rejection candle bounce
    fvg_imm = empty_pack()   # FVG 3-candle completion bar
    fvg_mit = empty_pack()   # FVG limit mitigation starting i + 1
    fvg_bnc = empty_pack()   # FVG tap + bullish/bearish bounce close
    sweep = empty_pack()     # Liquidity sweep of confirmed swing H/L
    sweep_wick = empty_pack()  # Liquidity sweep with strong rejection wick >= 0.35
    sweep_fvg = empty_pack()   # Liquidity sweep followed within 6 bars by opposite FVG

    # Active confirmed swing levels for BOS & sweeps: list of (confirm_bar, level_px)
    active_sh: list[tuple[int, float]] = []
    active_sl: list[tuple[int, float]] = []
    last_sh_bos_px = np.nan
    last_sl_bos_px = np.nan
    bos_high_broken = False
    bos_low_broken = False

    # Active unmitigated OBs and FVGs for bounce triggers:
    # (created_bar, side, top, bot, struct_sl)
    active_obs: list[tuple[int, int, float, float, float]] = []
    active_fvgs: list[tuple[int, int, float, float, float]] = []

    last_bull_sweep_bar = -10**9
    last_bear_sweep_bar = -10**9

    for t in range(WARMUP_BARS, n - 2):
        # 1. Register any newly confirmed swing pivots at bar t (pivot was at t - right)
        if is_sh[t]:
            px = h[t - right]
            active_sh.append((t, px))
            last_sh_bos_px = px
            bos_high_broken = False
        if is_sl[t]:
            px = l[t - right]
            active_sl.append((t, px))
            last_sl_bos_px = px
            bos_low_broken = False

        # Prune aged pivots
        if active_sh:
            active_sh = [(cb, px) for (cb, px) in active_sh if (t - cb) <= max_pivot_age]
        if active_sl:
            active_sl = [(cb, px) for (cb, px) in active_sl if (t - cb) <= max_pivot_age]

        # 2. Check active OB bounces (active OBs created at < t)
        next_obs = []
        for cb, side, ztop, zbot, ssl in active_obs:
            if (t - cb) > max_mit_bars:
                continue
            if side == 1:
                if c[t] < zbot:
                    continue  # invalidated
                if l[t] <= ztop and c[t] > o[t] and c[t] >= zbot:
                    if ob_bnc["sig"][t] == 0:
                        ob_bnc["sig"][t] = 1
                        ob_bnc["zone_top"][t] = ztop
                        ob_bnc["zone_bot"][t] = zbot
                        ob_bnc["struct_sl"][t] = ssl
                    continue  # consumed once bounced
            else:
                if c[t] > ztop:
                    continue  # invalidated
                if h[t] >= zbot and c[t] < o[t] and c[t] <= ztop:
                    if ob_bnc["sig"][t] == 0:
                        ob_bnc["sig"][t] = -1
                        ob_bnc["zone_top"][t] = ztop
                        ob_bnc["zone_bot"][t] = zbot
                        ob_bnc["struct_sl"][t] = ssl
                    continue
            next_obs.append((cb, side, ztop, zbot, ssl))
        active_obs = next_obs

        # 3. Check active FVG bounces (active FVGs created at < t)
        next_fvgs = []
        for cb, side, ztop, zbot, ssl in active_fvgs:
            if (t - cb) > max_mit_bars:
                continue
            if side == 1:
                if c[t] < zbot:
                    continue
                if l[t] <= ztop and c[t] > o[t] and c[t] >= zbot:
                    if fvg_bnc["sig"][t] == 0:
                        fvg_bnc["sig"][t] = 1
                        fvg_bnc["zone_top"][t] = ztop
                        fvg_bnc["zone_bot"][t] = zbot
                        fvg_bnc["struct_sl"][t] = ssl
                    continue
            else:
                if c[t] > ztop:
                    continue
                if h[t] >= zbot and c[t] < o[t] and c[t] <= ztop:
                    if fvg_bnc["sig"][t] == 0:
                        fvg_bnc["sig"][t] = -1
                        fvg_bnc["zone_top"][t] = ztop
                        fvg_bnc["zone_bot"][t] = zbot
                        fvg_bnc["struct_sl"][t] = ssl
                    continue
            next_fvgs.append((cb, side, ztop, zbot, ssl))
        active_fvgs = next_fvgs

        # 4. Break of Structure (BOS) + Order Block detection (last opposite candle before BOS)
        bull_bos = (not bos_high_broken) and np.isfinite(last_sh_bos_px) and (c[t] > last_sh_bos_px) and (body[t] >= 0.30 * rng[t])
        bear_bos = (not bos_low_broken) and np.isfinite(last_sl_bos_px) and (c[t] < last_sl_bos_px) and (body[t] >= 0.30 * rng[t])

        if bull_bos:
            bos_high_broken = True
            # Find last bearish candle in [t - ob_lookback, t - 1]
            ob_idx = -1
            for k in range(t - 1, max(WARMUP_BARS, t - ob_lookback) - 1, -1):
                if c[k] < o[k]:
                    ob_idx = k
                    break
            if ob_idx != -1:
                ztop, zbot = h[ob_idx], l[ob_idx]
                ssl = zbot - 0.20 * atr[t]
                bos["sig"][t] = 1
                bos["zone_top"][t] = ztop
                bos["zone_bot"][t] = zbot
                bos["struct_sl"][t] = ssl
                ob_mit["sig"][t] = 1
                ob_mit["zone_top"][t] = ztop
                ob_mit["zone_bot"][t] = zbot
                ob_mit["struct_sl"][t] = ssl
                active_obs.append((t, 1, ztop, zbot, ssl))

        if bear_bos:
            bos_low_broken = True
            ob_idx = -1
            for k in range(t - 1, max(WARMUP_BARS, t - ob_lookback) - 1, -1):
                if c[k] > o[k]:
                    ob_idx = k
                    break
            if ob_idx != -1:
                ztop, zbot = h[ob_idx], l[ob_idx]
                ssl = ztop + 0.20 * atr[t]
                if bos["sig"][t] == 0:
                    bos["sig"][t] = -1
                    bos["zone_top"][t] = ztop
                    bos["zone_bot"][t] = zbot
                    bos["struct_sl"][t] = ssl
                    ob_mit["sig"][t] = -1
                    ob_mit["zone_top"][t] = ztop
                    ob_mit["zone_bot"][t] = zbot
                    ob_mit["struct_sl"][t] = ssl
                active_obs.append((t, -1, ztop, zbot, ssl))

        # 5. Fair Value Gap (FVG) completion at bar t (uses t-2, t-1, t)
        bull_gap = l[t] - h[t - 2]
        bear_gap = l[t - 2] - h[t]
        if bull_gap >= fvg_min_atr * atr[t] and c[t - 1] > o[t - 1]:
            ztop, zbot = l[t], h[t - 2]
            ssl = l[t - 1] - 0.20 * atr[t]
            fvg_imm["sig"][t] = 1
            fvg_imm["zone_top"][t] = ztop
            fvg_imm["zone_bot"][t] = zbot
            fvg_imm["struct_sl"][t] = ssl
            fvg_mit["sig"][t] = 1
            fvg_mit["zone_top"][t] = ztop
            fvg_mit["zone_bot"][t] = zbot
            fvg_mit["struct_sl"][t] = ssl
            active_fvgs.append((t, 1, ztop, zbot, ssl))
            if (t - last_bull_sweep_bar) <= 6:
                sweep_fvg["sig"][t] = 1
                sweep_fvg["zone_top"][t] = ztop
                sweep_fvg["zone_bot"][t] = zbot
                sweep_fvg["struct_sl"][t] = ssl
        elif bear_gap >= fvg_min_atr * atr[t] and c[t - 1] < o[t - 1]:
            ztop, zbot = l[t - 2], h[t]
            ssl = h[t - 1] + 0.20 * atr[t]
            fvg_imm["sig"][t] = -1
            fvg_imm["zone_top"][t] = ztop
            fvg_imm["zone_bot"][t] = zbot
            fvg_imm["struct_sl"][t] = ssl
            fvg_mit["sig"][t] = -1
            fvg_mit["zone_top"][t] = ztop
            fvg_mit["zone_bot"][t] = zbot
            fvg_mit["struct_sl"][t] = ssl
            active_fvgs.append((t, -1, ztop, zbot, ssl))
            if (t - last_bear_sweep_bar) <= 6:
                sweep_fvg["sig"][t] = -1
                sweep_fvg["zone_top"][t] = ztop
                sweep_fvg["zone_bot"][t] = zbot
                sweep_fvg["struct_sl"][t] = ssl

        # 6. Liquidity Sweeps (strictly against confirmed pivots with cb < t)
        # Check bull sweep (wick below confirmed swing low, close back above)
        swept_low = False
        new_active_sl = []
        for cb, px in active_sl:
            if cb < t and l[t] < px:
                if not swept_low and c[t] > px:
                    swept_low = True
                # Level was breached (swept or broken), remove from un-swept pool
            else:
                new_active_sl.append((cb, px))
        active_sl = new_active_sl

        swept_high = False
        new_active_sh = []
        for cb, px in active_sh:
            if cb < t and h[t] > px:
                if not swept_high and c[t] < px:
                    swept_high = True
            else:
                new_active_sh.append((cb, px))
        active_sh = new_active_sh

        if swept_low and not swept_high:
            ssl = l[t] - 0.20 * atr[t]
            sweep["sig"][t] = 1
            sweep["struct_sl"][t] = ssl
            last_bull_sweep_bar = t
            if lw[t] >= 0.35 and c[t] > o[t]:
                sweep_wick["sig"][t] = 1
                sweep_wick["struct_sl"][t] = ssl
        elif swept_high and not swept_low:
            ssl = h[t] + 0.20 * atr[t]
            sweep["sig"][t] = -1
            sweep["struct_sl"][t] = ssl
            last_bear_sweep_bar = t
            if uw[t] >= 0.35 and c[t] < o[t]:
                sweep_wick["sig"][t] = -1
                sweep_wick["struct_sl"][t] = ssl

    return {
        "bos": bos,
        "ob_mit": ob_mit,
        "ob_bnc": ob_bnc,
        "fvg_imm": fvg_imm,
        "fvg_mit": fvg_mit,
        "fvg_bnc": fvg_bnc,
        "sweep": sweep,
        "sweep_wick": sweep_wick,
        "sweep_fvg": sweep_fvg,
    }


@dataclass(frozen=True)
class SmcVariant:
    name: str
    family: str       # "BOS" | "OB_MIT" | "OB_BNC" | "FVG_IMM" | "FVG_MIT" | "FVG_BNC" | "SWEEP" | "SWEEP_WICK" | "SWEEP_FVG" | "CTRL"
    tf: str           # "5min" | "15min"
    setup_key: str    # key in smc_packs or "rand_*"
    entry_mode: str   # "next_open" | "gz_fav" | "zone_edge" | "zone_mid"
    stop_mode: str    # "atr_2.0" | "struct_cap"
    tp1_rr: float
    tp2_rr: float
    partial_frac: float = 0.0
    move_be: bool = False
    filter_mode: str = "all"   # "all" | "htf1h" | "ny930" | "rvol15" | "htf1h_ny930"
    mit_bars: int = 16
    golden_bars: int = 8
    max_bars: int | None = None


def simulate_smc_variant(prep: dict, v: SmcVariant, cost_pts: float) -> dict:
    """
    Simulate one SMC variant strictly on TRAIN with zero intra-bar look-ahead
    and sequential non-overlapping locking (`next_free = exit_bar + 1`).
    """
    O = prep["O"]
    H = prep["H"]
    L = prep["L"]
    C = prep["C"]
    atr = prep["atr"]
    n = len(C)

    pack = prep["packs"][v.setup_key]
    sig_arr = pack["sig"].copy()
    ztop_arr = pack["zone_top"]
    zbot_arr = pack["zone_bot"]
    ssl_arr = pack["struct_sl"]

    if v.filter_mode in ("htf1h", "htf_align"):
        sig_arr = np.where((sig_arr == 1) & prep["hu_htf"], 1, np.where((sig_arr == -1) & prep["hd_htf"], -1, 0))
    elif v.filter_mode == "ny930":
        sig_arr = np.where(prep["ny930"], sig_arr, 0)
    elif v.filter_mode == "rvol15":
        sig_arr = np.where(prep["rvol"] >= 1.5, sig_arr, 0)
    elif v.filter_mode == "htf1h_ny930":
        m_1h = np.where((sig_arr == 1) & prep["hu_htf"], 1, np.where((sig_arr == -1) & prep["hd_htf"], -1, 0))
        sig_arr = np.where(prep["ny930"], m_1h, 0)

    sig_indices = np.flatnonzero(sig_arr != 0)
    if len(sig_indices) == 0:
        return dict(n_signals=0, n_filled=0, n_resolved=0, n_long=0, wins=0.0,
                    gross_R=np.array([]), net_1x_R=np.array([]), net_2x_R=np.array([]),
                    risk_atr=np.array([]))

    gross_list: list[float] = []
    net1_list: list[float] = []
    net2_list: list[float] = []
    win_list: list[float] = []
    side_list: list[int] = []
    risk_atr_list: list[float] = []
    n_signals = 0
    n_filled = 0
    next_free = 0

    for i in sig_indices:
        if i < next_free or i + 2 >= n:
            continue
        side = int(sig_arr[i])
        c_i = C[i]
        atr_i = max(float(atr[i]), 1e-9)
        n_signals += 1

        # Reference risk for Golden Zone sizing & limit invalidation
        if np.isfinite(ssl_arr[i]):
            raw_r = (c_i - ssl_arr[i]) if side == 1 else (ssl_arr[i] - c_i)
            r_ref = float(np.clip(raw_r, 0.6 * atr_i, 2.8 * atr_i))
        else:
            r_ref = 2.0 * atr_i
        sig_sl_ref = c_i - side * r_ref

        if v.entry_mode == "next_open":
            entry_bar = i + 1
            fill_px = float(O[i + 1])
            sl_check_start = i + 1
            tp_check_start = i + 1
        elif v.entry_mode in ("gz_fav", "gz_inner", "zone_edge", "zone_mid"):
            if v.entry_mode in ("gz_fav", "gz_inner"):
                off = 0.30 if v.entry_mode == "gz_fav" else 0.18
                limit_px = c_i - side * off * r_ref
                win_bars = v.golden_bars
                inv_sl = sig_sl_ref
                inv_tp = c_i + side * 2.5 * r_ref
            else:
                zt, zb = float(ztop_arr[i]), float(zbot_arr[i])
                if not (np.isfinite(zt) and np.isfinite(zb)):
                    continue
                if v.entry_mode == "zone_edge":
                    limit_px = zt if side == 1 else zb
                else:
                    limit_px = 0.5 * (zt + zb)
                win_bars = v.mit_bars
                inv_sl = zb if side == 1 else zt
                inv_tp = c_i + side * 2.5 * r_ref

            # Limit must be passive (at or better than signal close)
            if (side == 1 and limit_px > c_i) or (side == -1 and limit_px < c_i):
                limit_px = c_i

            filled = False
            fill_bar = -1
            fill_px = np.nan
            max_j = min(i + win_bars, n - 2)
            for j in range(i + 1, max_j + 1):
                if side == 1:
                    if O[j] <= inv_sl or O[j] >= inv_tp:
                        break
                    if O[j] <= limit_px:
                        filled, fill_bar, fill_px = True, j, float(O[j])
                        break
                    if L[j] <= limit_px:
                        filled, fill_bar, fill_px = True, j, float(limit_px)
                        break
                    if L[j] <= inv_sl or H[j] >= inv_tp:
                        break
                else:
                    if O[j] >= inv_sl or O[j] <= inv_tp:
                        break
                    if O[j] >= limit_px:
                        filled, fill_bar, fill_px = True, j, float(O[j])
                        break
                    if H[j] >= limit_px:
                        filled, fill_bar, fill_px = True, j, float(limit_px)
                        break
                    if H[j] >= inv_sl or L[j] <= inv_tp:
                        break

            if not filled:
                continue
            entry_bar = fill_bar
            sl_check_start = fill_bar
            tp_check_start = fill_bar + 1  # Zero intra-bar look-ahead
        else:
            raise ValueError(f"Unknown entry_mode: {v.entry_mode}")

        # Determine SL & TP from fill_px
        if v.stop_mode == "atr_2.0":
            risk_pts = 2.0 * atr_i
            sl_px = fill_px - side * risk_pts
        elif v.stop_mode == "struct_cap":
            if np.isfinite(ssl_arr[i]):
                raw_d = (fill_px - ssl_arr[i]) if side == 1 else (ssl_arr[i] - fill_px)
                risk_pts = float(np.clip(raw_d, 0.60 * atr_i, 2.80 * atr_i))
            else:
                risk_pts = 2.0 * atr_i
            sl_px = fill_px - side * risk_pts
        else:
            raise ValueError(f"Unknown stop_mode: {v.stop_mode}")

        if risk_pts <= 0.0:
            continue

        tp1_px = fill_px + side * v.tp1_rr * risk_pts
        tp2_px = fill_px + side * v.tp2_rr * risk_pts
        n_filled += 1

        # Resolve trade forward (conservative SL-first tie-breaking)
        end_bar = n - 1 if v.max_bars is None else min(entry_bar + v.max_bars, n - 1)
        tp1_hit = False
        cur_sl = sl_px
        realized_R = None
        exit_bar = end_bar

        for k in range(sl_check_start, end_bar + 1):
            can_tp = k >= tp_check_start
            if side == 1:
                sl_t = L[k] <= cur_sl
                tp1_t = can_tp and (not tp1_hit) and (H[k] >= tp1_px)
                tp2_t = can_tp and (H[k] >= tp2_px)
            else:
                sl_t = H[k] >= cur_sl
                tp1_t = can_tp and (not tp1_hit) and (L[k] <= tp1_px)
                tp2_t = can_tp and (L[k] <= tp2_px)

            if sl_t:
                if not tp1_hit:
                    realized_R = -1.0
                else:
                    rem = 0.0 if v.move_be else -1.0
                    realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * rem
                exit_bar = k
                break

            if v.partial_frac <= 0.0:
                if tp1_t:
                    realized_R = v.tp1_rr
                    exit_bar = k
                    break
            else:
                if not tp1_hit:
                    if tp1_t:
                        tp1_hit = True
                        if v.move_be:
                            adverse = (L[k] <= fill_px) if side == 1 else (H[k] >= fill_px)
                            if tp2_t and not adverse:
                                realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * v.tp2_rr
                                exit_bar = k
                                break
                            cur_sl = fill_px
                        else:
                            if tp2_t:
                                realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * v.tp2_rr
                                exit_bar = k
                                break
                else:
                    if tp2_t:
                        realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * v.tp2_rr
                        exit_bar = k
                        break

        if realized_R is None:
            if v.max_bars is None:
                continue  # unresolved at end of TRAIN -> do not leak into 2026
            exit_R = side * (C[end_bar] - fill_px) / risk_pts
            if not tp1_hit:
                realized_R = exit_R
            else:
                realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * exit_R

        cost_R = cost_pts / risk_pts
        gross_list.append(realized_R)
        net1_list.append(realized_R - cost_R)
        net2_list.append(realized_R - 2.0 * cost_R)
        win_list.append(1.0 if realized_R > 0 else 0.0)
        side_list.append(side)
        risk_atr_list.append(risk_pts / atr_i)
        next_free = exit_bar + 1

    return dict(
        n_signals=n_signals,
        n_filled=n_filled,
        n_resolved=len(gross_list),
        n_long=sum(1 for s in side_list if s == 1),
        wins=float(sum(win_list)),
        gross_R=np.asarray(gross_list, dtype=float),
        net_1x_R=np.asarray(net1_list, dtype=float),
        net_2x_R=np.asarray(net2_list, dtype=float),
        risk_atr=np.asarray(risk_atr_list, dtype=float),
    )


def build_matched_random_pack(n: int, target_count: int, long_frac: float, seed: int = 42) -> dict[str, np.ndarray]:
    """Deterministic matched-direction-ratio random control pack."""
    rng = np.random.default_rng(seed)
    pool = np.arange(WARMUP_BARS, n - 10)
    k = min(max(1, target_count), len(pool))
    pick = np.sort(rng.choice(pool, size=k, replace=False))
    sides = np.where(rng.random(k) < long_frac, 1, -1).astype(np.int8)
    sig = np.zeros(n, dtype=np.int8)
    sig[pick] = sides
    nan_arr = np.full(n, np.nan)
    return dict(sig=sig, zone_top=nan_arr, zone_bot=nan_arr, struct_sl=nan_arr)


def prepare_market_tf(market: str, tf: str, data_dir: Path) -> dict:
    # Always load 5min strictly on TRAIN first, then resample cleanly for 15m/1h/4h
    df_5m = qb.load_market(market, data_dir=data_dir, split="train", tf="5min")
    assert not df_5m.empty, f"Empty {market}"
    assert df_5m.index.max() < qb.HOLDOUT_START, "Holdout leak detected!"
    df = df_5m if tf == "5min" else qb.resample_ohlcv(df_5m, rule=tf)
    assert not df.empty, f"Empty {market} {tf}"
    assert df.index.max() < qb.HOLDOUT_START, "Holdout leak detected!"

    htf_rule = {"5min": "1h", "15min": "1h", "1h": "4h", "4h": "1D"}[tf]

    c = df["close"]
    eps = max(float(c.median()) * 1e-7, 1e-9)
    atr = qb.rma(qb.true_range(df), 14).clip(lower=eps).to_numpy(dtype=float)
    hu_htf, hd_htf = qb.htf_trend(df, htf_rule, 10, 20)
    avg_vol = df["volume"].rolling(20).mean()
    rvol = (df["volume"] / avg_vol).where(avg_vol > 0, 0.0).to_numpy(dtype=float)
    ny930 = in_ny_window(df.index, 930, 1130)

    packs = detect_smc_signals(df, left=5, right=5, ob_lookback=12, fvg_min_atr=0.30, max_pivot_age=96, max_mit_bars=16)

    n = len(df)
    rand_n = n // 8 if tf in ("5min", "15min") else max(n // 3, min(n - WARMUP_BARS - 20, 2000))
    packs["rand_50_50"] = build_matched_random_pack(n, rand_n, 0.50, seed=42)
    packs["rand_long_65"] = build_matched_random_pack(n, rand_n, 0.65, seed=43)
    packs["rand_long_100"] = build_matched_random_pack(n, rand_n, 1.00, seed=44)
    packs["rand_short_100"] = build_matched_random_pack(n, rand_n, 0.00, seed=45)

    return dict(
        market=market,
        tf=tf,
        O=df["open"].to_numpy(dtype=float),
        H=df["high"].to_numpy(dtype=float),
        L=df["low"].to_numpy(dtype=float),
        C=c.to_numpy(dtype=float),
        atr=atr,
        hu_htf=hu_htf.to_numpy(dtype=bool),
        hd_htf=hd_htf.to_numpy(dtype=bool),
        rvol=rvol,
        ny930=ny930,
        packs=packs,
    )


def build_variants(tfs: list[str] | tuple[str, ...] = ("5min", "15min")) -> list[SmcVariant]:
    variants: list[SmcVariant] = []

    core_families_ltf = [
        ("BOS", "bos", ["next_open", "gz_fav"]),
        ("OB_MIT", "ob_mit", ["zone_edge", "zone_mid"]),
        ("OB_BNC", "ob_bnc", ["next_open", "gz_fav"]),
        ("FVG_IMM", "fvg_imm", ["next_open", "gz_fav"]),
        ("FVG_MIT", "fvg_mit", ["zone_edge", "zone_mid"]),
        ("FVG_BNC", "fvg_bnc", ["next_open", "gz_fav"]),
        ("SWEEP", "sweep", ["next_open", "gz_fav"]),
        ("SWEEP_WICK", "sweep_wick", ["next_open", "gz_fav"]),
        ("SWEEP_FVG", "sweep_fvg", ["next_open", "gz_fav"]),
    ]

    core_families_htf = [
        ("FVG_MIT", "fvg_mit", ["zone_edge", "zone_mid", "gz_inner", "gz_fav"]),
        ("FVG_IMM", "fvg_imm", ["next_open", "gz_inner", "gz_fav"]),
        ("FVG_BNC", "fvg_bnc", ["next_open", "gz_inner", "gz_fav"]),
        ("OB_BNC", "ob_bnc", ["next_open", "gz_inner", "gz_fav"]),
        ("OB_MIT", "ob_mit", ["zone_edge", "zone_mid"]),
        ("BOS", "bos", ["next_open", "gz_inner", "gz_fav"]),
        ("SWEEP_FVG", "sweep_fvg", ["next_open", "gz_inner", "gz_fav"]),
        ("SWEEP_WICK", "sweep_wick", ["next_open", "gz_inner", "gz_fav"]),
    ]

    for tf in tfs:
        is_htf = tf in ("1h", "4h")
        fams = core_families_htf if is_htf else core_families_ltf
        for fam, skey, entries in fams:
            for em in entries:
                for sm in ("atr_2.0", "struct_cap"):
                    for tp in (1.5, 2.0, 2.5):
                        variants.append(
                            SmcVariant(
                                name=f"{tf}_{fam}_{em}_{sm}_TP{tp:.1f}",
                                family=fam,
                                tf=tf,
                                setup_key=skey,
                                entry_mode=em,
                                stop_mode=sm,
                                tp1_rr=tp,
                                tp2_rr=tp,
                                filter_mode="all",
                            )
                        )

        if is_htf:
            htf_filter_targets = [
                ("FVG_MIT", "fvg_mit", "zone_edge"),
                ("FVG_MIT", "fvg_mit", "zone_mid"),
                ("OB_BNC", "ob_bnc", "next_open"),
                ("OB_BNC", "ob_bnc", "gz_inner"),
                ("BOS", "bos", "next_open"),
                ("BOS", "bos", "gz_inner"),
                ("SWEEP_FVG", "sweep_fvg", "next_open"),
                ("SWEEP_FVG", "sweep_fvg", "gz_inner"),
            ]
            for fam, skey, em in htf_filter_targets:
                for flt in ("htf_align", "rvol15"):
                    for sm in ("atr_2.0", "struct_cap"):
                        for tp in (1.5, 2.0, 2.5):
                            variants.append(
                                SmcVariant(
                                    name=f"{tf}_{fam}_{flt}_{em}_{sm}_TP{tp:.1f}",
                                    family=fam,
                                    tf=tf,
                                    setup_key=skey,
                                    entry_mode=em,
                                    stop_mode=sm,
                                    tp1_rr=tp,
                                    tp2_rr=tp,
                                    filter_mode=flt,
                                )
                            )
            for fam, skey, em in htf_filter_targets:
                variants.append(
                    SmcVariant(
                        name=f"{tf}_{fam}_{em}_struct_cap_PARTIAL_BE",
                        family=fam,
                        tf=tf,
                        setup_key=skey,
                        entry_mode=em,
                        stop_mode="struct_cap",
                        tp1_rr=1.5,
                        tp2_rr=2.5,
                        partial_frac=0.5,
                        move_be=True,
                        filter_mode="all",
                    )
                )
            for rkey in ("rand_50_50", "rand_long_65", "rand_long_100", "rand_short_100"):
                for flt in ("all", "htf_align"):
                    for tp in (1.5, 2.0, 2.5):
                        variants.append(
                            SmcVariant(
                                name=f"{tf}_CTRL_{rkey}_{flt}_atr2.0_TP{tp:.1f}",
                                family="CTRL",
                                tf=tf,
                                setup_key=rkey,
                                entry_mode="next_open",
                                stop_mode="atr_2.0",
                                tp1_rr=tp,
                                tp2_rr=tp,
                                filter_mode=flt,
                            )
                        )
        else:
            filter_targets = [
                ("BOS", "bos", "next_open"),
                ("OB_MIT", "ob_mit", "zone_mid"),
                ("OB_BNC", "ob_bnc", "next_open"),
                ("FVG_MIT", "fvg_mit", "zone_mid"),
                ("FVG_BNC", "fvg_bnc", "next_open"),
                ("SWEEP", "sweep", "next_open"),
                ("SWEEP_WICK", "sweep_wick", "next_open"),
                ("SWEEP_FVG", "sweep_fvg", "next_open"),
            ]
            for fam, skey, em in filter_targets:
                for flt in ("htf1h", "ny930", "rvol15", "htf1h_ny930"):
                    for sm in ("atr_2.0", "struct_cap"):
                        for tp in (1.5, 2.5):
                            variants.append(
                                SmcVariant(
                                    name=f"{tf}_{fam}_{flt}_{em}_{sm}_TP{tp:.1f}",
                                    family=fam,
                                    tf=tf,
                                    setup_key=skey,
                                    entry_mode=em,
                                    stop_mode=sm,
                                    tp1_rr=tp,
                                    tp2_rr=tp,
                                    filter_mode=flt,
                                )
                            )
            for fam, skey, em in filter_targets:
                variants.append(
                    SmcVariant(
                        name=f"{tf}_{fam}_{em}_struct_cap_PARTIAL_BE",
                        family=fam,
                        tf=tf,
                        setup_key=skey,
                        entry_mode=em,
                        stop_mode="struct_cap",
                        tp1_rr=1.5,
                        tp2_rr=2.5,
                        partial_frac=0.5,
                        move_be=True,
                        filter_mode="all",
                    )
                )
            for rkey in ("rand_50_50", "rand_long_65", "rand_long_100", "rand_short_100"):
                for flt in ("all", "htf1h", "ny930"):
                    for tp in (1.5, 2.0, 2.5):
                        variants.append(
                            SmcVariant(
                                name=f"{tf}_CTRL_{rkey}_{flt}_atr2.0_TP{tp:.1f}",
                                family="CTRL",
                                tf=tf,
                                setup_key=rkey,
                                entry_mode="next_open",
                                stop_mode="atr_2.0",
                                tp1_rr=tp,
                                tp2_rr=tp,
                                filter_mode=flt,
                            )
                        )

    return variants


def summarize_array(arr: np.ndarray) -> tuple[float, float]:
    if len(arr) == 0:
        return np.nan, np.nan
    mean = float(np.mean(arr))
    se = float(np.std(arr, ddof=1) / np.sqrt(len(arr))) if len(arr) > 1 else np.nan
    return mean, se


def run_lab(data_dir: Path, markets: list[str], tfs: list[str], out_dir: Path, out_prefix: str) -> None:
    variants = build_variants(tfs)
    print(f"Prepared {len(variants)} variants across {len(markets)} markets, tfs={tfs} (TRAIN 2024-2025 ONLY).")

    # Load and detect SMC signals once per (tf, market)
    prepped: dict[tuple[str, str], dict] = {}
    for tf in tfs:
        for mk in markets:
            p = prepare_market_tf(mk, tf, data_dir)
            prepped[(tf, mk)] = p
            counts = {k: int((p["packs"][k]["sig"] != 0).sum()) for k in ("bos", "ob_mit", "ob_bnc", "fvg_imm", "fvg_mit", "fvg_bnc", "sweep", "sweep_wick", "sweep_fvg")}
            print(f"[{tf:5s} {mk:6s}] bars={len(p['C']):,} | raw signals: " + ", ".join(f"{k}={v}" for k, v in counts.items()))

    per_mkt_rows: list[dict] = []
    pooled_rows: list[dict] = []

    for v in variants:
        g_all, n1_all, n2_all, ra_all = [], [], [], []
        tot_sig = 0
        tot_fill = 0
        tot_long = 0
        tot_wins = 0.0

        for mk in markets:
            p = prepped[(v.tf, mk)]
            res = simulate_smc_variant(p, v, COST_PTS_BASE[mk])
            n_res = res["n_resolved"]
            tot_sig += res["n_signals"]
            tot_fill += res["n_filled"]
            tot_long += res["n_long"]
            tot_wins += res["wins"]

            gm, gse = summarize_array(res["gross_R"])
            n1m, _ = summarize_array(res["net_1x_R"])
            n2m, _ = summarize_array(res["net_2x_R"])
            wr = (res["wins"] / n_res) if n_res > 0 else np.nan
            wr_se = float(np.sqrt(wr * (1.0 - wr) / n_res)) if (n_res > 0 and np.isfinite(wr)) else np.nan
            fill_pct = (100.0 * res["n_filled"] / res["n_signals"]) if res["n_signals"] > 0 else np.nan
            lpct = (100.0 * res["n_long"] / n_res) if n_res > 0 else np.nan

            per_mkt_rows.append(
                dict(
                    variant=v.name,
                    family=v.family,
                    tf=v.tf,
                    entry_mode=v.entry_mode,
                    stop_mode=v.stop_mode,
                    filter_mode=v.filter_mode,
                    tp1_rr=v.tp1_rr,
                    tp2_rr=v.tp2_rr,
                    market=mk,
                    n_signals=res["n_signals"],
                    n_filled=res["n_filled"],
                    n=n_res,
                    long_pct=round(lpct, 1) if np.isfinite(lpct) else np.nan,
                    fill_pct=round(fill_pct, 2) if np.isfinite(fill_pct) else np.nan,
                    win_pct=round(100.0 * wr, 2) if np.isfinite(wr) else np.nan,
                    SE_win_pct=round(100.0 * wr_se, 2) if np.isfinite(wr_se) else np.nan,
                    gross_avg_R=round(gm, 4) if np.isfinite(gm) else np.nan,
                    SE_R=round(gse, 4) if np.isfinite(gse) else np.nan,
                    net_1x_R=round(n1m, 4) if np.isfinite(n1m) else np.nan,
                    net_2x_R=round(n2m, 4) if np.isfinite(n2m) else np.nan,
                    med_risk_atr=round(float(np.median(res["risk_atr"])), 3) if len(res["risk_atr"]) else np.nan,
                )
            )
            if n_res > 0:
                g_all.append(res["gross_R"])
                n1_all.append(res["net_1x_R"])
                n2_all.append(res["net_2x_R"])
                ra_all.append(res["risk_atr"])

        if g_all:
            G = np.concatenate(g_all)
            N1 = np.concatenate(n1_all)
            N2 = np.concatenate(n2_all)
            RA = np.concatenate(ra_all)
            n_tot = len(G)
            gm, gse = summarize_array(G)
            n1m, _ = summarize_array(N1)
            n2m, _ = summarize_array(N2)
            wr = tot_wins / n_tot
            wr_se = float(np.sqrt(wr * (1.0 - wr) / n_tot))
            fill_pct = (100.0 * tot_fill / tot_sig) if tot_sig > 0 else np.nan
            lpct = 100.0 * tot_long / n_tot
            med_ra = float(np.median(RA))
        else:
            n_tot = 0
            gm = gse = n1m = n2m = wr = wr_se = fill_pct = lpct = med_ra = np.nan

        pooled_rows.append(
            dict(
                variant=v.name,
                family=v.family,
                tf=v.tf,
                entry_mode=v.entry_mode,
                stop_mode=v.stop_mode,
                filter_mode=v.filter_mode,
                tp1_rr=v.tp1_rr,
                tp2_rr=v.tp2_rr,
                n_signals=tot_sig,
                n_filled=tot_fill,
                n=n_tot,
                long_pct=round(lpct, 1) if np.isfinite(lpct) else np.nan,
                fill_pct=round(fill_pct, 2) if np.isfinite(fill_pct) else np.nan,
                win_pct=round(100.0 * wr, 2) if np.isfinite(wr) else np.nan,
                SE_win_pct=round(100.0 * wr_se, 2) if np.isfinite(wr_se) else np.nan,
                gross_avg_R=round(gm, 4) if np.isfinite(gm) else np.nan,
                SE_R=round(gse, 4) if np.isfinite(gse) else np.nan,
                net_1x_R=round(n1m, 4) if np.isfinite(n1m) else np.nan,
                net_2x_R=round(n2m, 4) if np.isfinite(n2m) else np.nan,
                med_risk_atr=round(med_ra, 3) if np.isfinite(med_ra) else np.nan,
            )
        )

    df_mkt = pd.DataFrame(per_mkt_rows)
    df_pool = pd.DataFrame(pooled_rows)

    # Attach matched random baseline (50/50 AND direction-mix matched via rand_long_100/rand_short_100)
    ctrl_map = {}
    for rkey_lbl in ("rand_50_50", "rand_long_100", "rand_short_100"):
        sub = df_pool[df_pool["variant"].str.contains(f"CTRL_{rkey_lbl}")]
        for _, r in sub.iterrows():
            ctrl_map[(rkey_lbl, r["tf"], r["filter_mode"], r["tp1_rr"])] = (r["gross_avg_R"], r["net_1x_R"])

    ctrl_gross_col, ctrl_dir_col = [], []
    for _, r in df_pool.iterrows():
        flt_key = r["filter_mode"] if r["filter_mode"] in ("all", "htf1h", "htf_align", "ny930") else "all"
        tp_key = r["tp1_rr"] if r["tp1_rr"] in (1.5, 2.0, 2.5) else 1.5
        cg, _ = ctrl_map.get(("rand_50_50", r["tf"], flt_key, tp_key), (np.nan, np.nan))
        lg, _ = ctrl_map.get(("rand_long_100", r["tf"], flt_key, tp_key), (np.nan, np.nan))
        sg, _ = ctrl_map.get(("rand_short_100", r["tf"], flt_key, tp_key), (np.nan, np.nan))
        lp = r["long_pct"] / 100.0 if np.isfinite(r["long_pct"]) else 0.5
        dir_g = round(lp * lg + (1.0 - lp) * sg, 4) if (np.isfinite(lg) and np.isfinite(sg)) else np.nan
        ctrl_gross_col.append(cg)
        ctrl_dir_col.append(dir_g)
    df_pool["ctrl_gross_R"] = ctrl_gross_col
    df_pool["ctrl_dir_gross_R"] = ctrl_dir_col

    df_pool.to_csv(out_dir / f"{out_prefix}_results.csv", index=False)
    df_mkt.to_csv(out_dir / f"{out_prefix}_per_market_results.csv", index=False)

    # --- Console Summary ---
    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 25)
    non_ctrl = df_pool[df_pool["family"] != "CTRL"]

    print("\n" + "=" * 120)
    print(f"OB / FVG / SWEEP LAB SUMMARY ({len(non_ctrl)} strategy variants + {len(df_pool)-len(non_ctrl)} controls, TRAIN 2024-2025)")
    print(f"  net_1x_R > 0: {int((non_ctrl['net_1x_R'] > 0).sum())} / {len(non_ctrl)}")
    print(f"  net_2x_R > 0: {int((non_ctrl['net_2x_R'] > 0).sum())} / {len(non_ctrl)}")
    print(f"  net_1x_R >= +0.10: {int((non_ctrl['net_1x_R'] >= 0.10).sum())} / {len(non_ctrl)}")
    print("=" * 120)

    print("\n--- TOP 20 BY net_1x_R (min n=200) ---")
    top = non_ctrl[non_ctrl["n"] >= 200].sort_values("net_1x_R", ascending=False).head(20)
    print(top[["variant", "n", "long_pct", "fill_pct", "win_pct", "SE_win_pct", "gross_avg_R", "SE_R", "net_1x_R", "net_2x_R", "ctrl_dir_gross_R", "med_risk_atr"]].to_string(index=False))

    print("\n--- TOP 15 BY gross_avg_R (min n=200) ---")
    top_g = non_ctrl[non_ctrl["n"] >= 200].sort_values("gross_avg_R", ascending=False).head(15)
    print(top_g[["variant", "n", "long_pct", "fill_pct", "win_pct", "SE_win_pct", "gross_avg_R", "SE_R", "net_1x_R", "net_2x_R", "ctrl_dir_gross_R", "med_risk_atr"]].to_string(index=False))

    print("\n--- BEST VARIANT PER FAMILY ---")
    best_fam = non_ctrl[non_ctrl["n"] >= 100].sort_values("net_1x_R", ascending=False).groupby(["tf", "family"], as_index=False).first()
    print(best_fam.sort_values(["tf", "net_1x_R"], ascending=[True, False])[["tf", "family", "variant", "n", "long_pct", "fill_pct", "win_pct", "gross_avg_R", "SE_R", "net_1x_R", "net_2x_R", "ctrl_dir_gross_R"]].to_string(index=False))

    print("\n--- MATCHED RANDOM CONTROLS ---")
    print(df_pool[df_pool["family"] == "CTRL"][["variant", "n", "win_pct", "gross_avg_R", "SE_R", "net_1x_R", "net_2x_R"]].to_string(index=False))


def main() -> None:
    parser = argparse.ArgumentParser(description="Rework 2: OB / FVG / Liquidity Sweep Lab (TRAIN 2024-2025 ONLY).")
    parser.add_argument("--data-dir", default=str(qb.DEFAULT_DATA_DIR))
    parser.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS), choices=list(qb.ALL_MARKETS))
    parser.add_argument("--tfs", nargs="+", default=["5min", "15min"], choices=["5min", "15min", "1h", "4h"])
    parser.add_argument("--out-dir", default="/Users/jayshields/qss-algo")
    parser.add_argument("--out-prefix", default="ob_smc")
    args = parser.parse_args()
    run_lab(Path(args.data_dir), args.markets, args.tfs, Path(args.out_dir), args.out_prefix)


if __name__ == "__main__":
    main()
