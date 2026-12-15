"""
QSS 15m, Pullback-in-Trend, and Mean-Reversion/Fade Audit (TRAIN 2024-2025 ONLY).

Audits:
1. 15m QSS Refined & Ultimate individual features, filters (incl. 1h HTF, VIX,
   NY 9:30-11:30 ET, Asia 19:00-21:00 ET), distance buckets, and full models.
2. Pullback-in-trend triggers on BOTH 5m and 15m (HTF 30m/1h + EMA10>EMA20
   reclaim, cross-back reclaim, EMA20 touch, VWAP touch, pullback zone, with/without
   RVOL, ADX, VIX, NY/Asia sessions).
3. Mean-reversion / fade triggers on BOTH 5m and 15m (fading squeeze_fire,
   BB_breakout, BB re-entry, extreme EMA10/VWAP ATR extensions, climax wicks,
   with/without chop ADX<=18/14, reversal bars, NY/Asia sessions).
4. Matched random controls (all bars, NY 9:30-11:30, Asia 19:00-21:00, ADX<=18)
   with Newey-West HAC forward ATR returns (3, 6, 12, 24 bars), sequential
   non-overlapping win rates at 1.0R / 1.5R / 2.5R, SE, and BH FDR q-values.

Usage:
    /Users/jayshields/qss-algo/.venv/bin/python tf_mr_audit.py
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Callable

import numpy as np
import pandas as pd

from feature_audit import (
    BE_15,
    BE_25,
    HORIZONS,
    TRAIN_END,
    WARMUP_BARS,
    bh_fdr,
    forward_returns_atr,
    hac_mean_stats,
    in_ny_window,
    load_train_data,
    load_train_vix,
    normal_two_sided_p,
    sequential_win_rate,
)
from qss_backtest import (
    ALL_MARKETS,
    DEFAULT_DATA_DIR,
    crossover,
    crossunder,
    dmi,
    ema,
    htf_trend,
    percentrank,
    refined_signals,
    resample_ohlcv,
    resolve_vix,
    rma,
    squeeze_parts,
    true_range,
    ultimate_signals,
    vwap_daily,
)

BE_10 = 0.50


def compute_tf_features(df: pd.DataFrame, vix: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Compute QSS, pullback-in-trend, and mean-reversion features on any timeframe df."""
    c, o, h, l = df["close"], df["open"], df["high"], df["low"]
    eps = max(float(c.median()) * 1e-7, 1e-9)

    ef = ema(c, 10)
    es = ema(c, 20)
    atr = rma(true_range(df), 14)
    atr_s = atr.clip(lower=eps)
    vw = vwap_daily(df, (h + l + c) / 3.0)

    hu30, hd30 = htf_trend(df, "30min", 10, 20)
    hu1h, hd1h = htf_trend(df, "1h", 10, 20)

    slope = ((es - es.shift(5)) / atr_s).fillna(0.0)
    spread = (ef - es).abs() / atr_s

    basis, bb_up, bb_dn, kc_up, kc_dn = squeeze_parts(df, 20, 2.0, 1.5)
    in_sq = (bb_up < kc_up) & (bb_dn > kc_dn)
    sq_recent = in_sq.shift(1).fillna(False).astype(float).rolling(8, min_periods=1).max() > 0
    bb_x_up = crossover(c, bb_up)
    bb_x_dn = crossunder(c, bb_dn)
    bb_re_up = crossunder(c, bb_up)  # pushed above BB_up then closed back inside
    bb_re_dn = crossover(c, bb_dn)   # pushed below BB_dn then closed back inside
    lsf = sq_recent & bb_x_up
    ssf = sq_recent & bb_x_dn

    avg_vol = df["volume"].rolling(20).mean()
    rvol = (df["volume"] / avg_vol).where(avg_vol > 0, 0.0)
    rng = (h - l).clip(lower=eps)
    body = (c - o).abs()
    bf = body / rng
    cl = (c - l) / rng
    uw = (h - np.maximum(o, c)) / rng
    lw = (np.minimum(o, c) - l) / rng

    conv_ref = bf >= 0.30
    ultra = rvol >= 3.0
    lq = (cl >= 0.62) & (uw <= 0.45) & conv_ref
    sq_ = (cl <= 0.38) & (lw <= 0.45) & conv_ref

    _, _, adx = dmi(df, 14, 14)
    rank = percentrank(atr, 100)

    ema_up = (ef > es).to_numpy(dtype=bool)
    ema_dn = (ef < es).to_numpy(dtype=bool)
    hu30_a, hd30_a = hu30.to_numpy(dtype=bool), hd30.to_numpy(dtype=bool)
    hu1h_a, hd1h_a = hu1h.to_numpy(dtype=bool), hd1h.to_numpy(dtype=bool)
    slope_up = (slope >= 0.05).to_numpy(dtype=bool)
    slope_dn = (slope <= -0.05).to_numpy(dtype=bool)
    spread_ok = (spread >= 0.05).to_numpy(dtype=bool)
    adx_trend = (adx >= 18.0).to_numpy(dtype=bool)
    adx_chop18 = (adx <= 18.0).to_numpy(dtype=bool)
    adx_chop14 = (adx <= 14.0).to_numpy(dtype=bool)

    tru30 = ema_up & hu30_a & slope_up & spread_ok & adx_trend
    trd30 = ema_dn & hd30_a & slope_dn & spread_ok & adx_trend
    tru1h = ema_up & hu1h_a & slope_up & spread_ok & adx_trend
    trd1h = ema_dn & hd1h_a & slope_dn & spread_ok & adx_trend

    dfast = ((c - ef) / atr_s).to_numpy(dtype=float)
    dvw = ((c - vw) / atr_s).to_numpy(dtype=float)
    rng_atr = (rng / atr_s).to_numpy(dtype=float)
    uw_a = uw.to_numpy(dtype=float)
    lw_a = lw.to_numpy(dtype=float)

    clx_l = (rng_atr >= 2.2) & (uw_a > 0.45)
    clx_s = (rng_atr >= 2.2) & (lw_a > 0.45)

    up_bar = (c > o).to_numpy(dtype=bool)
    dn_bar = (c < o).to_numpy(dtype=bool)
    lbo = ((c > h.shift(1)) & (c > basis) & (c > o)).to_numpy(dtype=bool)
    sbo = ((c < l.shift(1)) & (c < basis) & (c < o)).to_numpy(dtype=bool)
    lrc = ((ef > es) & (c > ef) & (l <= ef) & (c > o)).to_numpy(dtype=bool)
    src = ((ef < es) & (c < ef) & (h >= ef) & (c < o)).to_numpy(dtype=bool)

    # Pullback-in-trend variants
    lrc_cross = ((ef > es) & (c.shift(1) < ef.shift(1)) & (c > ef) & (c > o)).to_numpy(dtype=bool)
    src_cross = ((ef < es) & (c.shift(1) > ef.shift(1)) & (c < ef) & (c < o)).to_numpy(dtype=bool)
    l_e20_pb = ((ef > es) & (l <= es) & (c > es) & (c > o)).to_numpy(dtype=bool)
    s_e20_pb = ((ef < es) & (h >= es) & (c < es) & (c < o)).to_numpy(dtype=bool)
    l_vw_pb = ((ef > es) & (l <= vw) & (c > vw) & (c > o)).to_numpy(dtype=bool)
    s_vw_pb = ((ef < es) & (h >= vw) & (c < vw) & (c < o)).to_numpy(dtype=bool)
    l_pb_zone = ema_up & hu30_a & (dfast >= -1.5) & (dfast <= 0.0) & up_bar
    s_pb_zone = ema_dn & hd30_a & (dfast <= 1.5) & (dfast >= 0.0) & dn_bar

    lsf_a = lsf.to_numpy(dtype=bool)
    ssf_a = ssf.to_numpy(dtype=bool)
    ltrig = lsf_a | lbo | lrc
    strig = ssf_a | sbo | src

    ny_2h = in_ny_window(df.index, 930, 1130)
    asia_2h = in_ny_window(df.index, 1900, 2100)

    return dict(
        close=c.to_numpy(dtype=float),
        high=h.to_numpy(dtype=float),
        low=l.to_numpy(dtype=float),
        atr=atr_s.to_numpy(dtype=float),
        up_bar=up_bar,
        dn_bar=dn_bar,
        ema_up=ema_up,
        ema_dn=ema_dn,
        vw_l=(c > vw).to_numpy(dtype=bool),
        vw_s=(c < vw).to_numpy(dtype=bool),
        hu30=hu30_a,
        hd30=hd30_a,
        hu1h=hu1h_a,
        hd1h=hd1h_a,
        slope_up=slope_up,
        slope_dn=slope_dn,
        spread_ok=spread_ok,
        adx_trend=adx_trend,
        adx_chop18=adx_chop18,
        adx_chop14=adx_chop14,
        tru30=tru30,
        trd30=trd30,
        tru1h=tru1h,
        trd1h=trd1h,
        in_sq=in_sq.to_numpy(dtype=bool),
        bb_x_up=bb_x_up.to_numpy(dtype=bool),
        bb_x_dn=bb_x_dn.to_numpy(dtype=bool),
        bb_re_up=bb_re_up.to_numpy(dtype=bool),
        bb_re_dn=bb_re_dn.to_numpy(dtype=bool),
        lsf=lsf_a,
        ssf=ssf_a,
        lrc=lrc,
        src=src,
        lbo=lbo,
        sbo=sbo,
        ltrig=ltrig,
        strig=strig,
        lrc_cross=lrc_cross,
        src_cross=src_cross,
        l_e20_pb=l_e20_pb,
        s_e20_pb=s_e20_pb,
        l_vw_pb=l_vw_pb,
        s_vw_pb=s_vw_pb,
        l_pb_zone=l_pb_zone,
        s_pb_zone=s_pb_zone,
        rvol=rvol.to_numpy(dtype=float),
        hi_vol=(rvol >= 1.5).to_numpy(dtype=bool),
        ultra=ultra.to_numpy(dtype=bool),
        lq=lq.to_numpy(dtype=bool),
        sq_=sq_.to_numpy(dtype=bool),
        uw=uw_a,
        lw=lw_a,
        clx_l=clx_l,
        clx_s=clx_s,
        adx=adx.to_numpy(dtype=float),
        rank=rank.to_numpy(dtype=float),
        hv=(rank >= 85.0).to_numpy(dtype=bool),
        dfast=dfast,
        dvw=dvw,
        vix_rising=vix["rising"],
        vix_falling=vix["falling"],
        vix_danger=vix["danger"],
        ny_2h=ny_2h,
        asia_2h=asia_2h,
        first_2h=(ny_2h | asia_2h),
    )


@dataclass(frozen=True)
class AuditSpec:
    name: str
    group: str
    kind: str  # "directional", "filter_lift", "random"
    make_sides: Callable[[dict[str, np.ndarray]], tuple[np.ndarray, np.ndarray]]
    make_base: Callable[[dict[str, np.ndarray]], tuple[np.ndarray, np.ndarray]] | None = None


def build_15m_core_specs() -> list[AuditSpec]:
    """Core 15m QSS feature, filter-lift, and composite model specs."""
    return [
        # Trend
        AuditSpec("15m_trend:EMA10>EMA20", "15m_trend", "directional", lambda f: (f["ema_up"], f["ema_dn"])),
        AuditSpec("15m_trend:close>VWAP", "15m_trend", "directional", lambda f: (f["vw_l"], f["vw_s"])),
        AuditSpec("15m_trend:HTF_30m", "15m_trend", "directional", lambda f: (f["hu30"], f["hd30"])),
        AuditSpec("15m_trend:HTF_1h", "15m_trend", "directional", lambda f: (f["hu1h"], f["hd1h"])),
        AuditSpec("15m_trend:EMA_slope>=0.05", "15m_trend", "directional", lambda f: (f["slope_up"], f["slope_dn"])),
        AuditSpec("15m_trend:EMA_spread>=0.05", "15m_trend", "directional", lambda f: (f["spread_ok"] & f["ema_up"], f["spread_ok"] & f["ema_dn"])),
        AuditSpec("15m_trend:ADX>=18+EMA", "15m_trend", "directional", lambda f: (f["adx_trend"] & f["ema_up"], f["adx_trend"] & f["ema_dn"])),
        AuditSpec("15m_trend:full_reg_30m", "15m_trend", "directional", lambda f: (f["tru30"], f["trd30"])),
        AuditSpec("15m_trend:full_reg_1h", "15m_trend", "directional", lambda f: (f["tru1h"], f["trd1h"])),
        # Momentum / Volume / Candle
        AuditSpec("15m_mom:squeeze_fire", "15m_mom", "directional", lambda f: (f["lsf"], f["ssf"])),
        AuditSpec("15m_mom:BB_breakout", "15m_mom", "directional", lambda f: (f["bb_x_up"], f["bb_x_dn"])),
        AuditSpec("15m_mom:EMA_reclaim", "15m_mom", "directional", lambda f: (f["lrc"], f["src"])),
        AuditSpec("15m_mom:breakout(lbo/sbo)", "15m_mom", "directional", lambda f: (f["lbo"], f["sbo"])),
        AuditSpec("15m_mom:any_trigger", "15m_mom", "directional", lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_vol:RVOL>=1.5+bar", "15m_vol", "directional", lambda f: (f["hi_vol"] & f["up_bar"], f["hi_vol"] & f["dn_bar"])),
        AuditSpec("15m_vol:ultra>=3.0+bar", "15m_vol", "directional", lambda f: (f["ultra"] & f["up_bar"], f["ultra"] & f["dn_bar"])),
        AuditSpec("15m_candle:quality", "15m_candle", "directional", lambda f: (f["lq"], f["sq_"])),
        # Full models
        AuditSpec("15m_model:Refined(VIXon)", "15m_model", "directional", lambda f: (f["ref_vix_l"], f["ref_vix_s"])),
        AuditSpec("15m_model:Refined(VIXoff)", "15m_model", "directional", lambda f: (f["ref_off_l"], f["ref_off_s"])),
        AuditSpec("15m_model:Ultimate(VIXon)", "15m_model", "directional", lambda f: (f["ult_vix_l"], f["ult_vix_s"])),
        AuditSpec("15m_model:Ultimate(VIXoff)", "15m_model", "directional", lambda f: (f["ult_off_l"], f["ult_off_s"])),
        # Filter lifts on 15m triggers
        AuditSpec("15m_lift:RVOL>=1.5", "15m_lift", "filter_lift", lambda f: (f["hi_vol"], f["hi_vol"]), lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_lift:ADX>=18", "15m_lift", "filter_lift", lambda f: (f["adx_trend"], f["adx_trend"]), lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_lift:HTF_1h_align", "15m_lift", "filter_lift", lambda f: (f["hu1h"], f["hd1h"]), lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_lift:high_vol>=85%", "15m_lift", "filter_lift", lambda f: (f["hv"], f["hv"]), lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_lift:vix_rising", "15m_lift", "filter_lift", lambda f: (f["vix_rising"], f["vix_rising"]), lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_lift:vix_falling", "15m_lift", "filter_lift", lambda f: (f["vix_falling"], f["vix_falling"]), lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_lift:NY_930_1130", "15m_lift", "filter_lift", lambda f: (f["ny_2h"], f["ny_2h"]), lambda f: (f["ltrig"], f["strig"])),
        AuditSpec("15m_lift:Asia_1900_2100", "15m_lift", "filter_lift", lambda f: (f["asia_2h"], f["asia_2h"]), lambda f: (f["ltrig"], f["strig"])),
    ]


def build_pb_and_mr_specs() -> list[AuditSpec]:
    """Pullback-in-trend and mean-reversion/fade specs (run identically on both 5m and 15m)."""
    return [
        # --- PULLBACK-IN-TREND ---
        AuditSpec("pb:HTF30+EMA10_reclaim", "pullback", "directional", lambda f: (f["lrc"] & f["hu30"], f["src"] & f["hd30"])),
        AuditSpec("pb:HTF1h+EMA10_reclaim", "pullback", "directional", lambda f: (f["lrc"] & f["hu1h"], f["src"] & f["hd1h"])),
        AuditSpec("pb:HTF30+EMA10_crossback", "pullback", "directional", lambda f: (f["lrc_cross"] & f["hu30"], f["src_cross"] & f["hd30"])),
        AuditSpec("pb:HTF1h+EMA10_crossback", "pullback", "directional", lambda f: (f["lrc_cross"] & f["hu1h"], f["src_cross"] & f["hd1h"])),
        AuditSpec("pb:HTF30+EMA20_touch", "pullback", "directional", lambda f: (f["l_e20_pb"] & f["hu30"], f["s_e20_pb"] & f["hd30"])),
        AuditSpec("pb:HTF30+VWAP_touch", "pullback", "directional", lambda f: (f["l_vw_pb"] & f["hu30"], f["s_vw_pb"] & f["hd30"])),
        AuditSpec("pb:HTF30+reclaim+RVOL>=1.5", "pullback", "directional", lambda f: (f["lrc"] & f["hu30"] & f["hi_vol"], f["src"] & f["hd30"] & f["hi_vol"])),
        AuditSpec("pb:HTF30+reclaim+ADX>=18", "pullback", "directional", lambda f: (f["lrc"] & f["hu30"] & f["adx_trend"], f["src"] & f["hd30"] & f["adx_trend"])),
        AuditSpec("pb:HTF30+reclaim+NY930", "pullback", "directional", lambda f: (f["lrc"] & f["hu30"] & f["ny_2h"], f["src"] & f["hd30"] & f["ny_2h"])),
        AuditSpec("pb:HTF30+reclaim+Asia1900", "pullback", "directional", lambda f: (f["lrc"] & f["hu30"] & f["asia_2h"], f["src"] & f["hd30"] & f["asia_2h"])),
        AuditSpec("pb:HTF30+reclaim+VIXalign", "pullback", "directional", lambda f: (f["lrc"] & f["hu30"] & f["vix_falling"], f["src"] & f["hd30"] & f["vix_rising"])),
        AuditSpec("pb:HTF30+zone[-1.5,0]", "pullback", "directional", lambda f: (f["l_pb_zone"], f["s_pb_zone"])),
        # --- MEAN-REVERSION / FADE ---
        AuditSpec("fade:squeeze_fire", "mean_rev", "directional", lambda f: (f["ssf"], f["lsf"])),
        AuditSpec("fade:squeeze_fire+NY930", "mean_rev", "directional", lambda f: (f["ssf"] & f["ny_2h"], f["lsf"] & f["ny_2h"])),
        AuditSpec("fade:squeeze_fire+Asia1900", "mean_rev", "directional", lambda f: (f["ssf"] & f["asia_2h"], f["lsf"] & f["asia_2h"])),
        AuditSpec("fade:squeeze_fire+chop18", "mean_rev", "directional", lambda f: (f["ssf"] & f["adx_chop18"], f["lsf"] & f["adx_chop18"])),
        AuditSpec("fade:BB_breakout", "mean_rev", "directional", lambda f: (f["bb_x_dn"], f["bb_x_up"])),
        AuditSpec("fade:BB_breakout+chop18", "mean_rev", "directional", lambda f: (f["bb_x_dn"] & f["adx_chop18"], f["bb_x_up"] & f["adx_chop18"])),
        AuditSpec("fade:BB_breakout+chop14", "mean_rev", "directional", lambda f: (f["bb_x_dn"] & f["adx_chop14"], f["bb_x_up"] & f["adx_chop14"])),
        AuditSpec("fade:BB_breakout+wick>=0.30", "mean_rev", "directional", lambda f: (f["bb_x_dn"] & (f["lw"] >= 0.30), f["bb_x_up"] & (f["uw"] >= 0.30))),
        AuditSpec("fade:BB_reenter", "mean_rev", "directional", lambda f: (f["bb_re_dn"], f["bb_re_up"])),
        AuditSpec("fade:ExtEMA10>=2.0", "mean_rev", "directional", lambda f: (f["dfast"] <= -2.0, f["dfast"] >= 2.0)),
        AuditSpec("fade:ExtEMA10>=2.5", "mean_rev", "directional", lambda f: (f["dfast"] <= -2.5, f["dfast"] >= 2.5)),
        AuditSpec("fade:ExtEMA10>=3.0", "mean_rev", "directional", lambda f: (f["dfast"] <= -3.0, f["dfast"] >= 3.0)),
        AuditSpec("fade:ExtEMA10>=2.5+revBar", "mean_rev", "directional", lambda f: ((f["dfast"] <= -2.5) & f["up_bar"], (f["dfast"] >= 2.5) & f["dn_bar"])),
        AuditSpec("fade:ExtEMA10>=2.5+chop18", "mean_rev", "directional", lambda f: ((f["dfast"] <= -2.5) & f["adx_chop18"], (f["dfast"] >= 2.5) & f["adx_chop18"])),
        AuditSpec("fade:ExtEMA10>=2.5+NY930", "mean_rev", "directional", lambda f: ((f["dfast"] <= -2.5) & f["ny_2h"], (f["dfast"] >= 2.5) & f["ny_2h"])),
        AuditSpec("fade:ExtEMA10>=2.5+Asia1900", "mean_rev", "directional", lambda f: ((f["dfast"] <= -2.5) & f["asia_2h"], (f["dfast"] >= 2.5) & f["asia_2h"])),
        AuditSpec("fade:ExtVWAP>=2.5", "mean_rev", "directional", lambda f: (f["dvw"] <= -2.5, f["dvw"] >= 2.5)),
        AuditSpec("fade:ExtVWAP>=3.0", "mean_rev", "directional", lambda f: (f["dvw"] <= -3.0, f["dvw"] >= 3.0)),
        AuditSpec("fade:ExtVWAP>=3.0+revBar", "mean_rev", "directional", lambda f: ((f["dvw"] <= -3.0) & f["up_bar"], (f["dvw"] >= 3.0) & f["dn_bar"])),
        AuditSpec("fade:climax_wick", "mean_rev", "directional", lambda f: (f["clx_s"], f["clx_l"])),
        # --- MATCHED RANDOM CONTROLS ---
        AuditSpec("ctrl:random_all_bars", "control", "random", lambda f: (f["rand_all_l"], f["rand_all_s"])),
        AuditSpec("ctrl:random_NY930", "control", "random", lambda f: (f["rand_ny_l"], f["rand_ny_s"])),
        AuditSpec("ctrl:random_Asia1900", "control", "random", lambda f: (f["rand_asia_l"], f["rand_asia_s"])),
        AuditSpec("ctrl:random_chop18", "control", "random", lambda f: (f["rand_chop_l"], f["rand_chop_s"])),
        AuditSpec("ctrl:random_long_only", "control", "random", lambda f: (f["rand_long_l"], np.zeros_like(f["rand_long_l"]))),
    ]


def eval_slice(
    f: dict[str, np.ndarray],
    fwd: dict[int, np.ndarray],
    l_mask: np.ndarray,
    s_mask: np.ndarray,
    warm_mask: np.ndarray,
) -> dict[str, float]:
    """Evaluate HAC forward ATR returns (3,6,12,24) and non-overlapping 1.0R/1.5R/2.5R win rates."""
    l_m = l_mask & warm_mask & ~s_mask
    s_m = s_mask & warm_mask & ~l_mask
    both_m = l_m | s_m
    side_arr = np.where(l_m, 1, np.where(s_m, -1, 0)).astype(np.int8)

    res: dict[str, float] = {}
    for h in HORIZONS:
        signed = fwd[h] * side_arr
        n_h, mu_h, se_h, t_h = hac_mean_stats(signed, both_m, maxlags=h)
        res[f"n_h{h}"] = n_h
        res[f"mu_h{h}"] = mu_h
        res[f"se_h{h}"] = se_h
        res[f"t_h{h}"] = t_h

    _, mu_l12, _, t_l12 = hac_mean_stats(fwd[12], l_m, maxlags=12)
    _, mu_s12, _, t_s12 = hac_mean_stats(-fwd[12], s_m, maxlags=12)
    res["n_long"] = int(l_m.sum())
    res["n_short"] = int(s_m.sum())
    res["mu_long_h12"] = mu_l12
    res["t_long_h12"] = t_l12
    res["mu_short_h12"] = mu_s12
    res["t_short_h12"] = t_s12

    for k_lbl, k_tp, be in (("10", 1.0, BE_10), ("15", 1.5, BE_15), ("25", 2.5, BE_25)):
        nt, wt, wrt, set_ = sequential_win_rate(f["close"], f["high"], f["low"], f["atr"], side_arr, k_tp)
        res[f"n{k_lbl}"] = nt
        res[f"w{k_lbl}"] = wt
        res[f"wr{k_lbl}"] = wrt
        res[f"se{k_lbl}"] = set_
        res[f"z{k_lbl}"] = (wrt - be) / set_ if (np.isfinite(wrt) and set_ > 0) else np.nan
    return res


def add_random_controls(f: dict[str, np.ndarray], warm: np.ndarray, seed: int = 42) -> None:
    """Attach deterministic random entry masks (50/50 L/S) matching bar regimes."""
    rng = np.random.default_rng(seed)
    n = len(f["close"])
    idx = np.flatnonzero(warm)

    def make_rand(mask: np.ndarray, target_n: int) -> tuple[np.ndarray, np.ndarray]:
        pool = np.flatnonzero(warm & mask)
        rl = np.zeros(n, dtype=bool)
        rs = np.zeros(n, dtype=bool)
        if len(pool) == 0:
            return rl, rs
        k = min(target_n, len(pool))
        pick = rng.choice(pool, size=k, replace=False)
        sides = rng.choice([1, -1], size=k)
        rl[pick[sides == 1]] = True
        rs[pick[sides == -1]] = True
        return rl, rs

    target_all = min(len(idx) // 10, 8000)
    f["rand_all_l"], f["rand_all_s"] = make_rand(np.ones(n, dtype=bool), target_all)
    f["rand_ny_l"], f["rand_ny_s"] = make_rand(f["ny_2h"], max(1, int(f["ny_2h"].sum())))
    f["rand_asia_l"], f["rand_asia_s"] = make_rand(f["asia_2h"], max(1, int(f["asia_2h"].sum())))
    f["rand_chop_l"], f["rand_chop_s"] = make_rand(f["adx_chop18"], min(8000, max(1, int(f["adx_chop18"].sum()))))
    rl_only, _ = make_rand(np.ones(n, dtype=bool), target_all)
    # Use 100% long on picked bars for long-only drift benchmark
    pool_all = np.flatnonzero(warm)
    pick_l = rng.choice(pool_all, size=min(target_all, len(pool_all)), replace=False)
    rand_long = np.zeros(n, dtype=bool)
    rand_long[pick_l] = True
    f["rand_long_l"] = rand_long


def eval_15m_buckets(market: str, f: dict[str, np.ndarray], fwd: dict[int, np.ndarray], warm: np.ndarray) -> list[dict]:
    """Audit continuous distance/regime buckets on 15m triggers."""
    rows: list[dict] = []
    trig_side = np.where(f["ltrig"] & ~f["strig"], 1, np.where(f["strig"] & ~f["ltrig"], -1, 0)).astype(np.int8)
    signed_ext = np.where(trig_side == 1, f["dfast"], np.where(trig_side == -1, -f["dfast"], np.nan))
    signed_vw = np.where(trig_side == 1, f["dvw"], np.where(trig_side == -1, -f["dvw"], np.nan))

    def add_b(group_name: str, arr: np.ndarray, edges: list[float]):
        for lo, hi in zip(edges[:-1], edges[1:]):
            in_b = (trig_side != 0) & (arr >= lo) & (arr < hi)
            ev = eval_slice(f, fwd, in_b & (trig_side == 1), in_b & (trig_side == -1), warm)
            rows.append(dict(market=market, timeframe="15min", group=group_name, bucket=f"[{lo:.2f},{hi:.2f})", **ev))

    add_b("15m_ExtEMA10_on_trig", signed_ext, [-20.0, 0.0, 1.0, 2.0, 3.5, 50.0])
    add_b("15m_ExtVWAP_on_trig", signed_vw, [-20.0, 0.0, 1.0, 2.0, 4.0, 50.0])
    add_b("15m_ADX_on_trig", f["adx"], [0.0, 14.0, 18.0, 25.0, 100.0])
    add_b("15m_RVOL_on_trig", f["rvol"], [0.0, 0.8, 1.5, 3.0, 100.0])
    return rows


def pool_results(df_mkt: pd.DataFrame) -> pd.DataFrame:
    """Pool per-market metrics across markets for each (timeframe, feature)."""
    rows: list[dict] = []
    for (tf, feat, grp, kind), g in df_mkt.groupby(["timeframe", "feature", "group", "kind"], sort=False):
        row: dict = dict(timeframe=tf, feature=feat, group=grp, kind=kind, n_markets=len(g))
        for h in HORIZONS:
            mu = g[f"mu_h{h}"].to_numpy(dtype=float)
            se = g[f"se_h{h}"].to_numpy(dtype=float)
            ok = np.isfinite(mu) & np.isfinite(se) & (se > 0)
            if ok.any():
                w = 1.0 / (se[ok] ** 2)
                mp = float(np.sum(w * mu[ok]) / np.sum(w))
                sp = float(np.sqrt(1.0 / np.sum(w)))
                row[f"mu_h{h}"] = mp
                row[f"se_h{h}"] = sp
                row[f"t_h{h}"] = mp / sp
                row[f"p_h{h}"] = normal_two_sided_p(mp / sp)
                row[f"pos_mkts_h{h}"] = int((mu[ok] > 0).sum())
            else:
                row[f"mu_h{h}"] = row[f"se_h{h}"] = row[f"t_h{h}"] = row[f"p_h{h}"] = np.nan
                row[f"pos_mkts_h{h}"] = 0
            row[f"n_h{h}"] = int(g[f"n_h{h}"].sum())

        for k_lbl, be in (("10", BE_10), ("15", BE_15), ("25", BE_25)):
            nt = int(g[f"n{k_lbl}"].sum())
            wt = int(g[f"w{k_lbl}"].sum())
            if nt > 0:
                wr = wt / nt
                se = float(np.sqrt(be * (1.0 - be) / nt))
                z = (wr - be) / se
                row[f"n{k_lbl}"] = nt
                row[f"w{k_lbl}"] = wt
                row[f"wr{k_lbl}"] = wr
                row[f"se{k_lbl}"] = se
                row[f"z{k_lbl}"] = z
                row[f"p{k_lbl}"] = normal_two_sided_p(z)
            else:
                row[f"n{k_lbl}"] = row[f"w{k_lbl}"] = 0
                row[f"wr{k_lbl}"] = row[f"se{k_lbl}"] = row[f"z{k_lbl}"] = row[f"p{k_lbl}"] = np.nan

        if kind == "filter_lift" and "mu_diff_h12" in g.columns:
            dmu = g["mu_diff_h12"].to_numpy(dtype=float)
            dse = g["se_diff_h12"].to_numpy(dtype=float)
            ok = np.isfinite(dmu) & np.isfinite(dse) & (dse > 0)
            if ok.any():
                w = 1.0 / (dse[ok] ** 2)
                dmu_p = float(np.sum(w * dmu[ok]) / np.sum(w))
                dse_p = float(np.sqrt(1.0 / np.sum(w)))
                row["mu_diff_h12"] = dmu_p
                row["t_diff_h12"] = dmu_p / dse_p
                row["p_diff_h12"] = normal_two_sided_p(dmu_p / dse_p)
            else:
                row["mu_diff_h12"] = row["t_diff_h12"] = row["p_diff_h12"] = np.nan
            n_on15, w_on15 = int(g["n15"].sum()), int(g["w15"].sum())
            n_off15, w_off15 = int(g["n15_off"].sum()), int(g["w15_off"].sum())
            if n_on15 > 0 and n_off15 > 0:
                p_on, p_off = w_on15 / n_on15, w_off15 / n_off15
                se_d = float(np.sqrt(p_on * (1 - p_on) / n_on15 + p_off * (1 - p_off) / n_off15))
                row["wr15_off"] = p_off
                row["wr15_lift"] = p_on - p_off
                row["z15_lift"] = (p_on - p_off) / se_d if se_d > 0 else np.nan
                row["p15_lift"] = normal_two_sided_p(row["z15_lift"])
            else:
                row["wr15_off"] = row["wr15_lift"] = row["z15_lift"] = row["p15_lift"] = np.nan

        rows.append(row)

    P = pd.DataFrame(rows)
    for col in ("p_h12", "p10", "p15", "p25"):
        P[col.replace("p", "q", 1)] = bh_fdr(P[col].to_numpy(dtype=float))
    if "p15_lift" in P.columns:
        P["q15_lift"] = bh_fdr(P["p15_lift"].to_numpy(dtype=float))

    # Attach matched random baseline comparison per timeframe
    rand_map = {}
    for tf, g in P[P["group"] == "control"].groupby("timeframe"):
        base_r = g[g["feature"] == "ctrl:random_all_bars"]
        if not base_r.empty:
            rand_map[(tf, "all")] = float(base_r["wr15"].iloc[0])
        ny_r = g[g["feature"] == "ctrl:random_NY930"]
        if not ny_r.empty:
            rand_map[(tf, "ny")] = float(ny_r["wr15"].iloc[0])
        as_r = g[g["feature"] == "ctrl:random_Asia1900"]
        if not as_r.empty:
            rand_map[(tf, "asia")] = float(as_r["wr15"].iloc[0])
        ch_r = g[g["feature"] == "ctrl:random_chop18"]
        if not ch_r.empty:
            rand_map[(tf, "chop")] = float(ch_r["wr15"].iloc[0])

    verdicts = []
    rand_wr15_col = []
    for _, r in P.iterrows():
        tf = r["timeframe"]
        feat = r["feature"]
        if "NY930" in feat and (tf, "ny") in rand_map:
            r_wr = rand_map[(tf, "ny")]
        elif "Asia1900" in feat and (tf, "asia") in rand_map:
            r_wr = rand_map[(tf, "asia")]
        elif "chop" in feat and (tf, "chop") in rand_map:
            r_wr = rand_map[(tf, "chop")]
        else:
            r_wr = rand_map.get((tf, "all"), BE_15)
        rand_wr15_col.append(r_wr)

        if r["kind"] == "random":
            verdicts.append("RANDOM_CTRL")
            continue
        if r["kind"] == "filter_lift":
            ql = r.get("q15_lift", np.nan)
            lift = r.get("wr15_lift", 0.0)
            if np.isfinite(ql) and ql < 0.05 and lift > 0.01:
                verdicts.append("HELPFUL_FILTER(FDR<0.05)")
            elif np.isfinite(ql) and ql < 0.05 and lift < -0.01:
                verdicts.append("HURTS_EDGE(FDR<0.05)")
            else:
                verdicts.append("NOISE_FILTER")
            continue

        q12, q10, q15, q25 = r["q_h12"], r["q10"], r["q15"], r["q25"]
        fdr_wr = (np.isfinite(q15) and q15 < 0.05) or (np.isfinite(q25) and q25 < 0.05) or (np.isfinite(q10) and q10 < 0.05)
        pos12 = r["pos_mkts_h12"]
        n_mk = r["n_markets"]
        consistent = (pos12 >= max(6, n_mk - 2)) or (pos12 <= min(2, n_mk - 6))
        edge_vs_rand = (r["wr15"] - r_wr) if np.isfinite(r["wr15"]) else 0.0
        edge10 = (r["wr10"] - BE_10) if np.isfinite(r["wr10"]) else 0.0
        edge15 = (r["wr15"] - BE_15) if np.isfinite(r["wr15"]) else 0.0
        edge25 = (r["wr25"] - BE_25) if np.isfinite(r["wr25"]) else 0.0
        if fdr_wr and consistent and (edge15 > 0.015 or edge25 > 0.015 or edge10 > 0.015) and edge_vs_rand > 0.01:
            verdicts.append("CANDIDATE(FDR<0.05)")
        elif fdr_wr and (edge15 < -0.015 or edge10 < -0.015):
            verdicts.append("INVERSE(FDR<0.05)")
        elif np.isfinite(q12) and q12 < 0.05 and consistent:
            verdicts.append("DRIFT_ONLY(no_WR_edge)" if r["t_h12"] > 0 else "INVERSE_DRIFT")
        elif abs(r["t_h12"]) >= 1.96 or (np.isfinite(r["z15"]) and abs(r["z15"]) >= 1.96):
            verdicts.append("SUSPECT_MT_FALSE_POS")
        else:
            verdicts.append("NOISE")

    P["ctrl_wr15"] = rand_wr15_col
    P["verdict"] = verdicts
    return P


def run(data_dir: str, markets: list[str], out_prefix: str) -> None:
    vix_path = str(resolve_vix(data_dir=data_dir))
    specs_15m_core = build_15m_core_specs()
    specs_pb_mr = build_pb_and_mr_specs()

    mkt_rows: list[dict] = []
    bkt_rows: list[dict] = []

    for mk in markets:
        df_5m = load_train_data(data_dir, mk)
        df_15m = resample_ohlcv(df_5m, rule="15min")
        assert df_15m.index.max() < pd.Timestamp(TRAIN_END, tz="UTC"), "Holdout leak on 15m!"
        print(f"[{mk}] 5m={len(df_5m):,} bars | 15m={len(df_15m):,} bars (up to {df_15m.index[-1].strftime('%Y-%m-%d %H:%M')})")

        for tf_name, df_tf, extra_specs in [
            ("5min", df_5m, []),
            ("15min", df_15m, specs_15m_core),
        ]:
            vix = load_train_vix(df_tf, vix_path)
            f = compute_tf_features(df_tf, vix)
            warm = np.zeros(len(df_tf), dtype=bool)
            warm[WARMUP_BARS:] = True
            add_random_controls(f, warm, seed=42)

            if tf_name == "15min":
                t_ref_on, _ = refined_signals(df_tf, vix=vix)
                t_ref_off, _ = refined_signals(df_tf, vix=None)
                t_ult_on, _ = ultimate_signals(df_tf, vix=vix)
                t_ult_off, _ = ultimate_signals(df_tf, vix=None)
                f["ref_vix_l"] = t_ref_on["sig"].to_numpy() == 1
                f["ref_vix_s"] = t_ref_on["sig"].to_numpy() == -1
                f["ref_off_l"] = t_ref_off["sig"].to_numpy() == 1
                f["ref_off_s"] = t_ref_off["sig"].to_numpy() == -1
                f["ult_vix_l"] = t_ult_on["sig"].to_numpy() == 1
                f["ult_vix_s"] = t_ult_on["sig"].to_numpy() == -1
                f["ult_off_l"] = t_ult_off["sig"].to_numpy() == 1
                f["ult_off_s"] = t_ult_off["sig"].to_numpy() == -1

            fwd = forward_returns_atr(f["close"], f["atr"], HORIZONS)

            for sp in extra_specs + specs_pb_mr:
                l_m, s_m = sp.make_sides(f)
                if sp.kind == "filter_lift":
                    assert sp.make_base is not None
                    bl, bs = sp.make_base(f)
                    ev_on = eval_slice(f, fwd, bl & l_m, bs & s_m, warm)
                    ev_off = eval_slice(f, fwd, bl & ~l_m, bs & ~s_m, warm)
                    row = dict(market=mk, timeframe=tf_name, feature=sp.name, group=sp.group, kind=sp.kind, **ev_on)
                    row["mu_off_h12"] = ev_off["mu_h12"]
                    row["se_off_h12"] = ev_off["se_h12"]
                    row["mu_diff_h12"] = ev_on["mu_h12"] - ev_off["mu_h12"]
                    row["se_diff_h12"] = float(np.hypot(ev_on["se_h12"], ev_off["se_h12"]))
                    row["n15_off"] = ev_off["n15"]
                    row["w15_off"] = ev_off["w15"]
                    mkt_rows.append(row)
                else:
                    ev = eval_slice(f, fwd, l_m, s_m, warm)
                    mkt_rows.append(dict(market=mk, timeframe=tf_name, feature=sp.name, group=sp.group, kind=sp.kind, **ev))

            if tf_name == "15min":
                bkt_rows.extend(eval_15m_buckets(mk, f, fwd, warm))

    df_mkt = pd.DataFrame(mkt_rows)
    df_pooled = pool_results(df_mkt)
    df_bkt = pd.DataFrame(bkt_rows)

    # Pool 15m buckets
    b_rows = []
    for (grp, bkt), g in df_bkt.groupby(["group", "bucket"], sort=False):
        r: dict = dict(group=grp, bucket=bkt, n_h12=int(g["n_h12"].sum()))
        mu = g["mu_h12"].to_numpy(dtype=float)
        se = g["se_h12"].to_numpy(dtype=float)
        ok = np.isfinite(mu) & np.isfinite(se) & (se > 0)
        if ok.any():
            w = 1.0 / (se[ok] ** 2)
            r["mu_h12"] = float(np.sum(w * mu[ok]) / np.sum(w))
            r["t_h12"] = r["mu_h12"] / float(np.sqrt(1.0 / np.sum(w)))
        else:
            r["mu_h12"] = r["t_h12"] = np.nan
        for k_lbl, be in (("10", BE_10), ("15", BE_15), ("25", BE_25)):
            nt, wt = int(g[f"n{k_lbl}"].sum()), int(g[f"w{k_lbl}"].sum())
            if nt > 0:
                wr = wt / nt
                se_k = float(np.sqrt(be * (1.0 - be) / nt))
                r[f"n{k_lbl}"], r[f"wr{k_lbl}"], r[f"se{k_lbl}"], r[f"z{k_lbl}"] = nt, wr, se_k, (wr - be) / se_k
            else:
                r[f"n{k_lbl}"] = 0
                r[f"wr{k_lbl}"] = r[f"se{k_lbl}"] = r[f"z{k_lbl}"] = np.nan
        b_rows.append(r)
    df_bkt_pooled = pd.DataFrame(b_rows)

    df_mkt.to_csv(f"{out_prefix}_per_market_results.csv", index=False)
    df_pooled.to_csv(f"{out_prefix}_pooled_results.csv", index=False)
    df_bkt_pooled.to_csv(f"{out_prefix}_15m_buckets_results.csv", index=False)

    # --- Print Console Summaries ---
    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 30)

    def show_table(sub: pd.DataFrame, title: str, cols: list[str]) -> None:
        print("\n" + "=" * 120)
        print(title)
        print("=" * 120)
        fmt = sub[cols].copy()
        for c_ in ("mu_h3", "mu_h6", "mu_h12", "mu_h24", "mu_diff_h12"):
            if c_ in fmt:
                fmt[c_] = fmt[c_].map(lambda x: f"{x:+.4f}" if np.isfinite(x) else "   nan")
        for c_ in ("t_h12", "t_h24", "t_diff_h12", "z10", "z15", "z25", "z15_lift"):
            if c_ in fmt:
                fmt[c_] = fmt[c_].map(lambda x: f"{x:+.2f}" if np.isfinite(x) else " nan")
        for c_ in ("wr10", "wr15", "se15", "wr25", "se25", "ctrl_wr15", "wr15_off"):
            if c_ in fmt:
                fmt[c_] = fmt[c_].map(lambda x: f"{100*x:5.1f}%" if np.isfinite(x) else "  nan")
        if "wr15_lift" in fmt:
            fmt["wr15_lift"] = fmt["wr15_lift"].map(lambda x: f"{100*x:+5.1f}%" if np.isfinite(x) else "  nan")
        for c_ in ("q_h12", "q10", "q15", "q15_lift"):
            if c_ in fmt:
                fmt[c_] = fmt[c_].map(lambda x: f"{x:.3g}" if np.isfinite(x) else "nan")
        print(fmt.to_string(index=False))

    cols_main = [
        "timeframe", "feature", "n_h12", "mu_h3", "mu_h12", "t_h12", "pos_mkts_h12",
        "n10", "wr10", "z10", "n15", "wr15", "se15", "z15", "ctrl_wr15",
        "n25", "wr25", "z25", "q15", "verdict",
    ]
    show_table(
        df_pooled[(df_pooled["timeframe"] == "15min") & (df_pooled["kind"] != "filter_lift") & (df_pooled["group"].str.startswith("15m_"))],
        "15m QSS FEATURES & MODELS (POOLED 9 MARKETS, TRAIN 2024-2025)",
        cols_main,
    )
    show_table(
        df_pooled[(df_pooled["timeframe"] == "15min") & (df_pooled["kind"] == "filter_lift")],
        "15m FILTER LIFTS ON TRIGGERS (ON vs OFF among ltrig/strig)",
        ["feature", "n_h12", "mu_h12", "mu_diff_h12", "t_diff_h12", "n15", "wr15", "wr15_off", "wr15_lift", "z15_lift", "q15_lift", "verdict"],
    )
    show_table(
        df_pooled[df_pooled["group"].isin(["pullback", "control"])],
        "PULLBACK-IN-TREND TRIGGERS (5m & 15m) vs MATCHED RANDOM CONTROLS (BE: 50.0% @1R, 40.0% @1.5R, 28.6% @2.5R)",
        cols_main,
    )
    show_table(
        df_pooled[df_pooled["group"].isin(["mean_rev", "control"])],
        "MEAN-REVERSION / FADE TRIGGERS (5m & 15m) vs MATCHED RANDOM CONTROLS (BE: 50.0% @1R, 40.0% @1.5R, 28.6% @2.5R)",
        cols_main,
    )

    print("\n" + "=" * 120)
    print("15m DISTANCE / REGIME BUCKETS ON TRIGGERS")
    print("=" * 120)
    bf = df_bkt_pooled.copy()
    bf["mu_h12"] = bf["mu_h12"].map(lambda x: f"{x:+.4f}" if np.isfinite(x) else "nan")
    bf["t_h12"] = bf["t_h12"].map(lambda x: f"{x:+.2f}" if np.isfinite(x) else "nan")
    for c_ in ("wr10", "wr15", "se15", "wr25"):
        bf[c_] = bf[c_].map(lambda x: f"{100*x:5.1f}%" if np.isfinite(x) else "nan")
    for c_ in ("z10", "z15", "z25"):
        bf[c_] = bf[c_].map(lambda x: f"{x:+.2f}" if np.isfinite(x) else "nan")
    print(bf[["group", "bucket", "n_h12", "mu_h12", "t_h12", "n10", "wr10", "n15", "wr15", "se15", "z15", "n25", "wr25", "z25"]].to_string(index=False))


def main() -> None:
    parser = argparse.ArgumentParser(description="QSS 15m, Pullback-in-Trend, and Mean-Reversion Audit (TRAIN only).")
    parser.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR))
    parser.add_argument("--markets", nargs="+", default=list(ALL_MARKETS), choices=list(ALL_MARKETS))
    parser.add_argument("--out-prefix", default="/Users/jayshields/qss-algo/tf_mr_audit")
    args = parser.parse_args()
    run(args.data_dir, args.markets, args.out_prefix)


if __name__ == "__main__":
    main()
