"""
QSS Feature Audit (strictly on 2024-01-01 to 2025-12-31 TRAIN split).

Evaluates every individual signal/score component, sub-filter, regime/VIX/session
condition, and composite score bucket in QSS Refined and QSS Ultimate across all 9
instruments (US30, SPX500, NAS100, DAX, XAUUSD, XAGUSD, USDJPY, GBPUSD, BTCUSD).

Methodology & Statistical Rigor:
1. Strict TRAIN isolation: all data (instrument bars and VIX) are sliced to
   [2024-01-01, 2026-01-01) BEFORE computing any indicator, forward return, or trade.
   The 2026 holdout is NEVER loaded into analysis.
2. Safe ATR/range floor: uses a scale-invariant epsilon derived from median price
   so FX pairs (GBPUSD ~1.25, 5m ATR ~0.0005) are never distorted by fixed 0.01 floors.
3. Forward returns: signed forward return in ATR units over horizons h in {3, 6, 12, 24}
   bars (15m, 30m, 1h, 2h), reported with Newey-West (HAC, maxlags=h) standard errors
   and t-statistics to account for overlapping horizon autocorrelation.
4. Bucketed trade win rates: evaluated at 1.5R (break-even 40.0%) and 2.5R (break-even
   28.6%) using a 2.0 ATR stop and conservative intra-bar SL-first tie-breaking.
   Trades are de-clustered sequentially (non-overlapping per feature/target) so count
   `n` and binomial standard error `SE` are not inflated by overlapping bars.
5. Multiple-testing control: Benjamini-Hochberg FDR q-values and Bonferroni thresholds
   across all audited features, plus per-market sign consistency and honest noise flags.

Usage:
    /Users/jayshields/qss-algo/.venv/bin/python feature_audit.py
    /Users/jayshields/qss-algo/.venv/bin/python feature_audit.py --markets US30 GBPUSD BTCUSD
"""

from __future__ import annotations

import argparse
import os
from dataclasses import dataclass
from typing import Callable

import numpy as np
import pandas as pd

from qss_backtest import (
    ALL_MARKETS,
    DEFAULT_DATA_DIR,
    crossover,
    crossunder,
    dmi,
    ema,
    htf_trend,
    load,
    percentrank,
    refined_signals,
    resolve_dataset,
    resolve_vix,
    rma,
    split_train_holdout,
    squeeze_parts,
    true_range,
    ultimate_signals,
    vwap_daily,
)

TRAIN_START = "2024-01-01"
TRAIN_END = "2026-01-01"  # exclusive upper bound -> 2024-01-01 through 2025-12-31
WARMUP_BARS = 120
HORIZONS = (3, 6, 12, 24)  # 15m, 30m, 1h, 2h on 5m chart
STOP_ATR = 2.0
BE_15 = 1.0 / (1.0 + 1.5)  # 0.4000
BE_25 = 1.0 / (1.0 + 2.5)  # 0.285714...


def load_train_data(data_dir: str, market: str) -> pd.DataFrame:
    """Load 5m data for `market` and strictly slice to TRAIN [2024-01-01, 2026-01-01)."""
    path = resolve_dataset(market, data_dir=data_dir)
    df = load(path)
    train_df, _ = split_train_holdout(df)
    assert len(train_df) > WARMUP_BARS + 50, f"{market}: insufficient train rows ({len(train_df)})"
    assert train_df.index.max() < pd.Timestamp(TRAIN_END, tz="UTC"), "Holdout leak detected!"
    return train_df


def load_train_vix(df: pd.DataFrame, vix_path: str, ma_len: int = 10, slope_len: int = 3) -> dict[str, np.ndarray]:
    """Build daily VIX flags using strictly < 2026-01-01 VIX and prior-day close (no look-ahead)."""
    v = pd.read_csv(vix_path)
    v["DATE"] = pd.to_datetime(v["DATE"], format="%m/%d/%Y").astype("datetime64[ns]")
    v = v[v["DATE"] < pd.Timestamp(TRAIN_END)].sort_values("DATE").set_index("DATE")["CLOSE"]
    ma = v.rolling(ma_len).mean()
    dl = v - v.shift(slope_len)
    d = pd.DataFrame({"close": v, "ma": ma, "delta": dl}).reset_index()
    ny = df.index.tz_convert("America/New_York")
    key = pd.DataFrame({"t": df.index, "day": pd.to_datetime(ny.date).astype("datetime64[ns]")})
    m = pd.merge_asof(
        key.sort_values("day"),
        d,
        left_on="day",
        right_on="DATE",
        direction="backward",
        allow_exact_matches=False,
    ).sort_values("t")
    return {
        "rising": ((m["close"] > m["ma"]) & (m["delta"] > 0)).fillna(False).to_numpy(dtype=bool),
        "falling": ((m["close"] < m["ma"]) & (m["delta"] < 0)).fillna(False).to_numpy(dtype=bool),
        "danger": (m["close"] > m["ma"]).fillna(False).to_numpy(dtype=bool),
    }


def in_ny_window(idx: pd.DatetimeIndex, start_hhmm: int, end_hhmm: int) -> np.ndarray:
    """Boolean mask for bar open times inside [start_hhmm, end_hhmm) in America/New_York."""
    ny = idx.tz_convert("America/New_York")
    hm = ny.hour * 100 + ny.minute
    return np.asarray((hm >= start_hhmm) & (hm < end_hhmm), dtype=bool)


def compute_all_features(df: pd.DataFrame, vix: dict[str, np.ndarray]) -> dict[str, np.ndarray]:
    """Compute every signal, score, sub-filter, and regime array from Refined & Ultimate."""
    c, o, h, l = df["close"], df["open"], df["high"], df["low"]
    eps = max(float(c.median()) * 1e-7, 1e-9)

    ef = ema(c, 10)
    es = ema(c, 20)
    atr = rma(true_range(df), 14)
    atr_s = atr.clip(lower=eps)
    vw_hlc3 = vwap_daily(df, (h + l + c) / 3.0)
    vw_close = vwap_daily(df, c)
    hu, hd = htf_trend(df, "30min", 10, 20)

    slope = ((es - es.shift(5)) / atr_s).fillna(0.0)
    spread = (ef - es).abs() / atr_s

    basis, bb_up, bb_dn, kc_up, kc_dn = squeeze_parts(df, 20, 2.0, 1.5)
    in_sq = (bb_up < kc_up) & (bb_dn > kc_dn)
    sq_recent = in_sq.shift(1).fillna(False).astype(float).rolling(8, min_periods=1).max() > 0
    bb_x_up = crossover(c, bb_up)
    bb_x_dn = crossunder(c, bb_dn)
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
    conv_ult = bf > 0.50
    ultra = rvol >= 3.0
    lq = (cl >= 0.62) & (uw <= 0.45) & conv_ref
    sq_ = (cl <= 0.38) & (lw <= 0.45) & conv_ref

    _, _, adx = dmi(df, 14, 14)
    rank = percentrank(atr, 100)

    ema_up = (ef > es).to_numpy(dtype=bool)
    ema_dn = (ef < es).to_numpy(dtype=bool)
    hu_a = hu.to_numpy(dtype=bool)
    hd_a = hd.to_numpy(dtype=bool)
    slope_up = (slope >= 0.05).to_numpy(dtype=bool)
    slope_dn = (slope <= -0.05).to_numpy(dtype=bool)
    spread_ok = (spread >= 0.05).to_numpy(dtype=bool)
    adx_trend = (adx >= 18.0).to_numpy(dtype=bool)

    tru = ema_up & hu_a & slope_up & spread_ok & adx_trend
    trd = ema_dn & hd_a & slope_dn & spread_ok & adx_trend
    in_sq_a = in_sq.to_numpy(dtype=bool)
    low_rank = (rank <= 20.0).to_numpy(dtype=bool)
    comp = in_sq_a | low_rank
    hv = (rank >= 85.0).to_numpy(dtype=bool)
    chop = ((adx <= 14.0) & (slope.abs() < 0.05)).to_numpy(dtype=bool)

    dfast = (c - ef) / atr_s
    dvw = (c - vw_hlc3) / atr_s
    rng_atr = rng / atr_s
    ext_l = ((dfast > 3.5) | (dvw > 4.0)).to_numpy(dtype=bool)
    ext_s = ((dfast < -3.5) | (dvw < -4.0)).to_numpy(dtype=bool)
    ext_fast_l = (dfast > 3.5).to_numpy(dtype=bool)
    ext_fast_s = (dfast < -3.5).to_numpy(dtype=bool)
    clx_l = ((rng_atr >= 2.2) & (uw > 0.45)).to_numpy(dtype=bool)
    clx_s = ((rng_atr >= 2.2) & (lw > 0.45)).to_numpy(dtype=bool)

    sl_l = np.minimum(c - atr * 2.0, np.minimum(es, vw_hlc3))
    sl_s = np.maximum(c + atr * 2.0, np.maximum(es, vw_hlc3))
    rl = (c - sl_l) / atr_s
    rs = (sl_s - c) / atr_s
    ok_l = ((rl >= 0.60) & (rl <= 2.80)).to_numpy(dtype=bool)
    ok_s = ((rs >= 0.60) & (rs <= 2.80)).to_numpy(dtype=bool)

    up_bar = (c > o).to_numpy(dtype=bool)
    dn_bar = (c < o).to_numpy(dtype=bool)
    lbo = ((c > h.shift(1)) & (c > basis) & (c > o)).to_numpy(dtype=bool)
    sbo = ((c < l.shift(1)) & (c < basis) & (c < o)).to_numpy(dtype=bool)
    lrc = ((ef > es) & (c > ef) & (l <= ef) & (c > o)).to_numpy(dtype=bool)
    src = ((ef < es) & (c < ef) & (h >= ef) & (c < o)).to_numpy(dtype=bool)
    bb_cont_l = ((c > basis) & (c > c.shift(1))).to_numpy(dtype=bool)
    bb_cont_s = ((c < basis) & (c < c.shift(1))).to_numpy(dtype=bool)

    lsf_a = lsf.to_numpy(dtype=bool)
    ssf_a = ssf.to_numpy(dtype=bool)
    ltrig = lsf_a | lbo | lrc
    strig = ssf_a | sbo | src

    # Sub-scores (QSS Refined)
    vw_l = (c > vw_hlc3).to_numpy(dtype=bool)
    vw_s = (c < vw_hlc3).to_numpy(dtype=bool)
    vw_c_l = (c > vw_close).to_numpy(dtype=bool)
    vw_c_s = (c < vw_close).to_numpy(dtype=bool)
    rvol_a = rvol.to_numpy(dtype=float)
    hi_vol = rvol_a >= 1.5
    ultra_a = ultra.to_numpy(dtype=bool)
    lq_a = lq.to_numpy(dtype=bool)
    sq_a = sq_.to_numpy(dtype=bool)
    conv_ref_a = conv_ref.to_numpy(dtype=bool)
    conv_ult_a = conv_ult.to_numpy(dtype=bool)

    f = lambda m, a: np.where(m, a, 0.0)
    tl = f(ema_up, 0.25) + f(vw_l, 0.20) + f(hu_a, 0.30) + f(slope_up, 0.15) + f(spread_ok & ema_up, 0.10)
    ts = f(ema_dn, 0.25) + f(vw_s, 0.20) + f(hd_a, 0.30) + f(slope_dn, 0.15) + f(spread_ok & ema_dn, 0.10)
    ml = f(lsf_a, 0.45) + f(lrc, 0.20) + f(lbo, 0.20) + f(bb_cont_l, 0.15)
    ms = f(ssf_a, 0.45) + f(src, 0.20) + f(sbo, 0.20) + f(bb_cont_s, 0.15)
    vl = f(hi_vol, 0.35) + f(hi_vol & conv_ref_a & up_bar, 0.35) + f(ultra_a & up_bar & lq_a & ~ext_l, 0.20) + f((rvol_a >= 1.0) & up_bar, 0.10)
    vs = f(hi_vol, 0.35) + f(hi_vol & conv_ref_a & dn_bar, 0.35) + f(ultra_a & dn_bar & sq_a & ~ext_s, 0.20) + f((rvol_a >= 1.0) & dn_bar, 0.10)

    dirl = np.where(tru, 0.50, np.where(ema_up & hu_a, 0.35, np.where(chop, 0.05, 0.15)))
    dirs = np.where(trd, 0.50, np.where(ema_dn & hd_a, 0.35, np.where(chop, 0.05, 0.15)))
    voll = np.where(comp, np.where(lsf_a, 0.25, 0.10), np.where(hv, 0.12, 0.22))
    vols = np.where(comp, np.where(ssf_a, 0.25, 0.10), np.where(hv, 0.12, 0.22))
    vr, vf, vd = vix["rising"], vix["falling"], vix["danger"]
    il = np.where(vf, 0.25, np.where(vr, 0.05, 0.15))
    is_ = np.where(vr, 0.23, np.where(vf, 0.10, 0.15))
    rgl = dirl + voll + il
    rgs = dirs + vols + is_

    kl = f(ok_l, 0.45) + f(~ext_l, 0.35) + f(~clx_l, 0.20)
    ks = f(ok_s, 0.45) + f(~ext_s, 0.35) + f(~clx_s, 0.20)

    conf_l = 0.30 * tl + 0.25 * ml + 0.20 * vl + 0.15 * rgl + 0.10 * kl
    conf_s = 0.30 * ts + 0.25 * ms + 0.20 * vs + 0.15 * rgs + 0.10 * ks
    conf_l_novix = 0.30 * tl + 0.25 * ml + 0.20 * vl + 0.15 * (dirl + voll + 0.25) + 0.10 * kl
    conf_s_novix = 0.30 * ts + 0.25 * ms + 0.20 * vs + 0.15 * (dirs + vols + 0.25) + 0.10 * ks

    # QSS Ultimate raw scores
    ult_l = (
        f(ema_up, 1.5)
        + f(vw_c_l, 1.5)
        + f(hu_a, 2.0)
        + f(in_sq_a, 1.5)
        + f(bb_x_up.to_numpy(dtype=bool), 3.5)
        + f((rvol_a > 1.5) & conv_ult_a & up_bar, 2.0)
        + f((rvol_a > 3.0) & up_bar, 1.5)
        - f(ext_fast_l, 7.0)
    )
    ult_s = (
        f(ema_dn, 1.5)
        + f(vw_c_s, 1.5)
        + f(~hu_a, 2.0)
        + f(in_sq_a, 1.5)
        + f((rvol_a > 1.5) & conv_ult_a & dn_bar, 2.0)
        + f((rvol_a > 3.0) & dn_bar, 1.5)
        - f(ext_fast_s, 7.0)
    )
    ult_l_vix = ult_l - f(vd, 2.5)
    ult_s_vix = ult_s - f(vd, 2.5)

    ny_2h = in_ny_window(df.index, 930, 1130)
    asia_2h = in_ny_window(df.index, 1900, 2100)
    london = in_ny_window(df.index, 300, 800)

    return dict(
        close=c.to_numpy(dtype=float),
        high=h.to_numpy(dtype=float),
        low=l.to_numpy(dtype=float),
        atr=atr_s.to_numpy(dtype=float),
        up_bar=up_bar,
        dn_bar=dn_bar,
        # Trend
        ema_up=ema_up,
        ema_dn=ema_dn,
        vw_l=vw_l,
        vw_s=vw_s,
        vw_c_l=vw_c_l,
        vw_c_s=vw_c_s,
        hu=hu_a,
        hd=hd_a,
        slope_up=slope_up,
        slope_dn=slope_dn,
        spread_ok=spread_ok,
        adx_trend=adx_trend,
        tru=tru,
        trd=trd,
        # Momentum / Triggers
        in_sq=in_sq_a,
        bb_x_up=bb_x_up.to_numpy(dtype=bool),
        bb_x_dn=bb_x_dn.to_numpy(dtype=bool),
        lsf=lsf_a,
        ssf=ssf_a,
        lrc=lrc,
        src=src,
        lbo=lbo,
        sbo=sbo,
        bb_cont_l=bb_cont_l,
        bb_cont_s=bb_cont_s,
        ltrig=ltrig,
        strig=strig,
        # Volume / Candle quality / Extension
        rvol=rvol_a,
        hi_vol=hi_vol,
        ultra=ultra_a,
        conv_ref=conv_ref_a,
        conv_ult=conv_ult_a,
        cl_long=(cl >= 0.62).to_numpy(dtype=bool),
        cl_short=(cl <= 0.38).to_numpy(dtype=bool),
        uw_ok=(uw <= 0.45).to_numpy(dtype=bool),
        lw_ok=(lw <= 0.45).to_numpy(dtype=bool),
        lq=lq_a,
        sq_=sq_a,
        ext_l=ext_l,
        ext_s=ext_s,
        ext_fast_l=ext_fast_l,
        ext_fast_s=ext_fast_s,
        clx_l=clx_l,
        clx_s=clx_s,
        ok_l=ok_l,
        ok_s=ok_s,
        # Regime / VIX / Session
        comp=comp,
        low_rank=low_rank,
        hv=hv,
        chop=chop,
        vix_rising=vr,
        vix_falling=vf,
        vix_danger=vd,
        ny_2h=ny_2h,
        asia_2h=asia_2h,
        first_2h=(ny_2h | asia_2h),
        london=london,
        # Continuous / scores
        adx=adx.to_numpy(dtype=float),
        rank=rank.to_numpy(dtype=float),
        dfast=dfast.to_numpy(dtype=float),
        bf=bf.to_numpy(dtype=float),
        tl=tl,
        ts=ts,
        ml=ml,
        ms=ms,
        vl=vl,
        vs=vs,
        rgl=rgl,
        rgs=rgs,
        kl=kl,
        ks=ks,
        conf_l=conf_l,
        conf_s=conf_s,
        conf_l_novix=conf_l_novix,
        conf_s_novix=conf_s_novix,
        ult_l=ult_l,
        ult_s=ult_s,
        ult_l_vix=ult_l_vix,
        ult_s_vix=ult_s_vix,
    )


def forward_returns_atr(close: np.ndarray, atr: np.ndarray, horizons: tuple[int, ...]) -> dict[int, np.ndarray]:
    """Unsigned forward return (close[t+h] - close[t]) / atr[t] for each horizon h."""
    out = {}
    n = len(close)
    for h in horizons:
        r = np.full(n, np.nan, dtype=float)
        r[: n - h] = (close[h:] - close[: n - h]) / atr[: n - h]
        out[h] = r
    return out


def hac_mean_stats(signed_ret: np.ndarray, mask: np.ndarray, maxlags: int) -> tuple[int, float, float, float]:
    """
    Compute (n, mean, se_hac, t_hac) of `signed_ret[mask]` using a Bartlett
    Newey-West kernel with `maxlags` over the bar-time grid.
    """
    valid = mask & np.isfinite(signed_ret)
    n = int(valid.sum())
    if n < 10:
        return n, np.nan, np.nan, np.nan
    mu = float(np.mean(signed_ret[valid]))
    e_full = np.where(valid, signed_ret - mu, 0.0)
    var_sum = float(np.dot(e_full, e_full))
    for d in range(1, maxlags + 1):
        w = 1.0 - d / (maxlags + 1.0)
        var_sum += 2.0 * w * float(np.dot(e_full[:-d], e_full[d:]))
    # Fallback floor at naive sample variance / 1 if numerical rounding dips negative
    if var_sum <= 0.0:
        var_sum = float(np.dot(e_full, e_full))
    se = float(np.sqrt(var_sum)) / n
    t_stat = mu / se if se > 0 else np.nan
    return n, mu, se, t_stat


def sequential_win_rate(
    close: np.ndarray,
    high: np.ndarray,
    low: np.ndarray,
    atr: np.ndarray,
    side_arr: np.ndarray,
    k_tp: float,
    stop_atr: float = STOP_ATR,
) -> tuple[int, int, float, float]:
    """
    Evaluate non-overlapping sequential trades at target `k_tp * R` with `stop_atr * ATR` stop.
    `side_arr`: int8 array (+1 long, -1 short, 0 no signal), already masked for warmup.
    Conservative SL-first tie-breaking when both SL and TP hit on the same bar.
    Returns (n_trades, n_wins, win_rate, se_vs_be).
    """
    n_bars = len(close)
    idx = np.flatnonzero(side_arr != 0)
    wins = 0
    total = 0
    next_free = 0
    be = 1.0 / (1.0 + k_tp)
    chunk = 512

    for i in idx:
        if i < next_free or i >= n_bars - 1:
            continue
        side = int(side_arr[i])
        e = close[i]
        r_dist = stop_atr * atr[i]
        if not np.isfinite(r_dist) or r_dist <= 0.0:
            continue
        sl = e - side * r_dist
        tp = e + side * k_tp * r_dist

        # Scan forward in chunks for speed, finding exact first SL and first TP
        i_sl = -1
        i_tp = -1
        pos = i + 1
        while pos < n_bars:
            end = min(pos + chunk, n_bars)
            if side == 1:
                sl_m = low[pos:end] <= sl
                tp_m = high[pos:end] >= tp
            else:
                sl_m = high[pos:end] >= sl
                tp_m = low[pos:end] <= tp
            if i_sl == -1 and sl_m.any():
                i_sl = pos + int(np.argmax(sl_m))
            if i_tp == -1 and tp_m.any():
                i_tp = pos + int(np.argmax(tp_m))
            if i_sl != -1 or i_tp != -1:
                break
            pos = end

        if i_sl == -1 and i_tp == -1:
            continue  # unresolved before end of TRAIN split -> do not peek into 2026

        if i_tp != -1 and (i_sl == -1 or i_tp < i_sl):
            wins += 1
            exit_bar = i_tp
        else:
            exit_bar = i_sl
        total += 1
        next_free = exit_bar + 1

    if total == 0:
        return 0, 0, np.nan, np.nan
    wr = wins / total
    se_be = float(np.sqrt(be * (1.0 - be) / total))
    return total, wins, wr, se_be


@dataclass(frozen=True)
class FeatureSpec:
    name: str
    category: str
    kind: str  # "directional", "undirected_raw", "filter_lift"
    make_sides: Callable[[dict[str, np.ndarray]], tuple[np.ndarray, np.ndarray]]
    # For filter_lift, optional baseline condition (long_base, short_base)
    make_base: Callable[[dict[str, np.ndarray]], tuple[np.ndarray, np.ndarray]] | None = None


def build_feature_specs() -> list[FeatureSpec]:
    """Return all directional features, sub-filters, regime/VIX/session, and score tests."""
    specs: list[FeatureSpec] = [
        # --- 1. TREND TERMS ---
        FeatureSpec("trend:EMA10>EMA20", "trend", "directional", lambda f: (f["ema_up"], f["ema_dn"])),
        FeatureSpec("trend:close>VWAP(hlc3)", "trend", "directional", lambda f: (f["vw_l"], f["vw_s"])),
        FeatureSpec("trend:close>VWAP(close)", "trend", "directional", lambda f: (f["vw_c_l"], f["vw_c_s"])),
        FeatureSpec("trend:HTF_30m", "trend", "directional", lambda f: (f["hu"], f["hd"])),
        FeatureSpec("trend:EMA_slope>=0.05", "trend", "directional", lambda f: (f["slope_up"], f["slope_dn"])),
        FeatureSpec(
            "trend:EMA_spread>=0.05",
            "trend",
            "directional",
            lambda f: (f["spread_ok"] & f["ema_up"], f["spread_ok"] & f["ema_dn"]),
        ),
        FeatureSpec(
            "trend:ADX>=18_with_EMA",
            "trend",
            "directional",
            lambda f: (f["adx_trend"] & f["ema_up"], f["adx_trend"] & f["ema_dn"]),
        ),
        FeatureSpec("trend:full_regime_up_dn", "trend", "directional", lambda f: (f["tru"], f["trd"])),
        # --- 2. MOMENTUM / TRIGGER TERMS ---
        FeatureSpec("mom:squeeze_fire(lsf/ssf)", "momentum", "directional", lambda f: (f["lsf"], f["ssf"])),
        FeatureSpec("mom:BB_breakout(x_up/dn)", "momentum", "directional", lambda f: (f["bb_x_up"], f["bb_x_dn"])),
        FeatureSpec("mom:EMA_reclaim(lrc/src)", "momentum", "directional", lambda f: (f["lrc"], f["src"])),
        FeatureSpec("mom:breakout(lbo/sbo)", "momentum", "directional", lambda f: (f["lbo"], f["sbo"])),
        FeatureSpec("mom:BB_cont(c>basis&c>c1)", "momentum", "directional", lambda f: (f["bb_cont_l"], f["bb_cont_s"])),
        FeatureSpec("mom:any_trigger(ltrig/strig)", "momentum", "directional", lambda f: (f["ltrig"], f["strig"])),
        FeatureSpec(
            "mom:in_squeeze+EMA_dir",
            "momentum",
            "directional",
            lambda f: (f["in_sq"] & f["ema_up"], f["in_sq"] & f["ema_dn"]),
        ),
        FeatureSpec(
            "mom:in_squeeze+bar_dir",
            "momentum",
            "directional",
            lambda f: (f["in_sq"] & f["up_bar"], f["in_sq"] & f["dn_bar"]),
        ),
        # --- 3. VOLUME & CANDLE QUALITY TERMS ---
        FeatureSpec(
            "vol:RVOL>=1.5+bar_dir",
            "volume",
            "directional",
            lambda f: (f["hi_vol"] & f["up_bar"], f["hi_vol"] & f["dn_bar"]),
        ),
        FeatureSpec(
            "vol:RVOL>=1.5+conv30+bar",
            "volume",
            "directional",
            lambda f: (f["hi_vol"] & f["conv_ref"] & f["up_bar"], f["hi_vol"] & f["conv_ref"] & f["dn_bar"]),
        ),
        FeatureSpec(
            "vol:RVOL>1.5+conv50+bar(Ult)",
            "volume",
            "directional",
            lambda f: ((f["rvol"] > 1.5) & f["conv_ult"] & f["up_bar"], (f["rvol"] > 1.5) & f["conv_ult"] & f["dn_bar"]),
        ),
        FeatureSpec(
            "vol:ultra_RVOL>=3.0+bar",
            "volume",
            "directional",
            lambda f: (f["ultra"] & f["up_bar"], f["ultra"] & f["dn_bar"]),
        ),
        FeatureSpec(
            "vol:ultra+candleQ+~ext",
            "volume",
            "directional",
            lambda f: (f["ultra"] & f["up_bar"] & f["lq"] & ~f["ext_l"], f["ultra"] & f["dn_bar"] & f["sq_"] & ~f["ext_s"]),
        ),
        FeatureSpec("candle:quality(lq/sq)", "candle", "directional", lambda f: (f["lq"], f["sq_"])),
        FeatureSpec(
            "candle:body>=0.30+bar",
            "candle",
            "directional",
            lambda f: (f["conv_ref"] & f["up_bar"], f["conv_ref"] & f["dn_bar"]),
        ),
        FeatureSpec(
            "candle:close_loc>=0.62",
            "candle",
            "directional",
            lambda f: (f["cl_long"] & f["up_bar"], f["cl_short"] & f["dn_bar"]),
        ),
        FeatureSpec(
            "candle:extended(ext_l/s)",
            "risk_ext",
            "directional",
            lambda f: (f["ext_l"], f["ext_s"]),
        ),
        FeatureSpec(
            "candle:climax(clx_l/s)",
            "risk_ext",
            "directional",
            lambda f: (f["clx_l"], f["clx_s"]),
        ),
        # --- 4. FILTER LIFT ON TRIGGERS (filter ON vs OFF among ltrig/strig) ---
        FeatureSpec(
            "lift_on_trig:RVOL>=1.5",
            "filter_lift",
            "filter_lift",
            lambda f: (f["hi_vol"], f["hi_vol"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "lift_on_trig:ultra_RVOL>=3",
            "filter_lift",
            "filter_lift",
            lambda f: (f["ultra"], f["ultra"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "lift_on_trig:candle_qual",
            "filter_lift",
            "filter_lift",
            lambda f: (f["lq"], f["sq_"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "lift_on_trig:~extended",
            "filter_lift",
            "filter_lift",
            lambda f: (~f["ext_l"], ~f["ext_s"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "lift_on_trig:~climax",
            "filter_lift",
            "filter_lift",
            lambda f: (~f["clx_l"], ~f["clx_s"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "lift_on_trig:stop_ok[0.6,2.8]",
            "filter_lift",
            "filter_lift",
            lambda f: (f["ok_l"], f["ok_s"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "lift_on_trig:in_squeeze",
            "filter_lift",
            "filter_lift",
            lambda f: (f["in_sq"], f["in_sq"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        # --- 5. REGIME, VIX & SESSION FILTERS (lift on triggers + EMA dir) ---
        FeatureSpec(
            "regime_trig:compression",
            "regime",
            "filter_lift",
            lambda f: (f["comp"], f["comp"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "regime_trig:high_vol>=85%",
            "regime",
            "filter_lift",
            lambda f: (f["hv"], f["hv"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "regime_trig:chop(ADX<=14)",
            "regime",
            "filter_lift",
            lambda f: (f["chop"], f["chop"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "regime_trig:trend_regime",
            "regime",
            "filter_lift",
            lambda f: (f["tru"], f["trd"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "vix_trig:vix_rising",
            "vix",
            "filter_lift",
            lambda f: (f["vix_rising"], f["vix_rising"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "vix_trig:vix_falling",
            "vix",
            "filter_lift",
            lambda f: (f["vix_falling"], f["vix_falling"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "vix_trig:vix_danger",
            "vix",
            "filter_lift",
            lambda f: (f["vix_danger"], f["vix_danger"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        # Asymmetric VIX tests: Long-only vs Short-only on triggers
        FeatureSpec(
            "vix_long_only:vix_rising",
            "vix",
            "filter_lift",
            lambda f: (f["vix_rising"], np.zeros_like(f["vix_rising"])),
            lambda f: (f["ltrig"], np.zeros_like(f["ltrig"])),
        ),
        FeatureSpec(
            "vix_short_only:vix_rising",
            "vix",
            "filter_lift",
            lambda f: (np.zeros_like(f["vix_rising"]), f["vix_rising"]),
            lambda f: (np.zeros_like(f["strig"]), f["strig"]),
        ),
        FeatureSpec(
            "vix_long_only:vix_falling",
            "vix",
            "filter_lift",
            lambda f: (f["vix_falling"], np.zeros_like(f["vix_falling"])),
            lambda f: (f["ltrig"], np.zeros_like(f["ltrig"])),
        ),
        FeatureSpec(
            "vix_raw_drift:rising_vs_all",
            "vix",
            "undirected_raw",
            lambda f: (f["vix_rising"], np.zeros_like(f["vix_rising"])),
        ),
        FeatureSpec(
            "vix_raw_drift:falling_vs_all",
            "vix",
            "undirected_raw",
            lambda f: (f["vix_falling"], np.zeros_like(f["vix_falling"])),
        ),
        # Session windows on triggers and with RVOL >= 1.5
        FeatureSpec(
            "session_trig:NY_930_1130",
            "session",
            "filter_lift",
            lambda f: (f["ny_2h"], f["ny_2h"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "session_trig:Asia_1900_2100",
            "session",
            "filter_lift",
            lambda f: (f["asia_2h"], f["asia_2h"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "session_trig:First2h_NY_Asia",
            "session",
            "filter_lift",
            lambda f: (f["first_2h"], f["first_2h"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "session_trig:London_0300_0800",
            "session",
            "filter_lift",
            lambda f: (f["london"], f["london"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        FeatureSpec(
            "session_trig:First2h+RVOL>=1.5",
            "session",
            "filter_lift",
            lambda f: (f["first_2h"] & f["hi_vol"], f["first_2h"] & f["hi_vol"]),
            lambda f: (f["ltrig"], f["strig"]),
        ),
        # --- 6. FULL COMPOSITE MODELS (reference) ---
        FeatureSpec("model:Refined_full(VIXon)", "model", "directional", lambda f: (f["ref_sig_l"], f["ref_sig_s"])),
        FeatureSpec("model:Ultimate_full(VIXon)", "model", "directional", lambda f: (f["ult_sig_l"], f["ult_sig_s"])),
    ]
    return specs


def bh_fdr(p_values: np.ndarray) -> np.ndarray:
    """Benjamini-Hochberg adjusted q-values (ignoring NaNs)."""
    q = np.full_like(p_values, np.nan, dtype=float)
    valid = np.isfinite(p_values)
    m = int(valid.sum())
    if m == 0:
        return q
    pv = p_values[valid]
    order = np.argsort(pv)
    ranks = np.arange(1, m + 1, dtype=float)
    adj = pv[order] * m / ranks
    # Enforce monotonicity from largest to smallest
    adj = np.minimum.accumulate(adj[::-1])[::-1]
    adj = np.clip(adj, 0.0, 1.0)
    out = np.empty(m, dtype=float)
    out[order] = adj
    q[valid] = out
    return q


def normal_two_sided_p(z: float) -> float:
    """Two-sided normal tail p-value without scipy dependency."""
    if not np.isfinite(z):
        return np.nan
    from math import erfc, sqrt
    return float(erfc(abs(z) / sqrt(2.0)))


def evaluate_directional_slice(
    f: dict[str, np.ndarray],
    fwd: dict[int, np.ndarray],
    l_mask: np.ndarray,
    s_mask: np.ndarray,
    warm_mask: np.ndarray,
) -> dict[str, float]:
    """Evaluate signed forward returns (HAC) and sequential 1.5R/2.5R win rates."""
    l_m = l_mask & warm_mask & ~s_mask
    s_m = s_mask & warm_mask & ~l_mask
    both_m = l_m | s_m
    side_arr = np.where(l_m, 1, np.where(s_m, -1, 0)).astype(np.int8)

    res: dict[str, float] = {}
    for h in HORIZONS:
        signed = fwd[h] * side_arr  # 0 outside both_m, +-fwd[h] inside
        n_h, mu_h, se_h, t_h = hac_mean_stats(signed, both_m, maxlags=h)
        res[f"n_h{h}"] = n_h
        res[f"mu_h{h}"] = mu_h
        res[f"se_h{h}"] = se_h
        res[f"t_h{h}"] = t_h

    # Long-only and Short-only at h=12 (1 hour) to spot asymmetry
    _, mu_l12, se_l12, t_l12 = hac_mean_stats(fwd[12], l_m, maxlags=12)
    _, mu_s12, se_s12, t_s12 = hac_mean_stats(-fwd[12], s_m, maxlags=12)
    res["n_long"] = int(l_m.sum())
    res["n_short"] = int(s_m.sum())
    res["mu_long_h12"] = mu_l12
    res["t_long_h12"] = t_l12
    res["mu_short_h12"] = mu_s12
    res["t_short_h12"] = t_s12

    n15, w15, wr15, se15 = sequential_win_rate(f["close"], f["high"], f["low"], f["atr"], side_arr, 1.5)
    n25, w25, wr25, se25 = sequential_win_rate(f["close"], f["high"], f["low"], f["atr"], side_arr, 2.5)
    res.update(
        n15=n15,
        w15=w15,
        wr15=wr15,
        se15=se15,
        z15=(wr15 - BE_15) / se15 if (np.isfinite(wr15) and se15 > 0) else np.nan,
        n25=n25,
        w25=w25,
        wr25=wr25,
        se25=se25,
        z25=(wr25 - BE_25) / se25 if (np.isfinite(wr25) and se25 > 0) else np.nan,
    )
    return res


def evaluate_score_buckets(
    market: str,
    f: dict[str, np.ndarray],
    fwd: dict[int, np.ndarray],
    warm_mask: np.ndarray,
) -> list[dict]:
    """Audit bucketed performance of Refined sub-scores, confidence, Ultimate score, ADX, RVOL, ATR rank."""
    rows: list[dict] = []

    def add_bucket_group(group_name: str, score_arr: np.ndarray, side_arr: np.ndarray, base_mask: np.ndarray, edges: list[float]):
        for lo, hi in zip(edges[:-1], edges[1:]):
            in_b = base_mask & (score_arr >= lo) & (score_arr < hi)
            l_m = in_b & (side_arr == 1)
            s_m = in_b & (side_arr == -1)
            ev = evaluate_directional_slice(f, fwd, l_m, s_m, warm_mask)
            rows.append(dict(market=market, group=group_name, bucket=f"[{lo:.2f},{hi:.2f})", **ev))

    # Dominant side for Refined (with VIX and without VIX)
    dom_side_ref = np.where(f["conf_l"] > f["conf_s"], 1, np.where(f["conf_s"] > f["conf_l"], -1, 0)).astype(np.int8)
    dom_conf_ref = np.maximum(f["conf_l"], f["conf_s"])
    trig_dom = ((dom_side_ref == 1) & f["ltrig"]) | ((dom_side_ref == -1) & f["strig"])
    qual_dom = ((dom_side_ref == 1) & f["lq"] & ~f["ext_l"] & ~f["clx_l"]) | (
        (dom_side_ref == -1) & f["sq_"] & ~f["ext_s"] & ~f["clx_s"]
    )
    add_bucket_group("Refined_conf_all_bars", dom_conf_ref, dom_side_ref, np.ones_like(warm_mask), [0.0, 0.40, 0.55, 0.65, 0.72, 1.01])
    add_bucket_group("Refined_conf_on_trig+qual", dom_conf_ref, dom_side_ref, trig_dom & qual_dom, [0.0, 0.55, 0.65, 0.72, 0.80, 1.01])

    # Individual Refined sub-scores (on dominant side)
    dom_trend = np.where(f["tl"] > f["ts"], 1, np.where(f["ts"] > f["tl"], -1, 0)).astype(np.int8)
    add_bucket_group("Refined_trend_score", np.maximum(f["tl"], f["ts"]), dom_trend, np.ones_like(warm_mask), [0.0, 0.35, 0.55, 0.80, 1.01])

    dom_mom = np.where(f["ml"] > f["ms"], 1, np.where(f["ms"] > f["ml"], -1, 0)).astype(np.int8)
    add_bucket_group("Refined_mom_score", np.maximum(f["ml"], f["ms"]), dom_mom, np.ones_like(warm_mask), [0.0, 0.15, 0.35, 0.60, 1.01])

    dom_vol = np.where(f["vl"] > f["vs"], 1, np.where(f["vs"] > f["vl"], -1, 0)).astype(np.int8)
    add_bucket_group("Refined_vol_score", np.maximum(f["vl"], f["vs"]), dom_vol, np.ones_like(warm_mask), [0.0, 0.10, 0.35, 0.70, 1.01])

    # Ultimate score buckets (VIX off and VIX on)
    dom_side_ult = np.where(f["ult_l"] > f["ult_s"], 1, np.where(f["ult_s"] > f["ult_l"], -1, 0)).astype(np.int8)
    dom_ult = np.maximum(f["ult_l"], f["ult_s"])
    add_bucket_group("Ultimate_score_VIXoff", dom_ult, dom_side_ult, np.ones_like(warm_mask), [-10.0, 4.0, 6.0, 8.0, 10.0, 20.0])

    dom_side_ultv = np.where(f["ult_l_vix"] > f["ult_s_vix"], 1, np.where(f["ult_s_vix"] > f["ult_l_vix"], -1, 0)).astype(np.int8)
    dom_ultv = np.maximum(f["ult_l_vix"], f["ult_s_vix"])
    add_bucket_group("Ultimate_score_VIXon", dom_ultv, dom_side_ultv, np.ones_like(warm_mask), [-10.0, 4.0, 6.0, 8.0, 10.0, 20.0])

    # Continuous indicator buckets paired with trigger direction
    trig_side = np.where(f["ltrig"] & ~f["strig"], 1, np.where(f["strig"] & ~f["ltrig"], -1, 0)).astype(np.int8)
    add_bucket_group("ADX_on_triggers", f["adx"], trig_side, trig_side != 0, [0.0, 14.0, 18.0, 25.0, 100.0])
    add_bucket_group("RVOL_on_triggers", f["rvol"], trig_side, trig_side != 0, [0.0, 0.8, 1.5, 3.0, 100.0])
    add_bucket_group("ATRrank_on_triggers", f["rank"], trig_side, trig_side != 0, [0.0, 20.0, 50.0, 85.0, 101.0])
    signed_ext = np.where(trig_side == 1, f["dfast"], np.where(trig_side == -1, -f["dfast"], np.nan))
    add_bucket_group("ExtEMA10_on_triggers", signed_ext, trig_side, trig_side != 0, [-20.0, 0.0, 1.0, 2.0, 3.5, 50.0])

    return rows


def pool_feature_results(df_mkt: pd.DataFrame) -> pd.DataFrame:
    """Pool per-market results via inverse-variance weighting for HAC returns and exact binomial sum for trades."""
    pooled_rows: list[dict] = []
    for (feat, cat, kind), g in df_mkt.groupby(["feature", "category", "kind"], sort=False):
        row: dict = dict(feature=feat, category=cat, kind=kind, n_markets=len(g))
        for h in HORIZONS:
            mu = g[f"mu_h{h}"].to_numpy(dtype=float)
            se = g[f"se_h{h}"].to_numpy(dtype=float)
            ok = np.isfinite(mu) & np.isfinite(se) & (se > 0)
            if ok.any():
                w = 1.0 / (se[ok] ** 2)
                mu_p = float(np.sum(w * mu[ok]) / np.sum(w))
                se_p = float(np.sqrt(1.0 / np.sum(w)))
                t_p = mu_p / se_p
                pos_cnt = int((mu[ok] > 0).sum())
                sig_cnt = int((np.abs(g[f"t_h{h}"].to_numpy(dtype=float)[ok]) >= 2.0).sum())
                same_sign_sig = int(((mu[ok] * np.sign(mu_p) > 0) & (np.abs(g[f"t_h{h}"].to_numpy(dtype=float)[ok]) >= 2.0)).sum())
            else:
                mu_p = se_p = t_p = np.nan
                pos_cnt = sig_cnt = same_sign_sig = 0
            row[f"n_h{h}"] = int(g[f"n_h{h}"].sum())
            row[f"mu_h{h}"] = mu_p
            row[f"se_h{h}"] = se_p
            row[f"t_h{h}"] = t_p
            row[f"p_h{h}"] = normal_two_sided_p(t_p)
            row[f"pos_mkts_h{h}"] = pos_cnt
            row[f"sig_mkts_h{h}"] = sig_cnt
            row[f"same_sig_h{h}"] = same_sign_sig

        # Long vs Short h=12 pooled
        for side_lbl in ("long", "short"):
            mu = g[f"mu_{side_lbl}_h12"].to_numpy(dtype=float)
            t_ = g[f"t_{side_lbl}_h12"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                se = np.where(np.abs(t_) > 1e-9, np.abs(mu / t_), np.nan)
            ok = np.isfinite(mu) & np.isfinite(se) & (se > 0)
            if ok.any():
                w = 1.0 / (se[ok] ** 2)
                mu_p = float(np.sum(w * mu[ok]) / np.sum(w))
                se_p = float(np.sqrt(1.0 / np.sum(w)))
                row[f"mu_{side_lbl}_h12"] = mu_p
                row[f"t_{side_lbl}_h12"] = mu_p / se_p
            else:
                row[f"mu_{side_lbl}_h12"] = np.nan
                row[f"t_{side_lbl}_h12"] = np.nan

        # Trade win rates (sum independent trades across markets)
        for k_str, be in (("15", BE_15), ("25", BE_25)):
            nt = int(g[f"n{k_str}"].sum())
            wt = int(g[f"w{k_str}"].sum())
            if nt > 0:
                wr = wt / nt
                se_be = float(np.sqrt(be * (1.0 - be) / nt))
                z = (wr - be) / se_be
            else:
                wr = se_be = z = np.nan
            row[f"n{k_str}"] = nt
            row[f"w{k_str}"] = wt
            row[f"wr{k_str}"] = wr
            row[f"se{k_str}"] = se_be
            row[f"z{k_str}"] = z
            row[f"p{k_str}"] = normal_two_sided_p(z)

        # For filter_lift rows: also pool difference vs baseline (OFF)
        if kind == "filter_lift" and "mu_off_h12" in g.columns:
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
                p_on = w_on15 / n_on15
                p_off = w_off15 / n_off15
                se_d = float(np.sqrt(p_on * (1 - p_on) / n_on15 + p_off * (1 - p_off) / n_off15))
                row["wr15_off"] = p_off
                row["wr15_lift"] = p_on - p_off
                row["z15_lift"] = (p_on - p_off) / se_d if se_d > 0 else np.nan
                row["p15_lift"] = normal_two_sided_p(row["z15_lift"])
            else:
                row["wr15_off"] = row["wr15_lift"] = row["z15_lift"] = row["p15_lift"] = np.nan

            n_on25, w_on25 = int(g["n25"].sum()), int(g["w25"].sum())
            n_off25, w_off25 = int(g["n25_off"].sum()), int(g["w25_off"].sum())
            if n_on25 > 0 and n_off25 > 0:
                p_on = w_on25 / n_on25
                p_off = w_off25 / n_off25
                se_d = float(np.sqrt(p_on * (1 - p_on) / n_on25 + p_off * (1 - p_off) / n_off25))
                row["wr25_off"] = p_off
                row["wr25_lift"] = p_on - p_off
                row["z25_lift"] = (p_on - p_off) / se_d if se_d > 0 else np.nan
            else:
                row["wr25_off"] = row["wr25_lift"] = row["z25_lift"] = np.nan

        pooled_rows.append(row)

    P = pd.DataFrame(pooled_rows)
    # Benjamini-Hochberg FDR across pooled tests
    for col in ("p_h6", "p_h12", "p_h24", "p15", "p25"):
        P[col.replace("p", "q", 1)] = bh_fdr(P[col].to_numpy(dtype=float))
    if "p_diff_h12" in P.columns:
        P["q_diff_h12"] = bh_fdr(P["p_diff_h12"].to_numpy(dtype=float))
    if "p15_lift" in P.columns:
        P["q15_lift"] = bh_fdr(P["p15_lift"].to_numpy(dtype=float))

    # Honest verdict assignment
    verdicts = []
    for _, r in P.iterrows():
        q12 = r.get("q_h12", np.nan)
        q15 = r.get("q15", np.nan)
        q25 = r.get("q25", np.nan)
        t12 = r.get("t_h12", 0.0)
        wr15 = r.get("wr15", np.nan)
        wr25 = r.get("wr25", np.nan)
        pos12 = r.get("pos_mkts_h12", 0)
        n_mkts = r.get("n_markets", 9)

        if r["kind"] == "filter_lift":
            qlift = r.get("q15_lift", np.nan)
            qdiff = r.get("q_diff_h12", np.nan)
            lift15 = r.get("wr15_lift", 0.0)
            if (np.isfinite(qlift) and qlift < 0.05 and lift15 > 0.01) or (
                np.isfinite(qdiff) and qdiff < 0.05 and r.get("mu_diff_h12", 0.0) > 0.03
            ):
                verdicts.append("HELPFUL_FILTER(FDR<0.05)")
            elif (np.isfinite(qlift) and qlift < 0.05 and lift15 < -0.01) or (
                np.isfinite(qdiff) and qdiff < 0.05 and r.get("mu_diff_h12", 0.0) < -0.03
            ):
                verdicts.append("HURTS_EDGE(FDR<0.05)")
            else:
                verdicts.append("NOISE_FILTER")
            continue

        # Directional or undirected_raw
        fdr_ret = np.isfinite(q12) and q12 < 0.05
        fdr_wr = (np.isfinite(q15) and q15 < 0.05) or (np.isfinite(q25) and q25 < 0.05)
        edge15 = (wr15 - BE_15) if np.isfinite(wr15) else 0.0
        edge25 = (wr25 - BE_25) if np.isfinite(wr25) else 0.0
        consistent = (pos12 >= max(6, n_mkts - 2)) or (pos12 <= min(2, n_mkts - 6))
        if (fdr_wr and (edge15 > 0.015 or edge25 > 0.015)) or (fdr_ret and abs(r["mu_h12"]) >= 0.04 and consistent):
            verdicts.append("PREDICTIVE(FDR<0.05)" if t12 > 0 else "INVERSE_SIGNAL(FDR<0.05)")
        elif fdr_ret and consistent:
            verdicts.append("TINY_DRIFT_ONLY" if t12 > 0 else "TINY_INVERSE_DRIFT")
        elif abs(t12) >= 1.96 or (np.isfinite(r.get("z15", np.nan)) and abs(r["z15"]) >= 1.96):
            verdicts.append("SUSPECT_MT_FALSE_POS")
        else:
            verdicts.append("NOISE")
    P["verdict"] = verdicts
    return P


def pool_bucket_results(df_b: pd.DataFrame) -> pd.DataFrame:
    """Pool continuous/score buckets across all 9 markets."""
    rows: list[dict] = []
    for (grp, bkt), g in df_b.groupby(["group", "bucket"], sort=False):
        r: dict = dict(group=grp, bucket=bkt)
        for h in (6, 12, 24):
            mu = g[f"mu_h{h}"].to_numpy(dtype=float)
            se = g[f"se_h{h}"].to_numpy(dtype=float)
            ok = np.isfinite(mu) & np.isfinite(se) & (se > 0)
            if ok.any():
                w = 1.0 / (se[ok] ** 2)
                mp = float(np.sum(w * mu[ok]) / np.sum(w))
                sp = float(np.sqrt(1.0 / np.sum(w)))
                r[f"mu_h{h}"] = mp
                r[f"t_h{h}"] = mp / sp
            else:
                r[f"mu_h{h}"] = r[f"t_h{h}"] = np.nan
        r["n_h12"] = int(g["n_h12"].sum())
        for k_str, be in (("15", BE_15), ("25", BE_25)):
            nt = int(g[f"n{k_str}"].sum())
            wt = int(g[f"w{k_str}"].sum())
            if nt > 0:
                wr = wt / nt
                se = float(np.sqrt(be * (1.0 - be) / nt))
                r[f"n{k_str}"] = nt
                r[f"wr{k_str}"] = wr
                r[f"se{k_str}"] = se
                r[f"z{k_str}"] = (wr - be) / se
            else:
                r[f"n{k_str}"] = 0
                r[f"wr{k_str}"] = r[f"se{k_str}"] = r[f"z{k_str}"] = np.nan
        rows.append(r)
    return pd.DataFrame(rows)


def run_audit(data_dir: str, markets: list[str], out_prefix: str) -> None:
    specs = build_feature_specs()
    vix_path = str(resolve_vix(data_dir=data_dir))

    mkt_rows: list[dict] = []
    bucket_rows: list[dict] = []

    for mk in markets:
        df = load_train_data(data_dir, mk)
        vix = load_train_vix(df, vix_path)
        f = compute_all_features(df, vix)
        t_ref, _ = refined_signals(df, vix=vix)
        t_ult, _ = ultimate_signals(df, vix=vix)
        f["ref_sig_l"] = (t_ref["sig"].to_numpy() == 1)
        f["ref_sig_s"] = (t_ref["sig"].to_numpy() == -1)
        f["ult_sig_l"] = (t_ult["sig"].to_numpy() == 1)
        f["ult_sig_s"] = (t_ult["sig"].to_numpy() == -1)
        fwd = forward_returns_atr(f["close"], f["atr"], HORIZONS)
        warm = np.zeros(len(df), dtype=bool)
        warm[WARMUP_BARS:] = True

        print(f"[{mk}] TRAIN bars={len(df):,} ({df.index[0].strftime('%Y-%m-%d')} .. {df.index[-1].strftime('%Y-%m-%d')}), "
              f"median_atr={np.median(f['atr']):.5g}")

        for sp in specs:
            l_m, s_m = sp.make_sides(f)
            if sp.kind == "filter_lift":
                assert sp.make_base is not None
                bl, bs = sp.make_base(f)
                on_l, on_s = bl & l_m, bs & s_m
                off_l, off_s = bl & ~l_m, bs & ~s_m
                ev_on = evaluate_directional_slice(f, fwd, on_l, on_s, warm)
                ev_off = evaluate_directional_slice(f, fwd, off_l, off_s, warm)
                row = dict(market=mk, feature=sp.name, category=sp.category, kind=sp.kind, **ev_on)
                row["mu_off_h12"] = ev_off["mu_h12"]
                row["se_off_h12"] = ev_off["se_h12"]
                row["mu_diff_h12"] = ev_on["mu_h12"] - ev_off["mu_h12"]
                row["se_diff_h12"] = float(np.hypot(ev_on["se_h12"], ev_off["se_h12"]))
                row["n15_off"] = ev_off["n15"]
                row["w15_off"] = ev_off["w15"]
                row["wr15_off"] = ev_off["wr15"]
                row["n25_off"] = ev_off["n25"]
                row["w25_off"] = ev_off["w25"]
                row["wr25_off"] = ev_off["wr25"]
                mkt_rows.append(row)
            else:
                ev = evaluate_directional_slice(f, fwd, l_m, s_m, warm)
                mkt_rows.append(dict(market=mk, feature=sp.name, category=sp.category, kind=sp.kind, **ev))

        bucket_rows.extend(evaluate_score_buckets(mk, f, fwd, warm))

    df_mkt = pd.DataFrame(mkt_rows)
    df_pooled = pool_feature_results(df_mkt)
    df_bkt = pd.DataFrame(bucket_rows)
    df_bkt_pooled = pool_bucket_results(df_bkt)

    df_mkt.to_csv(f"{out_prefix}_per_market_results.csv", index=False)
    df_pooled.to_csv(f"{out_prefix}_pooled_results.csv", index=False)
    df_bkt.to_csv(f"{out_prefix}_buckets_per_market_results.csv", index=False)
    df_bkt_pooled.to_csv(f"{out_prefix}_buckets_pooled_results.csv", index=False)

    # --- Console Summary ---
    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 30)

    print("\n" + "=" * 110)
    print(f"POOLED DIRECTIONAL & RAW FEATURES across {len(markets)} markets (TRAIN 2024-2025 ONLY)")
    print("Forward return in ATR units (Newey-West HAC t-stat); Sequential non-overlapping trades vs BE (40.0% @1.5R, 28.6% @2.5R)")
    print("=" * 110)
    d_show = df_pooled[df_pooled["kind"] != "filter_lift"].copy()
    cols_d = [
        "feature",
        "n_h12",
        "mu_h3",
        "mu_h6",
        "mu_h12",
        "t_h12",
        "mu_h24",
        "t_h24",
        "pos_mkts_h12",
        "n15",
        "wr15",
        "se15",
        "z15",
        "n25",
        "wr25",
        "se25",
        "z25",
        "q_h12",
        "q15",
        "verdict",
    ]
    d_fmt = d_show[cols_d].copy()
    for c_ in ("mu_h3", "mu_h6", "mu_h12", "mu_h24"):
        d_fmt[c_] = d_fmt[c_].map(lambda x: f"{x:+.4f}" if np.isfinite(x) else "   nan")
    for c_ in ("t_h12", "t_h24", "z15", "z25"):
        d_fmt[c_] = d_fmt[c_].map(lambda x: f"{x:+.2f}" if np.isfinite(x) else " nan")
    for c_ in ("wr15", "se15", "wr25", "se25"):
        d_fmt[c_] = d_fmt[c_].map(lambda x: f"{100*x:5.1f}%" if np.isfinite(x) else "  nan")
    for c_ in ("q_h12", "q15"):
        d_fmt[c_] = d_fmt[c_].map(lambda x: f"{x:.3g}" if np.isfinite(x) else "nan")
    print(d_fmt.to_string(index=False))

    print("\n" + "=" * 110)
    print("POOLED FILTER LIFT ON TRIGGERS (ON vs OFF among ltrig/strig) — Regime, VIX, Session, Quality")
    print("=" * 110)
    f_show = df_pooled[df_pooled["kind"] == "filter_lift"].copy()
    cols_f = [
        "feature",
        "n_h12",
        "mu_h12",
        "mu_diff_h12",
        "t_diff_h12",
        "n15",
        "wr15",
        "wr15_off",
        "wr15_lift",
        "z15_lift",
        "n25",
        "wr25",
        "wr25_off",
        "wr25_lift",
        "q15_lift",
        "verdict",
    ]
    f_fmt = f_show[cols_f].copy()
    for c_ in ("mu_h12", "mu_diff_h12"):
        f_fmt[c_] = f_fmt[c_].map(lambda x: f"{x:+.4f}" if np.isfinite(x) else "   nan")
    for c_ in ("t_diff_h12", "z15_lift"):
        f_fmt[c_] = f_fmt[c_].map(lambda x: f"{x:+.2f}" if np.isfinite(x) else " nan")
    for c_ in ("wr15", "wr15_off", "wr15_lift", "wr25", "wr25_off", "wr25_lift"):
        f_fmt[c_] = f_fmt[c_].map(lambda x: f"{100*x:+5.1f}%" if "lift" in c_ and np.isfinite(x) else (f"{100*x:5.1f}%" if np.isfinite(x) else "  nan"))
    f_fmt["q15_lift"] = f_fmt["q15_lift"].map(lambda x: f"{x:.3g}" if np.isfinite(x) else "nan")
    print(f_fmt.to_string(index=False))

    print("\n" + "=" * 110)
    print("POOLED BUCKETED SCORE & CONTINUOUS FEATURE ANALYSIS (TRAIN 2024-2025)")
    print("=" * 110)
    b_fmt = df_bkt_pooled.copy()
    for c_ in ("mu_h6", "mu_h12", "mu_h24"):
        b_fmt[c_] = b_fmt[c_].map(lambda x: f"{x:+.4f}" if np.isfinite(x) else "   nan")
    for c_ in ("t_h12", "t_h24", "z15", "z25"):
        b_fmt[c_] = b_fmt[c_].map(lambda x: f"{x:+.2f}" if np.isfinite(x) else " nan")
    for c_ in ("wr15", "se15", "wr25", "se25"):
        b_fmt[c_] = b_fmt[c_].map(lambda x: f"{100*x:5.1f}%" if np.isfinite(x) else "  nan")
    print(b_fmt[["group", "bucket", "n_h12", "mu_h12", "t_h12", "n15", "wr15", "se15", "z15", "n25", "wr25", "se25", "z25"]].to_string(index=False))

    # Per-market top highlights at 1.5R (non-overlapping, n>=30, |z|>=2.5)
    print("\n" + "=" * 110)
    print("PER-MARKET NOTABLE CELLS (n15 >= 30 and |z15| >= 2.5 — check against 9*50=450 tests!)")
    print("=" * 110)
    notable = df_mkt[(df_mkt["n15"] >= 30) & (df_mkt["z15"].abs() >= 2.5)].sort_values("z15", ascending=False)
    if notable.empty:
        print("None reached |z15| >= 2.5 with n15 >= 30.")
    else:
        n_fmt = notable[["market", "feature", "n15", "wr15", "se15", "z15", "mu_h12", "t_h12"]].copy()
        n_fmt["wr15"] = n_fmt["wr15"].map(lambda x: f"{100*x:5.1f}%")
        n_fmt["se15"] = n_fmt["se15"].map(lambda x: f"{100*x:4.1f}%")
        n_fmt["z15"] = n_fmt["z15"].map(lambda x: f"{x:+.2f}")
        n_fmt["mu_h12"] = n_fmt["mu_h12"].map(lambda x: f"{x:+.4f}" if np.isfinite(x) else "nan")
        n_fmt["t_h12"] = n_fmt["t_h12"].map(lambda x: f"{x:+.2f}" if np.isfinite(x) else "nan")
        print(n_fmt.to_string(index=False))


def main() -> None:
    parser = argparse.ArgumentParser(description="QSS Feature Audit on TRAIN (2024-2025) only.")
    parser.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR), help="Directory containing Dukascopy CSVs and vix_daily.csv")
    parser.add_argument("--markets", nargs="+", default=list(ALL_MARKETS), choices=list(ALL_MARKETS))
    parser.add_argument("--out-prefix", default="feature_audit", help="Prefix for output CSV files")
    args = parser.parse_args()
    run_audit(args.data_dir, args.markets, args.out_prefix)


if __name__ == "__main__":
    main()
