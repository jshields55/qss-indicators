"""
Phase 6 Track B: 5m Empirical Literature & Chart Patterns Lab
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31).
NEVER loads, tunes on, or evaluates 2026 holdout data.

Tests 3 concrete 5m literature / pattern specs with zero look-ahead and 1x/2x costs:
1. Gao, Han, Li & Zhou (2018) Intraday Momentum (SPX500, NAS100, US30, DAX):
   - Predictors at 10:00 ET: (i) prev 16:00 ET close -> 10:00 ET close (|ret| >= 0.75 * 5m ATR)
     and (ii) 09:30 -> 10:00 ET (|ret| >= 0.50 * 30m ATR), plus agreement.
   - Reports BOTH raw signed 15:30 -> 16:00 ET return (no brackets!) and bracketed 2.0 ATR SL
     with 1.0R / 1.5R / 25%@1R+75%@1.5R + 16:00 ET hard exit, with/without 1.25x vol gate.
2. Cash-Open Failed Range Break (GPT Spec C; NY 09:30-09:45 on NAS100/US30/SPX500/DAX,
   London 03:00-03:15 on DAX/XAUUSD):
   - Trigger in next 45m only: fade >= 0.25 * prior 5m ATR sweep beyond range + close back inside.
   - With/without prior 5m ATR >= 1.5x 20-day same-clock median & 2x cost gate (S >= 12.5 * cost_1x).
   - Structural stop 0.25 ATR beyond sweep extreme ([1.5, 3.0] ATR), 1.2R / 1.5R / 25%@1R+75%@1.5R
     (with/without 60m = 12-bar time stop), plus matched clock-time random controls.
3. Raschke "Holy Grail" 5m Trend Pullback & 5m NR7/Compression Pullback
   (NAS100, US30, DAX, XAUUSD, BTCUSD, USDJPY):
   - Completed 15m or 1h ADX(14) >= 25 + EMA10 vs EMA20 trend (strictly shift(1) + ffill).
   - Holy Grail (5m low/high touches EMA20 -> reclaim or breakout of pullback bar extreme)
     and 5m NR7 compression pullback (narrowest 7-bar range touching EMA10/EMA20 -> breakout).
   - Tested with/without 5m ATR >= 1.5x 20-day same-clock median and S >= 12.5 * cost_1x,
     at 1.2R / 1.5R / 2.0R / 25%@1R+75%@1.5R, plus matched vol-gated directional random controls.

Usage:
    PYTHONPATH=/Users/jayshields/qss-algo /Users/jayshields/qss-algo/.venv/bin/python /Users/jayshields/qss-algo/m5_patterns_lab.py
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE

WARMUP_BARS = 200


def causal_clock_median_atr(df: pd.DataFrame, atr: pd.Series, window: int = 20) -> np.ndarray:
    """
    Strictly causal 20-session same-clock median 5m ATR.
    For each bar at NY clock time `hm`, computes the median of the strictly PRIOR `window`
    sessions at that exact `hm` (`shift(1)` before rolling).
    """
    ny = df.index.tz_convert("America/New_York")
    hm = pd.Series(ny.hour * 100 + ny.minute, index=df.index)
    med = atr.groupby(hm).transform(lambda s: s.shift(1).rolling(window, min_periods=10).median())
    return med.to_numpy(dtype=float)


def summarize(arr: np.ndarray) -> tuple[float, float]:
    if len(arr) == 0:
        return np.nan, np.nan
    m = float(np.mean(arr))
    se = float(np.std(arr, ddof=1) / np.sqrt(len(arr))) if len(arr) > 1 else np.nan
    return m, se


def trade_loop(
    O: np.ndarray,
    H: np.ndarray,
    L: np.ndarray,
    C: np.ndarray,
    atr: np.ndarray,
    dates_yr: np.ndarray,
    cost_pts: float,
    entries: list[tuple[int, int, float, float, int, int, int | None]],
    tp1_rr: float,
    tp2_rr: float,
    partial_frac: float = 0.0,
    move_be: bool = False,
    max_bars: int | None = None,
    enforce_cost_gate: bool = False,
) -> dict:
    """
    Simulate pre-determined entries with zero intra-bar look-ahead and sequential non-overlap.
    Each entry tuple: (entry_bar, side, fill_px, stop_pts, sl_start, tp_start, hard_exit_bar)
    """
    n = len(C)
    g_l, n1_l, n2_l, w_l, s_l, y_l = [], [], [], [], [], []
    next_free = 0

    for entry_bar, side, fill_px, risk_pts, sl_start, tp_start, hard_exit in entries:
        if entry_bar < next_free or entry_bar >= n - 1:
            continue
        if not (np.isfinite(fill_px) and np.isfinite(risk_pts) and risk_pts > 0.0):
            continue
        if enforce_cost_gate and risk_pts < 12.5 * cost_pts:
            continue

        sl_px = fill_px - side * risk_pts
        tp1_px = fill_px + side * tp1_rr * risk_pts
        tp2_px = fill_px + side * tp2_rr * risk_pts

        end_bar = n - 1
        if max_bars is not None:
            end_bar = min(end_bar, entry_bar + max_bars)
        if hard_exit is not None:
            end_bar = min(end_bar, hard_exit)

        tp1_hit = False
        cur_sl = sl_px
        realized_R = None
        exit_bar = end_bar

        for k in range(sl_start, end_bar + 1):
            can_tp = k >= tp_start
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
                    rem = 0.0 if move_be else -1.0
                    realized_R = partial_frac * tp1_rr + (1.0 - partial_frac) * rem
                exit_bar = k
                break

            if partial_frac <= 0.0:
                if tp1_t:
                    realized_R = tp1_rr
                    exit_bar = k
                    break
            else:
                if not tp1_hit:
                    if tp1_t:
                        tp1_hit = True
                        if move_be:
                            adverse = (L[k] <= fill_px) if side == 1 else (H[k] >= fill_px)
                            if tp2_t and not adverse:
                                realized_R = partial_frac * tp1_rr + (1.0 - partial_frac) * tp2_rr
                                exit_bar = k
                                break
                            cur_sl = fill_px
                        else:
                            if tp2_t:
                                realized_R = partial_frac * tp1_rr + (1.0 - partial_frac) * tp2_rr
                                exit_bar = k
                                break
                else:
                    if tp2_t:
                        realized_R = partial_frac * tp1_rr + (1.0 - partial_frac) * tp2_rr
                        exit_bar = k
                        break

        if realized_R is None:
            if max_bars is None and hard_exit is None:
                continue  # unresolved at end of TRAIN
            exit_R = side * (C[end_bar] - fill_px) / risk_pts
            if not tp1_hit:
                realized_R = exit_R
            else:
                realized_R = partial_frac * tp1_rr + (1.0 - partial_frac) * exit_R

        cost_R = cost_pts / risk_pts
        g_l.append(realized_R)
        n1_l.append(realized_R - cost_R)
        n2_l.append(realized_R - 2.0 * cost_R)
        w_l.append(1.0 if realized_R > 0 else 0.0)
        s_l.append(side)
        y_l.append(int(dates_yr[entry_bar]))
        next_free = exit_bar + 1

    return dict(
        gross=np.asarray(g_l, dtype=float),
        net1=np.asarray(n1_l, dtype=float),
        net2=np.asarray(n2_l, dtype=float),
        win=np.asarray(w_l, dtype=float),
        side=np.asarray(s_l, dtype=np.int8),
        yr=np.asarray(y_l, dtype=np.int32),
    )


def record_rows(
    spec_group: str,
    variant: str,
    per_mkt_res: dict[str, dict],
    months: float,
    ctrl_map: dict[tuple[str, str], float] | None = None,
    ctrl_key_fn=None,
) -> tuple[dict, list[dict]]:
    """Aggregate per-market trade dicts into pooled + per-market summary rows."""
    mkt_rows = []
    g_all, n1_all, n2_all, w_all, s_all, y_all = [], [], [], [], [], []
    pos1 = pos2 = 0

    for mk, r in per_mkt_res.items():
        n = len(r["gross"])
        gm, gse = summarize(r["gross"])
        n1m, _ = summarize(r["net1"])
        n2m, _ = summarize(r["net2"])
        wr = float(np.mean(r["win"])) * 100.0 if n > 0 else np.nan
        wr_se = float(np.sqrt((wr / 100.0) * (1.0 - wr / 100.0) / n) * 100.0) if n > 0 else np.nan
        lpct = float(np.mean(r["side"] == 1) * 100.0) if n > 0 else np.nan
        if np.isfinite(n1m) and n1m > 0:
            pos1 += 1
        if np.isfinite(n2m) and n2m > 0:
            pos2 += 1
        mkt_rows.append(
            dict(
                spec=spec_group, variant=variant, market=mk, n=n,
                trades_per_mkt_mo=round(n / months, 2),
                long_pct=round(lpct, 1) if np.isfinite(lpct) else np.nan,
                win_rate=round(wr, 2) if np.isfinite(wr) else np.nan,
                SE_win=round(wr_se, 2) if np.isfinite(wr_se) else np.nan,
                gross_avg_R=round(gm, 4) if np.isfinite(gm) else np.nan,
                SE_R=round(gse, 4) if np.isfinite(gse) else np.nan,
                net_1x_R=round(n1m, 4) if np.isfinite(n1m) else np.nan,
                net_2x_R=round(n2m, 4) if np.isfinite(n2m) else np.nan,
            )
        )
        if n > 0:
            g_all.append(r["gross"]); n1_all.append(r["net1"]); n2_all.append(r["net2"])
            w_all.append(r["win"]); s_all.append(r["side"]); y_all.append(r["yr"])

    if g_all:
        G = np.concatenate(g_all); N1 = np.concatenate(n1_all); N2 = np.concatenate(n2_all)
        W = np.concatenate(w_all); S = np.concatenate(s_all); Y = np.concatenate(y_all)
        n_tot = len(G)
        gm, gse = summarize(G)
        n1m, _ = summarize(N1)
        n2m, _ = summarize(N2)
        wr = float(np.mean(W) * 100.0)
        wr_se = float(np.sqrt((wr / 100.0) * (1.0 - wr / 100.0) / n_tot) * 100.0)
        lpct = float(np.mean(S == 1) * 100.0)
        lg = float(np.mean(G[S == 1])) if (S == 1).any() else np.nan
        sg = float(np.mean(G[S == -1])) if (S == -1).any() else np.nan
        ln1 = float(np.mean(N1[S == 1])) if (S == 1).any() else np.nan
        sn1 = float(np.mean(N1[S == -1])) if (S == -1).any() else np.nan
        y24_1 = float(np.mean(N1[Y == 2024])) if (Y == 2024).any() else np.nan
        y25_1 = float(np.mean(N1[Y == 2025])) if (Y == 2025).any() else np.nan
        y24_2 = float(np.mean(N2[Y == 2024])) if (Y == 2024).any() else np.nan
        y25_2 = float(np.mean(N2[Y == 2025])) if (Y == 2025).any() else np.nan
    else:
        n_tot = 0
        gm = gse = n1m = n2m = wr = wr_se = lpct = lg = sg = ln1 = sn1 = y24_1 = y25_1 = y24_2 = y25_2 = np.nan

    ctrl_dir = np.nan
    if ctrl_map is not None and ctrl_key_fn is not None and np.isfinite(lpct):
        kl, ks = ctrl_key_fn()
        c_l, c_s = ctrl_map.get(kl, np.nan), ctrl_map.get(ks, np.nan)
        if np.isfinite(c_l) and np.isfinite(c_s):
            ctrl_dir = round((lpct / 100.0) * c_l + (1.0 - lpct / 100.0) * c_s, 4)

    pooled = dict(
        spec=spec_group, variant=variant, n=n_tot,
        trades_per_mkt_mo=round(n_tot / (len(per_mkt_res) * months), 2),
        long_pct=round(lpct, 1) if np.isfinite(lpct) else np.nan,
        win_rate=round(wr, 2) if np.isfinite(wr) else np.nan,
        SE_win=round(wr_se, 2) if np.isfinite(wr_se) else np.nan,
        gross_avg_R=round(gm, 4) if np.isfinite(gm) else np.nan,
        SE_R=round(gse, 4) if np.isfinite(gse) else np.nan,
        net_1x_R=round(n1m, 4) if np.isfinite(n1m) else np.nan,
        net_2x_R=round(n2m, 4) if np.isfinite(n2m) else np.nan,
        ctrl_dir_gross_R=ctrl_dir,
        pos_mkts_1x=pos1, pos_mkts_2x=pos2,
        long_gross_R=round(lg, 4) if np.isfinite(lg) else np.nan,
        short_gross_R=round(sg, 4) if np.isfinite(sg) else np.nan,
        long_net1_R=round(ln1, 4) if np.isfinite(ln1) else np.nan,
        short_net1_R=round(sn1, 4) if np.isfinite(sn1) else np.nan,
        yr24_net1_R=round(y24_1, 4) if np.isfinite(y24_1) else np.nan,
        yr25_net1_R=round(y25_1, 4) if np.isfinite(y25_1) else np.nan,
        yr24_net2_R=round(y24_2, 4) if np.isfinite(y24_2) else np.nan,
        yr25_net2_R=round(y25_2, 4) if np.isfinite(y25_2) else np.nan,
    )
    return pooled, mkt_rows


def load_5m_prep(market: str, data_dir: Path) -> dict:
    df = qb.load_market(market, data_dir=data_dir, split="train", tf="5min")
    assert not df.empty and df.index.max() < qb.HOLDOUT_START, "Holdout leak!"
    c = df["close"]
    eps = max(float(c.median()) * 1e-7, 1e-9)
    atr_s = qb.rma(qb.true_range(df), 14).clip(lower=eps)
    med_clock = causal_clock_median_atr(df, atr_s, window=20)
    ny = df.index.tz_convert("America/New_York")
    return dict(
        market=market,
        df=df,
        O=df["open"].to_numpy(dtype=float),
        H=df["high"].to_numpy(dtype=float),
        L=df["low"].to_numpy(dtype=float),
        C=c.to_numpy(dtype=float),
        atr=atr_s.to_numpy(dtype=float),
        med_clock=med_clock,
        ny_date=ny.date,
        hm=(ny.hour * 100 + ny.minute).to_numpy(dtype=int),
        yr=df.index.year.to_numpy(dtype=int),
    )


# =====================================================================
# SPEC 1: Gao, Han, Li & Zhou (2018) Intraday Momentum
# =====================================================================
def run_spec1_gao(prepped: dict[str, dict], months: float) -> tuple[list[dict], list[dict]]:
    markets = ["SPX500", "NAS100", "US30", "DAX"]
    pooled_out, mkt_out = [], []

    # Prepare session table per market
    sessions: dict[str, list[dict]] = {}
    for mk in markets:
        p = prepped[mk]
        df = p["df"]
        df30 = qb.resample_ohlcv(df, rule="30min")
        atr30 = qb.rma(qb.true_range(df30), 14).clip(lower=1e-9)
        ny30 = df30.index.tz_convert("America/New_York")
        map30 = {(d, h * 100 + m): float(v) for d, h, m, v in zip(ny30.date, ny30.hour, ny30.minute, atr30.to_numpy())}

        # Group bar indices by NY date
        by_day: dict = {}
        for idx, (d, hm) in enumerate(zip(p["ny_date"], p["hm"])):
            by_day.setdefault(d, {})[int(hm)] = idx

        days = sorted(by_day.keys())
        rows = []
        prev_1600_close = np.nan
        for d in days:
            m = by_day[d]
            if not all(k in m for k in (930, 955, 1525, 1530, 1555)):
                if 1555 in m:
                    prev_1600_close = float(p["C"][m[1555]])
                continue
            i930, i955, i1525, i1530, i1555 = m[930], m[955], m[1525], m[1530], m[1555]
            if i1525 < WARMUP_BARS or not np.isfinite(p["med_clock"][i1525]):
                prev_1600_close = float(p["C"][i1555])
                continue
            atr30_1000 = map30.get((d, 930), np.nan)
            if np.isfinite(prev_1600_close) and np.isfinite(atr30_1000):
                rows.append(
                    dict(
                        yr=int(p["yr"][i1530]),
                        i1530=i1530,
                        i1555=i1555,
                        o1530=float(p["O"][i1530]),
                        c1555=float(p["C"][i1555]),
                        atr1525=float(p["atr"][i1525]),
                        vol125=float(p["atr"][i1525]) >= 1.25 * float(p["med_clock"][i1525]),
                        r1_pts=float(p["C"][i955]) - prev_1600_close,
                        atr955=float(p["atr"][i955]),
                        ropen_pts=float(p["C"][i955]) - float(p["O"][i930]),
                        atr30=atr30_1000,
                    )
                )
            prev_1600_close = float(p["C"][i1555])
        sessions[mk] = rows

    # 1A. Raw signed 15:30 -> 16:00 ET return (no brackets)
    raw_specs = [
        ("gao_r1_all", lambda r: (1 if r["r1_pts"] > 0 else -1) if abs(r["r1_pts"]) >= 0.75 * r["atr955"] else 0),
        ("gao_r1_vol125", lambda r: ((1 if r["r1_pts"] > 0 else -1) if abs(r["r1_pts"]) >= 0.75 * r["atr955"] else 0) if r["vol125"] else 0),
        ("gao_ropen_all", lambda r: (1 if r["ropen_pts"] > 0 else -1) if abs(r["ropen_pts"]) >= 0.50 * r["atr30"] else 0),
        ("gao_ropen_vol125", lambda r: ((1 if r["ropen_pts"] > 0 else -1) if abs(r["ropen_pts"]) >= 0.50 * r["atr30"] else 0) if r["vol125"] else 0),
        ("gao_agree_all", lambda r: (1 if r["r1_pts"] > 0 else -1) if (abs(r["r1_pts"]) >= 0.75 * r["atr955"] and abs(r["ropen_pts"]) >= 0.50 * r["atr30"] and np.sign(r["r1_pts"]) == np.sign(r["ropen_pts"])) else 0),
        ("gao_agree_vol125", lambda r: ((1 if r["r1_pts"] > 0 else -1) if (abs(r["r1_pts"]) >= 0.75 * r["atr955"] and abs(r["ropen_pts"]) >= 0.50 * r["atr30"] and np.sign(r["r1_pts"]) == np.sign(r["ropen_pts"])) else 0) if r["vol125"] else 0),
    ]

    # Deterministic 15:30 random control (L=100%, S=100%, 50/50)
    rng = np.random.default_rng(101)
    rand_sides = {mk: rng.choice([1, -1], size=len(sessions[mk])) for mk in markets}

    def eval_raw(name: str, side_fn) -> dict[str, dict]:
        res_m = {}
        for mk in markets:
            c_pts = COST_PTS_BASE[mk]
            g_l, n1_l, n2_l, w_l, s_l, y_l = [], [], [], [], [], []
            for idx_r, r in enumerate(sessions[mk]):
                sd = side_fn(mk, idx_r, r)
                if sd == 0:
                    continue
                risk = 2.0 * r["atr1525"]
                ret_pts = sd * (r["c1555"] - r["o1530"])
                g_l.append(ret_pts / risk)
                n1_l.append((ret_pts - c_pts) / risk)
                n2_l.append((ret_pts - 2.0 * c_pts) / risk)
                w_l.append(1.0 if ret_pts > 0 else 0.0)
                s_l.append(sd)
                y_l.append(r["yr"])
            res_m[mk] = dict(gross=np.array(g_l), net1=np.array(n1_l), net2=np.array(n2_l), win=np.array(w_l), side=np.array(s_l), yr=np.array(y_l))
        return res_m

    ctrl_raw_map = {}
    for cname, sfn in [
        ("ctrl_1530_long", lambda mk, i, r: 1),
        ("ctrl_1530_short", lambda mk, i, r: -1),
        ("ctrl_1530_5050", lambda mk, i, r: int(rand_sides[mk][i])),
    ]:
        rm = eval_raw(cname, sfn)
        pr, mr = record_rows("SPEC1_GAO_RAW", cname, rm, months)
        ctrl_raw_map[cname] = pr["gross_avg_R"]
        pooled_out.append(pr); mkt_out.extend(mr)

    for sname, sfn in raw_specs:
        rm = eval_raw(sname, lambda mk, i, r, fn=sfn: fn(r))
        pr, mr = record_rows("SPEC1_GAO_RAW", f"RAW_{sname}", rm, months, ctrl_raw_map, lambda: ("ctrl_1530_long", "ctrl_1530_short"))
        pooled_out.append(pr); mkt_out.extend(mr)

    # 1B. Bracketed 2.0 * 5m ATR SL + TP1/TP2 + 16:00 ET hard exit
    def eval_bracket(side_fn, tp1: float, tp2: float, pfrac: float, move_be: bool, cost_gate: bool) -> dict[str, dict]:
        res_m = {}
        for mk in markets:
            p = prepped[mk]
            entries = []
            for idx_r, r in enumerate(sessions[mk]):
                sd = side_fn(mk, idx_r, r)
                if sd == 0:
                    continue
                # Entry at 15:30 open, SL & TP checked across [15:30..15:55] = [i1530..i1555]
                entries.append((r["i1530"], sd, r["o1530"], 2.0 * r["atr1525"], r["i1530"], r["i1530"], r["i1555"]))
            res_m[mk] = trade_loop(p["O"], p["H"], p["L"], p["C"], p["atr"], p["yr"], COST_PTS_BASE[mk], entries, tp1, tp2, pfrac, move_be, enforce_cost_gate=cost_gate)
        return res_m

    ctrl_b_map = {}
    for tp1, tp2, pfrac, mbe, tag in [(1.0, 1.0, 0.0, False, "TP1.0"), (1.5, 1.5, 0.0, False, "TP1.5"), (1.0, 1.5, 0.25, False, "P25_1.0_1.5"), (1.0, 1.5, 0.25, True, "P25_1.0_1.5_BE")]:
        for cname, sfn in [(f"ctrl_b_long_{tag}", lambda mk, i, r: 1), (f"ctrl_b_short_{tag}", lambda mk, i, r: -1)]:
            rm = eval_bracket(sfn, tp1, tp2, pfrac, mbe, False)
            pr, mr = record_rows("SPEC1_GAO_BRACKET", cname, rm, months)
            ctrl_b_map[cname] = pr["gross_avg_R"]
            pooled_out.append(pr); mkt_out.extend(mr)

        for sname, sfn in raw_specs:
            for cg in (False, True):
                vname = f"BRK_{sname}_{tag}{'_CG' if cg else ''}"
                rm = eval_bracket(lambda mk, i, r, fn=sfn: fn(r), tp1, tp2, pfrac, mbe, cg)
                pr, mr = record_rows("SPEC1_GAO_BRACKET", vname, rm, months, ctrl_b_map, lambda t=tag: (f"ctrl_b_long_{t}", f"ctrl_b_short_{t}"))
                pooled_out.append(pr); mkt_out.extend(mr)

    return pooled_out, mkt_out


# =====================================================================
# SPEC 2: Cash-Open Failed Range Break (GPT Spec C)
# =====================================================================
def run_spec2_frb(prepped: dict[str, dict], months: float) -> tuple[list[dict], list[dict]]:
    configs = [
        ("NY_0930_0945", ["NAS100", "US30", "SPX500", "DAX"], 930, 945, 1030),
        ("LDN_0300_0315", ["DAX", "XAUUSD"], 300, 315, 400),
    ]
    pooled_out, mkt_out = [], []
    rng = np.random.default_rng(202)

    for sess_name, mkts, r_start, t_start, t_end in configs:
        # Build causal session range & triggers
        trig_cache: dict[tuple[str, bool], list[tuple[int, int, float, float, int, int, int | None]]] = {}
        rand_cache: dict[tuple[str, int], list[tuple[int, int, float, float, int, int, int | None]]] = {}

        for mk in mkts:
            p = prepped[mk]
            O, H, L, C, atr, med_c, hm, days = p["O"], p["H"], p["L"], p["C"], p["atr"], p["med_clock"], p["hm"], p["ny_date"]
            n = len(C)

            # Group by NY date
            day_bars: dict = {}
            for i in range(WARMUP_BARS, n - 2):
                day_bars.setdefault(days[i], []).append(i)

            for vg in (False, True):
                trig_cache[(mk, vg)] = []
            rand_cache[(mk, 1)] = []
            rand_cache[(mk, -1)] = []

            for d, idxs in sorted(day_bars.items()):
                r_bars = [i for i in idxs if r_start <= hm[i] < t_start]
                w_bars = [i for i in idxs if t_start <= hm[i] < t_end]
                if len(r_bars) < 3 or len(w_bars) == 0:
                    continue
                r_hi = float(np.max(H[r_bars]))
                r_lo = float(np.min(L[r_bars]))

                # Random clock-time control: pick 1 random bar inside w_bars
                ri = int(rng.choice(w_bars))
                if ri + 1 < n:
                    r_stop = 2.0 * float(atr[ri])
                    rand_cache[(mk, 1)].append((ri + 1, 1, float(O[ri + 1]), r_stop, ri + 1, ri + 1, None))
                    rand_cache[(mk, -1)].append((ri + 1, -1, float(O[ri + 1]), r_stop, ri + 1, ri + 1, None))

                fired_ungated = False
                fired_gated = False
                for i in w_bars:
                    if i + 1 >= n or not np.isfinite(med_c[i]):
                        continue
                    prior_atr = float(atr[i - 1])
                    vol_ok = prior_atr >= 1.5 * float(med_c[i])
                    # Long fade: sweep below r_lo by >= 0.25*prior_atr and close back above r_lo
                    bull_f = (L[i] <= r_lo - 0.25 * prior_atr) and (C[i] > r_lo)
                    bear_f = (H[i] >= r_hi + 0.25 * prior_atr) and (C[i] < r_hi)
                    if bull_f and not bear_f:
                        sd = 1
                        fill_px = float(O[i + 1])
                        raw_sl = float(L[i]) - 0.25 * prior_atr
                        stop_pts = float(np.clip(fill_px - raw_sl, 1.5 * atr[i], 3.0 * atr[i]))
                    elif bear_f and not bull_f:
                        sd = -1
                        fill_px = float(O[i + 1])
                        raw_sl = float(H[i]) + 0.25 * prior_atr
                        stop_pts = float(np.clip(raw_sl - fill_px, 1.5 * atr[i], 3.0 * atr[i]))
                    else:
                        continue

                    if not fired_ungated:
                        trig_cache[(mk, False)].append((i + 1, sd, fill_px, stop_pts, i + 1, i + 1, None))
                        fired_ungated = True
                    if vol_ok and not fired_gated:
                        trig_cache[(mk, True)].append((i + 1, sd, fill_px, stop_pts, i + 1, i + 1, None))
                        fired_gated = True

        # Run controls + variants
        exits = [
            (1.2, 1.2, 0.0, False, None, "TP1.2"),
            (1.5, 1.5, 0.0, False, None, "TP1.5"),
            (1.0, 1.5, 0.25, False, None, "P25_1.0_1.5"),
            (1.0, 1.5, 0.25, True, None, "P25_1.0_1.5_BE"),
            (1.2, 1.2, 0.0, False, 12, "TP1.2_T60m"),
            (1.5, 1.5, 0.0, False, 12, "TP1.5_T60m"),
            (1.0, 1.5, 0.25, True, 12, "P25_1.0_1.5_BE_T60m"),
        ]
        ctrl_map = {}
        for tp1, tp2, pf, mbe, mb, etag in exits:
            for sd_lbl, sd_val in (("L", 1), ("S", -1)):
                rm_c = {mk: trade_loop(prepped[mk]["O"], prepped[mk]["H"], prepped[mk]["L"], prepped[mk]["C"], prepped[mk]["atr"], prepped[mk]["yr"], COST_PTS_BASE[mk], rand_cache[(mk, sd_val)], tp1, tp2, pf, mbe, mb, False) for mk in mkts}
                pr_c, mr_c = record_rows(f"SPEC2_FRB_{sess_name}", f"CTRL_{sess_name}_{sd_lbl}_{etag}", rm_c, months)
                ctrl_map[f"{sd_lbl}_{etag}"] = pr_c["gross_avg_R"]
                pooled_out.append(pr_c); mkt_out.extend(mr_c)

            for vg in (False, True):
                for cg in (False, True):
                    rm_v = {mk: trade_loop(prepped[mk]["O"], prepped[mk]["H"], prepped[mk]["L"], prepped[mk]["C"], prepped[mk]["atr"], prepped[mk]["yr"], COST_PTS_BASE[mk], trig_cache[(mk, vg)], tp1, tp2, pf, mbe, mb, cg) for mk in mkts}
                    vname = f"FRB_{sess_name}_{'VG15' if vg else 'noVG'}_{'CG' if cg else 'noCG'}_{etag}"
                    pr_v, mr_v = record_rows(f"SPEC2_FRB_{sess_name}", vname, rm_v, months, ctrl_map, lambda t=etag: (f"L_{t}", f"S_{t}"))
                    pooled_out.append(pr_v); mkt_out.extend(mr_v)

    return pooled_out, mkt_out


# =====================================================================
# SPEC 3: Raschke "Holy Grail" 5m Pullback & 5m NR7 Pullback
# =====================================================================
def run_spec3_raschke_nr7(prepped: dict[str, dict], months: float) -> tuple[list[dict], list[dict]]:
    mkts = ["NAS100", "US30", "DAX", "XAUUSD", "BTCUSD", "USDJPY"]
    pooled_out, mkt_out = [], []
    rng = np.random.default_rng(303)

    # Precompute triggers per market
    trig_store: dict[tuple[str, str, str, bool], list] = {}  # (mk, htf_rule, pat, vg)
    rand_store: dict[tuple[str, bool, int], list] = {}

    for mk in mkts:
        p = prepped[mk]
        df = p["df"]
        O, H, L, C, atr, med_c = p["O"], p["H"], p["L"], p["C"], p["atr"], p["med_clock"]
        n = len(C)
        e10 = qb.ema(df["close"], 10).to_numpy(dtype=float)
        e20 = qb.ema(df["close"], 20).to_numpy(dtype=float)
        bar_rng = H - L
        # NR7: current 5m bar range is strictly smallest (<=) of last 7 bars
        nr7 = (pd.Series(bar_rng).rolling(7).min().to_numpy() == bar_rng)
        vol_ok_arr = np.isfinite(med_c) & (atr >= 1.5 * med_c)

        # Matched vol-gated & ungated random entries
        for vg in (False, True):
            pool = np.flatnonzero((np.arange(n) >= WARMUP_BARS) & (np.arange(n) < n - 5) & (vol_ok_arr if vg else True))
            k = min(len(pool), 4000)
            pick = np.sort(rng.choice(pool, size=k, replace=False)) if len(pool) > 0 else np.array([], dtype=int)
            rand_store[(mk, vg, 1)] = [(int(i + 1), 1, float(O[i + 1]), 2.0 * float(atr[i]), int(i + 1), int(i + 1), None) for i in pick]
            rand_store[(mk, vg, -1)] = [(int(i + 1), -1, float(O[i + 1]), 2.0 * float(atr[i]), int(i + 1), int(i + 1), None) for i in pick]

        for htf_rule in ("15min", "1h"):
            df_h = qb.resample_ohlcv(df, rule=htf_rule)
            _, _, adx_h = qb.dmi(df_h, 14, 14)
            e10_h = qb.ema(df_h["close"], 10)
            e20_h = qb.ema(df_h["close"], 20)
            up_h = ((adx_h >= 25.0) & (e10_h > e20_h)).shift(1).reindex(df.index, method="ffill").fillna(False).to_numpy(dtype=bool)
            dn_h = ((adx_h >= 25.0) & (e10_h < e20_h)).shift(1).reindex(df.index, method="ffill").fillna(False).to_numpy(dtype=bool)

            for pat in ("hg_reclaim", "hg_stop", "nr7_stop"):
                for vg in (False, True):
                    trig_store[(mk, htf_rule, pat, vg)] = []

            for i in range(WARMUP_BARS, n - 5):
                if not (up_h[i] or dn_h[i]):
                    continue
                sd = 1 if up_h[i] else -1
                v_ok = bool(vol_ok_arr[i])

                # 1. Holy Grail Reclaim (close back across EMA20 -> next_open, 2.0 ATR stop or pullback extreme)
                hg_touch = (L[i] <= e20[i]) if sd == 1 else (H[i] >= e20[i])
                hg_rec = hg_touch and ((C[i] > e20[i] and C[i] > O[i]) if sd == 1 else (C[i] < e20[i] and C[i] < O[i]))
                if hg_rec:
                    fill_px = float(O[i + 1])
                    stop_pts = 2.0 * float(atr[i])
                    trig_store[(mk, htf_rule, "hg_reclaim", False)].append((i + 1, sd, fill_px, stop_pts, i + 1, i + 1, None))
                    if v_ok:
                        trig_store[(mk, htf_rule, "hg_reclaim", True)].append((i + 1, sd, fill_px, stop_pts, i + 1, i + 1, None))

                # 2. Classic Holy Grail Buy/Sell Stop above/below pullback bar extreme within next 3 bars
                if hg_touch:
                    trig_px = float(H[i]) if sd == 1 else float(L[i])
                    # Stop below pullback bar low (clamped [1.0, 2.5] ATR)
                    for j in range(i + 1, min(i + 4, n - 1)):
                        if sd == 1:
                            if O[j] <= L[i]:
                                break
                            if O[j] >= trig_px:
                                fp = float(O[j])
                                sp = float(np.clip(fp - float(L[i]), 1.0 * atr[i], 2.5 * atr[i]))
                                trig_store[(mk, htf_rule, "hg_stop", False)].append((j, 1, fp, sp, j, j + 1, None))
                                if v_ok:
                                    trig_store[(mk, htf_rule, "hg_stop", True)].append((j, 1, fp, sp, j, j + 1, None))
                                break
                            if H[j] >= trig_px:
                                fp = trig_px
                                sp = float(np.clip(fp - float(L[i]), 1.0 * atr[i], 2.5 * atr[i]))
                                trig_store[(mk, htf_rule, "hg_stop", False)].append((j, 1, fp, sp, j, j + 1, None))
                                if v_ok:
                                    trig_store[(mk, htf_rule, "hg_stop", True)].append((j, 1, fp, sp, j, j + 1, None))
                                break
                            if L[j] <= L[i]:
                                break
                        else:
                            if O[j] >= H[i]:
                                break
                            if O[j] <= trig_px:
                                fp = float(O[j])
                                sp = float(np.clip(float(H[i]) - fp, 1.0 * atr[i], 2.5 * atr[i]))
                                trig_store[(mk, htf_rule, "hg_stop", False)].append((j, -1, fp, sp, j, j + 1, None))
                                if v_ok:
                                    trig_store[(mk, htf_rule, "hg_stop", True)].append((j, -1, fp, sp, j, j + 1, None))
                                break
                            if L[j] <= trig_px:
                                fp = trig_px
                                sp = float(np.clip(float(H[i]) - fp, 1.0 * atr[i], 2.5 * atr[i]))
                                trig_store[(mk, htf_rule, "hg_stop", False)].append((j, -1, fp, sp, j, j + 1, None))
                                if v_ok:
                                    trig_store[(mk, htf_rule, "hg_stop", True)].append((j, -1, fp, sp, j, j + 1, None))
                                break
                            if H[j] >= H[i]:
                                break

                # 3. 5m NR7 Compression Pullback (NR7 bar touching EMA10 or EMA20 inside HTF trend)
                nr7_pb = nr7[i] and ((L[i] <= e10[i] and C[i] >= e20[i]) if sd == 1 else (H[i] >= e10[i] and C[i] <= e20[i]))
                if nr7_pb:
                    trig_px = float(H[i]) if sd == 1 else float(L[i])
                    for j in range(i + 1, min(i + 4, n - 1)):
                        if sd == 1:
                            if O[j] <= L[i]:
                                break
                            if O[j] >= trig_px or H[j] >= trig_px:
                                fp = float(O[j]) if O[j] >= trig_px else trig_px
                                sp = float(np.clip(fp - float(L[i]), 1.0 * atr[i], 2.5 * atr[i]))
                                trig_store[(mk, htf_rule, "nr7_stop", False)].append((j, 1, fp, sp, j, j + 1, None))
                                if v_ok:
                                    trig_store[(mk, htf_rule, "nr7_stop", True)].append((j, 1, fp, sp, j, j + 1, None))
                                break
                            if L[j] <= L[i]:
                                break
                        else:
                            if O[j] >= H[i]:
                                break
                            if O[j] <= trig_px or L[j] <= trig_px:
                                fp = float(O[j]) if O[j] <= trig_px else trig_px
                                sp = float(np.clip(float(H[i]) - fp, 1.0 * atr[i], 2.5 * atr[i]))
                                trig_store[(mk, htf_rule, "nr7_stop", False)].append((j, -1, fp, sp, j, j + 1, None))
                                if v_ok:
                                    trig_store[(mk, htf_rule, "nr7_stop", True)].append((j, -1, fp, sp, j, j + 1, None))
                                break
                            if H[j] >= H[i]:
                                break

    exits = [
        (1.2, 1.2, 0.0, False, "TP1.2"),
        (1.5, 1.5, 0.0, False, "TP1.5"),
        (2.0, 2.0, 0.0, False, "TP2.0"),
        (1.0, 1.5, 0.25, False, "P25_1.0_1.5"),
        (1.0, 1.5, 0.25, True, "P25_1.0_1.5_BE"),
    ]
    ctrl_map = {}
    for tp1, tp2, pf, mbe, etag in exits:
        for vg in (False, True):
            for sd_lbl, sd_val in (("L", 1), ("S", -1)):
                rm_c = {mk: trade_loop(prepped[mk]["O"], prepped[mk]["H"], prepped[mk]["L"], prepped[mk]["C"], prepped[mk]["atr"], prepped[mk]["yr"], COST_PTS_BASE[mk], rand_store[(mk, vg, sd_val)], tp1, tp2, pf, mbe, None, False) for mk in mkts}
                cname = f"CTRL_S3_{'VG15' if vg else 'noVG'}_{sd_lbl}_{etag}"
                pr_c, mr_c = record_rows("SPEC3_RASCHKE_NR7", cname, rm_c, months)
                ctrl_map[cname] = pr_c["gross_avg_R"]
                pooled_out.append(pr_c); mkt_out.extend(mr_c)

            for htf_rule in ("15min", "1h"):
                for pat in ("hg_reclaim", "hg_stop", "nr7_stop"):
                    for cg in (False, True):
                        rm_v = {mk: trade_loop(prepped[mk]["O"], prepped[mk]["H"], prepped[mk]["L"], prepped[mk]["C"], prepped[mk]["atr"], prepped[mk]["yr"], COST_PTS_BASE[mk], trig_store[(mk, htf_rule, pat, vg)], tp1, tp2, pf, mbe, None, cg) for mk in mkts}
                        vname = f"S3_{htf_rule}_{pat}_{'VG15' if vg else 'noVG'}_{'CG' if cg else 'noCG'}_{etag}"
                        pr_v, mr_v = record_rows(
                            "SPEC3_RASCHKE_NR7",
                            vname,
                            rm_v,
                            months,
                            ctrl_map,
                            lambda v_=vg, t=etag: (f"CTRL_S3_{'VG15' if v_ else 'noVG'}_L_{t}", f"CTRL_S3_{'VG15' if v_ else 'noVG'}_S_{t}"),
                        )
                        pooled_out.append(pr_v); mkt_out.extend(mr_v)

    return pooled_out, mkt_out


def main() -> None:
    parser = argparse.ArgumentParser(description="Phase 6 Track B: 5m Literature & Chart Patterns (TRAIN ONLY).")
    parser.add_argument("--data-dir", default=str(qb.DEFAULT_DATA_DIR))
    parser.add_argument("--out-dir", default="/Users/jayshields/qss-algo")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    out_dir = Path(args.out_dir)

    needed_mkts = ["SPX500", "NAS100", "US30", "DAX", "XAUUSD", "BTCUSD", "USDJPY"]
    prepped = {mk: load_5m_prep(mk, data_dir) for mk in needed_mkts}
    months = 24.0  # 2024-01-01 to 2025-12-31

    p1, m1 = run_spec1_gao(prepped, months)
    p2, m2 = run_spec2_frb(prepped, months)
    p3, m3 = run_spec3_raschke_nr7(prepped, months)

    df_pool = pd.DataFrame(p1 + p2 + p3)
    df_mkt = pd.DataFrame(m1 + m2 + m3)
    df_pool.to_csv(out_dir / "m5_patterns_results.csv", index=False)
    df_mkt.to_csv(out_dir / "m5_patterns_per_market_results.csv", index=False)

    pd.set_option("display.width", 230)
    pd.set_option("display.max_columns", 25)
    non_ctrl = df_pool[~df_pool["variant"].str.startswith(("ctrl_", "CTRL_"))]

    print("\n" + "=" * 120)
    print(f"5m LITERATURE & CHART PATTERNS SUMMARY ({len(non_ctrl)} strategy variants + {len(df_pool)-len(non_ctrl)} controls, TRAIN 2024-2025)")
    print(f"  net_1x_R > 0: {int((non_ctrl['net_1x_R'] > 0).sum())} / {len(non_ctrl)}")
    print(f"  net_2x_R > 0: {int((non_ctrl['net_2x_R'] > 0).sum())} / {len(non_ctrl)}")
    print(f"  net_2x_R >= +0.10: {int((non_ctrl['net_2x_R'] >= 0.10).sum())} / {len(non_ctrl)}")
    print("=" * 120)

    cols = ["spec", "variant", "n", "trades_per_mkt_mo", "long_pct", "win_rate", "gross_avg_R", "SE_R", "net_1x_R", "net_2x_R", "ctrl_dir_gross_R", "pos_mkts_2x", "long_net1_R", "short_net1_R", "yr24_net2_R", "yr25_net2_R"]
    print("\n--- SPEC 1A: GAO (2018) RAW 15:30->16:00 ET RETURN ---")
    print(df_pool[df_pool["spec"] == "SPEC1_GAO_RAW"][cols].to_string(index=False))

    print("\n--- TOP 15 BY net_2x_R (min n=50) ---")
    print(non_ctrl[non_ctrl["n"] >= 50].sort_values("net_2x_R", ascending=False).head(15)[cols].to_string(index=False))

    print("\n--- BEST VARIANT PER SPEC ---")
    bf = non_ctrl[non_ctrl["n"] >= 30].sort_values("net_2x_R", ascending=False).groupby("spec", as_index=False).first()
    print(bf[cols].to_string(index=False))


if __name__ == "__main__":
    main()
