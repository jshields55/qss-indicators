"""
Phase 6 Track A — MTF 1h -> 5m C2a & Cost-Gated 15m/30m C2a Lab.
STRICTLY TRAIN SPLIT (2024-01-01 to 2025-12-31 ONLY) -- NEVER touches 2026 holdout!

Tests across ALL 9 markets AND CORE5 (NAS100, US30, DAX, XAUUSD, BTCUSD):
1. Parent 1h passive C2a baseline simulated on 5m bars (zone_edge, [0.5, 2.5] 1h ATR SL):
   TP=2.5R, TP=2.0R, 25%@1R+75%@2R, TP=1.5R (ungated & cost-gated stop >= 12.5*cost_1x).
2. GPT Spec A (1h C2a -> 5m first-touch reclaim): first completed 5m bar touching proximal
   1h FVG edge closes strictly back in trend direction; enter next 5m open if within
   0.25 ATR(1h) of edge, keeping 1h structural SL ([0.5, 2.5] 1h ATR). Reports BOTH per-fill
   and per-parent-zone expectancy.
3. Claude Spec A (1h C2a -> 5m sweep+reclaim): inside active 1h FVG zone, 5m sweeps a causal
   5m swing (left=3, right=3) and closes back in trend direction; tests 1h structural SL and
   5m sweep SL (cost-gated) with TP1=1R(BE)+TP2=2.5R, 2.0R, 25%@1R+75%@2R.
4. Higher-frequency 30min & 15min C2a (FVG >= 0.30 ATR + max(RVOL[0], RVOL[1]) >= 1.5),
   WITH and WITHOUT cost gate stop_pts >= 12.5 * cost_1x.
5. 5m micro-FVG aligned with active 1h C2a OR 1h HTF bias, WITH/WITHOUT cost gate.

Logs all variants (ALL9 & CORE5 scopes) to m5_mtf_c2a_results.csv and
m5_mtf_c2a_per_market_results.csv.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE
from ob_smc_lab import confirmed_swing_pivots, detect_smc_signals

CORE5 = ["NAS100", "US30", "DAX", "XAUUSD", "BTCUSD"]
TRAIN_MONTHS = 24.0


def _build_1h_c2a_parents(df_1h: pd.DataFrame) -> list[dict]:
    """
    Build completed 1h C2a parent FVGs (`gap >= 0.30 ATR_1h`, `max(rvol[t], rvol[t-1]) >= 1.5`).
    Each parent becomes active strictly AFTER its 1h bar closes (`active_from = t_open + 1h`).
    """
    smc = detect_smc_signals(df_1h, left=5, right=5)
    fvg = smc["fvg_mit"]
    sig = fvg["sig"]
    zt = fvg["zone_top"]
    zb = fvg["zone_bot"]
    ssl = fvg["struct_sl"]

    c = df_1h["close"].to_numpy(dtype=float)
    v = df_1h["volume"].to_numpy(dtype=float)
    eps = max(float(np.median(c)) * 1e-7, 1e-9)
    atr_1h = qb.rma(qb.true_range(df_1h), 14).clip(lower=eps).to_numpy(dtype=float)
    avg_v = df_1h["volume"].rolling(20).mean().to_numpy(dtype=float)
    rvol = np.where(avg_v > 0, v / avg_v, 0.0)
    rv_prev = np.roll(rvol, 1); rv_prev[0] = 0.0

    c2a_mask = (sig != 0) & (np.maximum(rvol, rv_prev) >= 1.5)
    parents = []
    idx_1h = df_1h.index
    for t in np.flatnonzero(c2a_mask):
        side = int(sig[t])
        c_i = float(c[t])
        a_i = float(atr_1h[t])
        ssl_i = float(ssl[t])
        raw_r = (c_i - ssl_i) if side == 1 else (ssl_i - c_i)
        r_ref = float(np.clip(raw_r, 0.50 * a_i, 2.50 * a_i))
        parents.append(dict(
            active_ts=idx_1h[t] + pd.Timedelta(hours=1),
            side=side,
            c_1h=c_i,
            atr_1h=a_i,
            zt=float(zt[t]),
            zb=float(zb[t]),
            ssl_1h=ssl_i,
            inv_tp=c_i + side * 2.5 * r_ref,
        ))
    return parents


def _compute_c2a_tf_signals(df: pd.DataFrame, left: int = 5, right: int = 5) -> dict:
    """Compute C2a FVG_MIT signals + directional random controls on a given timeframe DataFrame."""
    smc = detect_smc_signals(df, left=left, right=right)
    fvg = smc["fvg_mit"]
    sig = fvg["sig"]
    c = df["close"].to_numpy(dtype=float)
    v = df["volume"].to_numpy(dtype=float)
    eps = max(float(np.median(c)) * 1e-7, 1e-9)
    atr = qb.rma(qb.true_range(df), 14).clip(lower=eps).to_numpy(dtype=float)
    avg_v = df["volume"].rolling(20).mean().to_numpy(dtype=float)
    rvol = np.where(avg_v > 0, v / avg_v, 0.0)
    rv_prev = np.roll(rvol, 1); rv_prev[0] = 0.0
    c2a_sig = np.where((sig != 0) & (np.maximum(rvol, rv_prev) >= 1.5), sig, 0).astype(np.int8)

    return dict(
        df=df,
        O=df["open"].to_numpy(dtype=float).tolist(),
        H=df["high"].to_numpy(dtype=float).tolist(),
        L=df["low"].to_numpy(dtype=float).tolist(),
        C=c.tolist(),
        atr=atr.tolist(),
        years=df.index.year.to_numpy(),
        fvg_sig=sig,
        c2a_sig=c2a_sig,
        zt=fvg["zone_top"],
        zb=fvg["zone_bot"],
        ssl=fvg["struct_sl"],
    )


def prepare_market_phase6(market: str, data_dir: Path) -> dict:
    df_5m = qb.load_market(market, data_dir=data_dir, split="train", tf="5min")
    assert not df_5m.empty, f"Empty train split for {market}"
    assert df_5m.index.max() < qb.HOLDOUT_START, "Holdout leakage!"

    df_15m = qb.resample_ohlcv(df_5m, "15min")
    df_30m = qb.resample_ohlcv(df_5m, "30min")
    df_1h = qb.resample_ohlcv(df_5m, "1h")

    parents_1h = _build_1h_c2a_parents(df_1h)
    idx_5m = df_5m.index
    n5 = len(df_5m)

    # Map each parent 1h FVG to its first 5m bar >= active_ts (strictly after 1h bar closes).
    # Parent-entry simulations below begin on the following 5m bar because Pine arms
    # at the close of this first bar and cannot process a fill on its arming bar.
    for p in parents_1h:
        p["start_5m"] = int(np.searchsorted(idx_5m, p["active_ts"], side="left"))

    # 5m causal swings (left=3, right=3) for Claude Spec A sweep+reclaim
    h5 = df_5m["high"].to_numpy(dtype=float)
    l5 = df_5m["low"].to_numpy(dtype=float)
    is_sh3, is_sl3 = confirmed_swing_pivots(h5, l5, left=3, right=3)
    last_sh3 = np.full(n5, np.nan)
    last_sl3 = np.full(n5, np.nan)
    cur_h = np.nan; cur_l = np.nan
    for idx in range(6, n5):
        if is_sh3[idx]: cur_h = h5[idx - 3]
        if is_sl3[idx]: cur_l = l5[idx - 3]
        last_sh3[idx] = cur_h
        last_sl3[idx] = cur_l

    # Completed 1h HTF trend mapped onto 5m (strictly shift(1) completed 1h bar)
    hu_1h_5m, hd_1h_5m = qb.htf_trend(df_5m, "1h", 10, 20)

    # Active 1h C2a directional mask on 5m bars (strictly non-anticipative: active for up to 192 5m bars from start_5m while not breached)
    act_1h_bull = np.zeros(n5, dtype=bool)
    act_1h_bear = np.zeros(n5, dtype=bool)
    c5 = df_5m["close"].to_numpy(dtype=float)
    for p in parents_1h:
        s5 = p["start_5m"]
        if s5 >= n5 - 2:
            continue
        end5 = min(s5 + 192, n5)
        if p["side"] == 1:
            # Find first breach of zb on 5m close
            breach = np.flatnonzero(c5[s5:end5] < p["zb"])
            stop5 = s5 + int(breach[0]) if len(breach) > 0 else end5
            act_1h_bull[s5:stop5] = True
        else:
            breach = np.flatnonzero(c5[s5:end5] > p["zt"])
            stop5 = s5 + int(breach[0]) if len(breach) > 0 else end5
            act_1h_bear[s5:stop5] = True

    tf_packs = {
        "5min": _compute_c2a_tf_signals(df_5m, left=5, right=5),
        "15min": _compute_c2a_tf_signals(df_15m, left=5, right=5),
        "30min": _compute_c2a_tf_signals(df_30m, left=5, right=5),
        "1h": _compute_c2a_tf_signals(df_1h, left=5, right=5),
    }

    # Add matched directional random controls on 5min, 15min, 30min, 1h
    for tf, pk in tf_packs.items():
        n = len(pk["C"])
        rng = np.random.default_rng({"5min": 605, "15min": 615, "30min": 630, "1h": 601}[tf])
        tgt_n = {"5min": 6000, "15min": 3500, "30min": 2200, "1h": 1500}[tf]
        cand = np.arange(120, max(121, n - 50))
        pick = np.sort(rng.choice(cand, min(tgt_n, len(cand)), replace=False))
        rL = np.zeros(n, dtype=np.int8); rL[pick] = 1
        rS = np.zeros(n, dtype=np.int8); rS[pick] = -1
        pk["rand_long"] = rL
        pk["rand_short"] = rS

    return dict(
        market=market,
        parents_1h=parents_1h,
        last_sh3=last_sh3,
        last_sl3=last_sl3,
        hu_1h_5m=hu_1h_5m.to_numpy(dtype=bool),
        hd_1h_5m=hd_1h_5m.to_numpy(dtype=bool),
        act_1h_bull=act_1h_bull,
        act_1h_bear=act_1h_bear,
        tf_packs=tf_packs,
    )


def _resolve_trade(
    O, H, L, C, side: int, fill_px: float, sl_px: float, dist: float,
    ss: int, ts: int, end_idx: int,
    tp1_rr: float, tp2_rr: float, partial_frac: float, move_be: bool,
) -> tuple[float | None, int]:
    tp1_px = fill_px + side * tp1_rr * dist
    tp2_px = fill_px + side * tp2_rr * dist
    tp1_hit = False
    cur_sl = sl_px
    for k in range(ss, end_idx):
        can_tp = k >= ts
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
                return -1.0, k
            rem = 0.0 if move_be else -1.0
            return partial_frac * tp1_rr + (1.0 - partial_frac) * rem, k

        if partial_frac <= 0.0 and not move_be:
            if tp1_t:
                return tp1_rr, k
        elif partial_frac <= 0.0 and move_be:
            # 0% partial at TP1 (just move SL to BE at TP1), 100% target at TP2
            if not tp1_hit:
                if tp1_t:
                    tp1_hit = True
                    adverse = (L[k] <= fill_px) if side == 1 else (H[k] >= fill_px)
                    if tp2_t and not adverse:
                        return tp2_rr, k
                    cur_sl = fill_px
            else:
                if tp2_t:
                    return tp2_rr, k
        else:
            if not tp1_hit:
                if tp1_t:
                    tp1_hit = True
                    if move_be:
                        adverse = (L[k] <= fill_px) if side == 1 else (H[k] >= fill_px)
                        if tp2_t and not adverse:
                            return partial_frac * tp1_rr + (1.0 - partial_frac) * tp2_rr, k
                        cur_sl = fill_px
                    else:
                        if tp2_t:
                            return partial_frac * tp1_rr + (1.0 - partial_frac) * tp2_rr, k
            else:
                if tp2_t:
                    return partial_frac * tp1_rr + (1.0 - partial_frac) * tp2_rr, k
    return None, end_idx - 1


def _tv_path_pts(o: float, h: float, l: float, side: int) -> tuple[float, float, bool]:
    dh = abs(o - h)
    dl = abs(o - l)
    is_tie = (dh == dl)
    h_first = (side == -1) if is_tie else (dh < dl)
    return (h, l, is_tie) if h_first else (l, h, is_tie)


def _seg_hits(a: float, b: float, lvl: float) -> bool:
    return min(a, b) <= lvl <= max(a, b)


def _tv_resolve_trade(
    O, H, L, C, side: int, fpx: float, lpx: float, dist: float,
    eb: int, fill_from_open: bool, end_idx: int,
    tp1_rr: float, tp2_rr: float, partial_frac: float, move_be: bool,
) -> tuple[float | None, int, int]:
    """Contract 2a + TV inferred OHLC path (open -> nearer extreme -> farther extreme -> close)."""
    sl_px = lpx - side * dist
    tp1_px = lpx + side * tp1_rr * dist
    tp2_px = lpx + side * tp2_rr * dist
    tp1_hit = False
    cur_sl = sl_px
    realized_partial = 0.0
    rem_frac = 1.0
    n_ties = 0

    for k in range(eb, end_idx):
        ok = float(O[k]); hk = float(H[k]); lk = float(L[k]); ck = float(C[k])
        p1, p2, is_tie = _tv_path_pts(ok, hk, lk, side)
        if is_tie:
            n_ties += 1

        # Open-gap checks
        if k > eb or fill_from_open:
            if (side == 1 and ok <= cur_sl) or (side == -1 and ok >= cur_sl):
                exit_r = realized_partial + rem_frac * (side * (ok - fpx) / dist)
                return exit_r, k, n_ties
            if partial_frac > 0.0 and not tp1_hit:
                if (side == 1 and ok >= tp1_px) or (side == -1 and ok <= tp1_px):
                    tp1_hit = True
                    realized_partial += partial_frac * (side * (ok - fpx) / dist)
                    rem_frac = 1.0 - partial_frac
                    if move_be:
                        cur_sl = fpx
                    if (side == 1 and ok >= tp2_px) or (side == -1 and ok <= tp2_px):
                        exit_r = realized_partial + rem_frac * (side * (ok - fpx) / dist)
                        return exit_r, k, n_ties
            elif (side == 1 and ok >= tp2_px) or (side == -1 and ok <= tp2_px):
                exit_r = realized_partial + rem_frac * (side * (ok - fpx) / dist)
                return exit_r, k, n_ties

        base_segs = [(ok, p1), (p1, p2), (p2, ck)]
        if k == eb and not fill_from_open:
            segs = []
            found = False
            for idx_s, (sa, sb) in enumerate(base_segs):
                if _seg_hits(sa, sb, fpx):
                    segs = [(fpx, sb)] + base_segs[idx_s + 1:]
                    found = True
                    break
            if not found:
                segs = base_segs
        else:
            segs = base_segs

        for sa, sb in segs:
            # Traverse sub-segment; loop at most once if TP1 triggers mid-segment
            cur_a = sa
            for _ in range(2):
                hs = _seg_hits(cur_a, sb, cur_sl)
                ht1 = (partial_frac > 0.0 or move_be) and (not tp1_hit) and _seg_hits(cur_a, sb, tp1_px)
                ht2 = _seg_hits(cur_a, sb, tp2_px)

                events = []
                if hs:
                    events.append((abs(cur_sl - cur_a), 0, "SL", cur_sl))
                if ht1:
                    events.append((abs(tp1_px - cur_a), 1, "TP1", tp1_px))
                if ht2:
                    events.append((abs(tp2_px - cur_a), 2, "TP2", tp2_px))
                if not events:
                    break
                events.sort(key=lambda x: (x[0], x[1]))  # SL has priority 0 on exact distance tie
                _, _, kind, epx = events[0]
                if kind == "SL":
                    exit_r = realized_partial + rem_frac * (side * (epx - fpx) / dist)
                    return exit_r, k, n_ties
                if kind == "TP2":
                    exit_r = realized_partial + rem_frac * (side * (epx - fpx) / dist)
                    return exit_r, k, n_ties
                # kind == "TP1"
                tp1_hit = True
                if partial_frac > 0.0:
                    realized_partial += partial_frac * (side * (epx - fpx) / dist)
                    rem_frac = 1.0 - partial_frac
                if move_be:
                    cur_sl = fpx
                cur_a = epx

    return None, end_idx - 1, n_ties


@dataclass(frozen=True)
class Phase6Variant:
    name: str
    family: str       # "P1H_ON_5M" | "GPT_SPEC_A" | "CLAUDE_SPEC_A" | "TF_C2A" | "M5_MICRO" | "CTRL"
    tf: str           # execution timeframe: "5min" | "15min" | "30min" | "1h"
    mode: str         # simulation driver
    tp1_rr: float
    tp2_rr: float
    partial_frac: float = 0.0
    move_be: bool = False
    cost_gate: bool = False
    stop_mode: str = "struct_cap"  # "struct_cap" | "1h_struct" | "5m_sweep" | "atr_2.0"
    filter_tag: str = "all"


def simulate_variant_mkt(prep: dict, v: Phase6Variant, cost_pts: float, contract: str = "v1") -> dict:
    min_stop_pts = 12.5 * cost_pts if v.cost_gate else 0.0

    gR_list, n1_list, n2_list, win_list, side_list, yr_list, ra_list = [], [], [], [], [], [], []
    n_parents = 0
    n_filled = 0
    n_ambig_inv_overlap = 0
    n_path_ties = 0

    if v.family in ("P1H_ON_5M", "GPT_SPEC_A", "CLAUDE_SPEC_A"):
        pk5 = prep["tf_packs"]["5min"]
        O, H, L, C, yrs = pk5["O"], pk5["H"], pk5["L"], pk5["C"], pk5["years"]
        atr5 = pk5["atr"]
        sh3, sl3 = prep["last_sh3"], prep["last_sl3"]
        n5 = len(C)
        next_free = 0

        for p in prep["parents_1h"]:
            s5 = p["start_5m"]
            if s5 < next_free or s5 + 2 >= n5:
                continue
            n_parents += 1
            side = p["side"]
            zt, zb, ssl_1h, a1h = p["zt"], p["zb"], p["ssl_1h"], p["atr_1h"]
            inv_tp = p["inv_tp"]
            max_j = min(s5 + 192, n5 - 2)  # 16 hours = 192 5m bars

            filled = False
            eb = -1
            fpx = np.nan
            ss = -1; ts = -1
            sl_ref_px = ssl_1h

            if v.mode == "parent_passive":
                lpx = zt if side == 1 else zb
                inv_sl = zb if side == 1 else zt
                fill_from_open = False
                bar_inv_overlap = False
                for j in range(s5 + 1, max_j + 1):
                    if contract == "v1":
                        inv_t = (L[j] <= inv_sl or H[j] >= inv_tp) if side == 1 else (H[j] >= inv_sl or L[j] <= inv_tp)
                        if side == 1:
                            if O[j] <= lpx:
                                filled, eb, fpx, fill_from_open = True, j, float(O[j]), True
                                bar_inv_overlap = inv_t
                                break
                            if L[j] <= lpx:
                                filled, eb, fpx, fill_from_open = True, j, float(lpx), False
                                bar_inv_overlap = inv_t
                                break
                        else:
                            if O[j] >= lpx:
                                filled, eb, fpx, fill_from_open = True, j, float(O[j]), True
                                bar_inv_overlap = inv_t
                                break
                            if H[j] >= lpx:
                                filled, eb, fpx, fill_from_open = True, j, float(lpx), False
                                bar_inv_overlap = inv_t
                                break
                        if inv_t:
                            break
                    else:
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
                if bar_inv_overlap:
                    n_ambig_inv_overlap += 1
                ss, ts = eb, eb + 1

            elif v.mode == "gpt_reclaim":
                for j in range(s5 + 1, max_j):
                    if side == 1:
                        if C[j] < zb or H[j] >= inv_tp:
                            break
                        if L[j] <= zt and C[j] > zt and C[j] > O[j]:
                            nxt = float(O[j + 1])
                            if nxt > zb and (nxt - zt) <= 0.25 * a1h:
                                filled, eb, fpx = True, j + 1, nxt
                            break
                    else:
                        if C[j] > zt or L[j] <= inv_tp:
                            break
                        if H[j] >= zb and C[j] < zb and C[j] < O[j]:
                            nxt = float(O[j + 1])
                            if nxt < zt and (zb - nxt) <= 0.25 * a1h:
                                filled, eb, fpx = True, j + 1, nxt
                            break
                if not filled:
                    continue
                ss, ts = eb, eb

            elif v.mode == "claude_sweep":
                for j in range(s5 + 1, max_j):
                    if side == 1:
                        if C[j] < zb or H[j] >= inv_tp:
                            break
                        sw_l = sl3[j]
                        if L[j] <= zt and C[j] >= zb and np.isfinite(sw_l) and L[j] < sw_l and C[j] > sw_l and C[j] > O[j]:
                            filled, eb, fpx = True, j + 1, float(O[j + 1])
                            if v.stop_mode == "5m_sweep":
                                sl_ref_px = L[j] - 0.20 * atr5[j]
                            break
                    else:
                        if C[j] > zt or L[j] <= inv_tp:
                            break
                        sw_h = sh3[j]
                        if H[j] >= zb and C[j] <= zt and np.isfinite(sw_h) and H[j] > sw_h and C[j] < sw_h and C[j] < O[j]:
                            filled, eb, fpx = True, j + 1, float(O[j + 1])
                            if v.stop_mode == "5m_sweep":
                                sl_ref_px = H[j] + 0.20 * atr5[j]
                            break
                if not filled:
                    continue
                ss, ts = eb, eb

            if v.stop_mode == "5m_sweep":
                a_ref = atr5[eb - 1]
                raw_d = (fpx - sl_ref_px) if side == 1 else (sl_ref_px - fpx)
                dist = float(np.clip(raw_d, 0.50 * a_ref, 3.00 * a_ref))
            elif contract == "v1" and v.mode == "parent_passive":
                # Contract 2a: canonical 1R & bracket fixed from planned limit lpx
                raw_d = (lpx - ssl_1h) if side == 1 else (ssl_1h - lpx)
                dist = float(np.clip(raw_d, 0.50 * a1h, 2.50 * a1h))
            else:
                raw_d = (fpx - ssl_1h) if side == 1 else (ssl_1h - fpx)
                dist = float(np.clip(raw_d, 0.50 * a1h, 2.50 * a1h))

            if dist <= 0 or dist < min_stop_pts:
                continue
            n_filled += 1

            if contract == "v1" and v.mode == "parent_passive":
                realized_R, exb, ties_k = _tv_resolve_trade(
                    O, H, L, C, side, fpx, lpx, dist, eb, fill_from_open, n5,
                    v.tp1_rr, v.tp2_rr, v.partial_frac, v.move_be,
                )
                n_path_ties += ties_k
            else:
                sl_px = fpx - side * dist
                realized_R, exb = _resolve_trade(
                    O, H, L, C, side, fpx, sl_px, dist, ss, ts, n5,
                    v.tp1_rr, v.tp2_rr, v.partial_frac, v.move_be,
                )
            if realized_R is None:
                continue
            next_free = exb + 1
            cR = cost_pts / dist
            gR_list.append(realized_R)
            n1_list.append(realized_R - cR)
            n2_list.append(realized_R - 2.0 * cR)
            win_list.append(1.0 if realized_R > 0 else 0.0)
            side_list.append(side)
            yr_list.append(int(yrs[s5]))
            ra_list.append(dist / a1h)

    else:
        pk = prep["tf_packs"][v.tf]
        O, H, L, C, atr, yrs = pk["O"], pk["H"], pk["L"], pk["C"], pk["atr"], pk["years"]
        zt_arr, zb_arr, ssl_arr = pk["zt"], pk["zb"], pk["ssl"]
        n = len(C)

        if v.mode == "tf_c2a":
            sig_arr = pk["c2a_sig"].copy()
            entry_mode = "zone_edge"
        elif v.mode == "m5_micro_parent":
            base = pk["c2a_sig"] if v.filter_tag == "c2a" else pk["fvg_sig"]
            sig_arr = np.where(((base == 1) & prep["act_1h_bull"]) | ((base == -1) & prep["act_1h_bear"]), base, 0).astype(np.int8)
            entry_mode = "zone_edge"
        elif v.mode == "m5_micro_htf":
            base = pk["c2a_sig"] if v.filter_tag == "c2a" else pk["fvg_sig"]
            sig_arr = np.where(((base == 1) & prep["hu_1h_5m"]) | ((base == -1) & prep["hd_1h_5m"]), base, 0).astype(np.int8)
            entry_mode = "zone_edge"
        elif v.mode in ("rand_long", "rand_short"):
            sig_arr = pk[v.mode].copy()
            entry_mode = "next_open"
        else:
            raise ValueError(v.mode)

        sig_indices = np.flatnonzero(sig_arr != 0)
        next_free = 0
        for i in sig_indices:
            if i < next_free or i + 2 >= n:
                continue
            side = int(sig_arr[i])
            c_i = C[i]
            atr_i = atr[i]
            n_parents += 1

            if entry_mode == "next_open":
                eb = i + 1
                fpx = float(O[i + 1])
                ss, ts = eb, eb
            else:
                zt, zb, ssl_i = float(zt_arr[i]), float(zb_arr[i]), float(ssl_arr[i])
                if not (np.isfinite(zt) and np.isfinite(zb) and np.isfinite(ssl_i)):
                    continue
                raw_r = (c_i - ssl_i) if side == 1 else (ssl_i - c_i)
                r_ref = float(np.clip(raw_r, 0.50 * atr_i, 2.50 * atr_i))
                lpx = zt if side == 1 else zb
                inv_sl = zb if side == 1 else zt
                inv_tp = c_i + side * 2.5 * r_ref
                filled = False
                eb = -1; fpx = np.nan
                fill_from_open = False
                bar_inv_overlap = False
                for j in range(i + 1, min(i + 17, n - 1)):
                    if contract == "v1":
                        inv_t = (L[j] <= inv_sl or H[j] >= inv_tp) if side == 1 else (H[j] >= inv_sl or L[j] <= inv_tp)
                        if side == 1:
                            if O[j] <= lpx: filled, eb, fpx, fill_from_open = True, j, float(O[j]), True; bar_inv_overlap = inv_t; break
                            if L[j] <= lpx: filled, eb, fpx, fill_from_open = True, j, float(lpx), False; bar_inv_overlap = inv_t; break
                        else:
                            if O[j] >= lpx: filled, eb, fpx, fill_from_open = True, j, float(O[j]), True; bar_inv_overlap = inv_t; break
                            if H[j] >= lpx: filled, eb, fpx, fill_from_open = True, j, float(lpx), False; bar_inv_overlap = inv_t; break
                        if inv_t: break
                    else:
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
                if bar_inv_overlap:
                    n_ambig_inv_overlap += 1
                ss, ts = eb, eb + 1

            if v.stop_mode == "atr_2.0":
                dist = 2.0 * atr_i
            elif contract == "v1" and entry_mode == "zone_edge":
                raw_d = (lpx - float(ssl_arr[i])) if side == 1 else (float(ssl_arr[i]) - lpx)
                dist = float(np.clip(raw_d, 0.50 * atr_i, 2.50 * atr_i))
            else:
                raw_d = (fpx - float(ssl_arr[i])) if side == 1 else (float(ssl_arr[i]) - fpx)
                dist = float(np.clip(raw_d, 0.50 * atr_i, 2.50 * atr_i))

            if dist <= 0 or dist < min_stop_pts:
                continue
            n_filled += 1

            if contract == "v1" and entry_mode == "zone_edge":
                realized_R, exb, ties_k = _tv_resolve_trade(
                    O, H, L, C, side, fpx, lpx, dist, eb, fill_from_open, n,
                    v.tp1_rr, v.tp2_rr, v.partial_frac, v.move_be,
                )
                n_path_ties += ties_k
            else:
                sl_px = fpx - side * dist
                realized_R, exb = _resolve_trade(
                    O, H, L, C, side, fpx, sl_px, dist, ss, ts, n,
                    v.tp1_rr, v.tp2_rr, v.partial_frac, v.move_be,
                )
            if realized_R is None:
                continue
            next_free = exb + 1
            cR = cost_pts / dist
            gR_list.append(realized_R)
            n1_list.append(realized_R - cR)
            n2_list.append(realized_R - 2.0 * cR)
            win_list.append(1.0 if realized_R > 0 else 0.0)
            side_list.append(side)
            yr_list.append(int(yrs[i]))
            ra_list.append(dist / atr_i)

    return dict(
        n_parents=n_parents,
        n_filled=n_filled,
        n_ambig_inv_overlap=n_ambig_inv_overlap,
        n_path_ties=n_path_ties,
        n=len(gR_list),
        wins=float(np.sum(win_list)),
        gR=np.array(gR_list, dtype=float),
        n1=np.array(n1_list, dtype=float),
        n2=np.array(n2_list, dtype=float),
        sides=np.array(side_list, dtype=np.int8),
        yrs=np.array(yr_list, dtype=int),
        risk_atr=np.array(ra_list, dtype=float),
    )


def build_variants() -> list[Phase6Variant]:
    vs = []

    # 0. Controls (for directional matching)
    for tf in ("5min", "15min", "30min", "1h"):
        for mode in ("rand_long", "rand_short"):
            for cg in (False, True):
                gtag = "_cg" if cg else ""
                for tp1, tp2, pf, be in [(2.5, 2.5, 0.0, False), (2.0, 2.0, 0.0, False), (1.5, 1.5, 0.0, False), (1.0, 2.0, 0.25, False)]:
                    vs.append(Phase6Variant(
                        f"CTRL_{tf}_{mode}{gtag}_TP{tp1}_{tp2}", "CTRL", tf, mode,
                        tp1, tp2, pf, be, cost_gate=cg, stop_mode="atr_2.0",
                    ))

    exits = [
        ("TP2.5", 2.5, 2.5, 0.0, False),
        ("TP2.0", 2.0, 2.0, 0.0, False),
        ("TP1.5", 1.5, 1.5, 0.0, False),
        ("split25_1_2", 1.0, 2.0, 0.25, False),
    ]

    # 1. Parent 1h passive C2a on 5m bars
    for cg in (False, True):
        gtag = "_cg" if cg else ""
        for lbl, tp1, tp2, pf, be in exits:
            vs.append(Phase6Variant(f"P1H_5m_passive{gtag}_{lbl}", "P1H_ON_5M", "5min", "parent_passive", tp1, tp2, pf, be, cost_gate=cg))

    # 2. GPT Spec A: 1h C2a -> 5m first-touch reclaim
    for cg in (False, True):
        gtag = "_cg" if cg else ""
        for lbl, tp1, tp2, pf, be in exits:
            vs.append(Phase6Variant(f"GPT_1h_5m_reclaim{gtag}_{lbl}", "GPT_SPEC_A", "5min", "gpt_reclaim", tp1, tp2, pf, be, cost_gate=cg))

    # 3. Claude Spec A: 1h C2a -> 5m sweep+reclaim
    claude_exits = [
        ("1Rbe_2.5R", 1.0, 2.5, 0.5, True),
        ("1Rbe0_2.5R", 1.0, 2.5, 0.0, True),
        ("TP2.0", 2.0, 2.0, 0.0, False),
        ("split25_1_2", 1.0, 2.0, 0.25, False),
    ]
    for sm in ("1h_struct", "5m_sweep"):
        for cg in (False, True):
            if sm == "5m_sweep" and not cg:
                continue  # 5m sweep stop tested with cost gate (plus 1h_struct both)
            gtag = "_cg" if cg else ""
            for lbl, tp1, tp2, pf, be in claude_exits:
                vs.append(Phase6Variant(f"CLAUDE_1h_5m_sweep_{sm}{gtag}_{lbl}", "CLAUDE_SPEC_A", "5min", "claude_sweep", tp1, tp2, pf, be, cost_gate=cg, stop_mode=sm))

    # 4. Higher-frequency 30min & 15min C2a (with and without cost gate)
    for tf in ("30min", "15min", "1h"):
        for cg in (False, True):
            gtag = "_cg" if cg else ""
            for lbl, tp1, tp2, pf, be in exits:
                vs.append(Phase6Variant(f"C2A_{tf}{gtag}_{lbl}", "TF_C2A", tf, "tf_c2a", tp1, tp2, pf, be, cost_gate=cg))

    # 5. 5m micro-FVG aligned with active 1h C2a or 1h HTF bias
    for mode, ftag in [("m5_micro_parent", "c2a"), ("m5_micro_parent", "raw"), ("m5_micro_htf", "c2a"), ("m5_micro_htf", "raw")]:
        for cg in (True, False):
            gtag = "_cg" if cg else ""
            for lbl, tp1, tp2, pf, be in exits:
                vs.append(Phase6Variant(f"M5_{mode}_{ftag}{gtag}_{lbl}", "M5_MICRO", "5min", mode, tp1, tp2, pf, be, cost_gate=cg, filter_tag=ftag))

    seen = set()
    return [v for v in vs if not (v.name in seen or seen.add(v.name))]


def main():
    repo_dir = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="Phase 6 Track A: MTF 1h->5m C2a & Cost-Gated 15m/30m C2a (TRAIN ONLY)")
    ap.add_argument("--data-dir", type=Path, default=qb.DEFAULT_DATA_DIR)
    ap.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS))
    ap.add_argument("--out-dir", type=Path, default=repo_dir)
    ap.add_argument("--contract", choices=["v1", "legacy"], default="v1",
                    help="v1 = Approved Contract v1 (1A + 2a + TV OHLC path); legacy = pre-contract behavior")
    args = ap.parse_args()

    print(f"=== Phase 6 Track A: MTF 1h->5m C2a & Cost-Gated 15m/30m | STRICT TRAIN (2024-2025) | contract={args.contract} ===")
    cache = {}
    for mk in args.markets:
        cache[mk] = prepare_market_phase6(mk, args.data_dir)
        print(f"  Loaded {mk:7s}: 5m={len(cache[mk]['tf_packs']['5min']['C'])}, "
              f"15m={len(cache[mk]['tf_packs']['15min']['C'])}, "
              f"30m={len(cache[mk]['tf_packs']['30min']['C'])}, "
              f"1h={len(cache[mk]['tf_packs']['1h']['C'])}, parents_1h={len(cache[mk]['parents_1h'])}")

    variants = build_variants()
    ordered = [v for v in variants if v.family == "CTRL"] + [v for v in variants if v.family != "CTRL"]

    ctrl_lookup = {}
    pooled_rows = []
    per_mkt_rows = []

    for v in ordered:
        per_mkt_res = {}
        for mk in args.markets:
            res = simulate_variant_mkt(cache[mk], v, COST_PTS_BASE[mk], contract=args.contract)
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
                variant=v.name, family=v.family, tf=v.tf, market=mk,
                n_parents=res["n_parents"], n_filled=res["n_filled"], n=nr,
                trades_per_mo=round(nr / TRAIN_MONTHS, 2),
                fill_rate=round(100.0 * res["n_filled"] / res["n_parents"], 1) if res["n_parents"] > 0 else 0.0,
                win_rate=round(100.0 * wr, 2) if nr > 0 else np.nan,
                se_win=round(se_w, 2) if nr > 0 else np.nan,
                gross_avg_R=round(gm, 4) if nr > 0 else np.nan,
                se_R=round(sr, 4) if nr > 0 else np.nan,
                net_1x_R=round(n1m, 4) if nr > 0 else np.nan,
                net_2x_R=round(n2m, 4) if nr > 0 else np.nan,
            ))

        scopes = [("ALL9", args.markets)]
        core_mkts = [m for m in CORE5 if m in per_mkt_res]
        if len(core_mkts) > 0:
            scopes.append(("CORE5", core_mkts))

        for scope, mlist in scopes:
            outs = [per_mkt_res[m] for m in mlist]
            n_par = sum(x["n_parents"] for x in outs)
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
            if v.family == "CTRL":
                ctrl_lookup[(scope, v.tf, v.mode, v.cost_gate, v.tp1_rr, v.tp2_rr, v.partial_frac)] = gm

            lm = sides == 1; sm = sides == -1
            lpct = float(np.mean(lm))
            # Match directional control (if exact exit match exists, else TP2.0/TP2.5)
            ckey_t = (v.tp1_rr, v.tp2_rr, v.partial_frac)
            if (scope, v.tf, "rand_long", v.cost_gate, *ckey_t) not in ctrl_lookup:
                ckey_t = (2.5, 2.5, 0.0) if v.tp2_rr >= 2.4 else (2.0, 2.0, 0.0)
            rL_g = ctrl_lookup.get((scope, v.tf, "rand_long", v.cost_gate, *ckey_t), np.nan)
            rS_g = ctrl_lookup.get((scope, v.tf, "rand_short", v.cost_gate, *ckey_t), np.nan)
            ctrl_dir = lpct * rL_g + (1.0 - lpct) * rS_g if np.isfinite(rL_g) and np.isfinite(rS_g) else np.nan
            excess_g = gm - ctrl_dir if np.isfinite(ctrl_dir) else np.nan

            wr = wins / n_res
            fill_frac = (n_res / n_par) if n_par > 0 else 0.0
            n1_mean = float(np.mean(n1))
            n2_mean = float(np.mean(n2))
            y24 = yrs == 2024; y25 = yrs == 2025
            mkts_pos_1x = sum(1 for x in outs if x["n"] > 0 and float(np.mean(x["n1"])) > 0)
            mkts_pos_2x = sum(1 for x in outs if x["n"] > 0 and float(np.mean(x["n2"])) > 0)

            pooled_rows.append(dict(
                scope=scope, variant=v.name, family=v.family, tf=v.tf,
                cost_gate=v.cost_gate, n_parents=n_par, n=n_res,
                trades_per_mkt_mo=round(n_res / (len(mlist) * TRAIN_MONTHS), 2),
                fill_rate=round(100.0 * n_fill / n_par, 1) if n_par > 0 else 0.0,
                long_pct=round(100.0 * lpct, 1),
                win_rate=round(100.0 * wr, 2),
                se_win=round(100.0 * np.sqrt(wr * (1.0 - wr) / n_res), 2),
                gross_avg_R=round(gm, 4),
                se_R=round(float(np.std(gR, ddof=1) / np.sqrt(n_res)) if n_res > 1 else np.nan, 4),
                net_1x_R=round(n1_mean, 4),
                net_2x_R=round(n2_mean, 4),
                per_parent_net_1x_R=round(fill_frac * n1_mean, 4),
                per_parent_net_2x_R=round(fill_frac * n2_mean, 4),
                ctrl_dir_gross_R=round(ctrl_dir, 4) if np.isfinite(ctrl_dir) else np.nan,
                excess_gross_R=round(excess_g, 4) if np.isfinite(excess_g) else np.nan,
                long_net1_R=round(float(np.mean(n1[lm])), 4) if lm.any() else np.nan,
                short_net1_R=round(float(np.mean(n1[sm])), 4) if sm.any() else np.nan,
                y24_net2x_R=round(float(np.mean(n2[y24])), 4) if y24.any() else np.nan,
                y25_net2x_R=round(float(np.mean(n2[y25])), 4) if y25.any() else np.nan,
                mkts_pos_1x=mkts_pos_1x,
                mkts_pos_2x=mkts_pos_2x,
                med_risk_atr=round(float(np.median(ra)), 2),
                ambig_inv_overlap=sum(x.get("n_ambig_inv_overlap", 0) for x in outs),
                path_ties=sum(x.get("n_path_ties", 0) for x in outs),
            ))

    df_pool = pd.DataFrame(pooled_rows)
    df_pm = pd.DataFrame(per_mkt_rows)
    sfx = "_v1" if args.contract == "v1" else ""
    out_main = args.out_dir / f"m5_mtf_c2a{sfx}_results.csv"
    out_pm = args.out_dir / f"m5_mtf_c2a{sfx}_per_market_results.csv"
    df_pool.to_csv(out_main, index=False)
    df_pm.to_csv(out_pm, index=False)

    cols = ["scope","variant","n","trades_per_mkt_mo","fill_rate","win_rate","gross_avg_R","se_R","net_1x_R","net_2x_R","per_parent_net_2x_R","excess_gross_R","long_net1_R","short_net1_R","mkts_pos_2x","ambig_inv_overlap","path_ties"]
    strat = df_pool[df_pool.family != "CTRL"]
    for sc in ("ALL9", "CORE5"):
        sub = strat[strat.scope == sc]
        print(f"\n=== {sc}: net_1x>0: {(sub.net_1x_R>0).sum()}/{len(sub)} | net_2x>0: {(sub.net_2x_R>0).sum()}/{len(sub)} | net_2x>=0.10: {(sub.net_2x_R>=0.10).sum()} ===")
        print(sub.sort_values("net_2x_R", ascending=False).head(15)[cols].to_string(index=False))

    print("\n=== BY FAMILY BEST (ALL9 vs CORE5) ===")
    for fam in ["P1H_ON_5M", "GPT_SPEC_A", "CLAUDE_SPEC_A", "TF_C2A", "M5_MICRO"]:
        for sc in ("ALL9", "CORE5"):
            s = strat[(strat.family == fam) & (strat.scope == sc)].sort_values("net_2x_R", ascending=False).head(3)
            if not s.empty:
                print(f"\n-- {fam} ({sc}) --")
                print(s[cols].to_string(index=False))


if __name__ == "__main__":
    main()
