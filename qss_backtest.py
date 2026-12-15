"""
QSS baseline backtest (Python port of the Pine logic).
Ports: QSS Refined Manual Edge and QSS Ultimate, run on Dukascopy 5m CSVs.

Assumptions (see HANDOFF.md):
- Entry at the close of the signal bar (the levels the indicator draws).
- SL/TP1/TP2 from the script's own risk math. If SL and a target are both touched
  inside one bar, SL is assumed to hit first (conservative).
- Bid prices only, no spread/slippage/commission.
- VIX filter is optional: pass vix=vix_flags(df, resolve_vix()) (daily Cboe VIX, prior day's close).
- HTF (30m) trend uses the last COMPLETED 30m bar (no look-ahead).
- VWAP resets at 17:00 New York time.
- Strict train/holdout split: TRAIN = 2024-01-01 to 2025-12-31 (inclusive),
  HOLDOUT = 2026-01-01+. Never tune on 2026.
"""
import argparse
from pathlib import Path
import numpy as np, pandas as pd
from numpy.lib.stride_tricks import sliding_window_view

EPS = 1e-9
DEFAULT_DATA_DIR = Path(__file__).resolve().parent / "data"
DATASETS = {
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
VIX_FILENAME = "vix_daily.csv"
ALL_MARKETS = list(DATASETS.keys())
BASELINE_6_MARKETS = ["US30", "SPX500", "NAS100", "DAX", "XAUUSD", "XAGUSD"]
UNTESTED_3_MARKETS = ["BTCUSD", "USDJPY", "GBPUSD"]

TRAIN_START = pd.Timestamp("2024-01-01", tz="UTC")
HOLDOUT_START = pd.Timestamp("2026-01-01", tz="UTC")

# ---------------------------------------------------------------- data
def resolve_dataset(market_or_path, data_dir=DEFAULT_DATA_DIR):
    """Resolve a market symbol (e.g. 'US30', 'GBPUSD', 'VIX') or CSV path to a Path."""
    key = str(market_or_path).strip()
    upper = key.upper()
    base = Path(data_dir)
    if upper in DATASETS:
        return base / DATASETS[upper]
    if upper == "VIX":
        return base / VIX_FILENAME
    p = Path(key)
    if p.exists() or "/" in key or "\\" in key or key.lower().endswith(".csv"):
        if not p.exists() and (base / key).exists():
            return base / key
        return p
    raise KeyError(f"Unknown market '{market_or_path}'. Known markets: {', '.join(ALL_MARKETS)}")

def resolve_vix(data_dir=DEFAULT_DATA_DIR, vix_path=None):
    """Return path to vix_daily.csv (or explicit override)."""
    return Path(vix_path) if vix_path else Path(data_dir) / VIX_FILENAME

def resolve_markets(markets=None, data_dir=DEFAULT_DATA_DIR, default=None):
    """Parse market list or comma-separated string into {market_name: Path}."""
    if markets is None:
        items = list(default) if default is not None else list(ALL_MARKETS)
    elif isinstance(markets, str):
        items = [x.strip() for x in markets.split(",") if x.strip()]
    else:
        items = []
        for m in markets:
            items.extend(x.strip() for x in str(m).split(",") if x.strip())
    if not items:
        items = list(default) if default is not None else list(ALL_MARKETS)
    expanded = []
    for item in items:
        if item.upper() == "ALL":
            expanded.extend(ALL_MARKETS)
        else:
            expanded.append(item)
    out = {}
    for item in expanded:
        name = item.upper() if item.upper() in DATASETS else Path(item).stem
        out[name] = resolve_dataset(item, data_dir=data_dir)
    return out

def split_train_holdout(df):
    """Return (train_df, holdout_df) with TRAIN = 2024-01-01..2025-12-31 UTC, HOLDOUT = 2026-01-01+ UTC."""
    train = df[(df.index >= TRAIN_START) & (df.index < HOLDOUT_START)].copy()
    holdout = df[df.index >= HOLDOUT_START].copy()
    return train, holdout

def select_split(df, split="train"):
    """Slice dataframe to 'train' (2024-2025), 'holdout' (2026+), or 'all'."""
    s = str(split).strip().lower()
    if s == "train":
        return df[(df.index >= TRAIN_START) & (df.index < HOLDOUT_START)].copy()
    if s == "holdout":
        return df[df.index >= HOLDOUT_START].copy()
    if s == "all":
        return df
    raise ValueError(f"Invalid split '{split}'. Expected 'train', 'holdout', or 'all'.")

def load(path):
    df = pd.read_csv(path)
    df.index = pd.to_datetime(df["timestamp"], unit="ms", utc=True)
    df = df.drop(columns="timestamp")
    return df[~df.index.duplicated()].sort_index()

def resample_ohlcv(df, rule="15min"):
    """Resample 5m OHLCV bars with zero look-ahead (left-labeled, left-closed, dropping empty bars)."""
    if rule is None:
        return df.copy()
    r = str(rule).strip().lower()
    alias = {"5m": "5min", "15m": "15min", "30m": "30min", "60m": "60min"}
    r = alias.get(r, r)
    if r in ("", "5min"):
        return df.copy()
    agg = {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
    out = df.resample(r, label="left", closed="left").agg(agg)
    return out.dropna(subset=["open", "high", "low", "close"])

def load_market(market_or_path, data_dir=DEFAULT_DATA_DIR, split="train", tf="5min"):
    """Resolve, load, apply train/holdout split, and optionally resample timeframe."""
    df = load(resolve_dataset(market_or_path, data_dir=data_dir))
    df = select_split(df, split=split)
    return resample_ohlcv(df, rule=tf)

# ---------------------------------------------------------------- helpers
def ema(s, n):  return s.ewm(span=n, adjust=False).mean()
def rma(s, n):  return s.ewm(alpha=1.0 / n, adjust=False).mean()

def true_range(df):
    pc = df["close"].shift(1)
    tr = pd.concat([df.high - df.low, (df.high - pc).abs(), (df.low - pc).abs()], axis=1).max(axis=1)
    tr.iloc[0] = df.high.iloc[0] - df.low.iloc[0]
    return tr

def vwap_daily(df, src):
    ny = df.index.tz_convert("America/New_York")
    day = (ny - pd.Timedelta(hours=17)).date          # session day rolls at 17:00 ET
    day = pd.Series(day, index=df.index)
    pv = (src * df.volume).groupby(day).cumsum()
    v = df.volume.groupby(day).cumsum()
    return (pv / v.replace(0, np.nan)).ffill()

def dmi(df, n=14, smooth=14):
    up = df.high.diff(); dn = -df.low.diff()
    plus = np.where((up > dn) & (up > 0), up, 0.0)
    minus = np.where((dn > up) & (dn > 0), dn, 0.0)
    atr = rma(true_range(df), n).clip(lower=EPS)
    dip = 100 * rma(pd.Series(plus, index=df.index), n) / atr
    dim = 100 * rma(pd.Series(minus, index=df.index), n) / atr
    dx = 100 * (dip - dim).abs() / (dip + dim).replace(0, np.nan)
    return dip, dim, rma(dx.fillna(0), smooth)

def percentrank(x, n):
    a = x.to_numpy(); out = np.full(len(a), 50.0)
    w = sliding_window_view(a, n + 1)
    cur = w[:, -1][:, None]; prev = w[:, :-1]
    out[n:] = (prev <= cur).sum(axis=1) / n * 100.0
    return pd.Series(out, index=x.index)

def htf_trend(df, rule, fast, slow):
    c = df.close.resample(rule, label="left", closed="left").last().dropna()
    up = (ema(c, fast) > ema(c, slow)).astype(float)
    dn = (ema(c, fast) < ema(c, slow)).astype(float)
    # completed bar only -> shift(1), then carry onto 5m index
    up = up.shift(1).reindex(df.index, method="ffill").fillna(0).astype(bool)
    dn = dn.shift(1).reindex(df.index, method="ffill").fillna(0).astype(bool)
    return up, dn

def crossover(a, b):  return (a > b) & (a.shift(1) <= b.shift(1))
def crossunder(a, b): return (a < b) & (a.shift(1) >= b.shift(1))

def squeeze_parts(df, n=20, bbm=2.0, kcm=1.5):
    basis = df.close.rolling(n).mean()
    sd = df.close.rolling(n).std(ddof=0)
    bb_up, bb_dn = basis + sd * bbm, basis - sd * bbm
    kc = rma(true_range(df), n)
    kc_up, kc_dn = basis + kc * kcm, basis - kc * kcm
    return basis, bb_up, bb_dn, kc_up, kc_dn


def vix_flags(df, vix_path, ma_len=10, slope_len=3):
    """Daily VIX approximation of the scripts' VIX filter, using the PRIOR day's close (no look-ahead)."""
    v = pd.read_csv(vix_path); v["DATE"] = pd.to_datetime(v["DATE"], format="%m/%d/%Y").astype("datetime64[ns]")
    v = v.sort_values("DATE").set_index("DATE")["CLOSE"]
    ma = v.rolling(ma_len).mean(); dl = v - v.shift(slope_len)
    d = pd.DataFrame({"close": v, "ma": ma, "delta": dl}).reset_index()
    ny = df.index.tz_convert("America/New_York")
    key = pd.DataFrame({"t": df.index, "day": pd.to_datetime(ny.date).astype("datetime64[ns]")})
    m = pd.merge_asof(key.sort_values("day"), d, left_on="day", right_on="DATE",
                      direction="backward", allow_exact_matches=False).sort_values("t")
    rising = ((m.close > m.ma) & (m.delta > 0)).to_numpy()
    falling = ((m.close < m.ma) & (m.delta < 0)).to_numpy()
    danger = (m.close > m.ma).to_numpy()
    return dict(rising=rising, falling=falling, danger=danger)

# ---------------------------------------------------------------- Refined
def refined_signals(df, p=None, vix=None):
    P = dict(ef=10, es=20, slope_len=5, min_slope=0.05, min_spread=0.05, sq_len=20,
             sq_lb=8, vol_len=20, rvol=1.5, ultra=2.0, min_close_loc=0.62, max_wick=0.45,
             min_body=0.30, max_ext=3.5, max_vwap_ext=4.0, climax=2.2, cooldown=5,
             block_same=True, regime_len=100, trend_adx=18.0, chop_adx=14.0, low_rank=20.0,
             high_rank=85.0, base_thr=0.72, min_trend=0.55, min_risk=0.55, chop_add=0.07,
             comp_add=0.04, hv_add=0.03, w=(0.30, 0.25, 0.20, 0.15, 0.10), atr_len=14,
             risk_mult=2.0, min_stop=0.60, max_stop=2.80, tp1=1.5, tp2=2.5, htf="30min",
             use_event=True, use_quality=True)
    if p: P.update(p)
    c, o, h, l = df.close, df.open, df.high, df.low
    ef, es = ema(c, P["ef"]), ema(c, P["es"])
    atr = rma(true_range(df), P["atr_len"]); atr_s = atr.clip(lower=EPS)
    vw = vwap_daily(df, (h + l + c) / 3)
    hu, hd = htf_trend(df, P["htf"], P["ef"], P["es"])
    slope = ((es - es.shift(P["slope_len"])) / atr_s).fillna(0)
    spread = (ef - es).abs() / atr_s
    basis, bb_up, bb_dn, kc_up, kc_dn = squeeze_parts(df, P["sq_len"])
    in_sq = (bb_up < kc_up) & (bb_dn > kc_dn)
    sq_recent = in_sq.shift(1).fillna(False).astype(float).rolling(P["sq_lb"], min_periods=1).max() > 0
    lsf = sq_recent & crossover(c, bb_up); ssf = sq_recent & crossunder(c, bb_dn)
    avg_vol = df.volume.rolling(P["vol_len"]).mean()
    rvol = (df.volume / avg_vol).where(avg_vol > 0, 0.0)
    rng = (h - l).clip(lower=EPS); body = (c - o).abs(); bf = body / rng
    cl = (c - l) / rng; uw = (h - np.maximum(o, c)) / rng; lw = (np.minimum(o, c) - l) / rng
    conv = bf >= P["min_body"]; ultra = rvol >= P["rvol"] * P["ultra"]
    lq = (cl >= P["min_close_loc"]) & (uw <= P["max_wick"]) & (bf >= P["min_body"])
    sq_ = (cl <= 1 - P["min_close_loc"]) & (lw <= P["max_wick"]) & (bf >= P["min_body"])
    dip, dim, adx = dmi(df)
    rank = percentrank(atr, P["regime_len"])
    tru = (ef > es) & hu & (slope >= P["min_slope"]) & (spread >= P["min_spread"]) & (adx >= P["trend_adx"])
    trd = (ef < es) & hd & (slope <= -P["min_slope"]) & (spread >= P["min_spread"]) & (adx >= P["trend_adx"])
    comp = in_sq | (rank <= P["low_rank"]); hv = rank >= P["high_rank"]
    chop = (adx <= P["chop_adx"]) & (slope.abs() < P["min_slope"])
    dfast = (c - ef) / atr_s; dvw = (c - vw) / atr_s; rng_atr = rng / atr_s
    ext_l = (dfast > P["max_ext"]) | (dvw > P["max_vwap_ext"])
    ext_s = (dfast < -P["max_ext"]) | (dvw < -P["max_vwap_ext"])
    clx_l = (rng_atr >= P["climax"]) & (uw > P["max_wick"])
    clx_s = (rng_atr >= P["climax"]) & (lw > P["max_wick"])
    sl_l = np.minimum(c - atr * P["risk_mult"], np.minimum(es, vw))
    sl_s = np.maximum(c + atr * P["risk_mult"], np.maximum(es, vw))
    rl, rs = c - sl_l, sl_s - c
    ok_l = (rl > 0) & (rl / atr_s >= P["min_stop"]) & (rl / atr_s <= P["max_stop"])
    ok_s = (rs > 0) & (rs / atr_s >= P["min_stop"]) & (rs / atr_s <= P["max_stop"])
    lbo = (c > h.shift(1)) & (c > basis) & (c > o); sbo = (c < l.shift(1)) & (c < basis) & (c < o)
    lrc = (ef > es) & (c > ef) & (l <= ef) & (c > o); src = (ef < es) & (c < ef) & (h >= ef) & (c < o)
    ltrig, strig = lsf | lbo | lrc, ssf | sbo | src
    f = lambda m, a: np.where(m, a, 0.0)
    # trend score
    tl = f(ef > es, .25) + f(c > vw, .20) + f(hu, .30) + f(slope >= P["min_slope"], .15) + f((spread >= P["min_spread"]) & (ef > es), .10)
    ts = f(ef < es, .25) + f(c < vw, .20) + f(hd, .30) + f(slope <= -P["min_slope"], .15) + f((spread >= P["min_spread"]) & (ef < es), .10)
    ml = f(lsf, .45) + f(lrc, .20) + f(lbo, .20) + f((c > basis) & (c > c.shift(1)), .15)
    ms = f(ssf, .45) + f(src, .20) + f(sbo, .20) + f((c < basis) & (c < c.shift(1)), .15)
    hi = rvol >= P["rvol"]
    vl = f(hi, .35) + f(hi & conv & (c > o), .35) + f(ultra & (c > o) & lq & ~ext_l, .20) + f((rvol >= 1) & (c > o), .10)
    vs = f(hi, .35) + f(hi & conv & (c < o), .35) + f(ultra & (c < o) & sq_ & ~ext_s, .20) + f((rvol >= 1) & (c < o), .10)
    dirl = np.where(tru, .5, np.where((ef > es) & hu, .35, np.where(chop, .05, .15)))
    dirs = np.where(trd, .5, np.where((ef < es) & hd, .35, np.where(chop, .05, .15)))
    voll = np.where(comp, np.where(lsf, .25, .10), np.where(hv, .12, .22))
    vols = np.where(comp, np.where(ssf, .25, .10), np.where(hv, .12, .22))
    vr = vix["rising"] if vix else np.zeros(len(df), bool)
    vf = vix["falling"] if vix else np.zeros(len(df), bool)
    if vix:
        il = np.where(vf, .25, np.where(vr, .05, .15)); is_ = np.where(vr, .23, np.where(vf, .10, .15))
    else:
        il = is_ = .25                                  # VIX off -> internals = 0.25
    rgl, rgs = dirl + voll + il, dirs + vols + is_
    kl = f(ok_l, .45) + f(~ext_l, .35) + f(~clx_l, .20)
    ks = f(ok_s, .45) + f(~ext_s, .35) + f(~clx_s, .20)
    w = P["w"]; wsum = sum(w)
    conf_l = (tl * w[0] + ml * w[1] + vl * w[2] + rgl * w[3] + kl * w[4]) / wsum
    conf_s = (ts * w[0] + ms * w[1] + vs * w[2] + rgs * w[3] + ks * w[4]) / wsum
    thr_l = P["base_thr"] + f(chop, P["chop_add"]) + f(comp & ~lsf, P["comp_add"]) + f(hv, P["hv_add"])
    thr_s = P["base_thr"] + f(chop, P["chop_add"]) + f(comp & ~ssf, P["comp_add"]) + f(hv, P["hv_add"])
    thr_l = thr_l + f(vr, 0.08); thr_s = thr_s - f(vr & (ts >= P["min_trend"]), 0.02)
    thr_l, thr_s = np.clip(thr_l, .5, .98), np.clip(thr_s, .5, .98)
    base_l = (conf_l >= thr_l) & (tl >= P["min_trend"]) & (kl >= P["min_risk"]) & ~ext_l & ~clx_l
    base_s = (conf_s >= thr_s) & (ts >= P["min_trend"]) & (ks >= P["min_risk"]) & ~ext_s & ~clx_s
    if P["use_event"]: base_l &= ltrig; base_s &= strig
    if P["use_quality"]: base_l &= lq; base_s &= sq_
    base_l, base_s = base_l.to_numpy(), base_s.to_numpy()
    cl_, cs_ = np.asarray(conf_l), np.asarray(conf_s)
    A = dict(c=c.to_numpy(), h=h.to_numpy(), l=l.to_numpy(),
             slL=sl_l.to_numpy(), slS=sl_s.to_numpy(), warm=max(P["regime_len"], 120))
    # sequential state: cooldown + same-side lockout until SL/TP2 touched
    n = len(df); sig = np.zeros(n, dtype=np.int8)
    in_long = in_short = False; last = -10**9; cur = None
    for i in range(A["warm"], n):
        okc = P["cooldown"] == 0 or (i - last) > P["cooldown"]
        rl_ = okc and (not P["block_same"] or not in_long) and base_l[i]
        rs_ = okc and (not P["block_same"] or not in_short) and base_s[i]
        sl_sig = rl_ and (not rs_ or cl_[i] > cs_[i]); ss_sig = rs_ and (not rl_ or cs_[i] > cl_[i])
        if sl_sig or ss_sig: last = i
        if sl_sig:
            e = A["c"][i]; s = A["slL"][i]; R = e - s
            cur = (1, s, e + R * P["tp2"]); in_long, in_short = True, False; sig[i] = 1
        elif ss_sig:
            e = A["c"][i]; s = A["slS"][i]; R = s - e
            cur = (-1, s, e - R * P["tp2"]); in_short, in_long = True, False; sig[i] = -1
        if cur is not None and i > last:        # resolution checked from the bar after entry
            side, s, t2 = cur
            if (side == 1 and (A["l"][i] <= s or A["h"][i] >= t2)) or (side == -1 and (A["h"][i] >= s or A["l"][i] <= t2)):
                in_long = in_short = False; cur = None
    t = pd.DataFrame({"sig": sig, "sl_long": sl_l.to_numpy(), "sl_short": sl_s.to_numpy(),
                      "atr": atr.to_numpy()}, index=df.index)
    return t, dict(P=P)

# ---------------------------------------------------------------- Ultimate
def ultimate_signals(df, p=None, vix=None):
    P = dict(ef=10, es=20, rvol=1.5, min_score=10.0, max_ext=3.5, atr_len=14, risk_mult=2.0,
             tp1=1.5, tp2=2.5, vol_len=20, htf="30min", use_vwap=True)
    if p: P.update(p)
    c, o, h, l = df.close, df.open, df.high, df.low
    e10, e20 = ema(c, P["ef"]), ema(c, P["es"])
    vw = vwap_daily(df, c)
    atr = rma(true_range(df), P["atr_len"]); atr_s = atr.clip(lower=EPS)
    hu, _ = htf_trend(df, P["htf"], 10, 20)
    basis, bb_up, bb_dn, kc_up, kc_dn = squeeze_parts(df)
    in_sq = bb_up < kc_up
    avg_vol = df.volume.rolling(P["vol_len"]).mean()
    rvol = (df.volume / avg_vol).where(avg_vol > 0, 0.0)
    conv = (c - o).abs() > (h - l) * 0.5
    ultra = rvol > P["rvol"] * 2.0
    dist = (c - e10) / atr_s
    ext_l, ext_s = dist > P["max_ext"], dist < -P["max_ext"]
    f = lambda m, a: np.where(m, a, 0.0)
    up, dn = c > o, ~(c > o)
    sL = f(e10 > e20, 1.5) + f((c > vw) & P["use_vwap"], 1.5) + f(hu, 2.0) + f(in_sq, 1.5) + f(crossover(c, bb_up), 3.5) \
        + f((rvol > P["rvol"]) & conv & up, 2.0) + f(ultra & up, 1.5) - f(ext_l, 7.0)
    sS = f(e10 < e20, 1.5) + f((c < vw) & P["use_vwap"], 1.5) + f(~hu, 2.0) + f(in_sq, 1.5) \
        + f((rvol > P["rvol"]) & conv & dn, 2.0) + f(ultra & dn, 1.5) - f(ext_s, 7.0)
    if vix:
        sL = sL - f(vix["danger"], 2.5); sS = sS - f(vix["danger"], 2.5)
    sigL, sigS = (sL >= P["min_score"]), (sS >= P["min_score"])
    # drawing-state logic: a new setup only when not already in that side
    n = len(df); sig = np.zeros(n, dtype=np.int8)
    slL = np.minimum(c - atr * P["risk_mult"], e20).to_numpy()
    slS = np.maximum(c + atr * P["risk_mult"], e20).to_numpy()
    C, H, L = c.to_numpy(), h.to_numpy(), l.to_numpy()
    in_long = in_short = False; cur = None; last_set = -1
    for i in range(120, n):
        if sigL[i] and not in_long:
            R = C[i] - slL[i]; cur = (1, slL[i], C[i] + R * P["tp2"]); in_long, in_short = True, False; sig[i] = 1; last_set = i
        if sigS[i] and not in_short:
            R = slS[i] - C[i]; cur = (-1, slS[i], C[i] - R * P["tp2"]); in_short, in_long = True, False; sig[i] = -1 if sig[i] == 0 else sig[i]; last_set = i
        if cur is not None and i > last_set:
            side, s, t2 = cur
            if (side == 1 and (L[i] <= s or H[i] >= t2)) or (side == -1 and (H[i] >= s or L[i] <= t2)):
                in_long = in_short = False; cur = None
    t = pd.DataFrame({"sig": sig, "sl_long": slL, "sl_short": slS, "atr": atr.to_numpy()}, index=df.index)
    extra = dict(raw_long=int(sigL.sum()), raw_short=int(sigS.sum()))
    return t, dict(P=P, **extra)

# ---------------------------------------------------------------- trades
def build_trades(df, t, tp1=1.5, tp2=2.5):
    C, H, L = df.close.to_numpy(), df.high.to_numpy(), df.low.to_numpy()
    idx = np.flatnonzero(t["sig"].to_numpy() != 0); rows = []
    for i in idx:
        side = int(t["sig"].iloc[i]); e = C[i]
        s = t["sl_long"].iloc[i] if side == 1 else t["sl_short"].iloc[i]
        R = (e - s) if side == 1 else (s - e)
        if R <= 0: continue
        T1, T2 = e + side * R * tp1, e + side * R * tp2
        hh, ll = H[i + 1:], L[i + 1:]
        def first(mask):
            return int(np.argmax(mask)) if mask.any() else 10**9
        if side == 1: isl, i1, i2 = first(ll <= s), first(hh >= T1), first(hh >= T2)
        else:         isl, i1, i2 = first(hh >= s), first(ll <= T1), first(ll <= T2)
        rows.append(dict(time=df.index[i], side=side, entry=e, sl=s, risk_pts=R, risk_atr=R / max(float(t["atr"].iloc[i]), EPS),
                         i_sl=isl, i_tp1=i1, i_tp2=i2))
    tr = pd.DataFrame(rows)
    if tr.empty: return tr
    tr["tp1_win"] = tr.i_tp1 < tr.i_sl
    tr["tp2_win"] = tr.i_tp2 < tr.i_sl
    tr["resolved"] = (tr.i_sl < 10**9) | (tr.i_tp1 < 10**9)
    tr = tr[tr.resolved].copy()
    tr["R_tp1"] = np.where(tr.tp1_win, tp1, -1.0)
    tr["R_tp2"] = np.where(tr.tp2_win, tp2, np.where(tr.i_sl < 10**9, -1.0, np.nan))
    tr["R_split"] = 0.5 * tr.R_tp1 + 0.5 * tr.R_tp2.fillna(-1.0)
    ny = tr.time.dt.tz_convert("America/New_York"); h_ = ny.dt.hour
    tr["session"] = np.select([(h_ >= 19) | (h_ < 3), (h_ >= 3) & (h_ < 8), (h_ >= 8) & (h_ < 17)],
                              ["Asia", "London", "NewYork"], "Other")
    tr["year"] = tr.time.dt.year
    return tr

def stats(tr, col, win_col, label=""):
    x = tr.dropna(subset=[col])
    if len(x) == 0: return dict(label=label, n=0)
    r = x[col]; w = x[win_col] if win_col else (r > 0)
    gp, gl = r[r > 0].sum(), -r[r < 0].sum()
    eq = r.cumsum(); dd = (eq.cummax() - eq).max()
    return dict(label=label, n=len(x), win_rate=round(100 * w.mean(), 1), avg_R=round(r.mean(), 3),
                total_R=round(r.sum(), 1), PF=round(gp / gl, 2) if gl > 0 else np.inf, maxDD_R=round(dd, 1))

def report(name, tr):
    print(f"\n===== {name} =====")
    if tr.empty: print("no trades"); return
    med_pts = tr.risk_pts.median()
    pts_fmt = f"{med_pts:.5f}" if med_pts < 1 else (f"{med_pts:.2f}" if med_pts < 100 else f"{med_pts:.0f}")
    print(f"trades: {len(tr)}  (long {int((tr.side==1).sum())} / short {int((tr.side==-1).sum())})  "
          f"median stop {pts_fmt} pts ({tr.risk_atr.median():.2f} ATR)")
    for col, w, lab in [("R_tp1", "tp1_win", "exit all @TP1 (1.5R)"), ("R_tp2", "tp2_win", "exit all @TP2 (2.5R)"),
                        ("R_split", None, "half TP1 / half TP2")]:
        print(" ", stats(tr, col, w, lab))
    for key in ["session", "year", "side"]:
        print(f"-- by {key} (exit @TP1 / exit @TP2) --")
        for k, g in tr.groupby(key):
            a, b = stats(g, "R_tp1", "tp1_win"), stats(g, "R_tp2", "tp2_win")
            print(f"  {k}: n={a['n']}  TP1 win {a.get('win_rate')}% avgR {a.get('avg_R')} | TP2 win {b.get('win_rate')}% avgR {b.get('avg_R')}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Run QSS baseline backtest.")
    ap.add_argument("target", nargs="?", help="Optional market symbol or CSV path (overrides --markets).")
    ap.add_argument("--data-dir", default=str(DEFAULT_DATA_DIR), help="Directory containing market CSVs and vix_daily.csv.")
    ap.add_argument("--markets", default="US30", help="Comma-separated market names or ALL (default: US30).")
    ap.add_argument("--split", choices=["train", "holdout", "all"], default="train", help="Data split (default: train = 2024-2025).")
    ap.add_argument("--tf", choices=["5min", "15min"], default="5min", help="Bar timeframe (default: 5min).")
    ap.add_argument("--vix", action="store_true", help="Enable daily prior-close VIX filter.")
    ap.add_argument("--vix-path", default=None, help="Optional explicit path to vix_daily.csv.")
    ap.add_argument("--save-trades", action="store_true", help="Write per-market trade CSVs.")
    args = ap.parse_args()

    market_map = resolve_markets([args.target] if args.target else args.markets, data_dir=args.data_dir)
    vix_path = resolve_vix(data_dir=args.data_dir, vix_path=args.vix_path) if args.vix else None
    vix_tag = "VIX on" if args.vix else "VIX off"

    for mk, path in market_map.items():
        df = resample_ohlcv(select_split(load(path), split=args.split), rule=args.tf)
        vx = vix_flags(df, vix_path) if vix_path else None
        print(f"\n[{mk} | tf={args.tf} | split={args.split}] {len(df)} bars, {df.index[0]} -> {df.index[-1]}")
        print("break-even win rate with zero edge: TP1-only 40.0%, TP2-only 28.6%")
        tR, mR = refined_signals(df, vix=vx); trR = build_trades(df, tR); report(f"{mk} {args.tf} REFINED ({vix_tag})", trR)
        tU, mU = ultimate_signals(df, vix=vx); trU = build_trades(df, tU); report(f"{mk} {args.tf} ULTIMATE ({vix_tag})", trU)
        print(f"\n[{mk}] Ultimate raw bars scoring >= threshold:", mU["raw_long"], "long /", mU["raw_short"], "short")
        if args.save_trades:
            prefix = f"{mk.lower()}_{args.tf}"
            trR.to_csv(f"{prefix}_refined_trades.csv", index=False)
            trU.to_csv(f"{prefix}_ultimate_trades.csv", index=False)
