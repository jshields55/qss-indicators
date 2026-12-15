"""
Order Flow & Volume Profile Lab (Phase 4 Track A).
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31 ONLY) -- NEVER touches 2026 holdout.

Tests across all 9 markets (15min, 1h, 4h via qb.load_market(..., split="train", tf="5min") -> resample_ohlcv):
1. Causal Volume Profile:
   - Prior completed NY-session (17:00 ET rollover) 5m Volume Profile -> pdPOC, pdVAH, pdVAL (70% VA)
   - Rolling N-bar causal Volume Profile (excluding current bar i) -> rollPOC, rollVAH, rollVAL
   - VA breakout (+ OF confirmation), VA retest, and POC bounce in HTF trend.
2. Causal OHLCV Order-Flow Proxies:
   - Bar delta pressure: vol * (2*c - h - l) / max(h - l, eps)
   - Causal swing CVD divergence (confirmed at pivot + right)
   - Delta absorption at confirmed swings (high RVOL + rejection wick + reversal close)
   - Initiative delta pullbacks (HTF trend + EMA10 pullback + RVOL + high delta pressure)
3. 1h / 4h FVG Mitigation (FVG_MIT) augmented with Order-Flow & Volume Profile filters.
4. Golden Zone (gz_inner, gz_fav) + zone_edge + next_open framing, 1.5R/2.0R/2.5R, 1x/2x COST_PTS_BASE,
   matched directional random controls (ctrl_dir_gross_R), L/S breakdown, and 2024 vs 2025 split.

Logs EVERY variant to orderflow_vp_results.csv and orderflow_vp_per_market_results.csv.
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE
from ob_smc_lab import detect_smc_signals


def _value_area_from_arrays(prices: np.ndarray, vols: np.ndarray, n_bins: int = 36):
    """Compute (POC, VAH, VAL) covering >= 70% of volume greedily around POC."""
    if len(prices) == 0:
        return np.nan, np.nan, np.nan
    lo = float(np.min(prices))
    hi = float(np.max(prices))
    if not np.isfinite(lo) or not np.isfinite(hi):
        return np.nan, np.nan, np.nan
    if hi <= lo:
        return lo, hi, lo
    tot_v = float(np.sum(vols))
    if tot_v <= 0:
        mid = 0.5 * (lo + hi)
        return mid, hi, lo

    edges = np.linspace(lo, hi, n_bins + 1)
    idx = np.clip(np.floor((prices - lo) / (hi - lo) * n_bins).astype(int), 0, n_bins - 1)
    hist = np.bincount(idx, weights=vols, minlength=n_bins)
    poc_i = int(np.argmax(hist))
    cum = float(hist[poc_i])
    l_i = poc_i
    r_i = poc_i
    target = 0.70 * tot_v
    while cum < target and (l_i > 0 or r_i < n_bins - 1):
        left_v = hist[l_i - 1] if l_i > 0 else -1.0
        right_v = hist[r_i + 1] if r_i < n_bins - 1 else -1.0
        if right_v >= left_v and r_i < n_bins - 1:
            r_i += 1
            cum += float(hist[r_i])
        elif l_i > 0:
            l_i -= 1
            cum += float(hist[l_i])
        else:
            break
    poc = 0.5 * (edges[poc_i] + edges[poc_i + 1])
    vah = float(edges[r_i + 1])
    val = float(edges[l_i])
    return poc, vah, val


def compute_prior_session_vp(df_5m: pd.DataFrame, target_index: pd.DatetimeIndex):
    """
    Strictly causal prior NY-session (17:00 ET rollover) Volume Profile from 5m bars.
    Session k's bars only produce (pdPOC, pdVAH, pdVAL) for session k+1 onward.
    """
    ny = df_5m.index.tz_convert("America/New_York")
    sess_day_5m = (ny - pd.Timedelta(hours=17)).date
    hlc3 = ((df_5m["high"] + df_5m["low"] + df_5m["close"]) / 3.0).to_numpy(dtype=float)
    vol = df_5m["volume"].to_numpy(dtype=float)

    # Group 5m indices by session day
    unique_days, inv = np.unique(sess_day_5m, return_inverse=True)
    day_vp = {}
    for d_idx in range(1, len(unique_days)):
        prev_mask = inv == (d_idx - 1)
        poc, vah, val = _value_area_from_arrays(hlc3[prev_mask], vol[prev_mask], n_bins=36)
        day_vp[unique_days[d_idx]] = (poc, vah, val)

    ny_t = target_index.tz_convert("America/New_York")
    sess_day_t = (ny_t - pd.Timedelta(hours=17)).date
    m = len(target_index)
    poc_out = np.full(m, np.nan)
    vah_out = np.full(m, np.nan)
    val_out = np.full(m, np.nan)
    for k, d in enumerate(sess_day_t):
        if d in day_vp:
            poc_out[k], vah_out[k], val_out[k] = day_vp[d]
    return poc_out, vah_out, val_out


def compute_rolling_vp(df: pd.DataFrame, window: int):
    """Strictly causal rolling Volume Profile using bars [i - window, ..., i - 1]."""
    hlc3 = ((df["high"] + df["low"] + df["close"]) / 3.0).to_numpy(dtype=float)
    vol = df["volume"].to_numpy(dtype=float)
    n = len(df)
    poc = np.full(n, np.nan)
    vah = np.full(n, np.nan)
    val = np.full(n, np.nan)
    for i in range(window, n):
        p, h_, l_ = _value_area_from_arrays(hlc3[i - window: i], vol[i - window: i], n_bins=28)
        poc[i], vah[i], val[i] = p, h_, l_
    return poc, vah, val


def _confirmed_swings_and_cvd(h: np.ndarray, l: np.ndarray, cvd_cum: np.ndarray, left: int = 5, right: int = 5):
    """
    Strictly causal swing pivots confirmed at idx = p + right.
    Returns last confirmed swing high/low arrays AND CVD divergence trigger arrays.
    """
    n = len(h)
    last_sh = np.full(n, np.nan)
    last_sl = np.full(n, np.nan)
    div_sig = np.zeros(n, dtype=np.int8)

    cur_sh = np.nan
    cur_sl = np.nan
    prev_sh_px = np.nan
    prev_sh_cvd = np.nan
    prev_sl_px = np.nan
    prev_sl_cvd = np.nan

    for idx in range(left + right, n):
        p = idx - right
        win_h = h[p - left: p + right + 1]
        win_l = l[p - left: p + right + 1]
        if h[p] == np.max(win_h) and np.sum(win_h == h[p]) == 1:
            cur_sh = h[p]
            if np.isfinite(prev_sh_px):
                if h[p] > prev_sh_px and cvd_cum[p] < prev_sh_cvd:
                    div_sig[idx] = -1  # Bearish CVD divergence confirmed at p + right
            prev_sh_px = h[p]
            prev_sh_cvd = cvd_cum[p]
        if l[p] == np.min(win_l) and np.sum(win_l == l[p]) == 1:
            cur_sl = l[p]
            if np.isfinite(prev_sl_px):
                if l[p] < prev_sl_px and cvd_cum[p] > prev_sl_cvd:
                    if div_sig[idx] == 0:
                        div_sig[idx] = 1  # Bullish CVD divergence confirmed at p + right
            prev_sl_px = l[p]
            prev_sl_cvd = cvd_cum[p]
        last_sh[idx] = cur_sh
        last_sl[idx] = cur_sl

    return last_sh, last_sl, div_sig


@dataclass(frozen=True)
class OFVPVariant:
    name: str
    family: str       # "VP" | "OF" | "FVG_OF_VP" | "CTRL"
    tf: str           # "15min" | "1h" | "4h"
    setup_key: str
    entry_mode: str   # "next_open" | "gz_inner" | "gz_fav" | "zone_edge"
    stop_mode: str    # "atr_1.5" | "atr_2.0" | "atr_2.5" | "struct_cap"
    tp_rr: float      # 1.5, 2.0, 2.5
    filter_mode: str = "all"   # "all" | "htf" | "ny930"
    golden_bars: int = 8
    mit_bars: int = 16


def prepare_market_of_vp(market: str, data_dir: Path, vix_path: Path) -> dict[str, dict]:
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

    out_by_tf = {}

    for tf in ["15min", "1h", "4h"]:
        df = dfs[tf]
        o = df["open"].to_numpy(dtype=float)
        h = df["high"].to_numpy(dtype=float)
        l = df["low"].to_numpy(dtype=float)
        c = df["close"].to_numpy(dtype=float)
        v = df["volume"].to_numpy(dtype=float)
        n = len(c)

        eps = max(float(np.median(c)) * 1e-7, 1e-9)
        atr_s = qb.rma(qb.true_range(df), 14).clip(lower=eps)
        atr = atr_s.to_numpy(dtype=float)
        rng = np.maximum(h - l, eps)
        uw = (h - np.maximum(o, c)) / rng
        lw = (np.minimum(o, c) - l) / rng
        cl = (c - l) / rng

        ef = qb.ema(df["close"], 10).to_numpy(dtype=float)
        es = qb.ema(df["close"], 20).to_numpy(dtype=float)
        avg_v = df["volume"].rolling(20).mean().to_numpy(dtype=float)
        rvol = np.where(avg_v > 0, v / avg_v, 0.0)

        # HTF trend (1h on 15m, 4h on 1h, 1D on 4h) — strictly completed bar via shift(1)
        htf_rule = {"15min": "1h", "1h": "4h", "4h": "1D"}[tf]
        hu_s, hd_s = qb.htf_trend(df, htf_rule, 10, 20)
        hu = hu_s.to_numpy(dtype=bool)
        hd = hd_s.to_numpy(dtype=bool)

        # Causal Volume Profile
        pd_poc, pd_vah, pd_val = compute_prior_session_vp(df_5m, df.index)
        if tf in ("15min", "1h"):
            roll_win = 96 if tf == "15min" else 48
            r_poc, r_vah, r_val = compute_rolling_vp(df, roll_win)
        else:
            r_poc, r_vah, r_val = pd_poc, pd_vah, pd_val

        # OHLCV Order-Flow proxies
        delta_ratio = (2.0 * c - h - l) / rng
        bar_delta = v * delta_ratio
        cvd_cum = np.cumsum(bar_delta)
        last_sh, last_sl, cvd_div = _confirmed_swings_and_cvd(h, l, cvd_cum, left=5, right=5)

        warm = 120 if tf != "4h" else 60

        def pack(sig_arr, ztop=None, zbot=None, ssl=None):
            s = sig_arr.astype(np.int8).copy()
            s[:min(warm, n)] = 0
            if ztop is None:
                ztop = c.copy()
            if zbot is None:
                zbot = c.copy()
            if ssl is None:
                ssl = np.where(s == 1, c - 2.0 * atr, np.where(s == -1, c + 2.0 * atr, np.nan))
            return dict(sig=s, zone_top=ztop, zone_bot=zbot, struct_sl=ssl)

        c_prev = np.roll(c, 1)
        c_prev[0] = c[0]

        # 1. Volume Profile signals
        # VP1: Prior-session VA breakout (trend-aligned)
        vp_va_l = hu & np.isfinite(pd_vah) & (c > pd_vah) & (c_prev <= pd_vah) & (c > o)
        vp_va_s = hd & np.isfinite(pd_val) & (c < pd_val) & (c_prev >= pd_val) & (c < o)
        vp_va_sig = np.where(vp_va_l & (~vp_va_s), 1, np.where(vp_va_s & (~vp_va_l), -1, 0))
        vp_va_ztop = np.where(vp_va_sig == 1, pd_vah, np.where(vp_va_sig == -1, pd_val + 0.1 * atr, np.nan))
        vp_va_zbot = np.where(vp_va_sig == 1, pd_vah - 0.1 * atr, np.where(vp_va_sig == -1, pd_val, np.nan))

        # VP2: Prior-session VA breakout + Order-Flow initiative confirmation
        vp_va_of_l = vp_va_l & (rvol >= 1.3) & (delta_ratio >= 0.30)
        vp_va_of_s = vp_va_s & (rvol >= 1.3) & (delta_ratio <= -0.30)
        vp_va_of_sig = np.where(vp_va_of_l & (~vp_va_of_s), 1, np.where(vp_va_of_s & (~vp_va_of_l), -1, 0))

        # VP3: Prior-session VA retest (already broke out, pulls back to VAH/VAL and bounces)
        vp_ret_l = hu & np.isfinite(pd_vah) & (c_prev > pd_vah) & (l <= pd_vah) & (c > pd_vah) & (c > o) & (delta_ratio > 0)
        vp_ret_s = hd & np.isfinite(pd_val) & (c_prev < pd_val) & (h >= pd_val) & (c < pd_val) & (c < o) & (delta_ratio < 0)
        vp_ret_sig = np.where(vp_ret_l & (~vp_ret_s), 1, np.where(vp_ret_s & (~vp_ret_l), -1, 0))

        # VP4: Prior-session POC bounce in HTF trend
        vp_poc_l = hu & np.isfinite(pd_poc) & (l <= pd_poc) & (c > pd_poc) & (c > o) & (delta_ratio >= 0.20)
        vp_poc_s = hd & np.isfinite(pd_poc) & (h >= pd_poc) & (c < pd_poc) & (c < o) & (delta_ratio <= -0.20)
        vp_poc_sig = np.where(vp_poc_l & (~vp_poc_s), 1, np.where(vp_poc_s & (~vp_poc_l), -1, 0))

        # VP5: Rolling VA breakout (15m / 1h)
        rv_bo_l = hu & np.isfinite(r_vah) & (c > r_vah) & (c_prev <= r_vah) & (c > o)
        rv_bo_s = hd & np.isfinite(r_val) & (c < r_val) & (c_prev >= r_val) & (c < o)
        rv_bo_sig = np.where(rv_bo_l & (~rv_bo_s), 1, np.where(rv_bo_s & (~rv_bo_l), -1, 0))
        rv_ztop = np.where(rv_bo_sig == 1, r_vah, np.where(rv_bo_sig == -1, r_val, np.nan))
        rv_zbot = rv_ztop.copy()

        # 2. Order-Flow signals
        # OF1: Causal Swing CVD divergence
        of_div_sig = cvd_div.copy()
        # OF1b: CVD divergence confirmed by candle direction
        of_div_c_sig = np.where((cvd_div == 1) & (c > o), 1, np.where((cvd_div == -1) & (c < o), -1, 0))

        # OF2: Delta Absorption at confirmed swing H/L
        abs_l = np.isfinite(last_sl) & (l <= last_sl + 0.5 * atr) & (rvol >= 1.5) & (lw >= 0.40) & (c > o)
        abs_s = np.isfinite(last_sh) & (h >= last_sh - 0.5 * atr) & (rvol >= 1.5) & (uw >= 0.40) & (c < o)
        of_abs_sig = np.where(abs_l & (~abs_s), 1, np.where(abs_s & (~abs_l), -1, 0))
        of_abs_ssl = np.where(of_abs_sig == 1, l - 0.2 * atr, np.where(of_abs_sig == -1, h + 0.2 * atr, np.nan))

        # OF3: Initiative Delta Pullback in HTF trend
        ipb_l = hu & (ef > es) & (l <= ef) & (c > ef) & (c > o) & (rvol >= 1.4) & (delta_ratio >= 0.35)
        ipb_s = hd & (ef < es) & (h >= ef) & (c < ef) & (c < o) & (rvol >= 1.4) & (delta_ratio <= -0.35)
        of_ipb_sig = np.where(ipb_l & (~ipb_s), 1, np.where(ipb_s & (~ipb_l), -1, 0))

        # 3. SMC FVG_MIT + Order-Flow / VP filters (on 1h & 4h primarily, plus 15min comparison)
        smc_packs = detect_smc_signals(df, left=5, right=5)
        fvg_base = smc_packs["fvg_mit"]
        fsig = fvg_base["sig"]
        f_ztop = fvg_base["zone_top"]
        f_zbot = fvg_base["zone_bot"]
        f_ssl = fvg_base["struct_sl"]

        # Shift t-1 impulse bar (middle candle of 3-candle FVG)
        dr_prev = np.roll(delta_ratio, 1); dr_prev[0] = 0.0
        rv_prev = np.roll(rvol, 1); rv_prev[0] = 0.0

        fvg_of_sig = np.where(
            ((fsig == 1) & (rv_prev >= 1.2) & (dr_prev >= 0.35)) |
            ((fsig == -1) & (rv_prev >= 1.2) & (dr_prev <= -0.35)),
            fsig, 0
        )
        fvg_rvol_sig = np.where((fsig != 0) & (np.maximum(rvol, rv_prev) >= 1.5), fsig, 0)
        # VP discount/premium: Long FVG edge <= pdPOC (or rollPOC), Short FVG edge >= pdPOC
        poc_ref = pd_poc if tf != "15min" else r_poc
        fvg_vp_disc_sig = np.where(
            ((fsig == 1) & np.isfinite(poc_ref) & (f_ztop <= poc_ref)) |
            ((fsig == -1) & np.isfinite(poc_ref) & (f_zbot >= poc_ref)),
            fsig, 0
        )
        # FVG + HTF trend alignment + OF impulse
        fvg_htf_of_sig = np.where(
            ((fvg_of_sig == 1) & hu) | ((fvg_of_sig == -1) & hd),
            fvg_of_sig, 0
        )

        # Matched directional random controls (50/50, 100% long, 100% short)
        rng = np.random.default_rng({"15min": 715, "1h": 701, "4h": 704}[tf])
        target_n = {"15min": 4000, "1h": 1500, "4h": 500}[tf]
        cand = np.arange(warm, max(warm + 1, n - 50))
        pick = np.sort(rng.choice(cand, min(target_n, len(cand)), replace=False))
        r50 = np.zeros(n, dtype=np.int8)
        r50[pick] = rng.choice(np.array([1, -1], dtype=np.int8), len(pick))
        rL = np.zeros(n, dtype=np.int8); rL[pick] = 1
        rS = np.zeros(n, dtype=np.int8); rS[pick] = -1

        ny_hm = df.index.tz_convert("America/New_York").hour * 100 + df.index.tz_convert("America/New_York").minute
        ny930 = (ny_hm >= 930) & (ny_hm < 1130)

        packs = {
            "vp_pd_va_bo": pack(vp_va_sig, vp_va_ztop, vp_va_zbot),
            "vp_pd_va_bo_of": pack(vp_va_of_sig, vp_va_ztop, vp_va_zbot),
            "vp_pd_va_retest": pack(vp_ret_sig),
            "vp_pd_poc_bnc": pack(vp_poc_sig),
            "vp_roll_va_bo": pack(rv_bo_sig, rv_ztop, rv_zbot),
            "of_cvd_div": pack(of_div_sig),
            "of_cvd_div_c": pack(of_div_c_sig),
            "of_absorb": pack(of_abs_sig, ssl=of_abs_ssl),
            "of_init_pb": pack(of_ipb_sig),
            "fvg_mit": fvg_base,
            "fvg_mit_of": pack(fvg_of_sig, f_ztop, f_zbot, f_ssl),
            "fvg_mit_rvol15": pack(fvg_rvol_sig, f_ztop, f_zbot, f_ssl),
            "fvg_mit_vp_disc": pack(fvg_vp_disc_sig, f_ztop, f_zbot, f_ssl),
            "fvg_mit_htf_of": pack(fvg_htf_of_sig, f_ztop, f_zbot, f_ssl),
            "rand_50_50": pack(r50),
            "rand_long_100": pack(rL),
            "rand_short_100": pack(rS),
        }

        out_by_tf[tf] = {
            "market": market,
            "tf": tf,
            "n_bars": n,
            "O": o.tolist(),
            "H": h.tolist(),
            "L": l.tolist(),
            "C": c.tolist(),
            "atr": atr.tolist(),
            "years": df.index.year.to_numpy(),
            "hu": hu,
            "hd": hd,
            "ny930": ny930,
            "packs": packs,
        }

    return out_by_tf


def simulate_of_vp(prep: dict, v: OFVPVariant, cost_pts: float) -> dict:
    O = prep["O"]
    H = prep["H"]
    L = prep["L"]
    C = prep["C"]
    atr = prep["atr"]
    years = prep["years"]
    n = prep["n_bars"]

    pk = prep["packs"][v.setup_key]
    sig_arr = pk["sig"].copy()
    if v.filter_mode == "htf":
        sig_arr = np.where(((sig_arr == 1) & prep["hu"]) | ((sig_arr == -1) & prep["hd"]), sig_arr, 0)
    elif v.filter_mode == "ny930":
        sig_arr = np.where(prep["ny930"], sig_arr, 0)

    ztop_arr = pk["zone_top"]
    zbot_arr = pk["zone_bot"]
    ssl_arr = pk["struct_sl"]

    sig_indices = np.flatnonzero(sig_arr != 0)
    if len(sig_indices) == 0:
        return dict(n_sig=0, n_fill=0, n=0, wins=0.0,
                    gR=np.array([]), n1=np.array([]), n2=np.array([]),
                    sides=np.array([], dtype=np.int8), yrs=np.array([], dtype=int),
                    risk_atr=np.array([]), hold=np.array([]))

    gR_list, n1_list, n2_list, win_list, side_list, yr_list, ra_list, hb_list = [], [], [], [], [], [], [], []
    n_sig = 0
    n_fill = 0
    next_free = 0

    for i in sig_indices:
        if i + 2 >= n or i < next_free:
            continue
        n_sig += 1
        side = int(sig_arr[i])
        c_i = C[i]
        atr_i = atr[i]

        ssl_i = float(ssl_arr[i]) if np.isfinite(ssl_arr[i]) else (c_i - side * 2.0 * atr_i)
        R_ref = (c_i - ssl_i) if side == 1 else (ssl_i - c_i)
        if R_ref <= 0:
            R_ref = 2.0 * atr_i
            ssl_i = c_i - side * R_ref

        if v.entry_mode == "next_open":
            eb = i + 1
            fpx = float(O[i + 1])
            ss, ts = eb, eb
        elif v.entry_mode in ("gz_inner", "gz_fav", "zone_edge"):
            if v.entry_mode == "zone_edge":
                lpx = float(ztop_arr[i]) if side == 1 else float(zbot_arr[i])
                if not np.isfinite(lpx):
                    continue
                max_wait = v.mit_bars
            else:
                off = -0.18 if v.entry_mode == "gz_inner" else -0.30
                lpx = c_i + side * off * R_ref
                max_wait = v.golden_bars

            tp2_ref = c_i + side * 2.5 * R_ref
            filled = False
            eb = -1
            fpx = np.nan
            for j in range(i + 1, min(i + max_wait + 1, n - 1)):
                if side == 1:
                    if O[j] <= ssl_i or O[j] >= tp2_ref:
                        break
                    if O[j] <= lpx:
                        filled, eb, fpx = True, j, float(O[j])
                        break
                    if L[j] <= lpx:
                        filled, eb, fpx = True, j, float(lpx)
                        break
                    if L[j] <= ssl_i or H[j] >= tp2_ref:
                        break
                else:
                    if O[j] >= ssl_i or O[j] <= tp2_ref:
                        break
                    if O[j] >= lpx:
                        filled, eb, fpx = True, j, float(O[j])
                        break
                    if H[j] >= lpx:
                        filled, eb, fpx = True, j, float(lpx)
                        break
                    if H[j] >= ssl_i or L[j] <= tp2_ref:
                        break
            if not filled:
                continue
            ss, ts = eb, eb + 1
        else:
            raise ValueError(f"Unknown entry_mode: {v.entry_mode}")

        if v.stop_mode == "struct_cap":
            raw_dist = (fpx - ssl_i) if side == 1 else (ssl_i - fpx)
            dist = float(np.clip(raw_dist, 0.5 * atr_i, 2.5 * atr_i))
            sl_px = fpx - side * dist
        elif v.stop_mode.startswith("atr_"):
            mult = float(v.stop_mode.split("_")[1])
            dist = mult * atr_i
            sl_px = fpx - side * dist
        else:
            raise ValueError(f"Unknown stop_mode: {v.stop_mode}")

        if dist <= 0:
            continue
        tp_px = fpx + side * v.tp_rr * dist
        n_fill += 1

        realized_R = None
        exb = n - 1
        for k in range(ss, n):
            if side == 1:
                if L[k] <= sl_px:
                    realized_R = -1.0; exb = k; break
                if k >= ts and H[k] >= tp_px:
                    realized_R = v.tp_rr; exb = k; break
            else:
                if H[k] >= sl_px:
                    realized_R = -1.0; exb = k; break
                if k >= ts and L[k] <= tp_px:
                    realized_R = v.tp_rr; exb = k; break

        if realized_R is None:
            continue

        next_free = exb + 1
        cR = cost_pts / dist
        gR_list.append(realized_R)
        n1_list.append(realized_R - cR)
        n2_list.append(realized_R - 2.0 * cR)
        win_list.append(1.0 if realized_R > 0 else 0.0)
        side_list.append(side)
        yr_list.append(int(years[i]))
        ra_list.append(dist / atr_i)
        hb_list.append(exb - eb)

    return dict(
        n_sig=n_sig, n_fill=n_fill, n=len(gR_list), wins=float(np.sum(win_list)),
        gR=np.array(gR_list, dtype=float),
        n1=np.array(n1_list, dtype=float),
        n2=np.array(n2_list, dtype=float),
        sides=np.array(side_list, dtype=np.int8),
        yrs=np.array(yr_list, dtype=int),
        risk_atr=np.array(ra_list, dtype=float),
        hold=np.array(hb_list, dtype=float),
    )


def build_variants() -> list[OFVPVariant]:
    vs = []

    # 1. Volume Profile strategies (15min, 1h, 4h)
    for tf in ["15min", "1h", "4h"]:
        vp_keys = ["vp_pd_va_bo", "vp_pd_va_bo_of", "vp_pd_va_retest", "vp_pd_poc_bnc"]
        if tf in ("15min", "1h"):
            vp_keys.append("vp_roll_va_bo")
        for sk in vp_keys:
            ems = ["next_open", "gz_inner"]
            if sk in ("vp_pd_va_bo", "vp_pd_va_bo_of", "vp_roll_va_bo"):
                ems.append("zone_edge")
            for em in ems:
                for sm in ["atr_2.0", "atr_2.5"]:
                    for rr in [1.5, 2.0, 2.5]:
                        vs.append(OFVPVariant(
                            name=f"VP_{tf}_{sk}_{em}_{sm}_TP{rr}",
                            family="VP", tf=tf, setup_key=sk,
                            entry_mode=em, stop_mode=sm, tp_rr=rr,
                        ))

    # 2. Order-Flow proxy strategies (15min, 1h, 4h)
    for tf in ["15min", "1h", "4h"]:
        for sk in ["of_cvd_div", "of_cvd_div_c", "of_absorb", "of_init_pb"]:
            ems = ["next_open", "gz_inner"]
            sms = ["atr_1.5", "atr_2.0"] if sk != "of_absorb" else ["atr_2.0", "struct_cap"]
            for em in ems:
                for sm in sms:
                    for rr in [1.5, 2.0, 2.5]:
                        vs.append(OFVPVariant(
                            name=f"OF_{tf}_{sk}_{em}_{sm}_TP{rr}",
                            family="OF", tf=tf, setup_key=sk,
                            entry_mode=em, stop_mode=sm, tp_rr=rr,
                        ))
            if sk in ("of_cvd_div_c", "of_absorb"):
                for rr in [1.5, 2.5]:
                    vs.append(OFVPVariant(
                        name=f"OF_{tf}_{sk}_htf_next_open_atr2.0_TP{rr}",
                        family="OF", tf=tf, setup_key=sk,
                        entry_mode="next_open", stop_mode="atr_2.0", tp_rr=rr,
                        filter_mode="htf",
                    ))

    # 3. 1h & 4h (plus 15min) FVG Mitigation + Order-Flow / VP Confirmation
    for tf in ["1h", "4h", "15min"]:
        for sk in ["fvg_mit", "fvg_mit_of", "fvg_mit_rvol15", "fvg_mit_vp_disc", "fvg_mit_htf_of"]:
            for em in ["zone_edge", "gz_inner"]:
                for sm in ["struct_cap", "atr_2.0"]:
                    for rr in [1.5, 2.0, 2.5]:
                        vs.append(OFVPVariant(
                            name=f"FVG_{tf}_{sk}_{em}_{sm}_TP{rr}",
                            family="FVG_OF_VP", tf=tf, setup_key=sk,
                            entry_mode=em, stop_mode=sm, tp_rr=rr,
                        ))

    # 4. Matched Directional Random Controls
    for tf in ["15min", "1h", "4h"]:
        for sk in ["rand_50_50", "rand_long_100", "rand_short_100"]:
            for sm in ["atr_2.0", "atr_1.5"]:
                for rr in [1.5, 2.0, 2.5]:
                    vs.append(OFVPVariant(
                        name=f"CTRL_{tf}_{sk}_{sm}_TP{rr}",
                        family="CTRL", tf=tf, setup_key=sk,
                        entry_mode="next_open", stop_mode=sm, tp_rr=rr,
                    ))

    seen = set()
    return [v for v in vs if not (v.name in seen or seen.add(v.name))]


def main():
    repo_dir = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="QSS Phase 4 Track A: Order Flow & Volume Profile Lab (TRAIN ONLY)")
    ap.add_argument("--data-dir", type=Path, default=qb.DEFAULT_DATA_DIR)
    ap.add_argument("--vix-path", type=Path, default=None)
    ap.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS))
    ap.add_argument("--out-dir", type=Path, default=repo_dir)
    args = ap.parse_args()

    vix_path = qb.resolve_vix(data_dir=args.data_dir, vix_path=args.vix_path)
    print("=== QSS Order Flow & Volume Profile Lab | STRICT TRAIN SPLIT (2024-01-01 .. < 2026-01-01) ===")

    cache = {"15min": {}, "1h": {}, "4h": {}}
    for mk in args.markets:
        res_mk = prepare_market_of_vp(mk, args.data_dir, vix_path)
        for tf in ["15min", "1h", "4h"]:
            cache[tf][mk] = res_mk[tf]
        print(f"  Loaded {mk:7s}: 15m={res_mk['15min']['n_bars']}, 1h={res_mk['1h']['n_bars']}, 4h={res_mk['4h']['n_bars']}")

    variants = build_variants()
    print(f"\nRunning {len(variants)} variants across {len(args.markets)} markets...")

    # First run controls to build directional lookup: (tf, sm_ref, rr) -> (rand_long_gross, rand_short_gross)
    ctrl_lookup = {}
    pooled_rows = []
    per_mkt_rows = []

    # Sort controls first so ctrl_lookup is populated before strategies
    ordered = [v for v in variants if v.family == "CTRL"] + [v for v in variants if v.family != "CTRL"]

    for v in ordered:
        per_mkt_out = []
        mkts_pos_1x = 0
        mkts_pos_2x = 0
        for mk in args.markets:
            res = simulate_of_vp(cache[v.tf][mk], v, COST_PTS_BASE[mk])
            per_mkt_out.append(res)
            nr = res["n"]
            if nr > 0:
                wr = res["wins"] / nr
                se_w = 100.0 * np.sqrt(wr * (1.0 - wr) / nr)
                gm = float(np.mean(res["gR"]))
                sr = float(np.std(res["gR"], ddof=1) / np.sqrt(nr)) if nr > 1 else np.nan
                n1m = float(np.mean(res["n1"]))
                n2m = float(np.mean(res["n2"]))
                if n1m > 0: mkts_pos_1x += 1
                if n2m > 0: mkts_pos_2x += 1
            else:
                wr = se_w = gm = sr = n1m = n2m = np.nan
            per_mkt_rows.append(dict(
                variant=v.name, family=v.family, tf=v.tf, market=mk,
                n_sig=res["n_sig"], n_fill=res["n_fill"], n=nr,
                fill_rate=round(100.0 * res["n_fill"] / res["n_sig"], 1) if res["n_sig"] > 0 else 0.0,
                win_rate=round(100.0 * wr, 2) if nr > 0 else np.nan,
                se_win=round(se_w, 2) if nr > 0 else np.nan,
                gross_avg_R=round(gm, 4) if nr > 0 else np.nan,
                se_R=round(sr, 4) if nr > 0 else np.nan,
                net_1x_R=round(n1m, 4) if nr > 0 else np.nan,
                net_2x_R=round(n2m, 4) if nr > 0 else np.nan,
            ))

        n_sig = sum(x["n_sig"] for x in per_mkt_out)
        n_fill = sum(x["n_fill"] for x in per_mkt_out)
        n_res = sum(x["n"] for x in per_mkt_out)
        wins = sum(x["wins"] for x in per_mkt_out)

        if n_res == 0:
            row = dict(
                variant=v.name, family=v.family, tf=v.tf, n_sig=n_sig, n_fill=n_fill, n=0,
                fill_rate=0.0, long_pct=np.nan, win_rate=np.nan, se_win=np.nan,
                gross_avg_R=np.nan, se_R=np.nan, net_1x_R=np.nan, net_2x_R=np.nan,
                ctrl_dir_gross_R=np.nan, excess_gross_R=np.nan,
                long_gross_R=np.nan, short_gross_R=np.nan, y24_net2x_R=np.nan, y25_net2x_R=np.nan,
                mkts_pos_1x=0, mkts_pos_2x=0, med_risk_atr=np.nan, med_hold=np.nan,
            )
            pooled_rows.append(row)
            continue

        gR = np.concatenate([x["gR"] for x in per_mkt_out if x["n"] > 0])
        n1 = np.concatenate([x["n1"] for x in per_mkt_out if x["n"] > 0])
        n2 = np.concatenate([x["n2"] for x in per_mkt_out if x["n"] > 0])
        sides = np.concatenate([x["sides"] for x in per_mkt_out if x["n"] > 0])
        yrs = np.concatenate([x["yrs"] for x in per_mkt_out if x["n"] > 0])
        ra = np.concatenate([x["risk_atr"] for x in per_mkt_out if x["n"] > 0])
        hb = np.concatenate([x["hold"] for x in per_mkt_out if x["n"] > 0])

        gm = float(np.mean(gR))
        if v.family == "CTRL":
            ctrl_lookup[(v.tf, v.setup_key, v.stop_mode, v.tp_rr)] = gm

        l_mask = sides == 1
        s_mask = sides == -1
        long_pct = float(np.mean(l_mask))
        sm_ref = "atr_1.5" if v.stop_mode == "struct_cap" else ("atr_2.0" if v.stop_mode == "atr_2.5" else v.stop_mode)
        rL_g = ctrl_lookup.get((v.tf, "rand_long_100", sm_ref, v.tp_rr), np.nan)
        rS_g = ctrl_lookup.get((v.tf, "rand_short_100", sm_ref, v.tp_rr), np.nan)
        ctrl_dir = long_pct * rL_g + (1.0 - long_pct) * rS_g if np.isfinite(rL_g) and np.isfinite(rS_g) else np.nan
        excess_g = gm - ctrl_dir if np.isfinite(ctrl_dir) else np.nan

        y24_m = yrs == 2024
        y25_m = yrs == 2025
        wr = wins / n_res

        pooled_rows.append(dict(
            variant=v.name, family=v.family, tf=v.tf,
            n_sig=n_sig, n_fill=n_fill, n=n_res,
            fill_rate=round(100.0 * n_fill / n_sig, 1) if n_sig > 0 else 0.0,
            long_pct=round(100.0 * long_pct, 1),
            win_rate=round(100.0 * wr, 2),
            se_win=round(100.0 * np.sqrt(wr * (1.0 - wr) / n_res), 2),
            gross_avg_R=round(gm, 4),
            se_R=round(float(np.std(gR, ddof=1) / np.sqrt(n_res)) if n_res > 1 else np.nan, 4),
            net_1x_R=round(float(np.mean(n1)), 4),
            net_2x_R=round(float(np.mean(n2)), 4),
            ctrl_dir_gross_R=round(ctrl_dir, 4) if np.isfinite(ctrl_dir) else np.nan,
            excess_gross_R=round(excess_g, 4) if np.isfinite(excess_g) else np.nan,
            long_gross_R=round(float(np.mean(gR[l_mask])), 4) if l_mask.any() else np.nan,
            short_gross_R=round(float(np.mean(gR[s_mask])), 4) if s_mask.any() else np.nan,
            y24_net2x_R=round(float(np.mean(n2[y24_m])), 4) if y24_m.any() else np.nan,
            y25_net2x_R=round(float(np.mean(n2[y25_m])), 4) if y25_m.any() else np.nan,
            mkts_pos_1x=mkts_pos_1x,
            mkts_pos_2x=mkts_pos_2x,
            med_risk_atr=round(float(np.median(ra)), 2),
            med_hold=round(float(np.median(hb)), 1),
        ))

    df_pool = pd.DataFrame(pooled_rows)
    df_pm = pd.DataFrame(per_mkt_rows)
    out_main = args.out_dir / "orderflow_vp_results.csv"
    out_pm = args.out_dir / "orderflow_vp_per_market_results.csv"
    df_pool.to_csv(out_main, index=False)
    df_pm.to_csv(out_pm, index=False)

    strat = df_pool[df_pool.family != "CTRL"]
    print(f"\nLogged {len(df_pool)} rows ({len(strat)} strategy + {len(df_pool)-len(strat)} ctrl) to {out_main}")
    print(f"Strategy net_1x_R > 0: {(strat.net_1x_R > 0).sum()} / {len(strat)} | net_2x_R > 0: {(strat.net_2x_R > 0).sum()} / {len(strat)}")
    print(f"Strategy net_1x_R >= 0.10: {(strat.net_1x_R >= 0.10).sum()} | net_2x_R >= 0.10: {(strat.net_2x_R >= 0.10).sum()}")

    cols = ["variant","n","fill_rate","long_pct","win_rate","gross_avg_R","se_R","net_1x_R","net_2x_R","excess_gross_R","long_gross_R","short_gross_R","y24_net2x_R","y25_net2x_R","mkts_pos_2x"]
    for fam in ["VP", "OF", "FVG_OF_VP", "CTRL"]:
        sub = df_pool[df_pool.family == fam].sort_values("net_2x_R", ascending=False)
        print(f"\n=== TOP 10 {fam} BY NET 2x ===")
        print(sub.head(10)[cols].to_string(index=False))


if __name__ == "__main__":
    main()
