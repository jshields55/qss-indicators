# Archived progress history

> Preserved chronological progress log. Some entries describe older status and are not the current project state. For current status and next actions, read [PROGRESS.md](PROGRESS.md) and [HANDOFF.md](HANDOFF.md). Use [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md) for the curated research and current source limitations.

---

# QSS Algo — Progress & Handoff

**Repo:** https://github.com/jshields55/qss-indicators  
**Local workspace:** `/Users/jayshields/qss-algo`

> **Workflow:** Before switching between Claude and Antigravity, update **Current State** and **Next Steps** below, commit, and `git push`. When picking up in the other tool, pull latest and read this file + `git log -n 5`.

---

## Current Files

- `START_HERE.md` — concise novice first-session path (~390 words).
- `QSS_REFERENCE.md` — full chart, dashboard, risk-sizing, alert, and Strategy Tester guide.
- `HANDOFF.md` — concise current briefing; long-form historical copy is in `HANDOFF_ARCHIVE.md`.
- `BACKTEST_RUN_TEMPLATE.md` — reproducible per-run record including candidate-search and holdout-exposure fields.
- `qss_fvg.pine` — TradingView Pine Script v6 (`QSS FVG Momentum [C2a]`): C2a research implementation for confirmed `1h` `FVG_MIT` + `rvol15` (`max(rvol[0], rvol[1]) >= 1.5`), with an `IDLE -> PENDING -> OPEN` state machine, fail-closed volume guard, preserved Golden Zone + SL + TP1/TP2 UX, and example-account sizing dashboard. TradingView compile/replay and Pine/Python parity remain pending.
- `qss_ultimate.pine` — TradingView Pine Script v6 (`Quant-Scored Scalper [Ultimate]`, legacy).
- `qss_refined.pine` — TradingView Pine Script v6 (`Quant-Scored Scalper [Refined Manual Edge]`, legacy).
- `qss_backtest.py` — Python backtest porting Refined and Ultimate logic onto Dukascopy 5m CSVs, with central `DATASETS`/`resolve_markets`/`resolve_vix` mapping (all 9 instruments + `vix_daily.csv`), zero-lookahead `resample_ohlcv(df, rule="15min")` (`--tf {5min,15min}`), strict `split_train_holdout`/`select_split` (`TRAIN` 2024-2025, `HOLDOUT` 2026+), and `EPS = 1e-9` ATR/range floor for FX.
- `diag.py`, `vix_test.py`, `session_test.py`, `confl.py` — Diagnostic, VIX, session/RVOL, and confluence test scripts with `--data-dir`, `--markets`, `--split` CLI flags (default `train`).
- `feature_audit.py` — Component-by-component signal and filter audit on 5m across all 9 markets on TRAIN (`2024-2025`) with Newey-West HAC t-stats, sequential trade win rates, and BH FDR control.
- `entry_exit_lab.py` — 198-variant entry/exit/filter lab on 5m TRAIN (`2024-2025`) across all 9 markets with next-bar-open, Golden Zone limit entries, stop/target grids, partials+BE, time stops, matched random controls, and 1x/2x spread/slippage.
- `tf_mr_audit.py` — 15m QSS feature/filter audit + 24 pullback-in-trend + 40 mean-reversion/fade variants across 5m and 15m on TRAIN (`2024-2025`) with matched random controls and BH FDR control.
- `pivot_lab.py` — 748-variant 15m QSS, pullback-in-trend, and mean-reversion/fade lab across all 9 markets (`6,732` runs) on TRAIN (`2024-2025`) with 1x/2x spread/slippage and matched controls.
- `sr_orb_lab.py` — 660-variant Support/Resistance & ORB lab (`5min` & `15min`, `5,940` rows) on TRAIN (`2024-2025`) with causal `(5,5)` pivots, prior-day `PDH/PDL`, ORBs, `next_open` vs Golden Zone limits, `1x/2x` costs, and matched controls.
- `ob_smc_lab.py` — Order Blocks, FVG mitigation, BOS & Liquidity Sweeps lab on TRAIN (`2024-2025`) across all 9 markets: `5min`/`15min` (488 strategy + 72 controls) and `1h`/`4h` follow-up (496 strategy + 48 controls) with directional random controls and `1x/2x` costs.
- `htf_lab.py` — 535-variant `1h` / `4h` & MTF `4h/1h -> 15m` lab (`4,815` rows) on TRAIN (`2024-2025`) testing QSS Refined/Ultimate, Donchian/EMA pullbacks & breakouts, Golden Zone limits, `1x/2x` costs, and `Random`/`RandomLong` controls.
- `orderflow_vp_lab.py` — 552-variant (+54 controls, `5,454` rows) causal Volume Profile, OHLCV delta/CVD/absorption, and `1h`/`4h` `FVG_MIT` confirmation lab on TRAIN (`2024-2025`).
- `ict_lab.py` — 1,404-variant (+108 controls, `13,608` rows) focused ICT lab (Killzones, Silver Bullet, Premium/Discount, OTE, `SWP_MSS_FVG`, `IFVG`, `BREAKER`, and `1h`/`4h` `FVG_MIT` refinements) on TRAIN (`2024-2025`).
- `holdout_eval.py` — Phase 5 frozen zero-tuning 2026 Holdout validation (`idx >= 2026-01-01` UTC, causal Dec 2025 warmup) across all 9 markets for the 5 pre-registered candidates (+ `C2a`/`C2b` RVOL variants, Pine-UX split exits, and directional random controls).
- `m5_mtf_c2a_lab.py` — Phase 6 Track A: 84-variant MTF `1h C2a -> 5m` (`P1H_5m_passive`, `GPT_1h_5m_reclaim`, `CLAUDE_1h_5m_sweep`), `30min`/`15min` `C2a`, and `5m` micro-FVG lab across `ALL9` and `CORE5` (`NAS100, US30, DAX, XAUUSD, BTCUSD`) on TRAIN (`2024-2025`) with `stop_pts >= 12.5 * cost_1x` gating.
- `m5_patterns_lab.py` — Phase 6 Track B: 230-variant (+59 controls) 5m empirical literature & chart pattern lab (Gao 2018 Intraday Momentum, Cash-Open Failed Range Break, Raschke Holy Grail & `5m` NR7) on TRAIN (`2024-2025`) with causal 20-day clock-median ATR gating and `stop_pts >= 12.5 * cost_1x`.
- `zone_retest_module.pine` & `README_zone_retest_module.md` — Phase 7 discretionary/research Pine v6 module (`4h`/`1h`/`15m` confirmed pivots `(3,3)`, `ZR` zone retest + `RT` break-and-retest, `stopLookback=5 + 0.10*ATR_5m`, `targetR=2.0`).
- `zone_retest_lab.py` — Phase 7 evaluation & cross-examination lab (122 variants across `ALL9` and `CORE5` on TRAIN `2024-2025`): faithful `zone_retest_module.pine` draft (`18` variants), structural improvements (`68` variants), and head-to-head + fusion vs `1h C2a` (`36` variants).
- `data/` *(gitignored)* — Dukascopy 5m CSVs (`2024-01-01` to `2026-12-14` for `btcusd`, `deuidxeur`, `gbpusd`, `usa30idxusd`, `usa500idxusd`, `usatechidxusd`, `usdjpy`, `xagusd`, `xauusd`) plus `vix_daily.csv`.

---

## Current State

- `.venv/` created with `pandas` and `numpy` (gitignored).
- Symlink dependency removed across all scripts; `qss_backtest.py` resolves all 9 markets + VIX directly under `data/` and enforces strict `TRAIN` (`2024-01-01`..`2025-12-31` UTC) vs `HOLDOUT` (`2026-01-01+` UTC) isolation.
- Fixed FX `clip(lower=0.01)` bug on `atr_s` and `rng` (`EPS = 1e-9`), enabling accurate `GBPUSD` and `USDJPY` evaluation.
- Completed Phases 1–4 on TRAIN (`2024-2025`), Phase 5 frozen 2026 Holdout validation (`holdout_eval.py`), Pine v6 `qss_fvg.pine` / `qss_fvg_strategy.pine` ports, Phase 6 (`m5_mtf_c2a_lab.py` + `m5_patterns_lab.py`), and Phase 7 (`zone_retest_lab.py` evaluating `zone_retest_module.pine`) strictly on TRAIN (`2024-2025`; 2026 holdout untouched for Phases 6–7), all independently verified.
- **Strategy Tester cost warning:** The Pine strategy's commission/slippage defaults are zero; the chart panel now states this explicitly. START_HERE.md adds a preflight for costs, margin, limit-fill mode, execution delay, and OHLC assumptions. TradingView runtime/UI and report assumptions remain unverified.
- **Beginner practice path:** START_HERE.md now contains a no-order Bar Replay walkthrough and a per-example log. It explicitly separates historical candle observation from server-side alerts and live-data paper/broker orders. No replay, compile, or novice comprehension review has been performed.
- **User performance target:** 55% winners at 2:1 or better across several markets remains an aspiration; current research has not met or established it. Do not tune rules to force it.
- **C2a historical evidence (qualified):** The previously reported Phase 5 frozen 2026 holdout showed pooled ALL9 net `+0.1263 R` at 1x / `+0.0882 R` at 2x for its preregistered candidate and assumptions. This does not establish future profitability, does not validate the current uncompiled Pine port, and does not validate later Phase 6–7 candidates. Pine compile/replay and parity are pending. The 5m zone-retest module remains a separate research scaffold.

---

## Next Steps

- [x] Remove `data_*.csv` symlink dependence and add CLI args (`--data-dir`, `--markets`, `--split`).
- [x] Add strict 2024-2025 TRAIN / 2026+ HOLDOUT split and fix FX ATR/range clipping bug.
- [x] Run baseline on TRAIN for `BTCUSD`, `USDJPY`, `GBPUSD`.
- [x] Complete 9-market component audit (`feature_audit.py`) and 198-variant entry/exit + cost test (`entry_exit_lab.py`) on TRAIN.
- [x] Add zero-lookahead `resample_ohlcv` / `--tf 15min` and complete `tf_mr_audit.py` + 748-variant `pivot_lab.py` (15m QSS, pullback-in-trend, mean-reversion/fade) on TRAIN.
- [x] Complete Phase 3 Reworks (`sr_orb_lab.py`, `ob_smc_lab.py` on `5m`/`15m` and `1h`/`4h`, `htf_lab.py`) on TRAIN (`2024-2025`).
- [x] Complete Phase 4 (`orderflow_vp_lab.py` and `ict_lab.py`) on TRAIN (`2024-2025`).
- [x] Run frozen zero-tuning 2026 Holdout validation (`holdout_eval.py`) across all 9 markets.
- [x] Create `qss_fvg.pine` & `qss_fvg_strategy.pine` (Pine v6 `C2a` ports).
- [x] Complete Phase 6 (`m5_mtf_c2a_lab.py` and `m5_patterns_lab.py`) on TRAIN (`2024-2025`; 2026 holdout untouched for Phase 6).
- [x] Complete Phase 7 (`zone_retest_lab.py` evaluating `zone_retest_module.pine`) on TRAIN (`2024-2025`; 2026 holdout untouched for Phase 7).
- [ ] Resolve passive better-fill bracket and fill-bar TP2 rules in the written parity contract.
- [ ] Compile both Pine scripts in TradingView; replay confirmed HTF setup, pending/fill, better-price gap fill, invalidation/expiry, fill-bar stop/target, same-bar stop+target, and alerts.
- [ ] Compare event timestamps, fill prices, stop/target levels, and per-trade R bar by bar against Python on matching feed/data. Document every mismatch; do not interpret Strategy Tester P&L until assumptions and event semantics match.
- [ ] Render the dashboard at typical chart sizes and check the new gap-size diagnostic text; after code parity, conduct the first-use novice comprehension review.
- [ ] Use the new no-order Bar Replay checklist in START_HERE.md for a novice walkthrough after compile/render; record state comprehension, OHLC ambiguities, and questions without treating replay as alert-delivery or broker-fill validation.
- [ ] Verify USD and non-USD position sizing against TradingView's currency conversion, then confirm point value, broker multiplier, minimum, and increment for target feeds.
- [ ] Paper-forward one frozen script/settings revision and reconcile alerts/model events; define a pause condition before any automation discussion.

---

## Handoff Log

- **2026-12-15:** Initialized `PROGRESS.md` to sync work between Claude and Antigravity via GitHub.

---

## Update 2026-12-15 (baseline complete)

- `qss_backtest.py` now includes `vix_flags()` (daily Cboe VIX, prior day's close) and a `vix=` argument on both models. New scripts: `session_test.py`, `confl.py`, `vix_test.py`. Scripts still use short data names (data_us30.csv etc.); needs a path fix to point at `data/`.
- Baseline, six markets (US30, SPX500, NAS100, DAX, XAUUSD, XAGUSD), 5m, 2024 to 2026: win rate is about 40% at 1.5R and 29% at 2.5R, the same as random entries with the same stops (break-even is 40.0% and 28.6%). VIX, first-2-hours session, volume and Ultimate+Refined agreement filters did not create an edge.
- Ultimate is long-biased (shorts need a perfect 10.0 score) and its stop has no distance cap. Refined's stops are always 2 to 2.8 ATR.
- Next: fix data paths, split 2024-2025 (tune) from 2026 (hold out), feature audit of the score components, test golden zone pullback entries and exit changes, then merge into one script. BTCUSD, USDJPY and GBPUSD not tested yet.

## Update 2026-12-15 (handoff)
- Added the latest `qss_backtest.py` (with `vix_flags`), `session_test.py`, `confl.py`, `vix_test.py` and `HANDOFF.md`. Another agent should read `HANDOFF.md` first.
- Data names are now symlinks (`data_us30.csv` etc. pointing into `data/`), gitignored.
- Next: train/holdout split, feature audit, pullback entries and exit tests, then merge into one Pine script.

## Update 2026-12-15 (9-market TRAIN audit & entry/exit lab)
- **Harness & FX fix**: Updated `qss_backtest.py`, `diag.py`, `vix_test.py`, `session_test.py`, and `confl.py` with central `data/` resolution, CLI flags (`--data-dir`, `--markets`, `--split` defaulting to `train`), strict 2024-2025 TRAIN / 2026+ HOLDOUT isolation, and `EPS = 1e-9` for ATR/range (`GBPUSD` previously clipped 100% of bars to `0.01`).
- **Untested markets on TRAIN (VIX off, BE 40.0% @1.5R / 28.6% @2.5R)**: `BTCUSD` Refined `40.6% / 29.9%` (`n=1,328`), Ultimate `39.5% / 28.9%` (`n=993`); `USDJPY` Refined `43.0% / 31.2%` (`n=1,352`), Ultimate `39.8% / 29.1%` (`n=882`); `GBPUSD` Refined `36.6% / 25.2%` (`n=1,430`), Ultimate `38.1% / 27.0%` (`n=827`). Pooled `vix_test.py` @1.5R: Refined VIX off `40.0%` (`n=4,110`), VIX on `40.4%` (`n=3,486`).
- **Feature audit (`feature_audit.py`, TRAIN 9 markets)**: Neither full model beats BE (`Refined(VIXon)` `40.4%`, `n=10,232, z=+0.73`; `Ultimate(VIXon)` `39.5%`, `n=4,714, z=-0.64`). 5m triggers (`squeeze_fire`, `BB_breakout`, `breakout`) show statistically significant post-close mean reversion (`lsf/ssf` `-0.0712 ATR` at 1h, `t=-4.60, q=5.79e-5`, `0/9` markets positive). Only `NY 9:30-11:30 ET` (`41.5%` vs `39.6%` @1.5R, `q=0.0026`) and `high_vol >= 85%` (`+0.0615 ATR` lift, `t=+4.44`, `wr15 q=0.109`) add lift, peaking around `+0.038 R` gross.
- **Entry & Exit Lab (`entry_exit_lab.py`, 198 variants on TRAIN 9 markets)**: `0 / 198` variants survive 2x spread/slippage, and `0 / 198` beat matched random controls after 1x costs. Golden Zone pullback limits suffer adverse selection (`next_open` `40.18%` -> `gz_inner` `39.38%` -> `gz_fav` `39.14%` @1.5R vs `Random gz_fav` `40.33%`). Best `NY 9:30-11:30 + high_vol` variant (`F2_Ref_vixOn_ny930_high_vol_next_open_TP2.5`: `n=801, gross=+0.1230 R, net_1x=+0.0546 R, net_2x=-0.0138 R`) stays within `< 1 SE` of `Random_ny930_next_open_TP2.5` (`n=1,083, gross=+0.0859 R, net_1x=+0.0034 R`).
- **Holdout status**: `2026-01-01+` holdout remains completely untouched.

## Update 2026-12-15 (Phase 2: 15m QSS, Pullback-in-Trend & Mean-Reversion/Fade)
- **15m resampling & baseline (`qss_backtest.py --tf 15min --split train`)**: Added zero-lookahead `resample_ohlcv(df, rule="15min")` (`label="left", closed="left"`). Across all 9 markets on TRAIN (pre-cost): `Refined` VIX off/on (`40.21%` `n=8,453` / `40.10%` `n=7,437` @1.5R) matches random (`40.3%`); `Ultimate` VIX off/on (`41.61%` `n=4,182` / `42.89%` `n=2,425` @1.5R) is `94.2%` longs (`2,284L / 141S`) and only `+1.7%` (~`1.6 SE`) above `15m random_long_only` (`41.4% +- 0.4%`).
- **Audit (`tf_mr_audit.py`, 5m & 15m TRAIN)**: All 15m features and 8 filter lifts fail BH FDR (`q15 >= 0.44`, `q15_lift >= 0.278`; `NY 9:30-11:30` lift vanishes on 15m). `0 / 24` pullback-in-trend variants beat matched random or pass FDR. 5m mean-reversion drift (`fade:squeeze_fire` `+0.0712 ATR` 1h) vanishes on 15m (`-0.0294 ATR, t=-1.11`), and top nominal fade cells (`5m fade:ExtEMA10>=2.0` `41.0%` @1.5R `q=0.0796`, `15m fade:BB_breakout+chop18` `30.4%` @2.5R `q=0.141`) fail FDR and stay `< +0.06 R` gross.
- **Pivot Lab (`pivot_lab.py`, 748 variants across 9 markets = 6,732 runs)**: 15m ATR (~1.8x 5m) halves cost/ATR (`0.096-0.316 ATR`), yet **`3 / 748`** (`0.4%`) have `net_1x_R > 0`, **`0 / 748`** have `net_2x_R > 0`, and **`0 / 748`** reach `+0.10 R` net (`Q15_Ref_vixOn_ny930_next_open_TP2.5` `+0.0299 R` net 1x / `-0.0204 R` net 2x; `Q15_Ultimate_vixOn_model_next_open_TP2.5` `+0.0243 R` / `-0.0675 R`; `PB_15min_pb_vwap_ny930_atr2.0_TP2.5` `+0.0056 R` / `-0.0569 R`; `MR_` `0 / 390` > 0 `net_1x_R`).
- **Holdout status**: `2026-01-01+` holdout remains strictly untouched across all 946 tested variants.

## Update 2026-12-15 (Phase 3: Strategy Reworks 1–3 + `1h`/`4h` SMC Follow-Up)
- **Rework 1 (`sr_orb_lab.py`, 660 variants, 5m & 15m)**: `net_1x_R > 0`: `51 / 660`; `net_2x_R > 0`: `5 / 660`; `net_1x_R >= +0.10`: `1 / 660`; `net_2x_R >= +0.10`: `0 / 660`. Top `15min_orb_ny15_retest_htf1h_rvol_next_atr2_TP2.5` (`n=713, gross=+0.2027 R, net_1x=+0.1460 R, net_2x=+0.0893 R` vs `ctrl_gross=+0.0363 R`) fails 660-trial multiple testing (`z_2x=1.43`) and per-market consistency (`4/9` negative at `1x`, `5/9` at `2x`). `PDHL` and `PIVOT` had `0 / 252` > 0 at `2x`; `5min` had `0 / 330` > 0 at `2x`; Golden Zone pullbacks underperformed `next_open`.
- **Rework 2 (`ob_smc_lab.py`, 488 strategy + 72 controls, 5m & 15m)**: `net_1x_R > 0`: `34 / 488`; `net_2x_R > 0`: `2 / 488`; `net_1x_R >= +0.10`: `1 / 488` (`15min_OB_BNC_htf1h_ny930_next_open_atr_2.0_TP2.5` `+0.1003 R` net 1x / `+0.0375 R` net 2x, Long-carried); `net_2x_R >= +0.10`: `0 / 488`. Discovered genuine symmetric gross signal in `15min_FVG_MIT_zone_edge_atr_2.0_TP2.5` (`n=9,663, 51.9%` L, `gross=+0.1134 R, z=+6.83` vs `ctrl_dir=+0.0153 R`, positive on both L & S), blocked by 15m costs (`net_1x=+0.0410 R, net_2x=-0.0314 R`).
- **Rework 3 (`htf_lab.py`, 535 variants on `1h`/`4h` & MTF `15m`)**: `1h`/`4h` cut 1x cost to `0.022-0.154 ATR`, but 2024-2025 bull drift gave blind `C_RandomLong_4h_model_TP2.5` `+0.1724 R` gross / `+0.1388 R` net 2x (`1h` `+0.1291` / `+0.0619`). `MTF 4h/1h -> 15m` had `0` > 0 at `2x`. `HTF_1h_dc20_htf_gz_inner_atr_2.5_TP2.5` (`n=1,720, net_1x=+0.1433 R, net_2x=+0.1146 R`) won only on `LONG` (`+0.3164 R` gross) while `SHORT` lost (`-0.0386 R` gross / `-0.0921 R` net 2x).
- **`1h`/`4h` SMC Follow-Up (`ob_smc_lab.py --tfs 1h 4h`, 496 strategy + 48 controls)**: `4h_BOS_htf_align` (`+0.1318 R` net 2x) was a 2024 bull artifact (`LONG +0.3238` vs `SHORT -0.2086`; `2024 +0.2907` -> `2025 +0.0484`). **`4h_FVG_MIT_zone_edge_struct_cap_TP2.0`** (`n=1,137, 53.0%` L, `fill=79.32%, win=37.91%, gross=+0.1372 R, z=+3.18, net_1x=+0.1108 R, net_2x=+0.0843 R`, `8/9` markets >0 at 1x & 2x, `2024/2025` `+0.1299/+0.1410` gross) and **`1h_FVG_MIT_zone_edge_struct_cap_TP2.5`** (`n=3,599, gross=+0.1417 R, z=+5.17, net_1x=+0.0832 R, net_2x=+0.0248 R`) confirm `FVG_MIT` (`zone_edge` + `struct_cap`) as the strongest non-drift structural edge, still just shy of `+0.10 R` at `2x` stress costs.
- **Holdout status**: `2026-01-01+` holdout remains strictly untouched.

## Update 2026-12-15 (Phase 4: Order Flow / Volume Profile & Focused ICT)
- **Track A (`orderflow_vp_lab.py`, 552 strategy + 54 controls, `15min`/`1h`/`4h`)**: `net_1x_R > 0`: `286 / 552`; `net_2x_R > 0`: `174 / 552`; `net_2x_R >= +0.10`: `10 / 552` (all 10 in `4h` `VP`/`OF`, Long-skewed `61.7%-81.7%` L, only `0.47-1.40 SE` above `CTRL_4h_rand_long_100` `+0.2318 R` gross). `15min` had `0` standalone `VP`/`OF` > 0 net `1x`. Symmetric `1h` winner: `FVG_1h_fvg_mit_rvol15_zone_edge_struct_cap_TP2.5` (`n=2,230`, `48.7%` L, `fill=69.4%`, `win=33.05%`, `gross=+0.1567 R`, `excess=+0.1487 R, z=+4.26`, `net_1x=+0.1084 R`, `net_2x=+0.0601 R`; both sides positive gross, `2024 +0.0456 / 2025 +0.0742` net `2x`, `6/9` markets > `0` at `2x`). On `4h`, baseline `FVG_4h_fvg_mit_zone_edge_struct_cap_TP2.0` (`n=1,202`, `net_1x=+0.1118 R`, `net_2x=+0.0855 R`) remained best.
- **Track B (`ict_lab.py`, 1,404 strategy + 108 controls, `15min`/`1h`/`4h`)**: `net_1x_R > 0`: `467 / 1,404`; `net_2x_R > 0`: `236 / 1,404`; `net_2x_R >= +0.10`: `32 / 1,404` (all 32 on `4h`). `15min` had `0 / 528` > 0 at `net_2x_R` (Killzones & Silver Bullet fail spread). `4h` `IFVG` (`+0.2109 R` net `2x`) is Long-carried (`short_net1=-0.0429 R`); `4h` `BOS_OTE` (`+0.1391 R` net `2x`, `n=250`) and `4h` `FVG_MIT + pd` (`+0.1378 R` net `2x`, `n=371`) fail cross-TF consistency on `1h`/`15m`. Strongest symmetric ICT refinement: `1h_FVG_MIT_htf_fvg_zone_edge_struct_cap_TP2.5` (`n=1,189`, `52.6%` L, `fill=74.00%`, `win=34.06%`, `gross=+0.1922 R`, `ctrl_dir=+0.0138 R`, `net_1x=+0.1330 R`, `net_2x=+0.0738 R`, `7/9` markets > `0` at `2x`, `long_net1=+0.2128 / short_net1=+0.0486`).
- **Holdout status**: `2026-01-01+` holdout remains strictly untouched.

## Update 2026-12-15 (Phase 5: Frozen 2026 Holdout Validation & `qss_fvg.pine`)
- **2026 Regime Flip (`holdout_eval.py`, 9 markets)**: Blind `4h rand_long_100` (`atr_1.5 TP2.5`) flipped from `+0.1966 R` gross (TRAIN) to `-0.1160 R` (HOLDOUT), collapsing `C5_HTF_1h_dc20_htf_gz_inner_atr_2.5_TP2.5` (`TRAIN +0.1433 R` net `1x` -> `HOLDOUT -0.0743 R` net `1x` / `-0.0964 R` net `2x`, `n=794`, `2/9` markets > `0` at `2x`).
- **OOS Winner (`C2a_1h_FVG_MIT_rvol15_ofvp_zone_edge_struct_cap_TP2.5`)**: Cleared `+0.10 R` net `1x` on **both** TRAIN (`n=2,223, +0.1106 R 1x, +0.0624 R 2x`) and 2026 HOLDOUT (`n=1,016, 47.3% L, 71.3% fill, win=33.27% +- 1.48%, gross=+0.1644 +- 0.0518 R, excess=+0.1484 R, net_1x=+0.1263 R, net_2x=+0.0882 R`), positive on both sides (`L +0.0801 / S +0.1678` net `1x`) and `8/9` markets at `1x` (`7/9` at `2x`; `USDJPY -0.1004 R`). `C2b` (`obsmc` `rvol[t]>=1.5`) also cleared `+0.10 R` (`n=803, net_1x=+0.1053 R, net_2x=+0.0687 R`, `7/9` 1x).
- **Other Frozen Candidates on 2026 HOLDOUT**: `C1` (`4h FVG_MIT TP2.0`: `n=584, net_1x=+0.0687 R, net_2x=+0.0483 R`, `8/9` 1x), `C3` (`1h+htf_fvg`: `n=529, net_1x=+0.0690 R, net_2x=+0.0265 R`, `4/9` 1x), `C4` (`1h FVG_MIT` baseline: `n=1,724, net_1x=+0.0564 R, net_2x=+0.0145 R`). Split exits (`50% @ 1.5R + 50% @ TP2`) lifted win rate (`C2a` `44.19%` noBE / `43.54%` BE) at lower net `1x` expectancy (`+0.0965` / `+0.0611 R`).
- **TRAIN `TP1.5 / 2.0 / 2.5` Target Sensitivity (`orderflow_vp_results.csv`, `FVG_1h_fvg_mit_rvol15_zone_edge_struct_cap`)**: `TP1.5` (`n=2,584, win=43.42%, gross=+0.0855 R, net_1x=+0.0362 R, net_2x=-0.0132 R`), `TP2.0` (`n=2,392, win=37.63%, gross=+0.1288 R, net_1x=+0.0801 R, net_2x=+0.0315 R`), `TP2.5` (`n=2,230, win=33.05%, gross=+0.1567 R, net_1x=+0.1084 R, net_2x=+0.0601 R`).
- **Pine v6 Port (`qss_fvg.pine` & `qss_fvg_strategy.pine`)**: Upgraded both scripts for **5-minute charts and Heikin Ashi compatibility**. Both use `ticker.standard(syminfo.tickerid)` + `request.security(..., signal_tf="60", ...)` so `1h C2a` signals, RVOL, fills, SL, and TP evaluate strictly on real standard OHLC prices even when visually viewing Heikin Ashi (`fill_orders_on_standard_ohlc=true` in `qss_fvg_strategy.pine`), plus toggleable `Passive Limit (Recommended)` vs `5m Reclaim Confirm` entry modes and auto-scaled Golden Zone boxes.

## Update 2026-12-16 (Phase 6: MTF `1h -> 5m` `C2a` & 5m Literature/Chart Patterns; TRAIN ONLY)
- **Track A (`m5_mtf_c2a_lab.py`, 84 variants, `ALL9` & `CORE5 = NAS100, US30, DAX, XAUUSD, BTCUSD`)**: `ALL9` had `48/84` > 0 at `net_1x`, `25/84` at `net_2x`, **`0/84` >= `+0.10 R` at `net_2x`** (top `P1H_5m_passive_TP2.5`: `n=2,321`, `10.75/mo`, `68.0%` fill, `gross=+0.1732 R`, `net_1x=+0.1255 R`, `net_2x=+0.0778 R`, `per_parent_net_2x=+0.0528 R`, `7/9` mkts `>0`). `CORE5` clears `+0.10 R` net `2x` on parent `1h` setups: `GPT_1h_5m_reclaim_TP2.5` (`n=933`, `41.6%` fill, `gross=+0.2567 R`, `net_2x=+0.1730 R`, `per_parent_net_2x=+0.0720 R`) vs `P1H_5m_passive_TP2.5` (`n=1,358`, `11.32/mo`, `67.4%` fill, `gross=+0.2526 R`, `net_1x=+0.2087 R`, `net_2x=+0.1647 R`, `per_parent_net_2x=+0.1109 R`, `5/5` mkts) and `C2A_1h_TP2.5` (`n=1,287`, `net_2x=+0.1545 R`, `5/5` mkts). `CLAUDE_1h_5m_sweep` (`ALL9` best `+0.0060 R`, `CORE5` `+0.0265 R`, `_5m_sweep_cg_` max `-0.0209 R`), cost-gated `30min`/`15min` `C2a` (`-0.0411` / `+0.0033 R` net `2x` `ALL9`), and `5m` micro-FVG (`+0.0177 R` `ALL9`) fail to match parent `1h C2a`.
- **Track B (`m5_patterns_lab.py`, 230 strategy + 59 controls)**: `22/230` > 0 at `net_1x`, `8/230` at `net_2x`, **`0/230` >= `+0.10 R` at `net_2x`**. Spec 1 (`Gao 2018` `15:30->16:00 ET`): `RAW_gao_r1_vol125` (`n=506`, `net_1x=+0.0343 R`, `net_2x=-0.0169 R`, `yr24 -0.1296 / yr25 +0.0755`); `0/48` bracket variants > 0 at `net_1x`. Spec 2 (`FRB`): best `FRB_NY_0930_0945_VG15_noCG_TP1.5_T60m` (`n=125`, `1.30/mo`, `gross=+0.1163 R`, `net_1x=+0.0755 R`, `net_2x=+0.0347 R`, `ctrl_dir=+0.0113 R`, `yr24 +0.1193 / yr25 -0.0181`); London `0/28` > 0 at `2x`. Spec 3 (`Raschke / 5m NR7`): `0/120` > 0 at `2x` (best `S3_1h_nr7_stop_VG15_CG_TP2.0` `n=285`, `net_1x=+0.0574 R`, `net_2x=-0.0010 R`).
- **Holdout status**: `2026` holdout remains untouched for all Phase 6 work.

## Update 2026-12-17 (Phase 7: `zone_retest_module.pine` Evaluation & Cross-Examination vs `C2a`; TRAIN ONLY)
- **Faithful `zone_retest_module.pine` draft (`G1_PINE_DRAFT`, 18 variants)**: **`0 / 18` positive at `net_1x_R` or `net_2x_R`** across `ALL9` and `CORE5`. Best `ALL9` (`G1_pine_4h_rt_next_open_TP2.0`, `n=3,920`, `18.15/mo`): `win=33.80%`, `gross=+0.0140 +- 0.0227 R`, `excess=+0.0179 R`, `net_1x=-0.0833 R`, `net_2x=-0.1806 R` (`0/9` mkts `>0`); `G1_pine_4h_zr_close_TP2.0` (`n=6,541`, `gross=-0.0355 R`, `net_2x=-0.3553 R`). `CORE5` best (`G1_pine_4h_rt_next_open_TP2.0`, `n=2,214`): `gross=+0.0298 R`, `net_1x=-0.0544 R`, `net_2x=-0.1386 R` (`0/5` mkts `>0`). Tight `stopLookback=5 + 0.10*ATR_5m` stop is crushed by 5m spread+slippage.
- **Structural improvements (`G2_IMPROVED`, 68 variants)**: **`0 / 68` reach `+0.10 R` at `net_2x_R`** (`ALL9`: `2/68 > 0` net `2x`; `CORE5`: `4/68 > 0` net `2x`). Best (`G2_mz4_4h_atr2_15m_cg_rv15_ny930_TP2.5`): `ALL9 n=524` (`2.43/mo`, `gross=+0.1288 +- 0.0715 R`, `net_1x=+0.0780 R`, `net_2x=+0.0272 R`, `4/9` mkts); `CORE5 n=360` (`3.00/mo`, `gross=+0.1764 +- 0.0873 R`, `net_1x=+0.1280 R`, `net_2x=+0.0796 R`, `y24 +0.0964 / y25 +0.0657`, `3/5` mkts `>0`; `~2.0 SE` over 68 trials).
- **Head-to-head & fusion vs `C2a` (`G3_C2A_CROSS`, 36 variants)**: `G3_C2a_passive_TP2.5` dominates (`CORE5 n=1,358`, `11.32/mo`, `win=35.79%`, `gross=+0.2526 +- 0.0455 R`, `excess=+0.2386 R`, **`net_1x=+0.2087 R`**, **`net_2x=+0.1647 R`**, `5/5` mkts `>0`; `ALL9 n=2,321`, `net_1x=+0.1255 R`, `net_2x=+0.0778 R`, `7/9` mkts `>0`). Fusion degrades `C2a`: `1h C2a` gating `5m ZR/RT` caps `CORE5` best at `net_2x=+0.0573 R` (`1.30/mo`), and filtering `C2a` with `4h/1h` S/R or `ZR/RT` cuts frequency `~85-90%` (`0.93-1.75/mo`) while dropping `CORE5 net_2x` to `+0.0347-+0.0718 R`.
- **Verdict & Holdout status**: Keep `zone_retest_module.pine` strictly as a discretionary/research scaffold (do not adopt standalone or inside `C2a`). `2026` holdout remains untouched for all Phase 7 work.

## Update 2026-12-17 (Cross-chat AI strategy research handoff)
- Added the consumed video lessons and continuity workflow to `HANDOFF.md`: Jooviers Gems’ discretionary higher-timeframe support/resistance and retest concepts; AI Pathways’ ALPHA workflow (architecture, logic, proof, hardening, adapt); and Michael Automates’ TradingView/Pine iteration demonstration and overfit/repaint caveats.
- Reaffirmed user preference to keep five-minute zone retest as a separate favorite research concept. Phase 7 evidence remains unchanged: faithful Pine-draft Python port had 0/18 positive variants after realistic costs; structural variants did not clear the robustness bar; ZR/RT gating degraded C2a. Keep 2026 holdout untouched.
- Cross-chat protocol: start with `HANDOFF.md`, `PROGRESS.md`, and recent git history; finish substantive sessions by recording decisions, source/artifact references, verified results, caveats, and next action in both documents. Do not treat video claims as independently verified or tune on a viewed holdout.

## Update 2026-12-17 (Beginner product gap research)
- Reviewed current `qss_fvg.pine` / `qss_fvg_strategy.pine` against the earlier creator videos, additional TradingView/Pine tutorials, and current official TradingView docs for strategy simulation, repainting, alerts, and risk sizing. Research scope and source links are in `HANDOFF.md`.
- Finding: the C2a research/implementation base is materially stronger than the first-time-user layer. Main gaps are plain-language setup states/reasons, no-trade/expiry explanations, glossary/onboarding, supported symbol/feed/timeframe guidance, alert snapshot/creation instructions, clearer limits on estimated sizing, and TradingView realtime/alert/paper-trading parity checks.
- Recommendation: next create a user-journey acceptance spec before changing strategy rules. Preserve C2a defaults and its separate evidence; improve the understandable presentation and guided operation around it. Do not optimize toward an isolated win-rate target (validated profile is about 33% at 2.5R) or rely on marketing claims from public buy/sell indicator videos as evidence.
- Proposed gates: explicit status/reason behavior; supported-symbol risk sizing checks; visual/repaint audit; Pine/Python bar-by-bar and TradingView Strategy Tester parity; fresh-snapshot alert verification; then paper-forward comparison. Keep the locked holdout unchanged for rule modifications.


## Update 2026-12-17 (Beginner-first product spec)
- Inspected the live main-branch Pine v6 implementation, not just prior notes: qss_fvg.pine has a three-state IDLE/PENDING/OPEN flow, 1h FVG + RVOL gate, standard-OHLC calculations, passive-limit default, expiry/invalidation, modeled fill, target/stop events, size estimate, dashboard, and separate arm/fill/exit alert conditions.
- Expanded learning research with TubeAlfred transcripts for TradingView's Technical Analysis Essentials, The Art of Trading's Pine repainting tutorial, and Humbled Trader's Claude + TradingView workflow. These inform onboarding, realistic AI claims, and explicit realtime/repaint verification; video marketing/performance claims are not treated as proof.
- Added a beginner-first product goal, code-grounded description of present behavior and gaps, first-use journey, acceptance criteria, research references, and build order to HANDOFF.md. The spec explicitly keeps C2a rules locked and treats any strategy changes as separate experiments.
- No Pine or strategy rules changed, no tests were run, and no beginner-ready claim is made. The next implementation step is a plain-language state/reason design (especially the unexplained IDLE state and the distinction between an armed setup, modeled fill, alert, and broker order), followed by the minimal dashboard/help pass.
- Main commit: 401d359988bc0c817d579416fa8346de38b0a11e (beginner-first product spec).


## Update 2026-12-17 (Beginner dashboard and Start Here draft)
- Implemented a plain-language dashboard pass in qss_fvg.pine: status/next condition, readable timeframe labels, entry/stop/target names, volume check, glossary, price basis, explicit model-fill/alert boundaries, estimated size/cash-risk wording, and historical research caveat.
- Added START_HERE.md for the first chart setup, status interpretation, key terms, broker sizing checks, alert creation, paper/replay use, and research limitations.
- Preserved C2a signal and trade logic; changed display text only. User should treat this as a reviewable UI draft, not a verified TradingView release.
- Updated HANDOFF.md with exact code-grounded changes, the unverified UI/compile boundary, and the next verification sequence.
- No tests were run and Pine was not compiled/rendered in TradingView. Next concrete work: compile and inspect dashboard size/wording on the intended 5m chart, replay each state, then add compatibility guidance and verify Pine/Python/alerts/sizing before any beginner-ready claim.
- Main commits: qss_fvg.pine 541f7b5 / ea2e96e / c471974 / 2d4b545; START_HERE.md f7bbfaa; handoff 4a60d63.


## Update 2026-12-17 (Timeframe clarity)
- Added readable minute/hour/day labels and a dashboard warning when the chart/signal timeframe pair differs from the C2a defaults (5m chart, 1h signal). The warning keeps the actual timeframes visible and says the baseline may not apply; it does not prevent execution.
- Updated START_HERE.md and HANDOFF.md to describe the warning and its limits.
- Still pending: Pine compile/render, state replay, price/alert parity, and symbol/feed-specific sizing checks. No tests run.


## Update 2026-12-17 (Pine input tooltips)
- Added plain-language tooltips for the principal signal, volume, entry, expiry, stop/target, and account-sizing inputs. They explain terms, default assumptions, and broker-specific sizing fields without changing input values or trade calculations.
- Updated START_HERE.md and HANDOFF.md.
- Pine compile/render, UI crowding, replay state coverage, event-price parity, alert snapshots, and broker sizing validation remain pending. No tests were run.


## Update 2026-12-17 (Custom-profile disclosure)
- The dashboard now compares research-relevant signal, volume, timeframe, entry, stop, target, and overlap inputs with the C2a defaults. It labels matching 5m/1h defaults “C2a research settings” and flags departures as CUSTOM, with a note that baseline results may not apply.
- Clarified in START_HERE.md and HANDOFF.md that sizing inputs change the estimate and require broker checks, while display-only changes do not alter the strategy profile.
- No trade calculations were changed. Pine compile/render and behavioral verification remain outstanding; no tests were run.


## Update 2026-12-17 (Compact dashboard)
- Reduced the first-use dashboard from 16 rows to 12, combining related risk/size and glossary/price-basis details and removing chart-history counts from the novice panel.
- Kept status, next condition, entry, stop, targets, stop distance, estimated sizing, volume availability, research limits, and the alert/no-order reminder.
- TradingView table docs warn that oversized tables can hide content; small-screen fit still needs a visual check. Pine compile/render and state replay remain pending. No tests were run.


## Critical audit update 2026-12-17 (HTF confirmation)
- Code inspection found both qss_fvg.pine and qss_fvg_strategy.pine request the current 1h expression tuple without a prior-HTF-bar offset. Their chart-bar confirmation does not by itself confirm the 1h request.
- TradingView's current repainting guidance explains that higher-timeframe request.security() may expose developing values on realtime bars and recommends an expression offset plus lookahead_on for confirmed HTF values.
- The Python C2a parent builder activates a zone only after the 1h candle closes. Pine/Python signal timing therefore needs an explicit parity check; this is a concrete risk, not yet proof every signal repaints.
- Updated the dashboard and START_HERE.md to say HTF parity is unverified and to avoid relying on live alerts/fills before this is corrected and checked.
- Next critical task is confirmed-HTF handling in both Pine scripts, matching Python event timing, and bar-by-bar verification. Keep the 2026 holdout sealed. No tests were run.


## Same-bar parity finding 2026-12-17
- Phase 6 Python parent-passive simulation starts scanning at the first 5m bar at/after the completed 1h signal boundary. Pine arms on that bar but blocks pending-fill evaluation until bar_index > armed_bar. A fill touched during the arming bar can therefore be counted by Python and missed by Pine.
- This is direct evidence of an execution-timing mismatch beyond the HTF realtime-confirmation concern. Prior metrics do not establish exact Pine parity.
- Added the precise finding and required parity work to HANDOFF.md. Next: implement a causally confirmed HTF Pine request and an explicit Python eligibility shift as a new candidate, then compare event/price traces and recalculate without using the 2026 holdout for tuning.


## TRAIN timing sensitivity 2026-12-17
- Ran the Phase 6 parent-passive C2a Python simulation using local 2024–2025 TRAIN data only. Compared eligibility at the first 5m bar on/after the 1h close with eligibility beginning one 5m bar later, matching Pine's no-fill-on-arming-bar state rule.
- ALL9: trades 2,321 -> 2,324; win rate 33.52% -> 33.73%; net 1x +0.1255R -> +0.1324R; net 2x +0.0778R -> +0.0841R. Seven of nine markets were positive at 2x costs in both scenarios.
- Market-level net 2x outcomes and caveats are in HANDOFF.md. Shifting start times altered the non-overlap scheduler and selected parent zones, so this is timing sensitivity, not a matched trade-by-trade impact estimate.
- This did not test current Pine HTF behavior or establish parity; the unoffset realtime HTF request is still unresolved. 2026 HOLDOUT remains untouched.


## HTF/arming-bar remediation draft 2026-12-17
- Updated qss_fvg.pine and qss_fvg_strategy.pine to offset each requested HTF tuple field by one HTF bar and pair it with lookahead_on. Added a runtime guard requiring chart timeframe < signal timeframe.
- Updated m5_mtf_c2a_lab.py to begin passive/reclaim/sweep parent entry checks on the 5m bar after arming, matching the Pine state machine's existing pending-fill timing.
- Updated START_HERE.md and the dashboard to state that Pine/Python parity remains pending. Existing saved Phase 6 metrics/CSVs are stale for this revised entry timing.
- Changes are draft-only and uncompiled; no tests were run. Next: TradingView compile/replay, regenerate TRAIN results, then one sealed HOLDOUT evaluation and bar-by-bar Pine/Python parity.


## Updated Phase 6 TRAIN results 2026-12-17
- Ran all 84 Phase 6 variants from the updated parent-entry lab in a temporary output folder, ALL9 and CORE5, 2024–2025 TRAIN only. The updated lab begins parent-entry scans on s5+1 while preserving the original 16-hour expiry boundary.
- Default parent-passive TP2.5: ALL9 n=2,319, 33.76% wins, +0.1334R net 1x / +0.0851R net 2x, 10.74 trades/market/month, 7/9 markets positive at 2x. CORE5 n=1,356, 35.91% wins, +0.2126R net 1x / +0.1681R net 2x, 11.30/mo, 5/5 positive.
- Compared with the old eligibility run, the aggregate change was modest. GPT reclaim is near the passive result on TRAIN; no selection conclusion is drawn.
- Full table and limitations are in HANDOFF.md. Results are not TradingView parity and do not include current realtime behavior. Temporary CSVs were not committed; repository result tables remain stale. 2026 HOLDOUT untouched.


## Update 2026-12-17 (Broader tutorial research and next quality gates)
- Reviewed auto-caption transcripts from AI Pathways' three-hour Claude trading-system course, Michael Automates' Pine strategy workflow, TC Trading's TradingView backtest tutorial, and The Art of Trading's repainting tutorial; added a source-by-source synthesis to `TRADINGVIEW_AI_RESEARCH.md`.
- The tutorials reinforce our existing direction: explicit rules, data and risk gates, realistic fees/slippage, controlled iteration, confirmed realtime signals, and separate proof from implementation. They do not verify that any advertised indicator is profitable.
- Compared those lessons with current QSS: the beginner dashboard/guide and Python research already cover several concepts, while Pine compilation/replay, event-level Pine/Python parity, alert snapshot behavior, broker-specific sizing, paper-forward behavior, and novice comprehension remain unverified.
- Next: resolve runtime/parity on the frozen profile, regenerate TRAIN, then evaluate untouched 2026 holdout once; afterwards validate alerts/sizing, paper-forward, and assess whether beginners understand no-setup reasons. Do not tune rules against the holdout. Keep zone retest separate.
- No Pine rules changed and no compile, replay, or test was run in this research update.


## Update 2026-12-17 (Pine confidence-label audit)
- Corrected stale source labels in both Pine scripts: “Validated C2a Preset” became “C2a research defaults,” the Strategy Tester exit option now says “C2a research default,” and “$10k Funded Account” became “Example Account.”
- Updated the current-file description in HANDOFF.md to reflect pending TradingView/Python parity. These are wording changes only; entry/exit logic and size formulas were not changed.
- No compile, replay, or tests run. The scripts remain drafts pending the runtime and parity gates.


## Update 2026-12-17 (Strategy Tester leverage and cost defaults)
- Static audit found `margin_long=0` / `margin_short=0` in the Strategy Tester script. TradingView documents zero margin as effectively infinite leverage and warns it can make results misleading.
- Changed default margin to 100% (1:1) and added a dashboard reminder to set broker-specific commission and slippage in Strategy Properties. Added the same guidance to START_HERE.md.
- This is a simulation-default change, not a signal-rule change; it may change accepted trades and results. No compile, replay, or tests were run. Recheck results only after the runtime/parity gate with identical fees, slippage, and margin assumptions.


## Update 2026-12-17 (Reclaim-mode bracket timing caveat)
- Static source review found the Strategy Tester reclaim path calculates its stop/targets from the signal-bar close but submits a market entry that can fill at the following bar's open under `process_orders_on_close=false`.
- Added a warning to the Strategy Tester input tooltip and START_HERE.md; no strategy calculations were changed. Passive Limit remains the intended C2a research default.
- Before relying on this optional reclaim mode, define execution semantics and align protective levels with actual simulated fill, then replay/compare entry, stop, target, and same-bar behavior. No compile/replay/tests run.


## Update 2026-12-17 (Under-minimum risk-size handling)
- Changed Strategy Tester default to skip a setup when risk-based quantity rounds below configured broker minimum; previously it forced the minimum by default, which could exceed the intended risk budget.
- Added an explanatory tooltip, a visible `SKIP: below configured minimum size` dashboard event, and START_HERE.md guidance.
- This changes eligible trades and may change results; signal criteria are unchanged. No compile/replay/tests run; verify the new behavior and broker-specific size inputs before using results.


## Update 2026-12-17 (Idle-state volume explanation)
- The indicator dashboard now shows the latest confirmed signal-timeframe RVOL and required threshold when volume is the known blocking gate, while noting that a qualifying gap is still required.
- Updated START_HERE.md to define this no-setup message. No setup, fill, risk, or exit rules changed.
- Pine compile/render and visual-fit review remain pending; no tests or replay run.


## Update 2026-12-17 (Strategy Tester sizing help)
- Added beginner-oriented tooltips to risk percentage, compounding base, contract multiplier, minimum lot, and quantity step inputs.
- Clarifies sizing assumptions without changing code calculations. TradingView compile and UI tooltip review remain pending.


## Update 2026-12-17 (Strategy Tester rule input help)
- Added contextual help to remaining signal, volume, execution, stop/target, exit, overlap, history, and date-window controls.
- Tooltips clarify which inputs alter the researched setup, which are display-only, and that Reclaim Confirm is experimental. No defaults or calculations changed; Pine compile/UI review pending.


## Update 2026-12-17 (Alert setup guidance)
- Clarified when to use the named alert conditions versus `Any alert() function call`, including which events the detailed dynamic path carries and how duplicate notifications can occur.
- No Pine alert code changed. Alert creation, snapshot behavior, and actual notification delivery remain unverified in TradingView.



## Update 2026-12-17 (AI-assisted scanner and TradingView workflow review)
- Reviewed Humbled Trader's *I Built an AI Trading System With Claude + TradingView*. TubeAlfred transcript access was unavailable for this follow-up; used a public-caption transcript mirror and linked it alongside the original video in `TRADINGVIEW_AI_RESEARCH.md`.
- Captured the transferable workflow lesson: specify a trader-owned rule, express its conditions explicitly, then use scanner automation, Pine simulation, broader Python comparison, and alerts as distinct steps.
- Recorded why the displayed outcomes are not durable edge evidence: 14 trades on one stock, an acknowledged 100%-equity sizing assumption, a limited selected-symbol test, and a 30-day/32-stock Python example while iteration was ongoing. Cost/slippage assumptions were not fully reproducible from the transcript.
- Updated the beginner-readiness gap analysis: condition-level diagnostics, full assumptions beside metrics, outcome measures beyond win rate, and explicit separation between pattern detection, simulated fills, and broker orders.
- No Pine code or trade rules changed. No compile, replay, or tests were run. The critical runtime/parity gate and novice comprehension review remain open.



## Update 2026-12-17 (Repeated-search and selection-bias audit)
- Added an experiment-wide selection-bias caveat to `TRADINGVIEW_AI_RESEARCH.md`: many hundreds of variants are recorded across the shared 2024–2025 TRAIN window; some feature audits apply BH FDR, but the handoff does not document one correction covering every later search.
- Linked TradingView's strategy research guidance and Bailey et al.'s paper on backtest overfitting.
- Clarified how to treat existing holdout evidence: Phase 5's frozen holdout applies to its preregistered candidate set; keep 2026 sealed for Phase 6–7 until exact rules and evaluation criteria are frozen. A best TRAIN result remains exploratory.
- No code, rules, or result files changed. No tests or TradingView verification were run.



## Update 2026-12-17 (Static novice dashboard audit)
- Compared current `qss_fvg.pine` and `START_HERE.md`: the existing dashboard already communicates pending versus modeled-open state, next condition, risk-size estimate, volume status, key terms, standard-OHLC use, and alerts-not-orders.
- Recorded the remaining idle-state clarity gap in `TRADINGVIEW_AI_RESEARCH.md`: it does not show the measured FVG size versus the minimum or distinguish no pattern from a too-small candidate. A compact “Why no setup?” aid should depend on an actual novice comprehension review.
- This was a read-only static review; TradingView visual fit is still unverified. No code or trading rules changed.
- Sequence remains: compile and replay; establish Pine/Python parity on matching data; then conduct a first-use comprehension review and revise only demonstrated confusion.



## Update 2026-12-17 (TradingView-to-paper bot reality check)
- Reviewed the follow-up Humbled Trader AI/IBKR workflow using the original YouTube video and a public-caption transcript mirror (not TubeAlfred; links and limitations are in `TRADINGVIEW_AI_RESEARCH.md`).
- The creator describes beginning with IBKR paper trading, then reports that bot results were “very meh” against the backtest; the presenter cites limited backtest scope and discretionary decisions not yet fully codified. This is a self-reported demonstration, not independent proof.
- Added a four-gate product sequence: strategy evidence, Pine/Python parity, TradingView fill/alert behavior, and paper-forward reconciliation. A working API connection proves connectivity only.
- No Pine changes or tests were made. Compile/replay, parity and paper observation are still outstanding.



## Update 2026-12-17 (Proposed beginner-release gates)
- Added a measurable six-gate acceptance table to `TRADINGVIEW_AI_RESEARCH.md`: Pine behavior, Python parity, simulation assumptions, evidence integrity, novice comprehension, and paper-forward reconciliation.
- Marked current evidence honestly: compile/replay and parity pending; visual fit/comprehension and paper reconciliation not verified.
- No code or backtest results changed; no tests were run.



## Static Pine label correction — 2026-12-17
- Source review found both dashboard scripts exposed a configurable signal timeframe while hard-coding the risk/volume row labels to “1h.” Changed those display strings to use a timeframe label derived from `signal_tf`.
- The indicator already had the label helper; the Strategy Tester copy now uses the same display formatting. Signal rules, values, orders, and sizing calculations are unchanged.
- This is a static display correction only. Pine compilation and TradingView layout review are still required.



## Update 2026-12-17 (Fill-bar exit timing review)
- Static read of `qss_fvg.pine` found an execution detail for the Pine/Python parity spec: the passive fill bar checks stop touch, but TP2 is checked only on subsequent bars. A target touched on the fill bar is not reported as reached by the indicator.
- OHLC may not establish whether target was touched before or after entry, so document an explicit sequencing rule for same-bar stop, TP2, both, and gaps before parity review.
- This is a code-reading observation, not a measured mismatch. No code/tests/results changed.



## First-use chart orientation — 2026-12-17
- Added an introductory chart-reading section to `START_HERE.md` for people new to candlesticks and chart timeframes. It explains the axes, candle body/wicks, default 5m chart versus 1h signal, and QSS states from idle to modeled exit.
- Repeats that a setup, line touch, modeled fill, or alert is not a broker order, and recommends following one setup in replay/paper observation before creating alerts.
- Added the change and remaining novice-comprehension caveat to `TRADINGVIEW_AI_RESEARCH.md`. This is documentation only; no user study or TradingView layout review has occurred.



## Update 2026-12-17 (Passive-limit fill-price parity review)
- Compared the indicator and Strategy Tester passive-limit branches. The indicator models an opening cross at the open and re-anchors brackets to that modeled fill; the Strategy Tester submits bracket levels around the requested limit, without a visible passive-branch rebase from the simulated average fill.
- TradingView documents that limit orders can receive a better fill and that opening gaps through price orders may fill at the open. Added the official reference and the parity decision to `TRADINGVIEW_AI_RESEARCH.md`.
- Need to choose and implement one bracket rule, then verify long/short better-price opening gaps and risk sizing. No execution test or backtest was run; no result changes are claimed.


- Follow-up read of `m5_mtf_c2a_lab.py` confirmed Python rebases stop distance and targets from the actual modeled opening fill, like the indicator; the Strategy Tester currently anchors its initial bracket to the requested limit. This is a concrete source-level parity question, not a measured trade-count/P&L difference.


## Update 2026-12-17 (Evidence wording and next gate)
- Replaced the overconfident “C2a remains undefeated” status with the bounded Phase 5 holdout result and its limits; clarified that it does not validate current Pine or Phase 6–7 candidates.
- Reframed the 55% win-rate objective as an unmet aspiration.
- Replaced the vague chart check with ordered next steps: define fill semantics, compile/replay, bar-by-bar parity, visual review, novice comprehension, paper reconciliation.
- Updated `HANDOFF.md` for the current cross-chat workflow.



## Update 2026-12-17 (AI-assisted candidate search workflow)

- Reviewed AI Pathways' *How To Actually Find A Profitable Strategy With Claude* using the video's YouTube auto-caption transcript through a public transcript mirror. TubeAlfred had insufficient credits for the transcript request in this pass; this source limitation is documented in `TRADINGVIEW_AI_RESEARCH.md`.
- Added practical process lessons: predefine the market, timeframe, data, exact rules, and pass criteria; log every variant; preserve a sealed out-of-sample window; model costs and next-bar/no-lookahead execution; assess a separate stress era and nearby settings; and set portfolio correlation, sizing, leverage, and shutoff limits.
- Kept creator performance claims separate from evidence. The reported candidate survival rate and portfolio results are not independently reproducible from the presented detail and do not validate QSS.
- QSS already has TRAIN/HOLDOUT separation, multi-market research, and cost scenarios. Next remains the current implementation gate: define fill/exit semantics, compile and replay Pine, then reconcile event-level Pine/Python behavior before any later holdout evaluation. No code, trading rules, or results changed; no tests or TradingView runs were performed.



## Update 2026-12-17 (Price-action / ICT strategy research)

- Added a source review of AI Pathways' *Claude Tested Over 25,000 ICT Strategies* to `TRADINGVIEW_AI_RESEARCH.md`, based on the video's YouTube captions via a public transcript mirror. TubeAlfred transcript access was blocked by zero available credits.
- Captured reusable research practice: make discretionary ideas explicit parameters; compare with a same-risk random baseline; account for broad variant search; transfer survivors to a second market without retuning; and keep a final window locked.
- The reported sweep/reversal plus one-minute FVG result is not the same strategy as C2a's HTF FVG+RVOL or the tested pivot-zone retest. The creator acknowledges that the best result was heavily tuned, its locked period favored dip-buying, and touch fills can overstate winners. No QSS rules or metrics are changed.
- Current next gate remains Pine compile/replay and timestamp/price parity against Python. Any later sweep/FVG idea must be separately specified and tested; no use of the sealed holdout for tuning. No tests or TradingView runs were performed.



## Update 2026-12-17 (Strategy-family review and alert lifecycle)

- Reviewed AI Pathways' *Claude Tested Over 9,000 Trading Strategies* using the video's YouTube captions via a public transcript mirror. Added the reported study design and evidence limits to `TRADINGVIEW_AI_RESEARCH.md`; results remain creator-reported and do not validate QSS.
- Cross-checked TradingView's official strategy-alert and strategy FAQ documentation. A strategy alert is a server-side script/settings snapshot, fill alerts are realtime broker-emulator events, and Pine strategies do not directly place orders via TradingView integrated brokers or built-in paper trading.
- Updated `START_HERE.md` to explain the difference among a QSS event, TradingView notification, external automation, and broker/paper acknowledgement. Added alert lifecycle as a separate release gate in the research checklist.
- No Pine code or signal rules changed. Alert delivery/end-to-end execution are unverified; no tests or TradingView runs were performed.



## Update 2026-12-17 (Cross-asset strategy-family study)

- Added an AI Pathways 9,000-strategy source review to `TRADINGVIEW_AI_RESEARCH.md`. It documents creator-reported walk-forward, cost, multiple-search, bootstrap, and regime checks alongside the important caveat that these results have not been independently reproduced.
- Clarified that family-level averages and surviving configurations do not establish a tradable product or validate QSS. No strategy selection changed.
- Updated `START_HERE.md`: TradingView's Strategy Tester report applies to the current chart symbol/feed and chart timeframe; it is not a pooled multi-market result. Compare instruments separately under consistent assumptions.
- No signal logic changed. No tests or TradingView runs were performed.



## Update 2026-12-17 (Public TradingView model and selection-process review)

- Added PineTester's eight-script TradingView study to `TRADINGVIEW_AI_RESEARCH.md`, including examples of a Hull/Kaufman/Supertrend cloud breakout and RSI+EMA mean-reversion rules, the parameter-selection protocol, and limitations.
- The vendor reports +108% average for hindsight-best settings versus +2% for settings chosen walk-forward; five of eight lost and none beat same-period Bitcoin buy-and-hold. This is one vendor-authored BTC/USDT 4h study with nine walk-forward windows, not proof about other markets or QSS.
- Added a research/reporting recommendation: when the exact QSS profile is frozen and parity is established, distinguish hindsight-best results from historical choices that could have been made in real time, and compare against a same-period benchmark under matching assumptions.
- No Pine strategy logic or metrics changed. No TradingView tests/replay were run; do not use the 2026 holdout for further tuning.



## Update 2026-12-17 (Large public Pine strategy screen)

- Added a review of CopyOrders' 600+ public Pine strategy screen to `TRADINGVIEW_AI_RESEARCH.md`. It reports 47,242 runs, then a long-only after-fee pass with per-cell quality gates; code translation and one-venue/window limits are stated.
- Concrete lesson: “53 of 53 cells positive” for one SMA strategy still yielded zero cells passing the study's quality screen because the typical trade sample was small. Another breakout model's sample varied sharply by timeframe (0/2 positive on 5m vs 12/13 on 4h), illustrating why QSS must not carry higher-timeframe crypto results over to its 5m FX/CFD context.
- Reinforced a novice reporting requirement: show sample size, market/feed/timeframe, costs, long/short side, concentration in top trades, and holdout state; explicitly mark insufficient samples inconclusive.
- Documentation only. No Pine rules/metrics changed; no tests or TradingView replay were run.



## Update 2026-12-17 (Beginner explanation of backtest metrics)

- Expanded `START_HERE.md` with a plain-language note to interpret trade count, net after-cost profit, profit factor, and drawdown together, and treat small samples as inconclusive regardless of green market counts.
- No Pine code, rules, or reported results changed. No tests or TradingView runs were performed.



## Update 2026-12-17 (Public support/resistance and sweep model comparison)

- Reviewed CopyOrders pages for a pivot S/R model, an EMA/liquidity-sweep/BOS model, and a simple RSI 30/70 mean-reversion model. Added their mechanical rule summaries and limitations to `TRADINGVIEW_AI_RESEARCH.md`.
- Under the screen's long-only Bybit crypto fee replay, the S/R model was roughly flat with 9/27 positive cells and 1 quality cell; sweep/BOS had 3/31 positive and 1 quality cell; RSI had 31/67 positive cells but a negative median. These are distinct third-party crypto models, not QSS's rules; the sweep model's extracted exit text is incomplete.
- No reason emerged to combine them with the QSS zone-retest module. The report now calls for model-, timeframe-, cost-, side-, and trade-count-specific evidence rather than relying on labels.
- No code or QSS results changed. No tests or TradingView runs were performed.


## Update 2026-12-17 (TradingView publication quality review)

- Added current official TradingView publishing expectations to the shared research report: realism, costs, no repaint/lookahead, short-timeframe sample context, transparent strategy defaults, self-contained novice-facing explanation, and a clear purpose for each module.
- Recorded the key distinction: meeting publication/moderation criteria and reaching 100 trades do not establish a profitable edge.
- Current next step remains technical/runtime verification and Pine/Python event-price parity, followed by novice comprehension and paper-forward gates. Keep modules distinct absent evidence of useful contribution.
- No Pine code, settings, or result metrics changed; no TradingView compile/replay/tests were performed.


## Update 2026-12-17 (Three-way fill and same-bar source audit)

- Confirmed by current-source read that the indicator and Python model share a better-fill opening-gap convention, structural bracket re-anchoring, and fill-bar stop-first / target-next-bar behavior.
- Confirmed the Strategy Tester uses requested-limit bracket levels and a broad pending-bar invalidation check before its entry execution, so three-way event/price parity is not established.
- TradingView's official docs warn that post-fill recalculation can expose historical final OHLC and create unrealistic results; do not use calc_on_order_fills as an unexamined workaround.
- Required next gate: define and implement common behavior for gaps, bracket anchoring, same-bar exits, and entry+invalidation touches; then TradingView compile/replay and event/price comparison against Python.
- No code/results changed and no compile, replay, or test was run.


## Update 2026-12-17 (Bar Magnifier plan constraint)

- Recorded TradingView's current Bar Magnifier behavior and its plan requirement in the shared research report.
- Since the current handoff says the user has Free plan, the validation path must work with standard OHLC broker-emulator assumptions. Bar Magnifier can be an optional comparison if plan access changes, but it cannot be a required gate.
- This does not resolve actual-fill bracket parity; that remains an explicit source-level gap. No code or results changed; no TradingView test was run.


## Update 2026-12-17 (Idle gap-size diagnostic)

- Added a compact price-pattern diagnostic to the indicator's existing idle dashboard row: last completed signal-bar upward/downward gap size versus the configured minimum.
- Updated START_HERE.md to explain that this is a snapshot and candle-direction/volume filters still apply. Trading logic and candidate metrics were not changed.
- No tests/replay were run. Pine compile, confirmed-higher-timeframe tuple behavior, and on-chart text fit remain to be checked in TradingView.


## Update 2026-12-17 (Reconcile beginner-gap assessment with idle diagnostic)

- Reconciled older static-review wording in TRADINGVIEW_AI_RESEARCH.md and HANDOFF.md with the new idle gap-size diagnostic.
- The dashboard now shows the latest completed signal-bar up/down gap sizes, minimum, and a reminder that direction and volume filters still apply. The volume row separately reports missing or low volume.
- Remaining UX questions are exact middle-candle filter diagnosis, text fit, and whether beginners understand waiting versus a failed filter. No Pine behavior/results changed in this documentation correction; no compile, replay, or user review was run.


## Update 2026-12-17 (Quote-currency sizing audit)

- Static audit found indicator and Strategy Tester sizing did not convert point-value risk from the chart symbol's currency to the account currency.
- Added official TradingView currency conversion: indicator size estimates convert to USD and fail closed when no rate is available; Strategy Tester sizing uses its selected account currency and skips if conversion fails.
- Clarified multiplier versus FX conversion in Pine tooltips and START_HERE.md. Strategy P&L and starting capital now display the selected account currency.
- Added quote-currency conversion as a required verification case alongside broker point value, multiplier, min lot, and size increment. No compile, replay, or backtest was run; these changes remain unverified.


## Update 2026-12-17 (Currency conversion edge case)

- Checked TradingView's official docs: syminfo.currency can be NONE for datasets that do not represent currency amounts; request.currency_rate with ignore_invalid_currency=true returns na when no conversion is available.
- Confirmed by source inspection that the indicator fails closed on an unavailable rate and the Strategy Tester requires a positive converted loss per unit. Added this limitation to the research report and handoff.
- This does not verify Pine compilation or runtime behavior. No tests or replay were run.


## Update 2026-12-17 (Confirmed HTF zone source and novice roadmap)

- Corrected `zone_retest_module.pine` to use prior completed source-timeframe pivot/ATR values with TradingView's documented offset + `lookahead_on` pattern; added a runtime guard requiring the source timeframe to exceed the chart timeframe.
- Updated the zone README, full research report, and handoff. Next product work is a state-by-state beginner UX spec, after compile/replay and execution-parity checks. Include plain-language setup status, missing condition, invalidation/expiry, hypothetical entry/risk/target, and alert versus broker action.
- TubeAlfred could not run the broader tutorial search because the account returned zero credits. Official TradingView docs were used for the HTF source audit; prior broader video/model findings remain documented.
- No tests, Pine compile, replay, backtest, or comprehension review were run. The source change needs TradingView validation and may shift signal timing.


## Update 2026-12-17 (Full idle setup-gate explanation)

- Improved the existing dashboard's idle explanation: it now shows gap size vs. minimum, required middle-candle direction, and RVOL pass/below/off/unavailable for the latest confirmed signal-timeframe bar.
- Updated `START_HERE.md`, the research report, and handoff. Setup rules, entry/exit behavior, size formulas, and performance results did not change.
- This helps a beginner see why the latest evaluation may not form a setup. It does not explain every past rejected candidate. No Pine compile, chart render/replay, or novice comprehension session was run; table text fit still needs review.
- Next: compile/render and replay on 5m chart / 1h signal, inspect every dashboard state and each diagnostic against the script conditions, then conduct a novice walkthrough before changing any signal logic.


## Update 2026-12-17 (Document indicator same-bar OHLC convention)

- Updated the first-use guide to explain the indicator's same-bar tie-break: stop wins if the stop and main target are both touched on one chart bar; a target is not credited on the fill bar. Historical candles do not reveal the intrabar path.
- Clarified that this assumption applies to the indicator model only, not the separate Strategy Tester or broker fills. Added the distinction to the research report and handoff.
- Documentation-only change. No Pine compile/replay or strategy parity review was run.


## Update 2026-12-17 (Pending cancellation levels exposed)

- Compared the current implementation against the beginner spec and found pending invalidation levels hidden from the dashboard; the visible stop could be confused with a pre-fill cancellation boundary.
- Dashboard now shows exact zone-edge and extension cancellation prices while pending, retains expiry bars, and labels the separate planned stop as “Stop if filled.” Updated START_HERE with the open-first / entry-touch-priority OHLC convention.
- No trade rules or results changed. No compile, render, replay, or novice review was run; longer table text needs visual review.


## Update 2026-12-17 (Pine input-help completeness)

- Added explanations to previously undocumented stop-distance clamp, overlapping-pending-signal, and display controls in both Pine scripts.
- Static scan: 29/29 indicator inputs and 34/34 Strategy Tester inputs now include tooltips. Signal settings explain effects; cosmetic settings identify themselves as display-only.
- No rule/default/metric changes. No Pine compile or TradingView tooltip-panel review was run; rendered help still needs UI review.


## Update 2026-12-17 (Exchange-prefixed feed identity)

- Changed both dashboard headers from ticker-only to `syminfo.tickerid` so the exchange/feed prefix is visible. Updated the indicator's named and dynamic alert messages to include exchange plus ticker; TradingView documents the `{{exchange}}:{{ticker}}` placeholders.
- Updated START_HERE, handoff, and research report. Identity helps users distinguish data feeds but does not validate a feed or symbol for QSS.
- Display/message-only changes; no compile, render, or alert-delivery check was run. Exact feed compatibility remains open.


## Update 2026-12-17 (Evidence class made explicit in chart panels)

- Broader review distinguished historical backtests, platform-verified account records, independent audits, and customer outcomes. Seller-owned verified account results can still exclude customer software and trading costs and do not prove transferability.
- Replaced the indicator's bare win-rate number with “Historical simulation only; Pine/Python parity and live results unverified.” Strategy Tester dashboard now labels “Simulated trades” and “Simulated Net P&L.” Detailed historical results remain in the guide/research docs with scope caveats.
- Updated START_HERE, handoff, and TRADINGVIEW_AI_RESEARCH.md with the evidence ladder and source limitations. No strategy rules or metrics changed.
- No Pine compile/render, Strategy Tester run, alert check, or live/paper record was generated. Current dashboard text and runtime remain unverified.


## Update 2026-12-17 (beginner Bar Replay practice path)

- Added a guided, no-order Bar Replay routine to START_HERE.md: select the exact feed and intended 5m chart; choose a historical start; advance one candle at a time; record setup states and levels; include non-signals/cancellations/losses; stop at the terminal state; and return to real-time data afterward.
- Added an observation log template for timestamp, exchange:symbol, chart/signal timeframe, starting state, event candle, outcome, and ambiguity.
- Clarified TradingView's replay boundary: new server-side alerts cannot be created in replay, while paper/broker orders use real-time data. Replay practice is not evidence of alert delivery or broker fills. Source: [TradingView Bar Replay guide](https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/).
- Documentation only. No compile, replay, order simulation, test, or novice comprehension review was run. Next product gate remains runtime validation and then a first-use walkthrough with observations recorded.


## Update 2026-12-17 (Strategy Tester cost/fill preflight)

- Static source inspection found no commission/slippage arguments in the strategy declaration. TradingView therefore starts with zero costs until users set them in Strategy Settings → Properties.
- Made the dashboard's tester-assumptions cell explicit: fees/slippage default to 0; enter actual costs. Added a quick-start preflight for account currency/capital/margin, commission/slippage, limit-order fill mode, order delay, and standard OHLC.
- Added current official TradingView Broker Emulator documentation and noted its 2021 Strategy Tester tutorial as basic navigation only; current docs govern current controls.
- Documentation/display wording only. No compile, render, strategy run, fill test, or novice review was performed. Runtime fit and actual properties remain to be verified.


## Update 2026-12-17 (AI-assisted run review workflow)

- Added BACKTEST_RUN_TEMPLATE.md to record exact Pine revision, feed/symbol, timeframes, dates, inputs, tester Properties, costs, fill assumptions, trade-list/report evidence, per-market results, parity issues, and evidence gaps for each future TradingView run.
- Linked the template from START_HERE.md so results can move between chats with their assumptions intact. It supports recording available values without requiring screenshots and warns against committing private account data.
- Added an indexed companion-page review of a recent AI-to-Pine tutorial to TRADINGVIEW_AI_RESEARCH.md. The full video/transcript was not accessible; no creator results were independently reproduced. It contributes workflow steps only.
- No Pine compile, TradingView run, backtest, or paper observation was performed.


## Update 2026-12-17 (first-use guide sequencing)

- Reordered START_HERE.md so the initial chart setup precedes Bar Replay instructions; the prior order asked the learner to replay before the indicator was added.
- Clarified the path: install QSS with defaults, then practice a full example in no-order replay, then create alerts.
- Documentation flow only. No novice walkthrough, chart render, or Pine runtime test was performed.


## Update 2026-12-17 (candidate search / holdout exposure record)

- Expanded BACKTEST_RUN_TEMPLATE.md to record rule freeze timing/revision, strategy-family/candidate ID, the number of variants explored, candidate selection method, the split role, and whether the test window or results were previously viewed during development.
- This addresses repeated-search and holdout-contamination risks already documented in TRADINGVIEW_AI_RESEARCH.md. It does not retroactively correct prior search exposure or re-evaluate any candidate.
- No new backtest or holdout run was performed.


## Update 2026-12-17 (first-session path)

- Added a five-step short path at the top of START_HERE.md: exact feed, 5m standard candles, add qss_fvg.pine with defaults, understand the basic dashboard states, then practice a full setup in no-order Bar Replay before configuring alerts.
- The short path points true chart beginners to the chart-literacy section and the full reference for detail.
- Static document flow only. No first-time user comprehension review or TradingView runtime review was performed.


- Follow-up wording pass: the first-session route now defines “feed” as the source of prices and explains that each 5-minute candle summarizes five minutes; this avoids assuming a novice already knows those chart terms.


## Update 2026-12-17 (beginner state-flow map)

- Added a simplified state-flow diagram to START_HERE.md: setup checks pass → waiting → modeled fill → stop/main target, with cancellation/expiry returning to no setup.
- The modeled-fill node is explicitly marked “not a broker order”; the guide points to the detailed rule text for candle sequencing and cancellation behavior.
- Markdown change only. Diagram rendering and novice comprehension have not been verified.


## Update 2026-12-17 (quick start/reference split)

- Moved the full 3,500-word first-use guide into QSS_REFERENCE.md, retaining chart basics, detailed setup/replay instructions, dashboard meanings, risk sizing, alerts, Strategy Tester assumptions, and evidence limits.
- Replaced START_HERE.md with a short first-session page, a five-step setup, a basic state diagram, the most important limitations, and links to the full reference, reproducible run template, handoff, and progress log.
- Static file fetch confirms the two documents were saved. Link-target and diagram rendering review, novice comprehension, and all TradingView runtime checks remain outstanding.


## Update 2026-12-17 (concise handoff and archive)

- Preserved the former approximately 16,700-word handoff in HANDOFF_ARCHIVE.md with a warning that it is historical reference.
- Replaced HANDOFF.md with a concise current briefing: product goal, exact current verification status, unresolved fill/parity gates, holdout cautions, user authorization, file map, and research access limits.
- Current Pine status remains unchanged: compile, replay, rendering, parity, and novice comprehension are not verified. This organization change does not validate strategy behavior.
