"""
Phase 5 — Frozen 2026 Holdout Validation (Zero Tuning!).
Evaluates ONLY the 5 frozen pre-registered candidates from Phases 3 & 4 + matched
directional random controls across all 9 markets, reporting TRAIN (2024-2025) and
HOLDOUT (2026+) side-by-side.

Rules (strict):
- Loads split="all" (5m -> resample_ohlcv to 1h / 4h) so Dec 2025 warms up causal
  indicators/4h FVGs cleanly (zero look-ahead).
- Evaluates two strict non-overlapping index ranges per market:
    TRAIN:   idx <  2026-01-01 UTC (signals & exit bars strictly <  first_2026_idx)
    HOLDOUT: idx >= 2026-01-01 UTC (signals & exit bars strictly >= first_2026_idx,
             fresh next_free = first_2026_idx so Dec 2025 trades do not lock Jan 2026).
- Exact signal/entry/stop/TP parity with ob_smc_lab.py, orderflow_vp_lab.py,
  ict_lab.py, and htf_lab.py.
- Also reports secondary Pine-UX split exits (50% @ TP1=1.5R + 50% @ TP2,
  with and without move-to-BE).

Outputs: holdout_eval_results.csv and holdout_eval_per_market_results.csv.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd

import qss_backtest as qb
from entry_exit_lab import COST_PTS_BASE
from ob_smc_lab import detect_smc_signals
from ict_lab import compute_htf_fvg_zones


@dataclass(frozen=True)
class FrozenSpec:
    name: str
    tf: str             # "1h" | "4h"
    setup_key: str      # "fvg_4h" | "fvg_1h_rvol15_ofvp" | "fvg_1h_rvol15_obsmc" | "fvg_1h_htf" | "fvg_1h_all" | "dc20_htf_1h" | "rand_*"
    entry_mode: str     # "zone_edge" | "gz_inner" | "next_open"
    stop_mode: str      # "struct_cap_ob" | "struct_cap_ofvp" | "atr_1.5" | "atr_2.0" | "atr_2.5"
    tp1_rr: float
    tp2_rr: float
    partial_frac: float = 0.0
    move_be: bool = False
    is_ctrl: bool = False
    ctrl_stop_ref: str = "atr_1.5"
    clip_r_ref: bool = True
    mit_bars: int = 16
    golden_bars: int = 8


def prepare_market_all(market: str, data_dir: Path) -> dict[str, dict]:
    df_5m = qb.load_market(market, data_dir=data_dir, split="all", tf="5min")
    assert not df_5m.empty, f"Empty dataset for {market}"

    out = {}
    for tf in ("4h", "1h"):
        df = qb.resample_ohlcv(df_5m, rule=tf)
        o = df["open"].to_numpy(dtype=float)
        h = df["high"].to_numpy(dtype=float)
        l = df["low"].to_numpy(dtype=float)
        c = df["close"].to_numpy(dtype=float)
        v = df["volume"].to_numpy(dtype=float)
        n = len(c)

        eps = max(float(np.median(c)) * 1e-7, 1e-9)
        atr = qb.rma(qb.true_range(df), 14).clip(lower=eps).to_numpy(dtype=float)
        avg_v = df["volume"].rolling(20).mean().to_numpy(dtype=float)
        rvol = np.where(avg_v > 0, v / avg_v, 0.0)
        rv_prev = np.roll(rvol, 1); rv_prev[0] = 0.0

        # Causal SMC FVG_MIT (from ob_smc_lab)
        smc = detect_smc_signals(df, left=5, right=5)
        fvg = smc["fvg_mit"]
        fsig = fvg["sig"]
        zt, zb, ssl = fvg["zone_top"], fvg["zone_bot"], fvg["struct_sl"]

        # Zero-lookahead 4h FVG zones mapped onto 1h (from ict_lab)
        if tf == "1h":
            htf_fvg_b, htf_fvg_s = compute_htf_fvg_zones(df, "4h")
            fvg_htf_sig = np.where((fsig == 1) & htf_fvg_b, 1, np.where((fsig == -1) & htf_fvg_s, -1, 0)).astype(np.int8)
        else:
            fvg_htf_sig = np.zeros(n, dtype=np.int8)

        # FVG_MIT + rvol15 (Phase 4A orderflow_vp_lab rule + ob_smc_lab rule)
        fvg_rv_ofvp = np.where((fsig != 0) & (np.maximum(rvol, rv_prev) >= 1.5), fsig, 0).astype(np.int8)
        fvg_rv_obsmc = np.where((fsig != 0) & (rvol >= 1.5), fsig, 0).astype(np.int8)

        # Phase 3 htf_lab Donchian 20 + 4h HTF trend on 1h
        hu4, hd4 = qb.htf_trend(df, "4h", 10, 20)
        dc20_hi = df["high"].shift(1).rolling(20).max()
        dc20_lo = df["low"].shift(1).rolling(20).min()
        dc_l = (df["close"] > dc20_hi) & hu4
        dc_s = (df["close"] < dc20_lo) & hd4
        dc_sig = np.where(dc_l & (~dc_s), 1, np.where(dc_s & (~dc_l), -1, 0)).astype(np.int8)
        dc_sig[:60] = 0
        e20 = qb.ema(df["close"], 20).to_numpy(dtype=float)
        vw = qb.vwap_daily(df, (df["high"] + df["low"] + df["close"]) / 3.0).to_numpy(dtype=float)
        dc_ssl = np.where(dc_sig == 1, np.minimum(c - 2.0 * atr, np.minimum(e20, vw)),
                          np.where(dc_sig == -1, np.maximum(c + 2.0 * atr, np.maximum(e20, vw)), np.nan))

        # Split boundary index (strictly < 2026-01-01 vs >= 2026-01-01 UTC)
        holdout_idx = int(np.searchsorted(df.index, qb.HOLDOUT_START, side="left"))
        assert 0 < holdout_idx < n, f"Invalid holdout split index for {market} ({tf})"

        # Matched directional random controls (seeded separately per split so each split has full coverage)
        rng = np.random.default_rng({"1h": 901, "4h": 904}[tf])
        r50 = np.zeros(n, dtype=np.int8)
        rL = np.zeros(n, dtype=np.int8)
        rS = np.zeros(n, dtype=np.int8)
        for s_start, s_end, tgt_n in [(120, holdout_idx - 20, 1500 if tf == "1h" else 500),
                                      (holdout_idx, n - 10, 800 if tf == "1h" else 300)]:
            if s_end > s_start:
                cand = np.arange(s_start, s_end)
                pick = np.sort(rng.choice(cand, min(tgt_n, len(cand)), replace=False))
                r50[pick] = rng.choice(np.array([1, -1], dtype=np.int8), len(pick))
                rL[pick] = 1
                rS[pick] = -1

        packs = {
            "fvg_4h": fvg,
            "fvg_1h_all": fvg,
            "fvg_1h_rvol15_ofvp": dict(sig=fvg_rv_ofvp, zone_top=zt, zone_bot=zb, struct_sl=ssl),
            "fvg_1h_rvol15_obsmc": dict(sig=fvg_rv_obsmc, zone_top=zt, zone_bot=zb, struct_sl=ssl),
            "fvg_1h_htf": dict(sig=fvg_htf_sig, zone_top=zt, zone_bot=zb, struct_sl=ssl),
            "dc20_htf_1h": dict(sig=dc_sig, zone_top=c.copy(), zone_bot=c.copy(), struct_sl=dc_ssl),
            "rand_50_50": dict(sig=r50, zone_top=c.copy(), zone_bot=c.copy(), struct_sl=np.full(n, np.nan)),
            "rand_long_100": dict(sig=rL, zone_top=c.copy(), zone_bot=c.copy(), struct_sl=np.full(n, np.nan)),
            "rand_short_100": dict(sig=rS, zone_top=c.copy(), zone_bot=c.copy(), struct_sl=np.full(n, np.nan)),
        }

        out[tf] = {
            "market": market,
            "tf": tf,
            "n_bars": n,
            "holdout_idx": holdout_idx,
            "O": o.tolist(),
            "H": h.tolist(),
            "L": l.tolist(),
            "C": c.tolist(),
            "atr": atr.tolist(),
            "packs": packs,
        }
    return out


def simulate_split(prep: dict, v: FrozenSpec, cost_pts: float, split_name: str) -> dict:
    """
    Simulate strictly within [start_idx, end_idx):
      - TRAIN:   [0, holdout_idx)
      - HOLDOUT: [holdout_idx, n_bars)
    Ensures zero cross-boundary state leakage (`next_free = start_idx`, exits < end_idx).
    """
    O, H, L, C, atr = prep["O"], prep["H"], prep["L"], prep["C"], prep["atr"]
    h_idx = prep["holdout_idx"]
    n_total = prep["n_bars"]

    if split_name == "TRAIN":
        start_idx, end_idx = 0, h_idx
    elif split_name == "HOLDOUT":
        start_idx, end_idx = h_idx, n_total
    else:
        raise ValueError(split_name)

    pk = prep["packs"][v.setup_key]
    sig_arr = pk["sig"]
    zt_arr, zb_arr, ssl_arr = pk["zone_top"], pk["zone_bot"], pk["struct_sl"]

    sig_indices = np.flatnonzero(sig_arr != 0)
    sig_indices = sig_indices[(sig_indices >= start_idx) & (sig_indices + 2 < end_idx)]

    if len(sig_indices) == 0:
        return dict(n_sig=0, n_fill=0, n=0, wins=0.0,
                    gR=np.array([]), n1=np.array([]), n2=np.array([]),
                    sides=np.array([], dtype=np.int8), risk_atr=np.array([]))

    gR_list, n1_list, n2_list, win_list, side_list, ra_list = [], [], [], [], [], []
    n_sig = 0
    n_fill = 0
    next_free = start_idx

    for i in sig_indices:
        if i < next_free or i + 2 >= end_idx:
            continue
        side = int(sig_arr[i])
        c_i = C[i]
        atr_i = max(float(atr[i]), 1e-9)
        n_sig += 1

        if np.isfinite(ssl_arr[i]):
            raw_r = (c_i - ssl_arr[i]) if side == 1 else (ssl_arr[i] - c_i)
            r_ref = float(np.clip(raw_r, 0.6 * atr_i, 2.8 * atr_i)) if v.clip_r_ref else float(raw_r)
        else:
            r_ref = 2.0 * atr_i
        if r_ref <= 0:
            r_ref = 2.0 * atr_i
        sig_sl_ref = c_i - side * r_ref

        if v.entry_mode == "next_open":
            eb = i + 1
            fpx = float(O[i + 1])
            ss, ts = eb, eb
        elif v.entry_mode in ("gz_inner", "zone_edge"):
            if v.entry_mode == "gz_inner":
                lpx = c_i - side * 0.18 * r_ref
                win_bars = v.golden_bars
                inv_sl = sig_sl_ref
                inv_tp = c_i + side * 2.5 * r_ref
            else:
                zt, zb = float(zt_arr[i]), float(zb_arr[i])
                if not (np.isfinite(zt) and np.isfinite(zb)):
                    continue
                lpx = zt if side == 1 else zb
                win_bars = v.mit_bars
                inv_sl = zb if side == 1 else zt
                inv_tp = c_i + side * 2.5 * r_ref
                if (side == 1 and lpx > c_i) or (side == -1 and lpx < c_i):
                    lpx = c_i

            filled = False
            eb = -1
            fpx = np.nan
            max_j = min(i + win_bars, end_idx - 2)
            for j in range(i + 1, max_j + 1):
                if side == 1:
                    if O[j] <= inv_sl or O[j] >= inv_tp:
                        break
                    if O[j] <= lpx:
                        filled, eb, fpx = True, j, float(O[j]); break
                    if L[j] <= lpx:
                        filled, eb, fpx = True, j, float(lpx); break
                    if L[j] <= inv_sl or H[j] >= inv_tp:
                        break
                else:
                    if O[j] >= inv_sl or O[j] <= inv_tp:
                        break
                    if O[j] >= lpx:
                        filled, eb, fpx = True, j, float(O[j]); break
                    if H[j] >= lpx:
                        filled, eb, fpx = True, j, float(lpx); break
                    if H[j] >= inv_sl or L[j] <= inv_tp:
                        break
            if not filled:
                continue
            ss, ts = eb, eb + 1
        else:
            raise ValueError(v.entry_mode)

        if v.stop_mode == "struct_cap_ob":
            raw_d = (fpx - ssl_arr[i]) if side == 1 else (ssl_arr[i] - fpx)
            dist = float(np.clip(raw_d, 0.60 * atr_i, 2.80 * atr_i))
        elif v.stop_mode == "struct_cap_ofvp":
            raw_d = (fpx - ssl_arr[i]) if side == 1 else (ssl_arr[i] - fpx)
            dist = float(np.clip(raw_d, 0.50 * atr_i, 2.50 * atr_i))
        elif v.stop_mode.startswith("atr_"):
            dist = float(v.stop_mode.split("_")[1]) * atr_i
        else:
            raise ValueError(v.stop_mode)

        if dist <= 0:
            continue
        sl_px = fpx - side * dist
        tp1_px = fpx + side * v.tp1_rr * dist
        tp2_px = fpx + side * v.tp2_rr * dist
        n_fill += 1

        tp1_hit = False
        cur_sl = sl_px
        realized_R = None
        exb = end_idx - 1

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
                    realized_R = -1.0
                else:
                    rem = 0.0 if v.move_be else -1.0
                    realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * rem
                exb = k
                break

            if v.partial_frac <= 0.0:
                if tp1_t:
                    realized_R = v.tp1_rr
                    exb = k
                    break
            else:
                if not tp1_hit:
                    if tp1_t:
                        tp1_hit = True
                        if v.move_be:
                            adverse = (L[k] <= fpx) if side == 1 else (H[k] >= fpx)
                            if tp2_t and not adverse:
                                realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * v.tp2_rr
                                exb = k
                                break
                            cur_sl = fpx
                        else:
                            if tp2_t:
                                realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * v.tp2_rr
                                exb = k
                                break
                else:
                    if tp2_t:
                        realized_R = v.partial_frac * v.tp1_rr + (1.0 - v.partial_frac) * v.tp2_rr
                        exb = k
                        break

        if realized_R is None:
            continue

        next_free = exb + 1
        cR = cost_pts / dist
        gR_list.append(realized_R)
        n1_list.append(realized_R - cR)
        n2_list.append(realized_R - 2.0 * cR)
        win_list.append(1.0 if realized_R > 0 else 0.0)
        side_list.append(side)
        ra_list.append(dist / atr_i)

    return dict(
        n_sig=n_sig, n_fill=n_fill, n=len(gR_list), wins=float(np.sum(win_list)),
        gR=np.array(gR_list, dtype=float),
        n1=np.array(n1_list, dtype=float),
        n2=np.array(n2_list, dtype=float),
        sides=np.array(side_list, dtype=np.int8),
        risk_atr=np.array(ra_list, dtype=float),
    )


def build_specs() -> list[FrozenSpec]:
    specs: list[FrozenSpec] = []

    # Matched directional random controls first
    for tf in ("4h", "1h"):
        for rk in ("rand_50_50", "rand_long_100", "rand_short_100"):
            for sm in ("atr_1.5", "atr_2.0", "atr_2.5"):
                for rr in (2.0, 2.5):
                    specs.append(FrozenSpec(
                        name=f"CTRL_{tf}_{rk}_{sm}_TP{rr:.1f}",
                        tf=tf, setup_key=rk, entry_mode="next_open",
                        stop_mode=sm, tp1_rr=rr, tp2_rr=rr, is_ctrl=True,
                    ))

    # 5 Frozen Pre-Registered Candidates (Primary Exits)
    specs.extend([
        FrozenSpec("C1_4h_FVG_MIT_all_zone_edge_struct_cap_TP2.0", "4h", "fvg_4h",
                   "zone_edge", "struct_cap_ob", 2.0, 2.0, ctrl_stop_ref="atr_1.5"),
        FrozenSpec("C2a_1h_FVG_MIT_rvol15_ofvp_zone_edge_struct_cap_TP2.5", "1h", "fvg_1h_rvol15_ofvp",
                   "zone_edge", "struct_cap_ofvp", 2.5, 2.5, ctrl_stop_ref="atr_1.5"),
        FrozenSpec("C2b_1h_FVG_MIT_rvol15_obsmc_zone_edge_struct_cap_TP2.5", "1h", "fvg_1h_rvol15_obsmc",
                   "zone_edge", "struct_cap_ob", 2.5, 2.5, ctrl_stop_ref="atr_1.5"),
        FrozenSpec("C3_1h_FVG_MIT_htf_fvg_zone_edge_struct_cap_TP2.5", "1h", "fvg_1h_htf",
                   "zone_edge", "struct_cap_ob", 2.5, 2.5, ctrl_stop_ref="atr_1.5"),
        FrozenSpec("C4_1h_FVG_MIT_all_zone_edge_struct_cap_TP2.5", "1h", "fvg_1h_all",
                   "zone_edge", "struct_cap_ob", 2.5, 2.5, ctrl_stop_ref="atr_1.5"),
        FrozenSpec("C5_HTF_1h_dc20_htf_gz_inner_atr_2.5_TP2.5", "1h", "dc20_htf_1h",
                   "gz_inner", "atr_2.5", 2.5, 2.5, ctrl_stop_ref="atr_2.5", clip_r_ref=False),
    ])

    # Secondary Pine-UX Split Exits (50% @ TP1=1.5R + 50% @ TP2, with and without move-to-BE)
    base_cands = [s for s in specs if not s.is_ctrl]
    for s in base_cands:
        for move_be in (False, True):
            tag = "BE" if move_be else "noBE"
            specs.append(FrozenSpec(
                name=f"{s.name}_split_1.5_{s.tp2_rr:.1f}_{tag}",
                tf=s.tf, setup_key=s.setup_key, entry_mode=s.entry_mode,
                stop_mode=s.stop_mode, tp1_rr=1.5, tp2_rr=s.tp2_rr,
                partial_frac=0.5, move_be=move_be,
                ctrl_stop_ref=s.ctrl_stop_ref, clip_r_ref=s.clip_r_ref,
            ))

    return specs


def main():
    repo_dir = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="Phase 5: Frozen 2026 Holdout Validation (Zero Tuning)")
    ap.add_argument("--data-dir", type=Path, default=qb.DEFAULT_DATA_DIR)
    ap.add_argument("--markets", nargs="+", default=list(qb.ALL_MARKETS))
    ap.add_argument("--out-dir", type=Path, default=repo_dir)
    args = ap.parse_args()

    print("=== Phase 5: Unsealing 2026 HOLDOUT Validation (Zero Tuning!) ===")
    cache = {"4h": {}, "1h": {}}
    for mk in args.markets:
        res_mk = prepare_market_all(mk, args.data_dir)
        for tf in ("4h", "1h"):
            cache[tf][mk] = res_mk[tf]
        h4, n4 = res_mk["4h"]["holdout_idx"], res_mk["4h"]["n_bars"]
        h1, n1 = res_mk["1h"]["holdout_idx"], res_mk["1h"]["n_bars"]
        print(f"  {mk:7s}: 4h TRAIN={h4} / HOLD={n4 - h4} | 1h TRAIN={h1} / HOLD={n1 - h1}")

    specs = build_specs()
    ctrl_lookup: dict[tuple[str, str, str, str, float], float] = {}
    pooled_rows = []
    per_mkt_rows = []

    for split_name in ("TRAIN", "HOLDOUT"):
        for v in specs:
            per_mkt_out = []
            mkts_pos_1x = 0
            mkts_pos_2x = 0
            for mk in args.markets:
                res = simulate_split(cache[v.tf][mk], v, COST_PTS_BASE[mk], split_name)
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
                    split=split_name, variant=v.name, is_ctrl=v.is_ctrl, tf=v.tf, market=mk,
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
                continue

            gR = np.concatenate([x["gR"] for x in per_mkt_out if x["n"] > 0])
            n1 = np.concatenate([x["n1"] for x in per_mkt_out if x["n"] > 0])
            n2 = np.concatenate([x["n2"] for x in per_mkt_out if x["n"] > 0])
            sides = np.concatenate([x["sides"] for x in per_mkt_out if x["n"] > 0])
            ra = np.concatenate([x["risk_atr"] for x in per_mkt_out if x["n"] > 0])

            gm = float(np.mean(gR))
            sr = float(np.std(gR, ddof=1) / np.sqrt(n_res)) if n_res > 1 else np.nan
            if v.is_ctrl:
                ctrl_lookup[(split_name, v.tf, v.setup_key, v.stop_mode, v.tp2_rr)] = gm

            lm = sides == 1
            sm = sides == -1
            lpct = float(np.mean(lm))
            rL_g = ctrl_lookup.get((split_name, v.tf, "rand_long_100", v.ctrl_stop_ref, v.tp2_rr), np.nan)
            rS_g = ctrl_lookup.get((split_name, v.tf, "rand_short_100", v.ctrl_stop_ref, v.tp2_rr), np.nan)
            ctrl_dir = lpct * rL_g + (1.0 - lpct) * rS_g if np.isfinite(rL_g) and np.isfinite(rS_g) else np.nan
            excess_g = gm - ctrl_dir if np.isfinite(ctrl_dir) else np.nan
            wr = wins / n_res

            pooled_rows.append(dict(
                split=split_name,
                variant=v.name,
                is_ctrl=v.is_ctrl,
                is_split_exit=(v.partial_frac > 0),
                tf=v.tf,
                n_signals=n_sig,
                n_resolved=n_res,
                fill_pct=round(100.0 * n_fill / n_sig, 1) if n_sig > 0 else 0.0,
                long_pct=round(100.0 * lpct, 1),
                win_pct=round(100.0 * wr, 2),
                se_win=round(100.0 * np.sqrt(wr * (1.0 - wr) / n_res), 2),
                gross_avg_R=round(gm, 4),
                se_R=round(sr, 4),
                ctrl_dir_gross_R=round(ctrl_dir, 4) if np.isfinite(ctrl_dir) else np.nan,
                excess_gross_R=round(excess_g, 4) if np.isfinite(excess_g) else np.nan,
                net_1x_R=round(float(np.mean(n1)), 4),
                net_2x_R=round(float(np.mean(n2)), 4),
                long_net1_R=round(float(np.mean(n1[lm])), 4) if lm.any() else np.nan,
                short_net1_R=round(float(np.mean(n1[sm])), 4) if sm.any() else np.nan,
                mkts_pos_1x=mkts_pos_1x,
                mkts_pos_2x=mkts_pos_2x,
                med_risk_atr=round(float(np.median(ra)), 2),
            ))

    df_pool = pd.DataFrame(pooled_rows)
    df_pm = pd.DataFrame(per_mkt_rows)
    out_main = args.out_dir / "holdout_eval_results.csv"
    out_pm = args.out_dir / "holdout_eval_per_market_results.csv"
    df_pool.to_csv(out_main, index=False)
    df_pm.to_csv(out_pm, index=False)

    cols = ["split","variant","n_signals","n_resolved","fill_pct","long_pct","win_pct","se_win","gross_avg_R","se_R","ctrl_dir_gross_R","excess_gross_R","net_1x_R","net_2x_R","long_net1_R","short_net1_R","mkts_pos_1x","mkts_pos_2x"]
    print("\n=== PRIMARY FROZEN CANDIDATES (TRAIN vs 2026 HOLDOUT) ===")
    prim = df_pool[(~df_pool.is_ctrl) & (~df_pool.is_split_exit)]
    print(prim[cols].to_string(index=False))

    print("\n=== SECONDARY PINE-UX SPLIT EXITS (2026 HOLDOUT) ===")
    sp_h = df_pool[(df_pool.split == "HOLDOUT") & df_pool.is_split_exit]
    print(sp_h[cols].to_string(index=False))

    print("\n=== RANDOM CONTROLS (TRAIN vs 2026 HOLDOUT) ===")
    ct = df_pool[df_pool.is_ctrl & (df_pool.variant.str.contains("atr_1.5|atr_2.5"))]
    print(ct[["split","variant","n_resolved","win_pct","gross_avg_R","se_R","net_1x_R","net_2x_R","mkts_pos_2x"]].to_string(index=False))

    print("\n=== 2026 HOLDOUT PER-MARKET BREAKDOWN (PRIMARY CANDIDATES) ===")
    prim_names = prim.variant.unique()
    pm_h = df_pm[(df_pm.split == "HOLDOUT") & (df_pm.variant.isin(prim_names))]
    for vn in prim_names:
        print(f"\n-- HOLDOUT: {vn} --")
        print(pm_h[pm_h.variant == vn][["market","n","fill_rate","win_rate","se_win","gross_avg_R","se_R","net_1x_R","net_2x_R"]].to_string(index=False))


if __name__ == "__main__":
    main()
