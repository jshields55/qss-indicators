"""
Phase 7 — Zone Retest Module Evaluation & Cross-Examination vs C2a.
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31 ONLY) -- NEVER touches 2026 holdout!

Tests across ALL9 and CORE5 (NAS100, US30, DAX, XAUUSD, BTCUSD):
1. Pine zone-signal state-machine port (zoneTf in 4h, 1h, 15min; ZR+RT, ZR-only, RT-only;
   stopLookback=5 + 0.10*ATR_5m, targetR=2.0; close vs next_open; 1x/2x COST_PTS_BASE).
   This does NOT yet reproduce Strategy Tester trade outcomes: imported _resolve_trade checks stops
   before targets on any same-bar collision, while TradingView infers an OHLC path; Pine also rejects
   stop distances <= syminfo.mintick, which this R-based lab does not model per symbol.
2. Structural improvements addressing README_zone_retest_module.md limitations:
   - Multi-zone pool (K=4 active un-broken 4h/1h S/R zones vs single latest pivot)
   - Wider structural stops (far_edge_of_zone, 2.0*ATR_5m, 2.0*ATR_15m) + stop >= 12.5*cost_1x gate
   - RVOL >= 1.5, NY 9:30-11:30 & LDN+NY 3:00-11:30 session filters, targetR in (1.5, 2.0, 2.5)
3. Cross-examination & fusion vs C2a (1h FVG + max(rvol[0],rvol[1]) >= 1.5 on 5m):
   - Head-to-head benchmark (trades/mo, win%, net_1x, net_2x, L/S, 2024/2025)
   - (a) 1h C2a active bias/zone gating 5m ZR/RT
   - (b) 4h/1h S/R zone confluence & ZR/RT confirmation filtering 1h C2a!

Logs all variants to zone_retest_results.csv and zone_retest_per_market_results.csv.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE
from ob_smc_lab import confirmed_swing_pivots
from m5_mtf_c2a_lab import CORE5, TRAIN_MONTHS, _build_1h_c2a_parents, _resolve_trade


def _in_ny_hm(idx: pd.DatetimeIndex, a: int, b: int) -> np.ndarray:
    ny = idx.tz_convert("America/New_York")
    hm = ny.hour * 100 + ny.minute
    return (hm >= a) & (hm < b)


def _pine_rma(source: pd.Series, length: int) -> pd.Series:
    """Pine ta.rma/ta.atr seed: SMA of first `length` values, then Wilder recursion."""
    values = source.to_numpy(dtype=float)
    out = np.full(len(values), np.nan)
    valid = np.flatnonzero(np.isfinite(values))
    if len(valid) < length:
        return pd.Series(out, index=source.index)
    seed_i = int(valid[length - 1])
    seed_values = values[valid[:length]]
    previous = float(np.mean(seed_values))
    out[seed_i] = previous
    for i in range(seed_i + 1, len(values)):
        if np.isfinite(values[i]):
            previous = (previous * (length - 1) + values[i]) / length
            out[i] = previous
    return pd.Series(out, index=source.index)

def build_pine_zone_series(
    df_5m: pd.DataFrame, zone_tf: str, left: int = 3, right: int = 3, atr_len: int = 14
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, list[tuple[pd.Timestamp, float, float, int]]]:
    """
    Port of the Pine confirmed-pivot zone series with band width frozen from
    ATR at the pivot bar. A pivot becomes visible only after the source bar
    carrying its right-side confirmation has completed. The 5m mapping uses
    shift(1) + forward-fill to mirror the prior completed HTF request.

    Returns separate latest pivot centers, pivot-bar ATRs, and pivot timestamps
    for resistance/support, plus confirmed events for the multi-zone variants.
    Timestamp arrays are integer nanoseconds (NaN before the first pivot).
    """
    df_src = qb.resample_ohlcv(df_5m, rule=zone_tf) if zone_tf != "5min" else df_5m
    h_s = df_src["high"].to_numpy(dtype=float)
    l_s = df_src["low"].to_numpy(dtype=float)
    ns = len(h_s)

    eps_s = max(float(np.median(df_src["close"].to_numpy(dtype=float))) * 1e-7, 1e-9)
    atr_src = _pine_rma(qb.true_range(df_src), atr_len).clip(lower=eps_s).to_numpy(dtype=float)
    is_sh, is_sl = confirmed_swing_pivots(h_s, l_s, left=left, right=right)

    latest_h = np.full(ns, np.nan)
    latest_l = np.full(ns, np.nan)
    high_atr = np.full(ns, np.nan)
    low_atr = np.full(ns, np.nan)
    high_time = np.full(ns, np.nan)
    low_time = np.full(ns, np.nan)
    cur_h = cur_l = cur_h_atr = cur_l_atr = np.nan
    cur_h_time = cur_l_time = np.nan
    events = []
    idx_s = df_src.index

    for j in range(left + right, ns):
        if is_sh[j]:
            pivot_j = j - right
            cur_h = float(h_s[pivot_j])
            cur_h_atr = float(atr_src[pivot_j])
            cur_h_time = float(idx_s[pivot_j].value)
            events.append((idx_s[j], cur_h, cur_h_atr, -1))
        if is_sl[j]:
            pivot_j = j - right
            cur_l = float(l_s[pivot_j])
            cur_l_atr = float(atr_src[pivot_j])
            cur_l_time = float(idx_s[pivot_j].value)
            events.append((idx_s[j], cur_l, cur_l_atr, 1))
        latest_h[j] = cur_h
        latest_l[j] = cur_l
        high_atr[j] = cur_h_atr
        low_atr[j] = cur_l_atr
        high_time[j] = cur_h_time
        low_time[j] = cur_l_time

    if zone_tf != "5min":
        def completed_map(values: np.ndarray) -> np.ndarray:
            return pd.Series(values, index=idx_s).shift(1).reindex(df_5m.index, method="ffill").to_numpy(dtype=float)
        sh_5m = completed_map(latest_h)
        sl_5m = completed_map(latest_l)
        high_atr_5m = completed_map(high_atr)
        low_atr_5m = completed_map(low_atr)
        high_time_5m = completed_map(high_time)
        low_time_5m = completed_map(low_time)
    else:
        sh_5m, sl_5m = latest_h, latest_l
        high_atr_5m, low_atr_5m = high_atr, low_atr
        high_time_5m, low_time_5m = high_time, low_time

    return sh_5m, sl_5m, high_atr_5m, low_atr_5m, high_time_5m, low_time_5m, events

def run_pine_draft_signals(
    O: np.ndarray, H: np.ndarray, L: np.ndarray, C: np.ndarray,
    sh: np.ndarray, sl: np.ndarray, sh_atr: np.ndarray, sl_atr: np.ndarray,
    sh_time: np.ndarray, sl_time: np.ndarray,
    zone_atr_width: float = 0.20, retest_bars: int = 20,
    use_zr: bool = True, use_rt: bool = True,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Source-level port of the zone_retest_module.pine signal state machine.
    Runtime parity is not established. Returns (sig_arr, zr_flag, rt_flag, zone_far_edge_sl).
    """
    n = len(C)
    sig = np.zeros(n, dtype=np.int8)
    is_zr = np.zeros(n, dtype=bool)
    is_rt = np.zeros(n, dtype=bool)
    far_edge = np.full(n, np.nan)

    wait_l = False
    wait_s = False
    l_brk_bar = -1
    s_brk_bar = -1
    flip_sup_bot = np.nan
    flip_sup_top = np.nan
    flip_res_bot = np.nan
    flip_res_top = np.nan

    for i in range(1, n):
        # Pine evaluates each active side independently. A missing first pivot
        # on one side must not suppress the other side or pending-state updates.
        res_valid = np.isfinite(sh[i]) and np.isfinite(sh_atr[i])
        sup_valid = np.isfinite(sl[i]) and np.isfinite(sl_atr[i])
        if res_valid:
            res_hw = sh_atr[i] * zone_atr_width
            res_bot = sh[i] - res_hw
            res_top = sh[i] + res_hw
        else:
            res_bot = res_top = np.nan
        if sup_valid:
            sup_hw = sl_atr[i] * zone_atr_width
            sup_bot = sl[i] - sup_hw
            sup_top = sl[i] + sup_hw
        else:
            sup_bot = sup_top = np.nan

        in_sup = sup_valid and L[i] <= sup_top and H[i] >= sup_bot
        in_res = res_valid and H[i] >= res_bot and L[i] <= res_top

        bull_zr = use_zr and in_sup and C[i] > sup_top and C[i] > O[i]
        bear_zr = use_zr and in_res and C[i] < res_bot and C[i] < O[i]

        # Match the current Pine expression literally: close[1] is compared with
        # the CURRENT bar's boundary (resistanceTop/supportBottom), not [1].
        # This preserves source parity. Current bands are frozen from pivot-bar ATR;
        # only a newly confirmed pivot replaces a band's center/width.
        new_res_zone = np.isfinite(sh_time[i]) and (not np.isfinite(sh_time[i - 1]) or sh_time[i] != sh_time[i - 1])
        new_sup_zone = np.isfinite(sl_time[i]) and (not np.isfinite(sl_time[i - 1]) or sl_time[i] != sl_time[i - 1])
        brk_above = res_valid and (not new_res_zone) and C[i] > res_top and C[i - 1] <= res_top
        brk_below = sup_valid and (not new_sup_zone) and C[i] < sup_bot and C[i - 1] >= sup_bot

        if use_rt and brk_above:
            wait_l = True
            l_brk_bar = i
            flip_sup_bot = res_bot
            flip_sup_top = res_top
            wait_s = False

        if use_rt and brk_below:
            wait_s = True
            s_brk_bar = i
            flip_res_bot = sup_bot
            flip_res_top = sup_top
            wait_l = False

        if wait_l and ((i - l_brk_bar) > retest_bars or C[i] < flip_sup_bot):
            wait_l = False
        if wait_s and ((i - s_brk_bar) > retest_bars or C[i] > flip_res_top):
            wait_s = False

        bull_rt = use_rt and wait_l and i > l_brk_bar and (L[i] <= flip_sup_top and H[i] >= flip_sup_bot) and C[i] > flip_sup_top and C[i] > O[i]
        bear_rt = use_rt and wait_s and i > s_brk_bar and (H[i] >= flip_res_bot and L[i] <= flip_res_top) and C[i] < flip_res_bot and C[i] < O[i]

        lsig = bull_zr or bull_rt
        ssig = bear_zr or bear_rt
        if lsig and not ssig:
            sig[i] = 1
            is_zr[i] = bull_zr
            is_rt[i] = bull_rt
            far_edge[i] = flip_sup_bot if bull_rt else sup_bot
            wait_l = False
        elif ssig and not lsig:
            sig[i] = -1
            is_zr[i] = bear_zr
            is_rt[i] = bear_rt
            far_edge[i] = flip_res_top if bear_rt else res_top
            wait_s = False

    return sig, is_zr, is_rt, far_edge


def run_multizone_pool_signals(
    idx_5m: pd.DatetimeIndex,
    O: np.ndarray, H: np.ndarray, L: np.ndarray, C: np.ndarray,
    events: list[tuple[pd.Timestamp, float, float, int]],
    zone_tf_td: pd.Timedelta,
    max_pool: int = 4, zone_atr_width: float = 0.20, retest_bars: int = 20,
    use_zr: bool = True, use_rt: bool = True,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Multi-zone pool (up to K=4 recent active un-broken S/R zones from source TF).
    - Source-TF events activate strictly AFTER source-TF bar completes (confirm_ts + zone_tf_td).
    - Support zone broken on 5m close below zbot flips to armed resistance retest (for retest_bars)
      and retires from active support pool; symmetric for resistance broken above ztop.
    - Retest requires break_bar < i (no same-bar break+retest).
    Returns (sig_arr, far_edge_sl).
    """
    n = len(C)
    sig = np.zeros(n, dtype=np.int8)
    far_edge = np.full(n, np.nan)

    # Map events onto 5m activation index
    ev_by_bar: dict[int, list[tuple[float, float, int]]] = {}
    for ts, px, a_s, side in events:
        act_idx = int(np.searchsorted(idx_5m, ts + zone_tf_td, side="left"))
        if 1 <= act_idx < n:
            ev_by_bar.setdefault(act_idx, []).append((px, a_s, side))

    sup_zones: list[tuple[float, float]] = []     # (bot, top)
    res_zones: list[tuple[float, float]] = []
    armed_l: list[tuple[float, float, int]] = []  # (bot, top, brk_bar)
    armed_s: list[tuple[float, float, int]] = []

    for i in range(1, n):
        if i in ev_by_bar:
            for px, a_s, side in ev_by_bar[i]:
                hw = a_s * zone_atr_width
                z = (px - hw, px + hw)
                if side == 1:
                    if not any(abs(0.5 * (zb + zt) - px) < 0.5 * hw for zb, zt in sup_zones):
                        sup_zones.append(z)
                        if len(sup_zones) > max_pool:
                            sup_zones.pop(0)
                else:
                    if not any(abs(0.5 * (zb + zt) - px) < 0.5 * hw for zb, zt in res_zones):
                        res_zones.append(z)
                        if len(res_zones) > max_pool:
                            res_zones.pop(0)

        bull_zr = False; bull_rt = False
        bear_zr = False; bear_rt = False
        l_edge = np.nan; s_edge = np.nan

        # Check active retests first (strictly broken on earlier bar)
        next_al = []
        for zb, zt, bb in armed_l:
            if (i - bb) > retest_bars or C[i] < zb:
                continue
            if use_rt and (L[i] <= zt and H[i] >= zb) and C[i] > zt and C[i] > O[i]:
                bull_rt = True
                l_edge = zb
                continue  # consumed
            next_al.append((zb, zt, bb))
        armed_l = next_al

        next_as = []
        for zb, zt, bb in armed_s:
            if (i - bb) > retest_bars or C[i] > zt:
                continue
            if use_rt and (H[i] >= zb and L[i] <= zt) and C[i] < zb and C[i] < O[i]:
                bear_rt = True
                s_edge = zt
                continue
            next_as.append((zb, zt, bb))
        armed_s = next_as

        # Check rejections & breaks on active support pool
        next_sup = []
        for zb, zt in sup_zones:
            if C[i] < zb:
                if use_rt and C[i - 1] >= zb:
                    armed_s.append((zb, zt, i))
                continue  # broken support retired
            if use_zr and (L[i] <= zt and H[i] >= zb) and C[i] > zt and C[i] > O[i]:
                if not bull_zr:
                    bull_zr = True
                    l_edge = zb if np.isnan(l_edge) else l_edge
            next_sup.append((zb, zt))
        sup_zones = next_sup

        # Check rejections & breaks on active resistance pool
        next_res = []
        for zb, zt in res_zones:
            if C[i] > zt:
                if use_rt and C[i - 1] <= zt:
                    armed_l.append((zb, zt, i))
                continue  # broken resistance retired
            if use_zr and (H[i] >= zb and L[i] <= zt) and C[i] < zb and C[i] < O[i]:
                if not bear_zr:
                    bear_zr = True
                    s_edge = zt if np.isnan(s_edge) else s_edge
            next_res.append((zb, zt))
        res_zones = next_res

        lsig = bull_zr or bull_rt
        ssig = bear_zr or bear_rt
        if lsig and not ssig:
            sig[i] = 1
            far_edge[i] = l_edge
        elif ssig and not lsig:
            sig[i] = -1
            far_edge[i] = s_edge

    return sig, far_edge


def prepare_market_phase7(market: str, data_dir: Path) -> dict:
    df_5m = qb.load_market(market, data_dir=data_dir, split="train", tf="5min")
    assert not df_5m.empty, f"Empty train split for {market}"
    assert df_5m.index.max() < qb.HOLDOUT_START, "Holdout leakage!"

    o = df_5m["open"].to_numpy(dtype=float)
    h = df_5m["high"].to_numpy(dtype=float)
    l = df_5m["low"].to_numpy(dtype=float)
    c = df_5m["close"].to_numpy(dtype=float)
    v = df_5m["volume"].to_numpy(dtype=float)
    n5 = len(c)

    eps5 = max(float(np.median(c)) * 1e-7, 1e-9)
    atr5 = _pine_rma(qb.true_range(df_5m), 14).clip(lower=eps5).to_numpy(dtype=float)
    avg_v5 = df_5m["volume"].rolling(20).mean().to_numpy(dtype=float)
    rvol5 = np.where(avg_v5 > 0, v / avg_v5, 0.0)

    # Completed 15m ATR mapped onto 5m (strictly shift(1) + ffill)
    df_15m = qb.resample_ohlcv(df_5m, "15min")
    eps15 = max(float(df_15m["close"].median()) * 1e-7, 1e-9)
    atr15_s = _pine_rma(qb.true_range(df_15m), 14).clip(lower=eps15)
    atr15_5m = atr15_s.shift(1).reindex(df_5m.index, method="ffill").to_numpy(dtype=float)

    # Pine draft rolling stopLookback=5
    low5_min = pd.Series(l).rolling(5).min().to_numpy(dtype=float)
    high5_max = pd.Series(h).rolling(5).max().to_numpy(dtype=float)
    pine_sl_l = low5_min - 0.10 * atr5
    pine_sl_s = high5_max + 0.10 * atr5

    # Sessions
    ny930 = _in_ny_hm(df_5m.index, 930, 1130)
    ny_ldn = _in_ny_hm(df_5m.index, 300, 1130)

    # Source-TF zone series & Pine draft signals + multi-zone pools
    packs = {}
    zone_pools_for_c2a = {}

    for ztf, ztd in [("4h", pd.Timedelta(hours=4)), ("1h", pd.Timedelta(hours=1)), ("15min", pd.Timedelta(minutes=15))]:
        sh, sl, sh_atr, sl_atr, sh_time, sl_time, events = build_pine_zone_series(df_5m, ztf, left=3, right=3, atr_len=14)
        sig_both, is_zr, is_rt, far_both = run_pine_draft_signals(o, h, l, c, sh, sl, sh_atr, sl_atr, sh_time, sl_time, use_zr=True, use_rt=True)
        sig_zr = np.where(is_zr & (~is_rt), sig_both, 0).astype(np.int8)
        sig_rt = np.where(is_rt, sig_both, 0).astype(np.int8)
        # Note: separate ZR-only and RT-only passes match Pine toggles useRejections/useBreakRetest
        sig_zr_only, _, _, far_zr = run_pine_draft_signals(o, h, l, c, sh, sl, sh_atr, sl_atr, sh_time, sl_time, use_zr=True, use_rt=False)
        sig_rt_only, _, _, far_rt = run_pine_draft_signals(o, h, l, c, sh, sl, sh_atr, sl_atr, sh_time, sl_time, use_zr=False, use_rt=True)

        packs[f"pine_{ztf}_both"] = (sig_both, far_both)
        packs[f"pine_{ztf}_zr"] = (sig_zr_only, far_zr)
        packs[f"pine_{ztf}_rt"] = (sig_rt_only, far_rt)

        if ztf in ("4h", "1h"):
            mz_sig, mz_far = run_multizone_pool_signals(df_5m.index, o, h, l, c, events, ztd, max_pool=4, use_zr=True, use_rt=True)
            packs[f"mz4_{ztf}_both"] = (mz_sig, mz_far)
            zone_pools_for_c2a[ztf] = (sh, sl, sh_atr, mz_sig)

    # C2a parent 1h FVGs (exact Phase 6 / Phase 5 rule)
    df_1h = qb.resample_ohlcv(df_5m, "1h")
    parents_1h = _build_1h_c2a_parents(df_1h)
    idx_5m = df_5m.index
    for p in parents_1h:
        p["start_5m"] = int(np.searchsorted(idx_5m, p["active_ts"], side="left"))

    # Active 1h C2a bias & zone masks on 5m bars (strictly non-anticipative)
    act_c2a_bull = np.zeros(n5, dtype=bool)
    act_c2a_bear = np.zeros(n5, dtype=bool)
    in_c2a_zone_bull = np.zeros(n5, dtype=bool)
    in_c2a_zone_bear = np.zeros(n5, dtype=bool)
    for p in parents_1h:
        s5 = p["start_5m"]
        if s5 >= n5 - 2:
            continue
        end5 = min(s5 + 192, n5)
        if p["side"] == 1:
            br = np.flatnonzero(c[s5:end5] < p["zb"])
            stop5 = s5 + int(br[0]) if len(br) > 0 else end5
            act_c2a_bull[s5:stop5] = True
            in_c2a_zone_bull[s5:stop5] |= (l[s5:stop5] <= p["zt"]) & (h[s5:stop5] >= p["zb"])
        else:
            br = np.flatnonzero(c[s5:end5] > p["zt"])
            stop5 = s5 + int(br[0]) if len(br) > 0 else end5
            act_c2a_bear[s5:stop5] = True
            in_c2a_zone_bear[s5:stop5] |= (h[s5:stop5] >= p["zb"]) & (l[s5:stop5] <= p["zt"])

    # Confluence flags on 1h C2a parents against 4h/1h S/R levels
    sh4, sl4, satr4, mz4_sig = zone_pools_for_c2a["4h"]
    sh1, sl1, satr1, mz1_sig = zone_pools_for_c2a["1h"]
    for p in parents_1h:
        s5 = p["start_5m"]
        if s5 >= n5:
            p["near_4h_sr"] = False
            p["near_1h_sr"] = False
            continue
        edge = p["zt"] if p["side"] == 1 else p["zb"]
        lvl4 = sl4[s5] if p["side"] == 1 else sh4[s5]
        lvl1 = sl1[s5] if p["side"] == 1 else sh1[s5]
        p["near_4h_sr"] = bool(np.isfinite(lvl4) and abs(edge - lvl4) <= 1.0 * p["atr_1h"])
        p["near_1h_sr"] = bool(np.isfinite(lvl1) and abs(edge - lvl1) <= 1.0 * p["atr_1h"])

    # Random controls on 5m
    rng = np.random.default_rng(705)
    cand = np.arange(500, max(501, n5 - 50))
    pick = np.sort(rng.choice(cand, min(6000, len(cand)), replace=False))
    rL = np.zeros(n5, dtype=np.int8); rL[pick] = 1
    rS = np.zeros(n5, dtype=np.int8); rS[pick] = -1
    packs["rand_long"] = (rL, np.full(n5, np.nan))
    packs["rand_short"] = (rS, np.full(n5, np.nan))

    return dict(
        market=market, n5=n5,
        O=o.tolist(), H=h.tolist(), L=l.tolist(), C=c.tolist(),
        atr5=atr5, atr15_5m=atr15_5m, rvol5=rvol5,
        pine_sl_l=pine_sl_l, pine_sl_s=pine_sl_s,
        ny930=ny930, ny_ldn=ny_ldn,
        years=df_5m.index.year.to_numpy(),
        packs=packs, parents_1h=parents_1h,
        act_c2a_bull=act_c2a_bull, act_c2a_bear=act_c2a_bear,
        in_c2a_zone_bull=in_c2a_zone_bull, in_c2a_zone_bear=in_c2a_zone_bear,
        mz4_sig=mz4_sig, mz1_sig=mz1_sig,
    )


@dataclass(frozen=True)
class ZRVariant:
    name: str
    group: str        # "G1_PINE_DRAFT" | "G2_IMPROVED" | "G3_C2A_CROSS" | "CTRL"
    pack_key: str     # key in prep["packs"] or "c2a_*"
    entry_mode: str   # "close" | "next_open" | "c2a_passive" | "c2a_zr_confirm"
    stop_mode: str    # "pine_lb5" | "far_edge" | "atr2_5m" | "atr2_15m" | "c2a_1h"
    tp1_rr: float
    tp2_rr: float
    partial_frac: float = 0.0
    move_be: bool = False
    cost_gate: bool = False
    rvol_gate: bool = False
    sess_filter: str = "all"   # "all" | "ny930" | "ny_ldn"
    c2a_gate: str = "none"     # "none" | "bias" | "zone" | "near_4h_sr" | "near_1h_sr"


def simulate_zr_variant(prep: dict, v: ZRVariant, cost_pts: float) -> dict:
    O, H, L, C, yrs = prep["O"], prep["H"], prep["L"], prep["C"], prep["years"]
    n5 = prep["n5"]
    min_stop_pts = 12.5 * cost_pts if v.cost_gate else 0.0

    gR_list, n1_list, n2_list, win_list, side_list, yr_list, ra_list = [], [], [], [], [], [], []
    n_sigs = 0
    n_filled = 0

    if v.entry_mode in ("c2a_passive", "c2a_zr_confirm"):
        next_free = 0
        zr_sig_arr = prep["mz1_sig"] if v.pack_key == "c2a_1h_mz" else prep["mz4_sig"]
        for p in prep["parents_1h"]:
            if v.c2a_gate == "near_4h_sr" and not p["near_4h_sr"]:
                continue
            if v.c2a_gate == "near_1h_sr" and not p["near_1h_sr"]:
                continue
            s5 = p["start_5m"]
            if s5 < next_free or s5 + 2 >= n5:
                continue
            n_sigs += 1
            side = p["side"]
            zt, zb, ssl_1h, a1h = p["zt"], p["zb"], p["ssl_1h"], p["atr_1h"]
            inv_tp = p["inv_tp"]
            max_j = min(s5 + 192, n5 - 2)

            filled = False; eb = -1; fpx = np.nan; ss = -1; ts = -1
            if v.entry_mode == "c2a_passive":
                lpx = zt if side == 1 else zb
                inv_sl = zb if side == 1 else zt
                for j in range(s5, max_j + 1):
                    if side == 1:
                        if O[j] <= inv_sl or O[j] >= inv_tp: break
                        if O[j] <= lpx: filled, eb, fpx = True, j, float(O[j]); break
                        if L[j] <= lpx: filled, eb, fpx = True, j, float(lpx); break
                        if L[j] <= inv_sl or H[j] >= inv_tp: break
                    else:
                        if O[j] >= inv_sl or O[j] <= inv_tp: break
                        if O[j] >= lpx: filled, eb, fpx = True, j, float(O[j]); break
                        if H[j] >= lpx: filled, eb, fpx = True, j, float(lpx); break
                        if H[j] >= inv_sl or L[j] <= inv_tp: break
                if not filled:
                    continue
                ss, ts = eb, eb + 1
            else:
                # 5m ZR/RT confirmation inside/near active 1h C2a zone
                for j in range(s5, max_j):
                    if side == 1:
                        if C[j] < zb or H[j] >= inv_tp: break
                        if L[j] <= zt and zr_sig_arr[j] == 1:
                            filled, eb, fpx = True, j + 1, float(O[j + 1]); break
                    else:
                        if C[j] > zt or L[j] <= inv_tp: break
                        if H[j] >= zb and zr_sig_arr[j] == -1:
                            filled, eb, fpx = True, j + 1, float(O[j + 1]); break
                if not filled:
                    continue
                ss, ts = eb, eb

            raw_d = (fpx - ssl_1h) if side == 1 else (ssl_1h - fpx)
            dist = float(np.clip(raw_d, 0.50 * a1h, 2.50 * a1h))
            if dist <= 0 or dist < min_stop_pts:
                continue
            sl_px = fpx - side * dist
            n_filled += 1
            # Conservative R resolver: _resolve_trade always checks stop before TP
            # when both are within one bar. TradingView's Strategy Tester instead
            # follows its inferred OHLC path. These are not exit-event parity metrics.
            res_R, exb = _resolve_trade(
                O, H, L, C, side, fpx, sl_px, dist, ss, ts, n5,
                v.tp1_rr, v.tp2_rr, v.partial_frac, v.move_be,
            )
            if res_R is None:
                continue
            next_free = exb + 1
            cR = cost_pts / dist
            gR_list.append(res_R); n1_list.append(res_R - cR); n2_list.append(res_R - 2.0 * cR)
            win_list.append(1.0 if res_R > 0 else 0.0); side_list.append(side)
            yr_list.append(int(yrs[s5])); ra_list.append(dist / a1h)

    else:
        sig_raw, far_arr = prep["packs"][v.pack_key]
        sig = sig_raw.copy()
        if v.rvol_gate:
            sig = np.where(prep["rvol5"] >= 1.5, sig, 0)
        if v.sess_filter == "ny930":
            sig = np.where(prep["ny930"], sig, 0)
        elif v.sess_filter == "ny_ldn":
            sig = np.where(prep["ny_ldn"], sig, 0)
        if v.c2a_gate == "bias":
            sig = np.where(((sig == 1) & prep["act_c2a_bull"]) | ((sig == -1) & prep["act_c2a_bear"]), sig, 0)
        elif v.c2a_gate == "zone":
            sig = np.where(((sig == 1) & prep["in_c2a_zone_bull"]) | ((sig == -1) & prep["in_c2a_zone_bear"]), sig, 0)

        atr5 = prep["atr5"]
        atr15 = prep["atr15_5m"]
        psl_l, psl_s = prep["pine_sl_l"], prep["pine_sl_s"]
        next_free = 0

        for i in np.flatnonzero(sig != 0):
            if i < next_free or i + 2 >= n5 or i < 50:
                continue
            side = int(sig[i])
            a5 = float(atr5[i])
            if not np.isfinite(a5):
                continue
            n_sigs += 1

            if v.entry_mode == "close":
                eb = i; fpx = float(C[i]); ss = i + 1; ts = i + 1
            elif v.entry_mode == "next_open":
                eb = i + 1; fpx = float(O[i + 1]); ss = i + 1; ts = i + 1
            else:
                raise ValueError(v.entry_mode)

            if v.stop_mode == "pine_lb5":
                sl_px = float(psl_l[i] if side == 1 else psl_s[i])
                dist = (fpx - sl_px) if side == 1 else (sl_px - fpx)
            elif v.stop_mode == "far_edge":
                fe = float(far_arr[i]) if np.isfinite(far_arr[i]) else (fpx - side * 2.0 * a5)
                base_sl = float(psl_l[i] if side == 1 else psl_s[i])
                sl_px = min(fe - 0.10 * a5, base_sl) if side == 1 else max(fe + 0.10 * a5, base_sl)
                raw_d = (fpx - sl_px) if side == 1 else (sl_px - fpx)
                dist = float(np.clip(raw_d, 0.50 * a5, 6.00 * a5))
                sl_px = fpx - side * dist
            elif v.stop_mode == "atr2_5m":
                dist = 2.0 * a5
                sl_px = fpx - side * dist
            elif v.stop_mode == "atr2_15m":
                a15 = float(atr15[i]) if np.isfinite(atr15[i]) else 2.0 * a5
                dist = 2.0 * a15
                sl_px = fpx - side * dist
            else:
                raise ValueError(v.stop_mode)

            if not np.isfinite(dist) or dist <= 0 or dist < min_stop_pts:
                continue
            n_filled += 1
            res_R, exb = _resolve_trade(
                O, H, L, C, side, fpx, sl_px, dist, ss, ts, n5,
                v.tp1_rr, v.tp2_rr, v.partial_frac, v.move_be,
            )
            if res_R is None:
                continue
            next_free = exb + 1
            cR = cost_pts / dist
            gR_list.append(res_R); n1_list.append(res_R - cR); n2_list.append(res_R - 2.0 * cR)
            win_list.append(1.0 if res_R > 0 else 0.0); side_list.append(side)
            yr_list.append(int(yrs[i])); ra_list.append(dist / a5)

    return dict(
        n_sigs=n_sigs, n_filled=n_filled, n=len(gR_list), wins=float(np.sum(win_list)),
        gR=np.array(gR_list, dtype=float), n1=np.array(n1_list, dtype=float), n2=np.array(n2_list, dtype=float),
        sides=np.array(side_list, dtype=np.int8), yrs=np.array(yr_list, dtype=int), risk_atr=np.array(ra_list, dtype=float),
    )


def build_variants() -> list[ZRVariant]:
    vs = []

    # 0. Directional Random Controls (for pine_lb5, atr2_5m, atr2_15m, with/without cost_gate)
    for rkey in ("rand_long", "rand_short"):
        for sm in ("pine_lb5", "atr2_5m", "atr2_15m"):
            for cg in (False, True):
                gtag = "_cg" if cg else ""
                for rr in (1.5, 2.0, 2.5):
                    vs.append(ZRVariant(f"CTRL_{rkey}_{sm}{gtag}_TP{rr}", "CTRL", rkey, "next_open", sm, rr, rr, cost_gate=cg))

    # Group 1: Faithful zone_retest_module.pine draft port
    for ztf in ("4h", "1h", "15min"):
        for setup in ("both", "zr", "rt"):
            for em in ("close", "next_open"):
                vs.append(ZRVariant(f"G1_pine_{ztf}_{setup}_{em}_TP2.0", "G1_PINE_DRAFT", f"pine_{ztf}_{setup}", em, "pine_lb5", 2.0, 2.0))

    # Group 2: Structural improvements (multi-zone pool K=4, wider stops, cost gate, RVOL, sessions, TP grid)
    for ztf in ("4h", "1h"):
        for sm in ("far_edge", "atr2_5m", "atr2_15m"):
            for cg in (False, True):
                gtag = "_cg" if cg else ""
                for rr in (1.5, 2.0, 2.5):
                    vs.append(ZRVariant(f"G2_mz4_{ztf}_{sm}{gtag}_TP{rr}", "G2_IMPROVED", f"mz4_{ztf}_both", "next_open", sm, rr, rr, cost_gate=cg))
        # Pine single-zone with cost gate & wider stop
        for sm in ("pine_lb5", "atr2_15m"):
            for rr in (1.5, 2.0, 2.5):
                vs.append(ZRVariant(f"G2_pine_{ztf}_{sm}_cg_TP{rr}", "G2_IMPROVED", f"pine_{ztf}_both", "next_open", sm, rr, rr, cost_gate=True))
        # RVOL & session filters on mz4 + atr2_15m + cost gate
        for rv in (False, True):
            for sf in ("all", "ny930", "ny_ldn"):
                if not rv and sf == "all":
                    continue
                rtag = "_rv15" if rv else ""
                for rr in (2.0, 2.5):
                    vs.append(ZRVariant(f"G2_mz4_{ztf}_atr2_15m_cg{rtag}_{sf}_TP{rr}", "G2_IMPROVED", f"mz4_{ztf}_both", "next_open", "atr2_15m", rr, rr, cost_gate=True, rvol_gate=rv, sess_filter=sf))

    # Group 3: Cross-examination & fusion vs C2a
    for cg in (False, True):
        gtag = "_cg" if cg else ""
        for rr in (2.0, 2.5):
            vs.append(ZRVariant(f"G3_C2a_passive{gtag}_TP{rr}", "G3_C2A_CROSS", "c2a_base", "c2a_passive", "c2a_1h", rr, rr, cost_gate=cg))
    # (a) 1h C2a bias/zone gating 5m ZR/RT
    for pk in ("mz4_4h_both", "mz4_1h_both", "pine_1h_both"):
        for gate in ("bias", "zone"):
            for sm in ("atr2_15m", "pine_lb5"):
                for rr in (2.0, 2.5):
                    vs.append(ZRVariant(f"G3_{pk}_c2a_{gate}_{sm}_cg_TP{rr}", "G3_C2A_CROSS", pk, "next_open", sm, rr, rr, cost_gate=True, c2a_gate=gate))
    # (b) 4h/1h S/R confluence filtering 1h C2a + ZR confirmation inside C2a
    for gate in ("near_4h_sr", "near_1h_sr"):
        for rr in (2.0, 2.5):
            vs.append(ZRVariant(f"G3_C2a_passive_{gate}_TP{rr}", "G3_C2A_CROSS", "c2a_base", "c2a_passive", "c2a_1h", rr, rr, c2a_gate=gate))
    for pk in ("c2a_1h_mz", "c2a_4h_mz"):
        for rr in (2.0, 2.5):
            vs.append(ZRVariant(f"G3_C2a_confirm_{pk}_TP{rr}", "G3_C2A_CROSS", pk, "c2a_zr_confirm", "c2a_1h", rr, rr))

    seen = set()
    return [v for v in vs if not (v.name in seen or seen.add(v.name))]


def main():
    repo_dir = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="Phase 7: Zone Retest Module Evaluation vs C2a (TRAIN ONLY)")
    ap.add_argument("--data-dir", type=Path, default=qb.DEFAULT_DATA_DIR)
    ap.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS))
    ap.add_argument("--out-dir", type=Path, default=repo_dir)
    args = ap.parse_args()

    print("=== Phase 7: Zone Retest Module Evaluation vs C2a | STRICT TRAIN (2024-2025) ===")
    cache = {}
    for mk in args.markets:
        cache[mk] = prepare_market_phase7(mk, args.data_dir)
        print(f"  Loaded {mk:7s}: 5m={cache[mk]['n5']}, parents_1h_C2a={len(cache[mk]['parents_1h'])}, "
              f"pine4h_sigs={int((cache[mk]['packs']['pine_4h_both'][0]!=0).sum())}")

    variants = build_variants()
    ordered = [v for v in variants if v.group == "CTRL"] + [v for v in variants if v.group != "CTRL"]

    ctrl_lookup = {}
    pooled_rows = []
    per_mkt_rows = []

    for v in ordered:
        per_mkt_res = {}
        for mk in args.markets:
            res = simulate_zr_variant(cache[mk], v, COST_PTS_BASE[mk])
            per_mkt_res[mk] = res
            nr = res["n"]
            if nr > 0:
                wr = res["wins"] / nr
                se_w = 100.0 * np.sqrt(wr * (1.0 - wr) / nr)
                gm = float(np.mean(res["gR"]))
                sr = float(np.std(res["gR"], ddof=1) / np.sqrt(nr)) if nr > 1 else np.nan
                n1m = float(np.mean(res["n1"]))
                n2m = float(np.mean(res["n2"]))
            else:
                wr = se_w = gm = sr = n1m = n2m = np.nan
            per_mkt_rows.append(dict(
                variant=v.name, group=v.group, market=mk,
                n_sigs=res["n_sigs"], n_filled=res["n_filled"], n=nr,
                trades_per_mo=round(nr / TRAIN_MONTHS, 2),
                win_rate=round(100.0 * wr, 2) if nr > 0 else np.nan,
                se_win=round(se_w, 2) if nr > 0 else np.nan,
                gross_avg_R=round(gm, 4) if nr > 0 else np.nan,
                se_R=round(sr, 4) if nr > 0 else np.nan,
                net_1x_R=round(n1m, 4) if nr > 0 else np.nan,
                net_2x_R=round(n2m, 4) if nr > 0 else np.nan,
            ))

        scopes = [("ALL9", args.markets)]
        core_mkts = [m for m in CORE5 if m in per_mkt_res]
        if core_mkts:
            scopes.append(("CORE5", core_mkts))

        for scope, mlist in scopes:
            outs = [per_mkt_res[m] for m in mlist]
            n_sig = sum(x["n_sigs"] for x in outs)
            n_fill = sum(x["n_filled"] for x in outs)
            n_res = sum(x["n"] for x in outs)
            wins = sum(x["wins"] for x in outs)
            if n_res == 0:
                continue

            gR = np.concatenate([x["gR"] for x in outs if x["n"] > 0])
            n1 = np.concatenate([x["n1"] for x in outs if x["n"] > 0])
            n2 = np.concatenate([x["n2"] for x in outs if x["n"] > 0])
            sides = np.concatenate([x["sides"] for x in outs if x["n"] > 0])
            yrs = np.concatenate([x["yrs"] for x in outs if x["n"] > 0])
            ra = np.concatenate([x["risk_atr"] for x in outs if x["n"] > 0])

            gm = float(np.mean(gR))
            if v.group == "CTRL":
                ctrl_lookup[(scope, v.pack_key, v.stop_mode, v.cost_gate, v.tp2_rr)] = gm

            lm = sides == 1; sm = sides == -1
            lpct = float(np.mean(lm))
            sm_ref = "atr2_15m" if v.stop_mode in ("c2a_1h", "atr2_15m") else ("atr2_5m" if v.stop_mode in ("far_edge", "atr2_5m") else "pine_lb5")
            rL_g = ctrl_lookup.get((scope, "rand_long", sm_ref, v.cost_gate, v.tp2_rr), np.nan)
            rS_g = ctrl_lookup.get((scope, "rand_short", sm_ref, v.cost_gate, v.tp2_rr), np.nan)
            ctrl_dir = lpct * rL_g + (1.0 - lpct) * rS_g if np.isfinite(rL_g) and np.isfinite(rS_g) else np.nan
            excess_g = gm - ctrl_dir if np.isfinite(ctrl_dir) else np.nan

            wr = wins / n_res
            y24 = yrs == 2024; y25 = yrs == 2025
            mkts_pos_1x = sum(1 for x in outs if x["n"] > 0 and float(np.mean(x["n1"])) > 0)
            mkts_pos_2x = sum(1 for x in outs if x["n"] > 0 and float(np.mean(x["n2"])) > 0)

            pooled_rows.append(dict(
                scope=scope, variant=v.name, group=v.group, stop_mode=v.stop_mode, cost_gate=v.cost_gate,
                n_sigs=n_sig, n=n_res,
                trades_per_mkt_mo=round(n_res / (len(mlist) * TRAIN_MONTHS), 2),
                pass_rate=round(100.0 * n_fill / n_sig, 1) if n_sig > 0 else 0.0,
                long_pct=round(100.0 * lpct, 1),
                win_rate=round(100.0 * wr, 2),
                se_win=round(100.0 * np.sqrt(wr * (1.0 - wr) / n_res), 2),
                gross_avg_R=round(gm, 4),
                se_R=round(float(np.std(gR, ddof=1) / np.sqrt(n_res)) if n_res > 1 else np.nan, 4),
                net_1x_R=round(float(np.mean(n1)), 4),
                net_2x_R=round(float(np.mean(n2)), 4),
                ctrl_dir_gross_R=round(ctrl_dir, 4) if np.isfinite(ctrl_dir) else np.nan,
                excess_gross_R=round(excess_g, 4) if np.isfinite(excess_g) else np.nan,
                long_net1_R=round(float(np.mean(n1[lm])), 4) if lm.any() else np.nan,
                short_net1_R=round(float(np.mean(n1[sm])), 4) if sm.any() else np.nan,
                y24_net2x_R=round(float(np.mean(n2[y24])), 4) if y24.any() else np.nan,
                y25_net2x_R=round(float(np.mean(n2[y25])), 4) if y25.any() else np.nan,
                mkts_pos_1x=mkts_pos_1x, mkts_pos_2x=mkts_pos_2x,
                med_risk_atr5m=round(float(np.median(ra)), 2),
            ))

    df_pool = pd.DataFrame(pooled_rows)
    df_pm = pd.DataFrame(per_mkt_rows)
    out_main = args.out_dir / "zone_retest_results.csv"
    out_pm = args.out_dir / "zone_retest_per_market_results.csv"
    df_pool.to_csv(out_main, index=False)
    df_pm.to_csv(out_pm, index=False)

    cols = ["scope","variant","n","trades_per_mkt_mo","pass_rate","win_rate","gross_avg_R","se_R","net_1x_R","net_2x_R","excess_gross_R","long_net1_R","short_net1_R","y24_net2x_R","y25_net2x_R","mkts_pos_2x"]
    strat = df_pool[df_pool.group != "CTRL"]

    for grp in ("G1_PINE_DRAFT", "G2_IMPROVED", "G3_C2A_CROSS"):
        for sc in ("ALL9", "CORE5"):
            sub = strat[(strat.group == grp) & (strat.scope == sc)].sort_values("net_2x_R", ascending=False)
            print(f"\n=== {grp} ({sc}): net_1x>0={(sub.net_1x_R>0).sum()}/{len(sub)}, net_2x>0={(sub.net_2x_R>0).sum()}/{len(sub)} ===")
            print(sub.head(10)[cols].to_string(index=False))


if __name__ == "__main__":
    main()
