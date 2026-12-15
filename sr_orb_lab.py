"""
Rework 1: Support & Resistance + Opening Range Breakouts (STRICTLY TRAIN SPLIT: 2024-01-01 to 2025-12-31).
NEVER loads or evaluates 2026 holdout data.

Strict zero look-ahead rules:
1. Swing pivots (left, right) are ONLY active starting at bar `pivot_idx + right`.
2. PDH/PDL strictly use the prior completed NY session day (17:00 ET rollover).
3. ORB ranges (NY 9:30-9:45, NY 9:30-10:00, London 3:00-3:30, Asia 19:00-19:30 ET)
   are ONLY tradeable AFTER the ORB window closes.
4. Reuses exact COST_PTS_BASE 1x/2x spread+slippage table and zero-lookahead
   entry/SL/TP simulator (next_open and Golden Zone limit pullbacks within 8 bars,
   sl_check_start=fill_bar, tp_check_start=fill_bar+1) with non-overlapping lock.
5. Every variant is compared against a matched random control (same tf, session mask,
   long/short proportion, signal count, stop/entry/target geometry).
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import time
import zlib
import numpy as np
import pandas as pd

import qss_backtest as qb

# Exact retail CFD / Dukascopy round-trip spread + slippage (price units) from entry_exit_lab.py
COST_PTS_BASE = {
    "US30": 3.5,
    "SPX500": 0.7,
    "NAS100": 2.5,
    "DAX": 2.5,
    "XAUUSD": 0.50,
    "XAGUSD": 0.025,
    "USDJPY": 0.012,
    "GBPUSD": 0.00012,
    "BTCUSD": 50.0,
}


@dataclass(frozen=True)
class SRVariant:
    name: str
    tf: str                 # "5min" | "15min"
    family: str             # "ORB" | "PDHL" | "PIVOT"
    setup: str              # setup key in signals dict
    filt: str               # "all" | "rvol" | "htf30m" | "htf1h" | "vix_ok" | "htf1h_rvol"
    entry_mode: str         # "next_open" | "gz_fav" | "gz_inner"
    stop_mode: str          # "atr_2.0" | "struct"
    tp_rr: float            # 1.5 | 2.0 | 2.5
    golden_bars: int = 8


def _ny_time_parts(idx: pd.DatetimeIndex):
    ny = idx.tz_convert("America/New_York")
    hm = (ny.hour * 100 + ny.minute).to_numpy()
    # Session day rolls at 17:00 ET so Asia (19:00-02:00), London (03:00+), NY (09:30+) share clean session keys
    sess_day = pd.Series((ny - pd.Timedelta(hours=17)).date, index=idx)
    return hm, sess_day


def compute_pdhl(df: pd.DataFrame, sess_day: pd.Series):
    """Strictly prior completed NY session day High and Low (17:00 ET rollover)."""
    day_hi = df["high"].groupby(sess_day).max().shift(1)
    day_lo = df["low"].groupby(sess_day).min().shift(1)
    pdh = sess_day.map(day_hi).to_numpy(dtype=float)
    pdl = sess_day.map(day_lo).to_numpy(dtype=float)
    return pdh, pdl


def compute_causal_pivots(H: np.ndarray, L: np.ndarray, left: int = 5, right: int = 5):
    """
    Causal swing pivots (left, right).
    A pivot at p = i - right is ONLY confirmed at bar i (using bars [p-left .. i] <= i).
    Returns active most recent confirmed resistance/support arrays and their confirmation flags.
    """
    n = len(H)
    res_lvl = np.full(n, np.nan)
    sup_lvl = np.full(n, np.nan)
    cur_res = np.nan
    cur_sup = np.nan

    for i in range(left + right, n):
        p = i - right
        win_h_left = H[p - left : p]
        win_h_right = H[p + 1 : i + 1]
        if H[p] > win_h_left.max() and H[p] >= win_h_right.max():
            cur_res = H[p]

        win_l_left = L[p - left : p]
        win_l_right = L[p + 1 : i + 1]
        if L[p] < win_l_left.min() and L[p] <= win_l_right.min():
            cur_sup = L[p]

        res_lvl[i] = cur_res
        sup_lvl[i] = cur_sup

    return res_lvl, sup_lvl


def compute_orb_signals(
    O: np.ndarray,
    H: np.ndarray,
    L: np.ndarray,
    C: np.ndarray,
    atr: np.ndarray,
    hm: np.ndarray,
    sess_day_codes: np.ndarray,
    orb_start: int,
    orb_end: int,
    trade_end: int,
):
    """
    Compute zero-lookahead ORB signals for a single ORB window [orb_start, orb_end)
    and active trading window [orb_end, trade_end).
    Note: trade_end may wrap past midnight only via sess_day_codes grouping;
    for Asia (19:00-19:30 -> trade until 02:00), hm >= 1930 or hm < 200.
    """
    n = len(C)
    sig_bo = np.zeros(n, dtype=np.int8)
    sig_ret = np.zeros(n, dtype=np.int8)
    sig_fail = np.zeros(n, dtype=np.int8)
    sl_bo_L = np.full(n, np.nan)
    sl_bo_S = np.full(n, np.nan)
    sl_fail_L = np.full(n, np.nan)
    sl_fail_S = np.full(n, np.nan)
    active_mask = np.zeros(n, dtype=bool)

    wraps_midnight = trade_end < orb_end
    cur_day = -1
    orb_hi = -np.inf
    orb_lo = np.inf
    orb_count = 0
    bo_taken = False
    ret_taken = False
    fail_taken = False
    first_bo_side = 0  # +1 broke above, -1 broke below

    for i in range(120, n):
        d = sess_day_codes[i]
        if d != cur_day:
            cur_day = d
            orb_hi = -np.inf
            orb_lo = np.inf
            orb_count = 0
            bo_taken = False
            ret_taken = False
            fail_taken = False
            first_bo_side = 0

        t = hm[i]
        if orb_start <= t < orb_end:
            if H[i] > orb_hi:
                orb_hi = H[i]
            if L[i] < orb_lo:
                orb_lo = L[i]
            orb_count += 1
            continue

        if wraps_midnight:
            in_trade = (t >= orb_end) or (t < trade_end)
        else:
            in_trade = (t >= orb_end) and (t < trade_end)

        if not in_trade or orb_count == 0 or not np.isfinite(orb_hi) or orb_hi <= orb_lo:
            continue

        active_mask[i] = True
        atr_i = max(atr[i], qb.EPS)
        c_i, o_i, h_i, l_i = C[i], O[i], H[i], L[i]

        # Structural stop: opposite ORB boundary clamped to [0.8, 2.8] ATR
        d_bo_L = np.clip(c_i - orb_lo, 0.8 * atr_i, 2.8 * atr_i)
        d_bo_S = np.clip(orb_hi - c_i, 0.8 * atr_i, 2.8 * atr_i)
        sl_bo_L[i] = c_i - d_bo_L
        sl_bo_S[i] = c_i + d_bo_S

        d_f_L = np.clip(c_i - (l_i - 0.5 * atr_i), 0.8 * atr_i, 2.8 * atr_i)
        d_f_S = np.clip((h_i + 0.5 * atr_i) - c_i, 0.8 * atr_i, 2.8 * atr_i)
        sl_fail_L[i] = c_i - d_f_L
        sl_fail_S[i] = c_i + d_f_S

        if not bo_taken:
            if c_i > orb_hi and c_i > o_i:
                sig_bo[i] = 1
                bo_taken = True
                first_bo_side = 1
                continue
            if c_i < orb_lo and c_i < o_i:
                sig_bo[i] = -1
                bo_taken = True
                first_bo_side = -1
                continue

        # After initial breakout in this session, watch for Break-and-Retest OR Failed-Breakout Reclaim
        if first_bo_side == 1:
            if (not ret_taken) and (l_i <= orb_hi + 0.25 * atr_i) and (c_i > orb_hi) and (c_i > o_i):
                sig_ret[i] = 1
                ret_taken = True
            elif (not fail_taken) and (c_i < orb_hi) and (c_i < o_i):
                sig_fail[i] = -1
                fail_taken = True
        elif first_bo_side == -1:
            if (not ret_taken) and (h_i >= orb_lo - 0.25 * atr_i) and (c_i < orb_lo) and (c_i < o_i):
                sig_ret[i] = -1
                ret_taken = True
            elif (not fail_taken) and (c_i > orb_lo) and (c_i > o_i):
                sig_fail[i] = 1
                fail_taken = True

    return {
        "bo": (sig_bo, sl_bo_L, sl_bo_S, active_mask),
        "retest": (sig_ret, sl_bo_L, sl_bo_S, active_mask),
        "fail": (sig_fail, sl_fail_L, sl_fail_S, active_mask),
    }


def compute_level_signals(
    O: np.ndarray,
    H: np.ndarray,
    L: np.ndarray,
    C: np.ndarray,
    atr: np.ndarray,
    res_lvl: np.ndarray,
    sup_lvl: np.ndarray,
    sess_day_codes: np.ndarray | None = None,
    retest_window: int = 12,
    cooldown: int = 6,
):
    """
    Generate causal Breakout, Break-and-Retest, Bounce, and Failed-Breakout Reclaim signals
    around confirmed S/R levels (`res_lvl`, `sup_lvl`).
    """
    n = len(C)
    sig_bo = np.zeros(n, dtype=np.int8)
    sig_ret = np.zeros(n, dtype=np.int8)
    sig_bnc = np.zeros(n, dtype=np.int8)
    sig_fail = np.zeros(n, dtype=np.int8)
    sl_L = np.full(n, np.nan)
    sl_S = np.full(n, np.nan)

    last_bo_bar = -10**9
    last_bo_side = 0
    last_bo_lvl = np.nan
    last_bo_day = -1

    last_sig_bo = -10**9
    last_sig_ret = -10**9
    last_sig_bnc = -10**9
    last_sig_fail = -10**9

    for i in range(120, n):
        res = res_lvl[i]
        sup = sup_lvl[i]
        atr_i = max(atr[i], qb.EPS)
        c_i, o_i, h_i, l_i = C[i], O[i], H[i], L[i]
        pc = C[i - 1]
        d = sess_day_codes[i] if sess_day_codes is not None else 0

        d_L = np.clip(c_i - (l_i - 0.5 * atr_i), 0.8 * atr_i, 2.8 * atr_i)
        d_S = np.clip((h_i + 0.5 * atr_i) - c_i, 0.8 * atr_i, 2.8 * atr_i)
        sl_L[i] = c_i - d_L
        sl_S[i] = c_i + d_S

        has_res = np.isfinite(res)
        has_sup = np.isfinite(sup)

        # 1. Level Breakout
        bo_side = 0
        if has_res and pc <= res and c_i > res and c_i > o_i:
            bo_side = 1
            if i - last_sig_bo > cooldown:
                sig_bo[i] = 1
                last_sig_bo = i
            last_bo_bar, last_bo_side, last_bo_lvl, last_bo_day = i, 1, res, d
        elif has_sup and pc >= sup and c_i < sup and c_i < o_i:
            bo_side = -1
            if i - last_sig_bo > cooldown:
                sig_bo[i] = -1
                last_sig_bo = i
            last_bo_bar, last_bo_side, last_bo_lvl, last_bo_day = i, -1, sup, d

        # 2. Break-and-Retest (within `retest_window` bars of breakout, same session day if PDHL)
        if bo_side == 0 and last_bo_side != 0 and (i - last_bo_bar) <= retest_window and d == last_bo_day:
            if i - last_sig_ret > cooldown:
                if last_bo_side == 1 and l_i <= last_bo_lvl + 0.25 * atr_i and c_i > last_bo_lvl and c_i > o_i:
                    sig_ret[i] = 1
                    last_sig_ret = i
                    last_bo_side = 0
                elif last_bo_side == -1 and h_i >= last_bo_lvl - 0.25 * atr_i and c_i < last_bo_lvl and c_i < o_i:
                    sig_ret[i] = -1
                    last_sig_ret = i
                    last_bo_side = 0

        # 3. S/R Bounce (rejection off level without prior break)
        if i - last_sig_bnc > cooldown:
            if has_sup and pc > sup and l_i <= sup + 0.20 * atr_i and c_i > sup and c_i > o_i:
                sig_bnc[i] = 1
                last_sig_bnc = i
            elif has_res and pc < res and h_i >= res - 0.20 * atr_i and c_i < res and c_i < o_i:
                sig_bnc[i] = -1
                last_sig_bnc = i

        # 4. Failed-Breakout Reclaim (wick or prior close beyond level, closes back inside)
        if i - last_sig_fail > cooldown:
            if has_res and (h_i > res or pc > res) and c_i < res and c_i < o_i:
                sig_fail[i] = -1
                last_sig_fail = i
            elif has_sup and (l_i < sup or pc < sup) and c_i > sup and c_i > o_i:
                sig_fail[i] = 1
                last_sig_fail = i

    return {
        "bo": (sig_bo, sl_L, sl_S),
        "retest": (sig_ret, sl_L, sl_S),
        "bounce": (sig_bnc, sl_L, sl_S),
        "fail": (sig_fail, sl_L, sl_S),
    }


def prepare_market_tf(market: str, data_dir: Path, vix_path: Path, tf: str):
    df = qb.load_market(market, data_dir=data_dir, split="train", tf=tf)
    assert not df.empty and df.index.max() < qb.HOLDOUT_START, "Holdout leakage!"

    O = df["open"].to_numpy(dtype=float)
    H = df["high"].to_numpy(dtype=float)
    L = df["low"].to_numpy(dtype=float)
    C = df["close"].to_numpy(dtype=float)
    atr = qb.rma(qb.true_range(df), 14).clip(lower=qb.EPS).to_numpy(dtype=float)

    hm, sess_day = _ny_time_parts(df.index)
    sess_codes = pd.factorize(sess_day)[0]

    # Filters (strictly causal)
    avg_vol = df["volume"].rolling(20).mean()
    rvol_ok = ((df["volume"] / avg_vol).where(avg_vol > 0, 0.0) >= 1.5).to_numpy()
    hu30, hd30 = qb.htf_trend(df, "30min", 10, 20)
    hu1h, hd1h = qb.htf_trend(df, "1h", 10, 20)
    vx = qb.vix_flags(df, str(vix_path))
    vix_ok_L = ~vx["rising"]
    vix_ok_S = ~vx["falling"]
    ny_win = (hm >= 930) & (hm < 1200)

    # 1. ORBs
    orb_specs = {
        "orb_ny15": (930, 945, 1600),
        "orb_ny30": (930, 1000, 1600),
        "orb_lon30": (300, 330, 1130),
        "orb_asia30": (1900, 1930, 200),
    }
    setups = {}
    orb_masks = {}
    for ok_name, (os_, oe_, te_) in orb_specs.items():
        res = compute_orb_signals(O, H, L, C, atr, hm, sess_codes, os_, oe_, te_)
        for kind, (sig, sL, sS, mask) in res.items():
            key = f"{ok_name}_{kind}"
            setups[key] = (sig, sL, sS, mask)
            orb_masks[key] = mask

    # 2. PDH/PDL
    pdh, pdl = compute_pdhl(df, sess_day)
    pdhl_res = compute_level_signals(O, H, L, C, atr, pdh, pdl, sess_day_codes=sess_codes, retest_window=12, cooldown=6)
    all_mask = np.ones(len(C), dtype=bool)
    all_mask[:120] = False
    for kind, (sig, sL, sS) in pdhl_res.items():
        setups[f"pdhl_{kind}"] = (sig, sL, sS, all_mask)
        if kind in ("bo", "bounce", "fail"):
            # NY active hours subset
            ny_sig = np.where(ny_win, sig, 0)
            setups[f"pdhl_{kind}_ny"] = (ny_sig, sL, sS, ny_win)

    # 3. Causal Pivot S/R (5, 5)
    piv_res, piv_sup = compute_causal_pivots(H, L, left=5, right=5)
    piv_out = compute_level_signals(O, H, L, C, atr, piv_res, piv_sup, sess_day_codes=None, retest_window=12, cooldown=6)
    for kind, (sig, sL, sS) in piv_out.items():
        setups[f"piv_{kind}"] = (sig, sL, sS, all_mask)
        if kind in ("bo", "bounce", "fail"):
            ny_sig = np.where(ny_win, sig, 0)
            setups[f"piv_{kind}_ny"] = (ny_sig, sL, sS, ny_win)

    return {
        "market": market,
        "tf": tf,
        "O": O.tolist(),
        "H": H.tolist(),
        "L": L.tolist(),
        "C": C.tolist(),
        "atr": atr.tolist(),
        "filters": {
            "all": (all_mask, all_mask),
            "rvol": (rvol_ok, rvol_ok),
            "htf30m": (hu30.to_numpy(), hd30.to_numpy()),
            "htf1h": (hu1h.to_numpy(), hd1h.to_numpy()),
            "vix_ok": (vix_ok_L, vix_ok_S),
            "htf1h_rvol": (hu1h.to_numpy() & rvol_ok, hd1h.to_numpy() & rvol_ok),
        },
        "setups": setups,
    }


def _simulate_signals(
    O: list,
    H: list,
    L: list,
    C: list,
    atr: list,
    sig_arr: np.ndarray,
    slL_arr: np.ndarray,
    slS_arr: np.ndarray,
    entry_mode: str,
    stop_mode: str,
    tp_rr: float,
    cost_pts: float,
    golden_bars: int = 8,
):
    """
    Zero-lookahead non-overlapping trade simulator matching entry_exit_lab.py & pivot_lab.py.
    """
    n = len(C)
    sig_indices = np.flatnonzero(sig_arr != 0)
    if len(sig_indices) == 0:
        return dict(n_signals=0, n_eligible=0, n_filled=0, n_resolved=0, wins=0, gross_R=[], net1_R=[], net2_R=[])

    gz_offsets = {"gz_fav": -0.30, "gz_inner": -0.18}
    gross_R = []
    net1_R = []
    net2_R = []
    wins = 0
    n_eligible = 0
    n_filled = 0
    busy_until = -1

    for i in sig_indices:
        if i <= busy_until or i + 2 >= n:
            continue
        n_eligible += 1
        side = int(sig_arr[i])
        c_i = C[i]
        atr_i = max(atr[i], qb.EPS)
        sig_sl = float(slL_arr[i] if side == 1 else slS_arr[i])
        if not np.isfinite(sig_sl):
            sig_sl = c_i - side * 2.0 * atr_i
        R_ref = (c_i - sig_sl) if side == 1 else (sig_sl - c_i)
        if R_ref <= 0:
            R_ref = 2.0 * atr_i
            sig_sl = c_i - side * R_ref

        if entry_mode == "next_open":
            entry_bar = i + 1
            fill_px = float(O[i + 1])
            sl_check_start = i + 1
            tp_check_start = i + 1
        elif entry_mode in gz_offsets:
            off = gz_offsets[entry_mode]
            limit_px = c_i + side * off * R_ref
            cancel_tp = c_i + side * 2.5 * R_ref

            filled = False
            fill_bar = -1
            fill_px = np.nan
            max_j = min(i + golden_bars, n - 2)
            for j in range(i + 1, max_j + 1):
                if side == 1:
                    if O[j] <= sig_sl or O[j] >= cancel_tp:
                        break
                    if O[j] <= limit_px:
                        filled, fill_bar, fill_px = True, j, float(O[j])
                        break
                    if L[j] <= limit_px:
                        filled, fill_bar, fill_px = True, j, float(limit_px)
                        break
                    if L[j] <= sig_sl or H[j] >= cancel_tp:
                        break
                else:
                    if O[j] >= sig_sl or O[j] <= cancel_tp:
                        break
                    if O[j] >= limit_px:
                        filled, fill_bar, fill_px = True, j, float(O[j])
                        break
                    if H[j] >= limit_px:
                        filled, fill_bar, fill_px = True, j, float(limit_px)
                        break
                    if H[j] >= sig_sl or L[j] <= cancel_tp:
                        break
            if not filled:
                continue
            entry_bar = fill_bar
            sl_check_start = fill_bar
            tp_check_start = fill_bar + 1
        else:
            raise ValueError(f"Unknown entry_mode: {entry_mode}")

        if stop_mode == "atr_2.0":
            sl_px = fill_px - side * 2.0 * atr_i
        elif stop_mode == "struct":
            raw_dist = (fill_px - sig_sl) if side == 1 else (sig_sl - fill_px)
            clamped = float(np.clip(raw_dist, 0.8 * atr_i, 2.8 * atr_i))
            sl_px = fill_px - side * clamped
        else:
            raise ValueError(f"Unknown stop_mode: {stop_mode}")

        risk_pts = (fill_px - sl_px) if side == 1 else (sl_px - fill_px)
        if risk_pts <= 0:
            continue

        n_filled += 1
        tp_px = fill_px + side * tp_rr * risk_pts
        realized_R = None
        exit_bar = n - 1

        for k in range(sl_check_start, n):
            can_tp = k >= tp_check_start
            if side == 1:
                sl_hit = L[k] <= sl_px
                tp_hit = can_tp and (H[k] >= tp_px)
            else:
                sl_hit = H[k] >= sl_px
                tp_hit = can_tp and (L[k] <= tp_px)

            # Conservative intra-bar ordering: SL checked strictly before TP
            if sl_hit:
                realized_R = -1.0
                exit_bar = k
                break
            if tp_hit:
                realized_R = tp_rr
                exit_bar = k
                break

        if realized_R is None:
            continue

        busy_until = exit_bar
        cost_R = cost_pts / risk_pts
        gross_R.append(realized_R)
        net1_R.append(realized_R - cost_R)
        net2_R.append(realized_R - 2.0 * cost_R)
        if realized_R > 0:
            wins += 1

    return dict(
        n_signals=len(sig_indices),
        n_eligible=n_eligible,
        n_filled=n_filled,
        n_resolved=len(gross_R),
        wins=wins,
        gross_R=gross_R,
        net1_R=net1_R,
        net2_R=net2_R,
    )


def run_variant_with_control(mkt_data: dict, v: SRVariant, cost_pts: float, seed_base: int = 123):
    sig_raw, slL, slS, domain_mask = mkt_data["setups"][v.setup]
    fL, fS = mkt_data["filters"][v.filt]

    sig = np.where(
        ((sig_raw == 1) & fL) | ((sig_raw == -1) & fS),
        sig_raw,
        0,
    ).astype(np.int8)

    O, H, L, C, atr = mkt_data["O"], mkt_data["H"], mkt_data["L"], mkt_data["C"], mkt_data["atr"]
    res = _simulate_signals(O, H, L, C, atr, sig, slL, slS, v.entry_mode, v.stop_mode, v.tp_rr, cost_pts, v.golden_bars)

    # Matched random control: same tf, domain_mask & filter-matched eligible bars, exact eligible count & L/S ratio
    n = len(C)
    n_sig = res["n_signals"]
    n_elig = res["n_eligible"]
    ctrl_res = dict(n_signals=0, n_eligible=0, n_filled=0, n_resolved=0, wins=0, gross_R=[], net1_R=[], net2_R=[])
    if n_sig > 0 and n_elig > 0:
        n_long = int((sig == 1).sum())
        p_long = n_long / n_sig
        elig = np.flatnonzero(domain_mask & (fL | fS) & (np.arange(n) >= 120) & (np.arange(n) < n - 300))
        if len(elig) > 0:
            key = f"{mkt_data['market']}|{v.tf}|{v.setup}|{v.filt}".encode()
            rng = np.random.default_rng(seed_base + zlib.crc32(key))
            k_pick = min(n_elig, len(elig))
            pick = np.sort(rng.choice(elig, size=k_pick, replace=False))
            sides = rng.choice(np.array([1, -1], dtype=np.int8), size=k_pick, p=[p_long, 1.0 - p_long])
            sig_ctrl = np.zeros(n, dtype=np.int8)
            sig_ctrl[pick] = sides
            ctrl_stop = "atr_2.0" if v.stop_mode == "atr_2.0" else "struct"
            ctrl_res = _simulate_signals(O, H, L, C, atr, sig_ctrl, slL, slS, v.entry_mode, ctrl_stop, v.tp_rr, cost_pts, v.golden_bars)

    return res, ctrl_res


def build_variants():
    variants = []

    def add(name, tf, family, setup, filt, entry_mode, stop_mode, tp_rr):
        variants.append(SRVariant(name, tf, family, setup, filt, entry_mode, stop_mode, tp_rr))

    for tf in ("5min", "15min"):
        # (a) Opening Range Breakouts + Break-and-Retest + Failed-Breakout Reclaim
        for orb in ("orb_ny15", "orb_ny30", "orb_lon30", "orb_asia30"):
            for kind in ("bo", "retest", "fail"):
                setup = f"{orb}_{kind}"
                for tp in (1.5, 2.0, 2.5):
                    add(f"{tf}_{setup}_all_next_atr2_TP{tp}", tf, "ORB", setup, "all", "next_open", "atr_2.0", tp)
                # Golden Zone pullbacks & structural stop on 1.5R and 2.5R
                for tp in (1.5, 2.5):
                    add(f"{tf}_{setup}_all_gzFav_atr2_TP{tp}", tf, "ORB", setup, "all", "gz_fav", "atr_2.0", tp)
                    add(f"{tf}_{setup}_all_gzInner_atr2_TP{tp}", tf, "ORB", setup, "all", "gz_inner", "atr_2.0", tp)
                    add(f"{tf}_{setup}_all_next_struct_TP{tp}", tf, "ORB", setup, "all", "next_open", "struct", tp)
                # Key filters: RVOL, HTF 1h, VIX, HTF 1h + RVOL
                for flt in ("rvol", "htf1h", "vix_ok", "htf1h_rvol"):
                    add(f"{tf}_{setup}_{flt}_next_atr2_TP2.0", tf, "ORB", setup, flt, "next_open", "atr_2.0", 2.0)
                    add(f"{tf}_{setup}_{flt}_next_atr2_TP2.5", tf, "ORB", setup, flt, "next_open", "atr_2.0", 2.5)

        # (b) PDH/PDL Breakouts, Retests, Bounces, Failed Breakouts
        for kind in ("bo", "retest", "bounce", "fail"):
            for suf in ("", "_ny"):
                if kind == "retest" and suf == "_ny":
                    continue
                setup = f"pdhl_{kind}{suf}"
                for tp in (1.5, 2.0, 2.5):
                    add(f"{tf}_{setup}_all_next_atr2_TP{tp}", tf, "PDHL", setup, "all", "next_open", "atr_2.0", tp)
                add(f"{tf}_{setup}_all_gzFav_atr2_TP2.0", tf, "PDHL", setup, "all", "gz_fav", "atr_2.0", 2.0)
                add(f"{tf}_{setup}_all_next_struct_TP2.0", tf, "PDHL", setup, "all", "next_open", "struct", 2.0)
                for flt in ("rvol", "htf30m", "htf1h", "vix_ok"):
                    add(f"{tf}_{setup}_{flt}_next_atr2_TP2.0", tf, "PDHL", setup, flt, "next_open", "atr_2.0", 2.0)

        # (c) Confirmed Causal Pivot S/R (5, 5)
        for kind in ("bo", "retest", "bounce", "fail"):
            for suf in ("", "_ny"):
                if kind == "retest" and suf == "_ny":
                    continue
                setup = f"piv_{kind}{suf}"
                for tp in (1.5, 2.0, 2.5):
                    add(f"{tf}_{setup}_all_next_atr2_TP{tp}", tf, "PIVOT", setup, "all", "next_open", "atr_2.0", tp)
                add(f"{tf}_{setup}_all_gzFav_atr2_TP2.0", tf, "PIVOT", setup, "all", "gz_fav", "atr_2.0", 2.0)
                add(f"{tf}_{setup}_all_next_struct_TP2.0", tf, "PIVOT", setup, "all", "next_open", "struct", 2.0)
                for flt in ("rvol", "htf30m", "htf1h", "vix_ok"):
                    add(f"{tf}_{setup}_{flt}_next_atr2_TP2.0", tf, "PIVOT", setup, flt, "next_open", "atr_2.0", 2.0)

    return variants


def summarize_arrays(n_signals, n_filled, wins, gross_R, net1_R, net2_R):
    n = len(gross_R)
    if n == 0:
        return dict(
            n_signals=n_signals, n_filled=n_filled, n=0,
            fill_pct=0.0, win_pct=np.nan, se_win_pct=np.nan,
            gross_avg_R=np.nan, se_R=np.nan, net_1x_R=np.nan, net_2x_R=np.nan,
        )
    g = np.asarray(gross_R, dtype=float)
    n1 = np.asarray(net1_R, dtype=float)
    n2 = np.asarray(net2_R, dtype=float)
    wr = wins / n
    return dict(
        n_signals=n_signals,
        n_filled=n_filled,
        n=n,
        fill_pct=round(100.0 * n_filled / n_signals, 1) if n_signals else 0.0,
        win_pct=round(100.0 * wr, 2),
        se_win_pct=round(100.0 * np.sqrt(wr * (1.0 - wr) / n), 2),
        gross_avg_R=round(float(g.mean()), 4),
        se_R=round(float(g.std(ddof=1) / np.sqrt(n)) if n > 1 else np.nan, 4),
        net_1x_R=round(float(n1.mean()), 4),
        net_2x_R=round(float(n2.mean()), 4),
    )


def main():
    ap = argparse.ArgumentParser(description="S/R + ORB Rework Lab (TRAIN 2024-2025 ONLY).")
    ap.add_argument("--data-dir", default=str(qb.DEFAULT_DATA_DIR))
    ap.add_argument("--markets", default=",".join(qb.ALL_MARKETS))
    ap.add_argument("--vix-path", default=None)
    ap.add_argument("--out-pooled", default="sr_orb_results.csv")
    ap.add_argument("--out-per-market", default="sr_orb_per_market_results.csv")
    args = ap.parse_args()

    t0 = time.time()
    data_dir = Path(args.data_dir)
    vix_path = qb.resolve_vix(data_dir=data_dir, vix_path=args.vix_path)
    markets = list(qb.resolve_markets(args.markets, data_dir=data_dir).keys())
    variants = build_variants()
    print(f"Preparing {len(markets)} markets on 5min & 15min TRAIN (2024-2025 ONLY) for {len(variants)} variants...")

    cache = {}
    for tf in ("5min", "15min"):
        for mk in markets:
            cache[(tf, mk)] = prepare_market_tf(mk, data_dir, vix_path, tf)
    print(f"Prepared all datasets in {time.time() - t0:.1f}s. Running simulations...")

    pooled_rows = []
    pm_rows = []

    for idx_v, v in enumerate(variants):
        p_nsig = p_nfill = p_wins = 0
        p_g, p_n1, p_n2 = [], [], []
        c_nsig = c_nfill = c_wins = 0
        c_g, c_n1, c_n2 = [], [], []

        for mk in markets:
            md = cache[(v.tf, mk)]
            cost = COST_PTS_BASE[mk]
            res, ctrl = run_variant_with_control(md, v, cost)

            s = summarize_arrays(res["n_eligible"], res["n_filled"], res["wins"], res["gross_R"], res["net1_R"], res["net2_R"])
            cs = summarize_arrays(ctrl["n_eligible"], ctrl["n_filled"], ctrl["wins"], ctrl["gross_R"], ctrl["net1_R"], ctrl["net2_R"])
            pm_rows.append(dict(
                variant=v.name, tf=v.tf, family=v.family, setup=v.setup, filt=v.filt,
                entry_mode=v.entry_mode, stop_mode=v.stop_mode, tp_rr=v.tp_rr, market=mk,
                n=s["n"], SE=s["se_R"], win_pct=s["win_pct"], fill_pct=s["fill_pct"],
                gross_avg_R=s["gross_avg_R"], net_1x_R=s["net_1x_R"], net_2x_R=s["net_2x_R"],
                ctrl_n=cs["n"], ctrl_gross_R=cs["gross_avg_R"], ctrl_net_1x_R=cs["net_1x_R"],
            ))

            p_nsig += res["n_eligible"]; p_nfill += res["n_filled"]; p_wins += res["wins"]
            p_g.extend(res["gross_R"]); p_n1.extend(res["net1_R"]); p_n2.extend(res["net2_R"])
            c_nsig += ctrl["n_eligible"]; c_nfill += ctrl["n_filled"]; c_wins += ctrl["wins"]
            c_g.extend(ctrl["gross_R"]); c_n1.extend(ctrl["net1_R"]); c_n2.extend(ctrl["net2_R"])

        ps = summarize_arrays(p_nsig, p_nfill, p_wins, p_g, p_n1, p_n2)
        pcs = summarize_arrays(c_nsig, c_nfill, c_wins, c_g, c_n1, c_n2)
        diff_R = round(ps["gross_avg_R"] - pcs["gross_avg_R"], 4) if np.isfinite(ps["gross_avg_R"]) and np.isfinite(pcs["gross_avg_R"]) else np.nan
        pooled_rows.append(dict(
            variant=v.name, tf=v.tf, family=v.family, setup=v.setup, filt=v.filt,
            entry_mode=v.entry_mode, stop_mode=v.stop_mode, tp_rr=v.tp_rr,
            n=ps["n"], SE=ps["se_R"], win_pct=ps["win_pct"], se_win_pct=ps["se_win_pct"],
            fill_pct=ps["fill_pct"], gross_avg_R=ps["gross_avg_R"],
            net_1x_R=ps["net_1x_R"], net_2x_R=ps["net_2x_R"],
            ctrl_n=pcs["n"], ctrl_win_pct=pcs["win_pct"], ctrl_gross_R=pcs["gross_avg_R"],
            ctrl_net_1x_R=pcs["net_1x_R"], excess_gross_R=diff_R,
        ))

    df_pool = pd.DataFrame(pooled_rows).sort_values("net_1x_R", ascending=False)
    df_pm = pd.DataFrame(pm_rows)
    df_pool.to_csv(args.out_pooled, index=False)
    df_pm.to_csv(args.out_per_market, index=False)

    print(f"\nDone in {time.time() - t0:.1f}s. Total variants: {len(df_pool)}")
    print(f"net_1x_R > 0: {int((df_pool.net_1x_R > 0).sum())} / {len(df_pool)}")
    print(f"net_2x_R > 0: {int((df_pool.net_2x_R > 0).sum())} / {len(df_pool)}")
    print(f"net_1x_R >= 0.10: {int((df_pool.net_1x_R >= 0.10).sum())} / {len(df_pool)}")
    print("\nTop 20 by net_1x_R:")
    cols = ["variant", "n", "win_pct", "fill_pct", "gross_avg_R", "SE", "net_1x_R", "net_2x_R", "ctrl_gross_R", "excess_gross_R"]
    print(df_pool.head(20)[cols].to_string(index=False))

    print("\nBy family summary (max net_1x_R, max net_2x_R, count > 0 net_1x):")
    fg = df_pool.groupby(["family", "tf"]).agg(
        variants=("variant", "count"),
        pos_1x=("net_1x_R", lambda s: int((s > 0).sum())),
        pos_2x=("net_2x_R", lambda s: int((s > 0).sum())),
        best_gross=("gross_avg_R", "max"),
        best_1x=("net_1x_R", "max"),
        best_2x=("net_2x_R", "max"),
    )
    print(fg.to_string())


if __name__ == "__main__":
    main()
