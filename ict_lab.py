"""
Phase 4 Track B: Focused ICT Concepts (+ Pullback Support) Lab
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31) across all 9 markets on 15min, 1h, 4h.
NEVER loads, tunes on, or evaluates 2026 holdout data.

Strict Zero-Look-Ahead Guarantees:
1. Causal swing pivots (5, 5): pivot at `p` only visible at `t >= p + 5`.
2. Causal dealing range: `[L_dr, H_dr]` updates ONLY on confirmed swing pivots; Equilibrium
   (50% Premium/Discount) and OTE (0.618-0.786 Fib retracement) are strictly causal.
3. ICT Sequence (`SWEEP_MSS_FVG`): liquidity sweep of confirmed pivot -> MSS/displacement
   FVG -> pullback limit entry starting `t + 1`.
4. Inverse FVG (`IFVG`): active FVG broken on close at `t` flips polarity starting `t + 1`.
5. Breaker Blocks (`BREAKER`): active OB broken on close at `t` flips into Breaker at `t + 1`.
6. HTF FVG overlap (`htf_fvg`): `15min`/`1h` FVG aligned with completed `1h`/`4h` FVG
   (only active after HTF 3-candle FVG bar closes, mapped forward via `ffill`).
7. Reuses `COST_PTS_BASE` 1x/2x and `simulate_smc_variant` (`tp_check_start = fill_bar + 1`,
   `non_overlapping` lock `next_free = exit_bar + 1`) + directional matched random controls.
8. Every variant logs pooled `LONG` vs `SHORT` and `2024` vs `2025` breakdowns directly.

Usage:
    PYTHONPATH=/Users/jayshields/qss-algo /Users/jayshields/qss-algo/.venv/bin/python /Users/jayshields/qss-algo/ict_lab.py
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE
from ob_smc_lab import (
    WARMUP_BARS,
    build_matched_random_pack,
    confirmed_swing_pivots,
    in_ny_window,
    simulate_smc_variant,
    SmcVariant,
    summarize_array,
)


def compute_htf_fvg_zones(df_ltf: pd.DataFrame, htf_rule: str, fvg_min_atr: float = 0.30, max_htf_age: int = 24) -> tuple[np.ndarray, np.ndarray]:
    """
    Detect completed HTF FVGs on `htf_rule` and map whether LTF bar `t` has an active
    completed bull/bear HTF FVG (zero look-ahead: HTF FVG active strictly after its 3rd
    HTF candle completes). Returns (bull_htf_fvg_zone_bounds, bear_htf_fvg_zone_bounds) as
    (bull_top, bull_bot, bear_top, bear_bot) mapped onto LTF bars? Simpler: check if LTF
    price `close[t]` is inside ANY active completed HTF FVG -> returns (in_bull_htf_fvg, in_bear_htf_fvg).
    """
    df_h = qb.resample_ohlcv(df_ltf, rule=htf_rule) if htf_rule != "none" else df_ltf
    o = df_h["open"].to_numpy(dtype=float)
    h = df_h["high"].to_numpy(dtype=float)
    l = df_h["low"].to_numpy(dtype=float)
    c = df_h["close"].to_numpy(dtype=float)
    nh = len(c)
    eps = max(float(np.median(c)) * 1e-7, 1e-9)
    atr_h = qb.rma(qb.true_range(df_h), 14).clip(lower=eps).to_numpy(dtype=float)

    bull_flag = np.zeros(nh, dtype=bool)
    bear_flag = np.zeros(nh, dtype=bool)
    active_bull: list[tuple[int, float, float]] = []
    active_bear: list[tuple[int, float, float]] = []

    for j in range(2, nh):
        # Update flags from FVGs created strictly BEFORE bar j (active at j)
        next_b = []
        for cb, top, bot in active_bull:
            if (j - cb) <= max_htf_age and c[j - 1] >= bot:
                if l[j] <= top and h[j] >= bot:
                    bull_flag[j] = True
                next_b.append((cb, top, bot))
        active_bull = next_b

        next_s = []
        for cb, top, bot in active_bear:
            if (j - cb) <= max_htf_age and c[j - 1] <= top:
                if h[j] >= bot and l[j] <= top:
                    bear_flag[j] = True
                next_s.append((cb, top, bot))
        active_bear = next_s

        # New HTF FVG completes at bar j close -> active from j+1 onward
        if (l[j] - h[j - 2]) >= fvg_min_atr * atr_h[j] and c[j - 1] > o[j - 1]:
            active_bull.append((j, l[j], h[j - 2]))
        elif (l[j - 2] - h[j]) >= fvg_min_atr * atr_h[j] and c[j - 1] < o[j - 1]:
            active_bear.append((j, l[j - 2], h[j]))

    # Map completed HTF bar j-1 onto LTF index -> wait: bull_flag[j] used bar j OHLC!
    # To guarantee zero look-ahead of HTF bar j, shift(1) so LTF only sees completed HTF bar j!
    s_b = pd.Series(bull_flag, index=df_h.index).shift(1).reindex(df_ltf.index, method="ffill").fillna(False).to_numpy(dtype=bool)
    s_s = pd.Series(bear_flag, index=df_h.index).shift(1).reindex(df_ltf.index, method="ffill").fillna(False).to_numpy(dtype=bool)
    return s_b, s_s


def detect_ict_packs(
    df: pd.DataFrame,
    left: int = 5,
    right: int = 5,
    fvg_min_atr: float = 0.30,
    max_pivot_age: int = 96,
    max_mit_bars: int = 16,
) -> tuple[dict[str, dict[str, np.ndarray]], dict[str, np.ndarray]]:
    """
    Detect causal ICT constructs and dealing-range masks on OHLCV DataFrame.
    Every construct at bar `t` uses strictly data <= `t`.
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

    is_sh, is_sl = confirmed_swing_pivots(h, l, left, right)

    def empty_pack():
        return dict(
            sig=np.zeros(n, dtype=np.int8),
            zone_top=np.full(n, np.nan),
            zone_bot=np.full(n, np.nan),
            struct_sl=np.full(n, np.nan),
        )

    fvg_mit = empty_pack()
    sweep_mss_fvg = empty_pack()  # Sweep -> MSS/FVG pullback
    ifvg_imm = empty_pack()       # Inverse FVG immediate break bar
    ifvg_ret = empty_pack()       # Inverse FVG retest limit
    brk_imm = empty_pack()        # Breaker immediate break bar
    brk_ret = empty_pack()        # Breaker retest limit
    bos_ote = empty_pack()        # Confirmed BOS -> OTE 0.618-0.786 limit entry

    # Causal dealing range masks
    in_discount = np.zeros(n, dtype=bool)
    in_premium = np.zeros(n, dtype=bool)
    in_ote_bull = np.zeros(n, dtype=bool)
    in_ote_bear = np.zeros(n, dtype=bool)
    sweep_prior_bull = np.zeros(n, dtype=bool)
    sweep_prior_bear = np.zeros(n, dtype=bool)

    active_sh: list[tuple[int, float]] = []
    active_sl: list[tuple[int, float]] = []
    dr_high = np.nan
    dr_low = np.nan
    last_sh_bos_px = np.nan
    last_sl_bos_px = np.nan
    bos_high_broken = False
    bos_low_broken = False

    # Active FVGs (created_bar, side, top, bot, ssl) for IFVG flipping
    active_fvgs: list[tuple[int, int, float, float, float]] = []
    # Active OBs (created_bar, side, top, bot, ssl) for Breaker flipping
    active_obs: list[tuple[int, int, float, float, float]] = []

    last_bull_sweep = -10**9
    last_bear_sweep = -10**9

    for t in range(WARMUP_BARS, n - 2):
        # 1. Confirmed swing pivots (pivot bar was t - right)
        if is_sh[t]:
            px = h[t - right]
            active_sh.append((t, px))
            dr_high = px
            last_sh_bos_px = px
            bos_high_broken = False
        if is_sl[t]:
            px = l[t - right]
            active_sl.append((t, px))
            dr_low = px
            last_sl_bos_px = px
            bos_low_broken = False

        if active_sh:
            active_sh = [(cb, px) for (cb, px) in active_sh if (t - cb) <= max_pivot_age]
        if active_sl:
            active_sl = [(cb, px) for (cb, px) in active_sl if (t - cb) <= max_pivot_age]

        # 2. Causal dealing range: Premium/Discount & OTE (0.618-0.786)
        if np.isfinite(dr_high) and np.isfinite(dr_low) and dr_high > dr_low:
            eq = 0.5 * (dr_high + dr_low)
            span = dr_high - dr_low
            in_discount[t] = c[t] <= eq
            in_premium[t] = c[t] >= eq
            # Bull OTE: pullback [H - 0.786*span, H - 0.618*span]
            ote_b_top = dr_high - 0.618 * span
            ote_b_bot = dr_high - 0.786 * span
            in_ote_bull[t] = (l[t] <= ote_b_top) and (c[t] >= ote_b_bot)
            # Bear OTE: pullback [L + 0.618*span, L + 0.786*span]
            ote_s_bot = dr_low + 0.618 * span
            ote_s_top = dr_low + 0.786 * span
            in_ote_bear[t] = (h[t] >= ote_s_bot) and (c[t] <= ote_s_top)

        # 3. Check active FVGs for polarity flip -> Inverse FVG (IFVG)
        next_fvgs = []
        for cb, side, ztop, zbot, ssl in active_fvgs:
            if (t - cb) > 24:
                continue
            if side == 1 and c[t] < zbot:
                # Broken Bull FVG -> Bearish IFVG
                if ifvg_imm["sig"][t] == 0:
                    ssl_ifvg = ztop + 0.20 * atr[t]
                    ifvg_imm["sig"][t] = -1
                    ifvg_imm["zone_top"][t] = ztop
                    ifvg_imm["zone_bot"][t] = zbot
                    ifvg_imm["struct_sl"][t] = ssl_ifvg
                    ifvg_ret["sig"][t] = -1
                    ifvg_ret["zone_top"][t] = ztop
                    ifvg_ret["zone_bot"][t] = zbot
                    ifvg_ret["struct_sl"][t] = ssl_ifvg
                continue
            if side == -1 and c[t] > ztop:
                # Broken Bear FVG -> Bullish IFVG
                if ifvg_imm["sig"][t] == 0:
                    ssl_ifvg = zbot - 0.20 * atr[t]
                    ifvg_imm["sig"][t] = 1
                    ifvg_imm["zone_top"][t] = ztop
                    ifvg_imm["zone_bot"][t] = zbot
                    ifvg_imm["struct_sl"][t] = ssl_ifvg
                    ifvg_ret["sig"][t] = 1
                    ifvg_ret["zone_top"][t] = ztop
                    ifvg_ret["zone_bot"][t] = zbot
                    ifvg_ret["struct_sl"][t] = ssl_ifvg
                continue
            next_fvgs.append((cb, side, ztop, zbot, ssl))
        active_fvgs = next_fvgs

        # 4. Check active OBs for failure -> Breaker Block
        next_obs = []
        for cb, side, ztop, zbot, ssl in active_obs:
            if (t - cb) > 32:
                continue
            if side == 1 and c[t] < zbot:
                # Failed Bull OB -> Bearish Breaker
                if brk_imm["sig"][t] == 0:
                    ssl_b = ztop + 0.20 * atr[t]
                    brk_imm["sig"][t] = -1
                    brk_imm["zone_top"][t] = ztop
                    brk_imm["zone_bot"][t] = zbot
                    brk_imm["struct_sl"][t] = ssl_b
                    brk_ret["sig"][t] = -1
                    brk_ret["zone_top"][t] = ztop
                    brk_ret["zone_bot"][t] = zbot
                    brk_ret["struct_sl"][t] = ssl_b
                continue
            if side == -1 and c[t] > ztop:
                # Failed Bear OB -> Bullish Breaker
                if brk_imm["sig"][t] == 0:
                    ssl_b = zbot - 0.20 * atr[t]
                    brk_imm["sig"][t] = 1
                    brk_imm["zone_top"][t] = ztop
                    brk_imm["zone_bot"][t] = zbot
                    brk_imm["struct_sl"][t] = ssl_b
                    brk_ret["sig"][t] = 1
                    brk_ret["zone_top"][t] = ztop
                    brk_ret["zone_bot"][t] = zbot
                    brk_ret["struct_sl"][t] = ssl_b
                continue
            next_obs.append((cb, side, ztop, zbot, ssl))
        active_obs = next_obs

        # 5. BOS -> OTE zone + new OB registration
        bull_bos = (not bos_high_broken) and np.isfinite(last_sh_bos_px) and (c[t] > last_sh_bos_px) and (body[t] >= 0.30 * rng[t])
        bear_bos = (not bos_low_broken) and np.isfinite(last_sl_bos_px) and (c[t] < last_sl_bos_px) and (body[t] >= 0.30 * rng[t])

        if bull_bos:
            bos_high_broken = True
            for k in range(t - 1, max(WARMUP_BARS, t - 12) - 1, -1):
                if c[k] < o[k]:
                    ztop, zbot = h[k], l[k]
                    active_obs.append((t, 1, ztop, zbot, zbot - 0.20 * atr[t]))
                    break
            if np.isfinite(dr_low) and c[t] > dr_low:
                # Causal OTE zone between dr_low and current BOS close/high
                leg_hi = h[t]
                span = leg_hi - dr_low
                if span >= 1.0 * atr[t]:
                    bos_ote["sig"][t] = 1
                    bos_ote["zone_top"][t] = leg_hi - 0.618 * span
                    bos_ote["zone_bot"][t] = leg_hi - 0.786 * span
                    bos_ote["struct_sl"][t] = dr_low - 0.20 * atr[t]

        if bear_bos:
            bos_low_broken = True
            for k in range(t - 1, max(WARMUP_BARS, t - 12) - 1, -1):
                if c[k] > o[k]:
                    ztop, zbot = h[k], l[k]
                    active_obs.append((t, -1, ztop, zbot, ztop + 0.20 * atr[t]))
                    break
            if np.isfinite(dr_high) and dr_high > l[t] and bos_ote["sig"][t] == 0:
                leg_lo = l[t]
                span = dr_high - leg_lo
                if span >= 1.0 * atr[t]:
                    bos_ote["sig"][t] = -1
                    bos_ote["zone_top"][t] = leg_lo + 0.786 * span
                    bos_ote["zone_bot"][t] = leg_lo + 0.618 * span
                    bos_ote["struct_sl"][t] = dr_high + 0.20 * atr[t]

        # 6. Liquidity Sweeps (strictly vs confirmed un-swept pivots cb < t)
        swept_low = False
        new_sl = []
        for cb, px in active_sl:
            if cb < t and l[t] < px:
                if not swept_low and c[t] > px:
                    swept_low = True
            else:
                new_sl.append((cb, px))
        active_sl = new_sl

        swept_high = False
        new_sh = []
        for cb, px in active_sh:
            if cb < t and h[t] > px:
                if not swept_high and c[t] < px:
                    swept_high = True
            else:
                new_sh.append((cb, px))
        active_sh = new_sh

        if swept_low and not swept_high:
            last_bull_sweep = t
        elif swept_high and not swept_low:
            last_bear_sweep = t

        sweep_prior_bull[t] = (t - last_bull_sweep) <= 12
        sweep_prior_bear[t] = (t - last_bear_sweep) <= 12

        # 7. FVG detection + Sweep->MSS/FVG sequence
        bull_gap = l[t] - h[t - 2]
        bear_gap = l[t - 2] - h[t]
        if bull_gap >= fvg_min_atr * atr[t] and c[t - 1] > o[t - 1]:
            ztop, zbot = l[t], h[t - 2]
            ssl = l[t - 1] - 0.20 * atr[t]
            fvg_mit["sig"][t] = 1
            fvg_mit["zone_top"][t] = ztop
            fvg_mit["zone_bot"][t] = zbot
            fvg_mit["struct_sl"][t] = ssl
            active_fvgs.append((t, 1, ztop, zbot, ssl))
            if (t - last_bull_sweep) <= 12:
                sweep_mss_fvg["sig"][t] = 1
                sweep_mss_fvg["zone_top"][t] = ztop
                sweep_mss_fvg["zone_bot"][t] = zbot
                sweep_mss_fvg["struct_sl"][t] = ssl
        elif bear_gap >= fvg_min_atr * atr[t] and c[t - 1] < o[t - 1]:
            ztop, zbot = l[t - 2], h[t]
            ssl = h[t - 1] + 0.20 * atr[t]
            fvg_mit["sig"][t] = -1
            fvg_mit["zone_top"][t] = ztop
            fvg_mit["zone_bot"][t] = zbot
            fvg_mit["struct_sl"][t] = ssl
            active_fvgs.append((t, -1, ztop, zbot, ssl))
            if (t - last_bear_sweep) <= 12:
                sweep_mss_fvg["sig"][t] = -1
                sweep_mss_fvg["zone_top"][t] = ztop
                sweep_mss_fvg["zone_bot"][t] = zbot
                sweep_mss_fvg["struct_sl"][t] = ssl

    packs = {
        "fvg_mit": fvg_mit,
        "sweep_mss_fvg": sweep_mss_fvg,
        "ifvg_imm": ifvg_imm,
        "ifvg_ret": ifvg_ret,
        "brk_imm": brk_imm,
        "brk_ret": brk_ret,
        "bos_ote": bos_ote,
    }
    masks = {
        "in_discount": in_discount,
        "in_premium": in_premium,
        "in_ote_bull": in_ote_bull,
        "in_ote_bear": in_ote_bear,
        "sweep_prior_bull": sweep_prior_bull,
        "sweep_prior_bear": sweep_prior_bear,
    }
    return packs, masks


def prepare_ict_market(market: str, tf: str, data_dir: Path) -> dict:
    df_5m = qb.load_market(market, data_dir=data_dir, split="train", tf="5min")
    assert not df_5m.empty, f"Empty {market}"
    assert df_5m.index.max() < qb.HOLDOUT_START, "Holdout leak detected!"
    df = qb.resample_ohlcv(df_5m, rule=tf)
    assert not df.empty and df.index.max() < qb.HOLDOUT_START

    htf_rule = {"15min": "1h", "1h": "4h", "4h": "1D"}[tf]
    c = df["close"]
    eps = max(float(c.median()) * 1e-7, 1e-9)
    atr = qb.rma(qb.true_range(df), 14).clip(lower=eps).to_numpy(dtype=float)
    hu_htf, hd_htf = qb.htf_trend(df, htf_rule, 10, 20)
    avg_vol = df["volume"].rolling(20).mean()
    rvol = (df["volume"] / avg_vol).where(avg_vol > 0, 0.0).to_numpy(dtype=float)

    # ICT Killzones & Silver Bullet (ET)
    ny_am = in_ny_window(df.index, 830, 1100)
    london = in_ny_window(df.index, 200, 500)
    ny_pm = in_ny_window(df.index, 1330, 1600)
    kz_all = ny_am | london | ny_pm
    sb = in_ny_window(df.index, 300, 400) | in_ny_window(df.index, 1000, 1100) | in_ny_window(df.index, 1400, 1500)

    # Causal HTF FVG overlap (for 15min -> 1h FVG, 1h -> 4h FVG, 4h -> 1D FVG)
    htf_fvg_b, htf_fvg_s = compute_htf_fvg_zones(df, htf_rule, fvg_min_atr=0.30, max_htf_age=24)

    packs, masks = detect_ict_packs(df, left=5, right=5, fvg_min_atr=0.30, max_pivot_age=96, max_mit_bars=16)

    n = len(df)
    rand_n = n // 8 if tf == "15min" else max(n // 3, min(n - WARMUP_BARS - 20, 2000))
    packs["rand_50_50"] = build_matched_random_pack(n, rand_n, 0.50, seed=42)
    packs["rand_long_100"] = build_matched_random_pack(n, rand_n, 1.00, seed=44)
    packs["rand_short_100"] = build_matched_random_pack(n, rand_n, 0.00, seed=45)

    yr2024 = (df.index >= "2024-01-01") & (df.index < "2025-01-01")
    yr2025 = (df.index >= "2025-01-01") & (df.index < "2026-01-01")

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
        ny930=ny_am,
        ny_am=ny_am,
        london=london,
        kz_all=kz_all,
        sb=sb,
        htf_fvg_b=htf_fvg_b,
        htf_fvg_s=htf_fvg_s,
        yr2024=np.asarray(yr2024, dtype=bool),
        yr2025=np.asarray(yr2025, dtype=bool),
        packs=packs,
        masks=masks,
    )


@dataclass(frozen=True)
class IctVariant:
    name: str
    family: str
    tf: str
    setup_key: str
    entry_mode: str   # "next_open" | "gz_inner" | "gz_fav" | "zone_edge" | "zone_mid"
    stop_mode: str    # "atr_2.0" | "struct_cap"
    tp_rr: float
    ict_filter: str   # "all" | "pd" | "ote" | "htf_align" | "htf_fvg" | "sweep_prior" | "ny_am" | "kz_all" | "sb" | "pd_htf"


def build_ict_variants() -> list[IctVariant]:
    vs: list[IctVariant] = []

    for tf in ("15min", "1h", "4h"):
        is_kz_tf = tf in ("15min", "1h")
        # 1. FVG_MIT Refinements (core + PD + OTE + HTF align + HTF FVG + Sweep-prior + Killzones/SB)
        fvg_filters = ["all", "pd", "ote", "htf_align", "htf_fvg", "sweep_prior", "pd_htf"]
        if is_kz_tf:
            fvg_filters.extend(["ny_am", "kz_all", "sb"])

        for flt in fvg_filters:
            for em in ("zone_edge", "zone_mid", "gz_inner"):
                for sm in ("struct_cap", "atr_2.0"):
                    for tp in (1.5, 2.0, 2.5):
                        vs.append(IctVariant(f"{tf}_FVG_MIT_{flt}_{em}_{sm}_TP{tp:.1f}", "FVG_MIT_ICT", tf, "fvg_mit", em, sm, tp, flt))

        # 2. Sweep -> MSS/FVG Pullback Sequence
        seq_filters = ["all", "pd", "htf_align"] + (["ny_am", "kz_all", "sb"] if is_kz_tf else [])
        for flt in seq_filters:
            for em in ("zone_edge", "zone_mid", "gz_inner"):
                for sm in ("struct_cap", "atr_2.0"):
                    for tp in (1.5, 2.0, 2.5):
                        vs.append(IctVariant(f"{tf}_SWP_MSS_FVG_{flt}_{em}_{sm}_TP{tp:.1f}", "SWP_MSS_FVG", tf, "sweep_mss_fvg", em, sm, tp, flt))

        # 3. Inverse FVG (IFVG) & Breaker Blocks (immediate + retest)
        for fam, skey, entries in [
            ("IFVG_IMM", "ifvg_imm", ["next_open", "gz_inner"]),
            ("IFVG_RET", "ifvg_ret", ["zone_edge", "zone_mid"]),
            ("BREAKER_IMM", "brk_imm", ["next_open", "gz_inner"]),
            ("BREAKER_RET", "brk_ret", ["zone_edge", "zone_mid"]),
        ]:
            flts = ["all", "pd", "htf_align"] + (["ny_am"] if is_kz_tf else [])
            for flt in flts:
                for em in entries:
                    for sm in ("struct_cap", "atr_2.0"):
                        for tp in (1.5, 2.0, 2.5):
                            vs.append(IctVariant(f"{tf}_{fam}_{flt}_{em}_{sm}_TP{tp:.1f}", fam, tf, skey, em, sm, tp, flt))

        # 4. BOS -> OTE (0.618-0.786 Fib Pullback)
        for flt in (["all", "htf_align"] + (["ny_am", "kz_all"] if is_kz_tf else [])):
            for em in ("zone_edge", "zone_mid"):  # zone_edge=0.618, zone_mid=0.702
                for sm in ("struct_cap", "atr_2.0"):
                    for tp in (1.5, 2.0, 2.5):
                        vs.append(IctVariant(f"{tf}_BOS_OTE_{flt}_{em}_{sm}_TP{tp:.1f}", "BOS_OTE", tf, "bos_ote", em, sm, tp, flt))

        # 5. Matched Random Controls (50/50, 100% long, 100% short)
        ctrl_flts = ["all", "htf_align"] + (["ny_am", "kz_all", "sb"] if is_kz_tf else [])
        for rkey in ("rand_50_50", "rand_long_100", "rand_short_100"):
            for flt in ctrl_flts:
                for tp in (1.5, 2.0, 2.5):
                    vs.append(IctVariant(f"{tf}_CTRL_{rkey}_{flt}_atr2.0_TP{tp:.1f}", "CTRL", tf, rkey, "next_open", "atr_2.0", tp, flt))

    return vs


def apply_ict_filter(prep: dict, sig: np.ndarray, ict_filter: str) -> np.ndarray:
    m = prep["masks"]
    if ict_filter == "all":
        return sig
    if ict_filter == "pd":
        return np.where((sig == 1) & m["in_discount"], 1, np.where((sig == -1) & m["in_premium"], -1, 0))
    if ict_filter == "ote":
        return np.where((sig == 1) & m["in_ote_bull"], 1, np.where((sig == -1) & m["in_ote_bear"], -1, 0))
    if ict_filter == "htf_align":
        return np.where((sig == 1) & prep["hu_htf"], 1, np.where((sig == -1) & prep["hd_htf"], -1, 0))
    if ict_filter == "pd_htf":
        return np.where((sig == 1) & m["in_discount"] & prep["hu_htf"], 1, np.where((sig == -1) & m["in_premium"] & prep["hd_htf"], -1, 0))
    if ict_filter == "htf_fvg":
        return np.where((sig == 1) & prep["htf_fvg_b"], 1, np.where((sig == -1) & prep["htf_fvg_s"], -1, 0))
    if ict_filter == "sweep_prior":
        return np.where((sig == 1) & m["sweep_prior_bull"], 1, np.where((sig == -1) & m["sweep_prior_bear"], -1, 0))
    if ict_filter == "ny_am":
        return np.where(prep["ny_am"], sig, 0)
    if ict_filter == "kz_all":
        return np.where(prep["kz_all"], sig, 0)
    if ict_filter == "sb":
        return np.where(prep["sb"], sig, 0)
    raise ValueError(f"Unknown ict_filter: {ict_filter}")


def eval_variant_with_submask(prep: dict, v: IctVariant, cost_pts: float, extra_mask: np.ndarray | None = None, side_keep: int | None = None) -> dict:
    """Delegate simulation to `simulate_smc_variant` with zero duplicated trade logic."""
    p_view = dict(prep)
    p_view["packs"] = {v.setup_key: dict(prep["packs"][v.setup_key])}
    sig = apply_ict_filter(prep, p_view["packs"][v.setup_key]["sig"], v.ict_filter)
    if extra_mask is not None:
        sig = np.where(extra_mask, sig, 0)
    if side_keep is not None:
        sig = np.where(sig == side_keep, sig, 0)
    p_view["packs"][v.setup_key]["sig"] = sig.astype(np.int8)

    sv = SmcVariant(
        name=v.name,
        family=v.family,
        tf=v.tf,
        setup_key=v.setup_key,
        entry_mode=v.entry_mode,
        stop_mode=v.stop_mode,
        tp1_rr=v.tp_rr,
        tp2_rr=v.tp_rr,
        filter_mode="all",
    )
    return simulate_smc_variant(p_view, sv, cost_pts)


def run_ict_lab(data_dir: Path, markets: list[str], out_dir: Path) -> None:
    variants = build_ict_variants()
    print(f"Prepared {len(variants)} ICT variants across {len(markets)} markets (15min, 1h, 4h TRAIN 2024-2025 ONLY).")

    prepped: dict[tuple[str, str], dict] = {}
    for tf in ("15min", "1h", "4h"):
        for mk in markets:
            p = prepare_ict_market(mk, tf, data_dir)
            prepped[(tf, mk)] = p
            cnts = {k: int((p["packs"][k]["sig"] != 0).sum()) for k in ("fvg_mit", "sweep_mss_fvg", "ifvg_imm", "brk_imm", "bos_ote")}
            print(f"[{tf:5s} {mk:6s}] bars={len(p['C']):,} | " + ", ".join(f"{k}={v}" for k, v in cnts.items()))

    per_mkt_rows: list[dict] = []
    pooled_rows: list[dict] = []

    for v in variants:
        g_all, n1_all, n2_all = [], [], []
        g_L, n1_L, g_S, n1_S = [], [], [], []
        n1_24, n2_24, n1_25, n2_25 = [], [], [], []
        tot_sig = tot_fill = tot_long = 0
        tot_wins = 0.0
        pos_mkts_1x = pos_mkts_2x = 0

        for mk in markets:
            p = prepped[(v.tf, mk)]
            c_pts = COST_PTS_BASE[mk]
            res = eval_variant_with_submask(p, v, c_pts)
            n_res = res["n_resolved"]
            tot_sig += res["n_signals"]
            tot_fill += res["n_filled"]
            tot_long += res["n_long"]
            tot_wins += res["wins"]

            gm, gse = summarize_array(res["gross_R"])
            n1m, _ = summarize_array(res["net_1x_R"])
            n2m, _ = summarize_array(res["net_2x_R"])
            if np.isfinite(n1m) and n1m > 0:
                pos_mkts_1x += 1
            if np.isfinite(n2m) and n2m > 0:
                pos_mkts_2x += 1
            wr = (res["wins"] / n_res) if n_res > 0 else np.nan
            wr_se = float(np.sqrt(wr * (1.0 - wr) / n_res)) if (n_res > 0 and np.isfinite(wr)) else np.nan
            fill_pct = (100.0 * res["n_filled"] / res["n_signals"]) if res["n_signals"] > 0 else np.nan
            lpct = (100.0 * res["n_long"] / n_res) if n_res > 0 else np.nan

            per_mkt_rows.append(
                dict(
                    variant=v.name, family=v.family, tf=v.tf, ict_filter=v.ict_filter,
                    entry_mode=v.entry_mode, stop_mode=v.stop_mode, tp_rr=v.tp_rr, market=mk,
                    n_signals=res["n_signals"], n_filled=res["n_filled"], n=n_res,
                    long_pct=round(lpct, 1) if np.isfinite(lpct) else np.nan,
                    fill_pct=round(fill_pct, 2) if np.isfinite(fill_pct) else np.nan,
                    win_pct=round(100.0 * wr, 2) if np.isfinite(wr) else np.nan,
                    SE_win_pct=round(100.0 * wr_se, 2) if np.isfinite(wr_se) else np.nan,
                    gross_avg_R=round(gm, 4) if np.isfinite(gm) else np.nan,
                    SE_R=round(gse, 4) if np.isfinite(gse) else np.nan,
                    net_1x_R=round(n1m, 4) if np.isfinite(n1m) else np.nan,
                    net_2x_R=round(n2m, 4) if np.isfinite(n2m) else np.nan,
                )
            )
            if n_res > 0:
                g_all.append(res["gross_R"]); n1_all.append(res["net_1x_R"]); n2_all.append(res["net_2x_R"])

            # Long/Short & 2024/2025 splits (only for non-CTRL to keep runtime ultra-fast)
            if v.family != "CTRL":
                rL = eval_variant_with_submask(p, v, c_pts, side_keep=1)
                rS = eval_variant_with_submask(p, v, c_pts, side_keep=-1)
                r24 = eval_variant_with_submask(p, v, c_pts, extra_mask=p["yr2024"])
                r25 = eval_variant_with_submask(p, v, c_pts, extra_mask=p["yr2025"])
                if rL["n_resolved"] > 0:
                    g_L.append(rL["gross_R"]); n1_L.append(rL["net_1x_R"])
                if rS["n_resolved"] > 0:
                    g_S.append(rS["gross_R"]); n1_S.append(rS["net_1x_R"])
                if r24["n_resolved"] > 0:
                    n1_24.append(r24["net_1x_R"]); n2_24.append(r24["net_2x_R"])
                if r25["n_resolved"] > 0:
                    n1_25.append(r25["net_1x_R"]); n2_25.append(r25["net_2x_R"])

        if g_all:
            G, N1, N2 = np.concatenate(g_all), np.concatenate(n1_all), np.concatenate(n2_all)
            n_tot = len(G)
            gm, gse = summarize_array(G)
            n1m, _ = summarize_array(N1)
            n2m, _ = summarize_array(N2)
            wr = tot_wins / n_tot
            wr_se = float(np.sqrt(wr * (1.0 - wr) / n_tot))
            fill_pct = (100.0 * tot_fill / tot_sig) if tot_sig > 0 else np.nan
            lpct = 100.0 * tot_long / n_tot
        else:
            n_tot = 0
            gm = gse = n1m = n2m = wr = wr_se = fill_pct = lpct = np.nan

        def cat_mean(lst):
            return round(float(np.mean(np.concatenate(lst))), 4) if lst else np.nan

        pooled_rows.append(
            dict(
                variant=v.name, family=v.family, tf=v.tf, ict_filter=v.ict_filter,
                entry_mode=v.entry_mode, stop_mode=v.stop_mode, tp_rr=v.tp_rr,
                n_signals=tot_sig, n_filled=tot_fill, n=n_tot,
                long_pct=round(lpct, 1) if np.isfinite(lpct) else np.nan,
                fill_pct=round(fill_pct, 2) if np.isfinite(fill_pct) else np.nan,
                win_pct=round(100.0 * wr, 2) if np.isfinite(wr) else np.nan,
                SE_win_pct=round(100.0 * wr_se, 2) if np.isfinite(wr_se) else np.nan,
                gross_avg_R=round(gm, 4) if np.isfinite(gm) else np.nan,
                SE_R=round(gse, 4) if np.isfinite(gse) else np.nan,
                net_1x_R=round(n1m, 4) if np.isfinite(n1m) else np.nan,
                net_2x_R=round(n2m, 4) if np.isfinite(n2m) else np.nan,
                pos_mkts_1x=pos_mkts_1x, pos_mkts_2x=pos_mkts_2x,
                long_gross_R=cat_mean(g_L), long_net1_R=cat_mean(n1_L),
                short_gross_R=cat_mean(g_S), short_net1_R=cat_mean(n1_S),
                yr24_net1_R=cat_mean(n1_24), yr24_net2_R=cat_mean(n2_24),
                yr25_net1_R=cat_mean(n1_25), yr25_net2_R=cat_mean(n2_25),
            )
        )

    df_mkt = pd.DataFrame(per_mkt_rows)
    df_pool = pd.DataFrame(pooled_rows)

    # Attach direction-matched random controls per (tf, filter_match, tp)
    ctrl_map = {}
    for rk in ("rand_50_50", "rand_long_100", "rand_short_100"):
        for _, r in df_pool[df_pool["variant"].str.contains(f"CTRL_{rk}")].iterrows():
            ctrl_map[(rk, r["tf"], r["ict_filter"], r["tp_rr"])] = r["gross_avg_R"]

    c_50, c_dir = [], []
    for _, r in df_pool.iterrows():
        fk = r["ict_filter"] if r["ict_filter"] in ("all", "htf_align", "ny_am", "kz_all", "sb") else "all"
        cg = ctrl_map.get(("rand_50_50", r["tf"], fk, r["tp_rr"]), np.nan)
        lg = ctrl_map.get(("rand_long_100", r["tf"], fk, r["tp_rr"]), np.nan)
        sg = ctrl_map.get(("rand_short_100", r["tf"], fk, r["tp_rr"]), np.nan)
        lp = r["long_pct"] / 100.0 if np.isfinite(r["long_pct"]) else 0.5
        dg = round(lp * lg + (1.0 - lp) * sg, 4) if (np.isfinite(lg) and np.isfinite(sg)) else np.nan
        c_50.append(cg); c_dir.append(dg)
    df_pool["ctrl_gross_R"] = c_50
    df_pool["ctrl_dir_gross_R"] = c_dir

    df_pool.to_csv(out_dir / "ict_results.csv", index=False)
    df_mkt.to_csv(out_dir / "ict_per_market_results.csv", index=False)

    pd.set_option("display.width", 240)
    pd.set_option("display.max_columns", 30)
    nc = df_pool[df_pool["family"] != "CTRL"]

    print("\n" + "=" * 125)
    print(f"ICT LAB SUMMARY ({len(nc)} strategy variants + {len(df_pool)-len(nc)} controls, 15m/1h/4h TRAIN 2024-2025)")
    print(f"  net_1x_R > 0: {int((nc['net_1x_R'] > 0).sum())} / {len(nc)}")
    print(f"  net_2x_R > 0: {int((nc['net_2x_R'] > 0).sum())} / {len(nc)}")
    print(f"  net_1x_R >= +0.10: {int((nc['net_1x_R'] >= 0.10).sum())} / {len(nc)}")
    print(f"  net_2x_R >= +0.10: {int((nc['net_2x_R'] >= 0.10).sum())} / {len(nc)}")
    print("=" * 125)

    cols = ["variant", "n", "long_pct", "fill_pct", "win_pct", "gross_avg_R", "SE_R", "net_1x_R", "net_2x_R", "ctrl_dir_gross_R", "pos_mkts_2x", "long_net1_R", "short_net1_R", "yr24_net2_R", "yr25_net2_R"]
    print("\n--- TOP 25 BY net_2x_R (min n=200) ---")
    print(nc[nc["n"] >= 200].sort_values("net_2x_R", ascending=False).head(25)[cols].to_string(index=False))

    print("\n--- BEST VARIANT PER (tf, family) BY net_2x_R (min n=100) ---")
    bf = nc[nc["n"] >= 100].sort_values("net_2x_R", ascending=False).groupby(["tf", "family"], as_index=False).first()
    print(bf.sort_values(["tf", "net_2x_R"], ascending=[True, False])[cols].to_string(index=False))


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 4 Track B: ICT Lab (TRAIN 2024-2025 ONLY).")
    parser.add_argument("--data-dir", default=str(qb.DEFAULT_DATA_DIR))
    parser.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS), choices=list(qb.ALL_MARKETS))
    parser.add_argument("--out-dir", default="/Users/jayshields/qss-algo")
    args = parser.parse_args()
    run_ict_lab(Path(args.data_dir), args.markets, Path(args.out_dir))


if __name__ == "__main__":
    main()
