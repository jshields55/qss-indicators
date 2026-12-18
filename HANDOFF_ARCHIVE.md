# Archived handoff history

> This is a preserved snapshot of the former, long-form handoff. It is historical reference only and may include older status statements. For current status and instructions, use [HANDOFF.md](HANDOFF.md), then consult [PROGRESS.md](PROGRESS.md) and [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md).

---

# QSS Algo: Handoff for any AI agent

Last updated: 2026-12-17. Read this file first, then `START_HERE.md` for the short novice path, `QSS_REFERENCE.md` for the full user guidance, `PROGRESS.md`, and `TRADINGVIEW_AI_RESEARCH.md`. The connected GitHub `main` branch is the shared source of truth; local data and generated results may not be present in every chat.

## 1. Who and how to work with them
- The user trades TradingView indicators on a Mac (zsh, Homebrew, Terminal). TradingView is on the free plan.
- They want short answers and exact copy-paste Terminal commands. Ask which folder a file is in before assuming. Do not give long multi-step explanations; they get frustrated with complexity.
- They want honest feedback. Do not promise results. Flag overfitting and noise.
- Tool access differs by chat. Check whether GitHub, local files, TradingView, and data are connected before assuming an operation is available. Keep this handoff and PROGRESS.md current when work is committed so another chat can resume.

## 2. Product goal and evidence target
Build a clear, reliable TradingView chart study and decision-support tool that a novice can understand. The current primary implementation is `qss_fvg.pine` (C2a); `qss_fvg_strategy.pine` is a separate Strategy Tester implementation. Keep the favorite five-minute zone-retest module as a separate research scaffold unless later evidence justifies a separate integration experiment.

The earlier performance aspiration remains a **target, not an achieved result**: at least 55% winners at 2:1 or better across several instruments, on data not used to select the rules. Existing research has not established that target, and current C2a historical results do not meet a 55% win-rate target. Do not distort rules or hide weak results to force a metric. The Golden Zone drawing logic is considered good and must not be edited without specific evidence and authorization.

User's stated context: 5m chart (sometimes 15m), mainly the first 2 hours of New York and Asia sessions, with attention to supporting volume and VIX spikes. Instruments of interest: US30, NAS100, SPX500, DAX, XAUUSD, XAGUSD, USDJPY, GBPUSD, BTCUSD.

## 2a. Current quality gate (2026-12-17)
- Recent research and beginner documentation are in `TRADINGVIEW_AI_RESEARCH.md` and `START_HERE.md`.
- Both Pine scripts have not yet been verified in TradingView by compile/replay. Event and price parity against Python is pending.
- Static comparison found unresolved fill semantics: the indicator and Python re-anchor risk/targets to a better passive fill at the opening price; Strategy Tester brackets are initially anchored to the requested limit. Fill-bar TP2 behavior also needs an explicit rule.
- The indicator's timeframe labels were made dynamic in source; this display-only change is still uncompiled and has not had a visual-fit review.
- Keep the 2026 holdout sealed for later Phase 6–7 candidates until their exact rules, costs, candidate selection, and evaluation criteria are frozen. Phase 5's earlier result applies only to its preregistered candidate set; it does not validate later candidates.
- Do not describe the indicator as profitable, ready for beginners, or operationally dependable until the relevant research, runtime, comprehension, and paper-forward gates in `TRADINGVIEW_AI_RESEARCH.md` are supported by evidence.

## 3. Pine scripts (repo root)
- `qss_ultimate.pine`: original 5m/15m scalper. Additive score; signal when score >= 10. Long max 13.5 (has a squeeze-fire bonus), short max is exactly 10.0 (no short squeeze term), so shorts need every factor and no VIX penalty. SL = lower of (close - 2 ATR) and EMA20 with NO cap on stop distance. Not bar-confirmed; setups are built on the first tick of a new bar. (Superseded by `qss_fvg.pine`.)
- `qss_refined.pine`: newer 5m/15m scalper. Normalized 0-1 scores (trend, momentum, volume, regime, risk) with weights, dynamic thresholds, quality filters, cooldown, same-side lockout until SL or TP2 is touched, stop cap (min 0.6 / max 2.8 ATR). (Superseded by `qss_fvg.pine`.)
- **`qss_fvg.pine`** *(NEW — Pine v6 `C2a` research implementation (TradingView/Python parity pending), `QSS FVG Momentum [C2a]`)*: 1h causal 3-candle FVG (`>= 0.30 ATR`) + RVOL >= 1.5 (`max(rvol[0], rvol[1])`, fail-closed when volume is missing/zero) + `IDLE -> PENDING -> OPEN` `barstate.isconfirmed` state machine + preserved Golden Zone + SL + TP1/TP2 visual UX + `$10k` / `0.5%` risk sizing dashboard (`TP2=2.5R` primary target; `TP1=1.5R` visual reference).
- Neither legacy QSS script has a session filter or position sizing. Volume on index/metal/FX CFDs is tick volume. VWAP resets daily.

## 4. Backtest harness (repo root)
- `qss_backtest.py`: Python port of both models, trade builder, stats, central dataset resolver (`DATASETS` mapping all 9 markets + `vix_daily.csv`), zero-lookahead `resample_ohlcv(df, rule="15min")` (`label="left", closed="left"`, `--tf {5min,15min}` CLI flag), and strict `split_train_holdout`/`select_split` helpers (`TRAIN` = `2024-01-01`..`2025-12-31` UTC, `HOLDOUT` = `2026-01-01+` UTC). `vix_flags()` builds a daily-VIX approximation (prior day's Cboe close, 10-day average, 3-day change; no look-ahead). Fixed `atr_s`/`rng` `clip(lower=0.01)` bug to `EPS = 1e-9` for FX/low-price pairs (`GBPUSD` median 5m ATR `0.000387`).
- `diag.py`, `vix_test.py`, `session_test.py`, `confl.py`: all updated to accept `--data-dir`, `--markets`, `--split` (default `train`), removing the `data_*.csv` symlink dependency.
- `feature_audit.py`: evaluates every individual signal/score component and filter on 5m across all 9 markets strictly on TRAIN (`2024-2025`), using Newey-West HAC t-stats, sequential 2.0 ATR SL trade win rates, and BH FDR control.
- `entry_exit_lab.py`: tests 198 entry/exit/filter variants on 5m across all 9 markets strictly on TRAIN (`2024-2025`) with realistic 1x and 2x per-instrument spread/slippage, Golden Zone pullback limits (zero intra-bar look-ahead), stop/target grids, partials+BE, time stops, and matched random controls.
- `tf_mr_audit.py`: evaluates 15m QSS features/filters, 24 pullback-in-trend variants (5m & 15m), and 40 mean-reversion/fade variants (5m & 15m) across all 9 markets strictly on TRAIN (`2024-2025`) with matched random controls, Newey-West HAC t-stats, and BH FDR control.
- `pivot_lab.py`: tests 748 variants across all 9 markets (`6,732` runs) strictly on TRAIN (`2024-2025`): 15m QSS (`Q15_`, 74 variants), pullback-in-trend (`PB_`, 216 variants), and mean-reversion/fade (`MR_`, 390 variants) plus matched controls with 1x/2x spread/slippage.
- `sr_orb_lab.py`: Rework 1 — tests 660 Support/Resistance & ORB variants across all 9 markets (`5,940` rows) on `5min` & `15min` strictly on TRAIN (`2024-2025`): ORB (`NY 9:30-9:45`, `NY 9:30-10:00`, `London 3:00-3:30`, `Asia 19:00-19:30`), prior-day `PDH/PDL` (17:00 ET rollover), and causal `(5,5)` swing pivots (`p + right`), with `next_open` vs Golden Zone limits (`gz_fav`/`gz_inner`), `1x/2x` `COST_PTS_BASE`, and matched random controls.
- `ob_smc_lab.py`: Rework 2 (+ `1h`/`4h` follow-up) — tests Order Blocks (`OB_BNC`/`OB_MIT`), FVG mitigation (`FVG_MIT`), BOS, and Liquidity Sweeps (`SWEEP_FVG`/`SWEEP_WICK`) across all 9 markets strictly on TRAIN (`2024-2025`): 488 strategy + 72 control variants on `5min`/`15min` (`ob_smc_results.csv`), plus 496 strategy + 48 control variants on `1h`/`4h` (`ob_smc_htf_results.csv`), with directional random controls (`rand_long_100`/`rand_short_100`) and `1x/2x` `COST_PTS_BASE`.
- `htf_lab.py`: Rework 3 — tests 535 variants on `1h` / `4h` & MTF `4h/1h -> 15m` across all 9 markets (`4,815` rows) strictly on TRAIN (`2024-2025`): `1h`/`4h` QSS Refined & Ultimate, Donchian/EMA pullback-continuation & breakouts, `next_open` vs Golden Zone limits, `1x/2x` `COST_PTS_BASE`, and `Random` vs `RandomLong` controls.
- `orderflow_vp_lab.py`: Phase 4 Track A — tests 552 strategy + 54 directional control variants across all 9 markets (`5,454` rows) on `15min`, `1h`, `4h` strictly on TRAIN (`2024-2025`): causal prior-session (`17:00 ET` rollover) and rolling Volume Profile (`POC`/`VAH`/`VAL`), OHLCV delta/CVD divergence/absorption, and `1h`/`4h` `FVG_MIT` + RVOL/delta/VP confirmation.
- `ict_lab.py`: Phase 4 Track B — tests 1,404 strategy + 108 directional control variants across all 9 markets (`13,608` rows) on `15min`, `1h`, `4h` strictly on TRAIN (`2024-2025`): Killzones, Silver Bullet, Premium/Discount & `0.618-0.786` OTE, `SWP_MSS_FVG`, `IFVG`, `BREAKER`, and `1h`/`4h` `FVG_MIT` refinements (including `htf_fvg` overlap).
- `holdout_eval.py`: Phase 5 — frozen zero-tuning 2026 Holdout validation (`idx >= 2026-01-01` UTC, with causal Dec 2025 warmup and independent split `next_free` state) evaluating 5 pre-registered candidates (+ `C2a`/`C2b` RVOL variants, Pine-UX split exits, and directional random controls) across all 9 markets.
- `m5_mtf_c2a_lab.py`: Phase 6 Track A — tests 84 variants across `ALL9` and `CORE5` (`NAS100, US30, DAX, XAUUSD, BTCUSD`) strictly on TRAIN (`2024-2025`): MTF `1h C2a -> 5m` (`P1H_5m_passive`, `GPT_1h_5m_reclaim`, `CLAUDE_1h_5m_sweep`), higher-frequency `30min`/`15min` `C2a`, and `5m` micro-FVGs with and without the `stop_pts >= 12.5 * cost_1x` gate.
- `m5_patterns_lab.py`: Phase 6 Track B — tests 230 strategy + 59 control variants strictly on TRAIN (`2024-2025`): (1) Gao et al. (2018) Intraday Momentum (`15:30 -> 16:00 ET`), (2) Cash-Open Failed Range Break (`NY 09:30-09:45` & `London 03:00-03:15`), and (3) Raschke "Holy Grail" & `5m` NR7 trend pullbacks, with causal 20-day clock-median ATR gating and `stop_pts >= 12.5 * cost_1x`.
- `zone_retest_module.pine` & `README_zone_retest_module.md`: Phase 7 discretionary/research Pine v6 draft module (`zoneTf` `4h`/`1h`/`15m` confirmed pivots `(3,3)`, `ZR` zone retest + `RT` break-and-retest, `stopLookback=5 + 0.10*ATR_5m`, `targetR=2.0`).
- `zone_retest_lab.py`: Phase 7 evaluation & cross-examination lab (122 variants across `ALL9` and `CORE5` strictly on TRAIN `2024-2025`): Group 1 faithful `zone_retest_module.pine` draft (`18` variants), Group 2 structural improvements (`68` variants: `K=4` multi-zone pools, `15m`/level stops, `cost_gate`, `RVOL >= 1.5`, sessions), and Group 3 head-to-head + fusion vs `1h C2a` (`36` variants).
- Assumptions: Dukascopy bid prices, `htf_trend` uses last completed 30m bar (`shift(1)`), VWAP resets 17:00 ET, conservative SL-first intra-bar tie-breaking. The Python port has NOT yet been diffed bar-by-bar against TradingView (`qss_ultimate.pine` uses `barstate.isnew` tick rather than bar close).

## 5. Environment and data
- Python: `python3 -m venv .venv && source .venv/bin/activate && pip install pandas numpy`
- 5m data, 2024-01-01 to 2026-12-14, from `npx dukascopy-node -i <id> -from 2024-01-01 -to 2026-12-14 -t m5 -f csv -v -dir ./data` with ids `usa30idxusd`, `usa500idxusd`, `usatechidxusd`, `deuidxeur`, `xauusd`, `xagusd`, `usdjpy`, `gbpusd`, `btcusd`. The `-v` flag adds volume.
- VIX daily: `curl -L -o data/vix_daily.csv https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv`
- All 9 markets are wired into `qss_backtest.py`; Phases 1–4 were developed strictly on TRAIN (`2024-01-01`..`2025-12-31`), and Phase 5 unsealed `2026-01-01+` HOLDOUT for a single frozen zero-tuning validation run (`holdout_eval.py`).

## 6. Results so far (break-even win rate with zero edge is 40.0% at 1.5R and 28.6% at 2.5R)
- US30 alone: Refined 40.5% / 28.5%; Ultimate 40.1% / 30.1%; random entries with the same stops 40.2% / 28.4%.
- Six markets pooled (US30, SPX500, NAS100, DAX, XAUUSD, XAGUSD), VIX off: Refined 40.3% / 28.9% (11,766 trades); Ultimate 39.8% / 29.1% (7,645).
- With daily VIX: Refined 40.4% / 29.0%; Ultimate 39.6% / 29.1%. Ultimate with VIX on is almost all longs (4,245 long vs 118 short).
- First 2h NY/Asia + RVOL >= 1.5 + VIX: Refined 40.0% / 28.0%; Ultimate 38.3% / 28.4%.
- Refined confirmed by Ultimate (US30, SPX500): about 40% / 29%.
- Per market at 1.5R (Refined, VIX off): NAS100 42.7%, DAX 41.1%, XAUUSD 41.5%, US30 40.5%, SPX500 39.4%, XAGUSD 37.5%. All within about 2 standard errors of 40%.
- Win rate at every target size from 0.5R to 3R is within about 1 point of random.
- **3 newly tested markets on TRAIN (2024-2025, `qss_backtest.py --split train`, VIX off)**:
  - `BTCUSD`: Refined 40.6% / 29.9% (`n=1,328`, `avgR +0.015/+0.046`); Ultimate 39.5% / 28.9% (`n=993`).
  - `USDJPY`: Refined 43.0% / 31.2% (`n=1,352`, `avgR +0.076/+0.092`); Ultimate 39.8% / 29.1% (`n=882`).
  - `GBPUSD`: Refined 36.6% / 25.2% (`n=1,430`, `avgR -0.086/-0.118`); Ultimate 38.1% / 27.0% (`n=827`).
  - Pooled `vix_test.py` across these 3 markets @1.5R: Refined VIX off 40.0% (`n=4,110`), VIX on 40.4% (`n=3,486`).
- **Feature audit (`feature_audit.py`, TRAIN 2024-2025 across all 9 markets, >1.34M bars)**:
  - Full models pooled on TRAIN: `Refined(VIXon)` `wr15=40.4%` (`n=10,232, z=+0.73`), `Ultimate(VIXon)` `39.5%` (`n=4,714, z=-0.64`). Neither score is monotonically predictive.
  - 5m momentum/squeeze triggers mean-revert after bar close (`squeeze_fire`: `mu_h12=-0.0712 ATR, t=-4.60, q=5.79e-5`, `0/9` markets positive at 1h; `BB_breakout`: `mu_h12=-0.0490, t=-3.89, q=4.29e-4`).
  - Trend, volume, quality, compression/chop, and VIX filters are mostly noise or reflect 2024-2025 bull drift. Only `NY 9:30-11:30 ET` (`wr15=41.5% vs 39.6%, q=0.0026`) and `high_vol >= 85%` (`mu_diff=+0.0615 ATR, t=+4.44`, `wr15 q=0.109`) show statistical lift, at most `+0.038 R` gross (far below costs).
- **Entry & Exit Lab (`entry_exit_lab.py`, 198 variants on TRAIN 2024-2025 across all 9 markets)**:
  - **0 / 198 variants** survive realistic 1x spread/slippage vs matched random controls, and **0 / 198** are positive at 2x costs.
  - Golden Zone pullback limit entries (`gz_mid` `39.86%`, `gz_inner` `39.38%`, `gz_fav` `39.14%` @1.5R) perform worse than `next_open` (`40.18%`) and worse than matched `Random gz_fav` (`40.33%`) due to adverse selection on breakout candles.
  - Tighter stops (`1.0-1.5 ATR`) amplify cost drag; `3.0 ATR` dilutes cost (`-0.092 R` net 1x @3R); partials+BE at `1.0R` inflate nominal win rate (`33.6% -> 49.6%`) while reducing gross `avg_R`; time stops stay net negative.
  - Best 1x variants combining `NY 9:30-11:30` + `high_vol` (`F2_Ref_vixOn_ny930_high_vol_next_open_TP2.5`: `n=801, gross=+0.1230 +- 0.0578 R, net_1x=+0.0546 R, net_2x=-0.0138 R`; `F2_Ref_vixOn_ny930_next_open_TP2.5`: `n=985, net_1x=+0.0385 R`) remain within `< 1 SE` of `Random_ny930_next_open_TP2.5` (`n=1,083, gross=+0.0859 +- 0.0492 R, net_1x=+0.0034 R`).
- **Phase 2 — 15m QSS, Pullback-in-Trend & Mean-Reversion/Fade (TRAIN 2024-2025, 9 markets)**:
  - **15m QSS baseline (`qss_backtest.py --tf 15min --split train`, pre-cost)**: `Refined` VIX off `40.21% / 29.24%` (`n=8,453`) and VIX on `40.10% / 29.00%` (`n=7,437`) match random (`40.3%` @1.5R). `Ultimate` VIX off `41.61% / 30.63%` (`n=4,182`) and VIX on `42.89% / 31.75%` (`n=2,425`) are `94.2%` longs (`2,284L / 141S`); against `15m random_long_only` (`41.4% +- 0.4%` @1.5R), Ultimate VIX on is only `+1.7%` (~`1.6 SE`) above blind 100%-long random entries during the 2024-2025 bull trend.
  - **15m/Pullback/MR Audit (`tf_mr_audit.py`)**: All individual 15m terms and all 8 15m filter lifts fail BH FDR (`q15 >= 0.44`, `q15_lift >= 0.278`; `NY 9:30-11:30` lift vanishes on 15m `40.8% vs 40.6%`). `0 / 24` pullback-in-trend variants (5m & 15m) beat matched random controls or pass FDR. On mean-reversion/fade (`40` variants), 5m `fade:squeeze_fire` (`+0.0712 ATR` at 1h, `t=+4.60`) and `fade:BB_breakout` (`+0.0490 ATR, t=+3.89`) fade away on 15m (`-0.0294 ATR, t=-1.11`); top nominal cells (`5m fade:ExtEMA10>=2.0` `41.0%` @1.5R `q=0.0796`, `15m fade:BB_breakout+chop18` `30.4%` @2.5R `q=0.141`) fail FDR and stay `< +0.06 R` gross.
  - **Pivot Lab (`pivot_lab.py`, 748 variants across 9 markets = 6,732 runs)**: Although 15m ATR (~1.8x 5m ATR) halves 1x spread/slippage in ATR units (`0.096-0.316 ATR`), **`3 / 748`** (`0.4%`) have `net_1x_R > 0`, **`0 / 748`** have `net_2x_R > 0`, and **`0 / 748`** reach `+0.10 R` net. Top `net_1x_R` (`Q15_Ref_vixOn_ny930_next_open_TP2.5` `+0.0299 R`, `net_2x -0.0204 R`; `Q15_Ultimate_vixOn_model_next_open_TP2.5` `+0.0243 R`, `net_2x -0.0675 R`; `PB_15min_pb_vwap_ny930_atr2.0_TP2.5` `+0.0056 R`, `net_2x -0.0569 R`) do not clear 2x stress costs or beat matched random / random-long controls cleanly. 15m Golden Zone pullbacks still hurt vs `next_open` (`-0.0774 R` -> `-0.1116 R` `gz_inner`, `-0.1210 R` `gz_fav`). `MR_` family: `0 / 390` > 0 `net_1x_R` (best 15m `-0.0331 R`, best 5m `-0.0711 R`).
- **Phase 3 — Strategy Reworks 1–3 + `1h`/`4h` SMC Follow-Up (TRAIN 2024-2025, 9 markets)**:
  - **Rework 1 — S/R + ORB (`sr_orb_lab.py`, 660 variants, `5min` & `15min`)**: `net_1x_R > 0`: `51 / 660` (`7.7%`); `net_2x_R > 0`: `5 / 660` (`0.8%`); `net_1x_R >= +0.10`: `1 / 660`; **`net_2x_R >= +0.10`: `0 / 660`**. Top variant `15min_orb_ny15_retest_htf1h_rvol_next_atr2_TP2.5` (`n=713`, `421L/292S`, `win=34.36%`, `gross=+0.2027 +- 0.0623 R`, `net_1x=+0.1460 R`, `net_2x=+0.0893 R` vs `ctrl_gross=+0.0363 R`) fails 660-trial multiple testing (`z_1x=2.34, z_2x=1.43`) and per-market consistency (`4/9` markets negative at `1x`, `5/9` at `2x`; carried by `GBPUSD`/`NAS100`/`BTCUSD`). `PDHL` and `PIVOT` had `0 / 252` `> 0` at `2x`; `5min` had `0 / 330` `> 0` at `2x`; Golden Zone pullbacks (`gz_fav`/`gz_inner`) again underperformed `next_open`.
  - **Rework 2 — OB / FVG / Liquidity Sweeps (`ob_smc_lab.py`, 488 strategy + 72 controls, `5min` & `15min`)**: `net_1x_R > 0`: `34 / 488` (`7.0%`); `net_2x_R > 0`: `2 / 488` (`0.4%`); `net_1x_R >= +0.10`: `1 / 488`; **`net_2x_R >= +0.10`: `0 / 488`** (max `net_2x_R = +0.0375 R`). Top `net_1x_R` (`15min_OB_BNC_htf1h_ny930_next_open_atr_2.0_TP2.5`, `n=653, net_1x=+0.1003 R, net_2x=+0.0375 R`) is Long-carried (`+0.2966` vs `-0.0242` gross) and fails 488-trial MT (`z_1x=1.55`). **Key discovery**: `15min_FVG_MIT_zone_edge_atr_2.0_TP2.5` (`n=9,663`, `51.9%` L, `fill=76.52%`) achieved **`gross=+0.1134 +- 0.0166 R` (`z=+6.83`, survives Bonferroni)** vs `ctrl_dir=+0.0153 R`, consistent across `2024/2025` (`+0.1190/+0.1061`) and both sides vs directional random, yet 15m spread/slippage reduced it to `net_1x=+0.0410 R`, `net_2x=-0.0314 R`.
  - **Rework 3 — HTF `1h` / `4h` & MTF `4h/1h -> 15m` (`htf_lab.py`, 535 variants)**: `1x` spread/slippage drops to `0.022-0.080 ATR` on `4h` and `0.045-0.154 ATR` on `1h`, **but 2024-2025 bull drift inflates blind random longs** (`C_RandomLong_4h_model_TP2.5`: `n=809`, `gross=+0.1724 +- 0.0581 R`, `net_2x=+0.1388 R` vs 50/50 `-0.0778 R`; `C_RandomLong_1h_model_TP2.5`: `+0.1291` gross / `+0.0619 R` net 2x). `QSS Refined` (`0 / 93` >= `+0.10 R` net 2x); `QSS Ultimate` (`Q4h_Ultimate_1D_vixOn` `+0.4926 R` net 2x on `n=172` = `98.3%` long; `Q1h_Ultimate_4h_vixOff` `+0.1442 R` net 2x on `n=1,092` = `92.4%` long, `~1.5 SE` above `RandomLong`). `MTF 4h/1h -> 15m` had `0` variants `> 0` at `2x`. `HTF_1h_dc20_htf_gz_inner_atr_2.5_TP2.5` formed a smooth plateau (`n=1,720, fill=71.4%, win=33.49%, gross=+0.1721 +- 0.0398 R, net_1x=+0.1433 R, net_2x=+0.1146 R`), **but** all profit came from `LONG` (`+0.3164 R` gross) while `SHORT` lost (`-0.0386 R` gross / `-0.0921 R` net 2x).
  - **`1h` / `4h` SMC Follow-Up (`ob_smc_lab.py --tfs 1h 4h`, 496 strategy + 48 controls)**: `net_1x_R > 0`: `204 / 496`; `net_2x_R > 0`: `106 / 496`; `net_1x_R >= +0.10`: `9 / 496`; `net_2x_R >= +0.10`: `1 / 496` (`4h_BOS_htf_align_next_open_atr_2.0_TP2.0`, `n=545, 70.3%` L, `net_2x=+0.1318 R` — 2024 bull artifact: `LONG +0.3238` vs `SHORT -0.2086`, `2024 +0.2907` -> `2025 +0.0484`). **`4h_FVG_MIT_zone_edge_struct_cap_TP2.0`** (`n=1,137`, `53.0%` L, `fill=79.32%`, `win=37.91% +- 1.44%`, `gross=+0.1372 +- 0.0432 R`, `z=+3.18` vs `ctrl_dir=+0.0171 R`, **`net_1x=+0.1108 R`**, **`net_2x=+0.0843 R`**, `8/9` markets `>0` at 1x & 2x, `2024/2025` gross `+0.1299/+0.1410`) and **`1h_FVG_MIT_zone_edge_struct_cap_TP2.5`** (`n=3,599`, `52.1%` L, `fill=74.89%`, `gross=+0.1417 +- 0.0274 R`, `z=+5.17`, `net_1x=+0.0832 R`, `net_2x=+0.0248 R`) confirm `FVG_MIT` (`zone_edge` + `struct_cap`) is the cleanest non-bull-drift-artifact structural edge across the entire study, yet it still sits below `+0.10 R` at `2x` stress costs (and Short alone is `-0.044` to `-0.059 R` at `2x`).
- **Phase 4 — Order Flow / Volume Profile & Focused ICT Concepts (TRAIN 2024-2025, 9 markets)**:
  - **Track A — Order Flow & Volume Profile (`orderflow_vp_lab.py`, 552 strategy + 54 controls, `15min`/`1h`/`4h`)**: `net_1x_R > 0`: `286 / 552`; `net_2x_R > 0`: `174 / 552`; `net_1x_R >= +0.10`: `21 / 552`; `net_2x_R >= +0.10`: `10 / 552` (all 10 in `4h` `VP`/`OF`). On `15min`, `0` standalone `VP`/`OF` variants > `0` net `1x`. All 10 `4h` `VP`/`OF` variants `>= +0.10 R` net `2x` (`VP_4h_vp_pd_va_retest` `+0.1802 R`, `OF_4h_of_cvd_div_c_htf` `+0.1892 R`, etc.) are Long-skewed (`61.7%-81.7%` L) and sit only `0.47-1.40 SE` above `CTRL_4h_rand_long_100` (`+0.2318 R` gross / `+0.1967 R` net `2x`). **Symmetric `1h` improvement**: `FVG_1h_fvg_mit_rvol15_zone_edge_struct_cap_TP2.5` (`n=2,230`, `48.7%` L, `fill=69.4%`, `win=33.05%`, `gross=+0.1567 +- 0.0349 R`, `ctrl_dir=+0.0080 R`, **`excess=+0.1487 R, z=+4.26`**; **`net_1x=+0.1084 R`**, **`net_2x=+0.0601 R`** vs `+0.0188 R` without `rvol15`; both sides positive gross `LONG +0.2472 / SHORT +0.0708`; both years positive `2024 +0.0456 / 2025 +0.0742` net `2x`; `6/9` markets > `0` at `2x`). On `4h`, neither `rvol15`, `of`, nor `vp_disc` beats baseline `FVG_4h_fvg_mit_zone_edge_struct_cap_TP2.0` (`n=1,202, net_1x=+0.1118 R, net_2x=+0.0855 R`).
  - **Track B — Focused ICT Concepts (`ict_lab.py`, 1,404 strategy + 108 controls, `15min`/`1h`/`4h`)**: `net_1x_R > 0`: `467 / 1,404`; `net_2x_R > 0`: `236 / 1,404`; `net_1x_R >= +0.10`: `61 / 1,404`; `net_2x_R >= +0.10`: `32 / 1,404` (all 32 on `4h`). On `15min`, `0 / 528` variants > `0` at `net_2x_R` (Killzones & Silver Bullet do not overcome 15m spread drag). `4h` `IFVG` (`+0.2109 R` net `2x`) is Long-carried (`short_net1=-0.0429 R`) and fails on `15m`/`1h`; `4h` `BOS_OTE` (`+0.1391 R` net `2x`) has `n=250` (`1.33 SE` over `ctrl_dir`) and fails on `15m`/`1h`; `4h` `FVG_MIT + pd` (`+0.1378 R` net `2x`, `n=371`) fails on `1h` (`-0.0109 R` net `1x`). **Strongest symmetric ICT refinement**: `1h_FVG_MIT_htf_fvg_zone_edge_struct_cap_TP2.5` (`1h` FVG inside completed `4h` FVG: `n=1,189`, `52.6%` L, `fill=74.00%`, `win=34.06%`, `gross=+0.1922 +- 0.0481 R` vs `ctrl_dir=+0.0138 R`, **`net_1x=+0.1330 R`**, **`net_2x=+0.0738 R`**, `7/9` markets > `0` at `2x`, `long_net1=+0.2128 / short_net1=+0.0486`, `2024 +0.0023 / 2025 +0.1383` net `2x`).
- **Phase 5 — Frozen 2026 Holdout Validation (`holdout_eval.py`, zero tuning, 9 markets pooled)**:
  - **2026 Regime Flip**: Blind `4h` `rand_long_100` (`atr_1.5 TP2.5`) flipped from `+0.1966 R` gross (`+0.1492 R` net `2x`) on TRAIN to **`-0.1160 R` gross (`-0.1509 R` net `2x`)** on 2026 HOLDOUT (while `rand_short_100` rose to `+0.1246 R` gross). This collapsed the long-skewed Donchian control **`C5_HTF_1h_dc20_htf_gz_inner_atr_2.5_TP2.5`** from `+0.1433 R` net `1x` (TRAIN) to **`-0.0743 R` net `1x` / `-0.0964 R` net `2x`** (`n=794`, `win=27.08% +- 1.58%`, `gross=-0.0523 +- 0.0552 R`, `2/9` markets > `0` at `2x`).
  - **OOS Winner — `C2a_1h_FVG_MIT_rvol15_ofvp_zone_edge_struct_cap_TP2.5`** (`max(rvol[t], rvol[t-1]) >= 1.5`, `zone_edge` limit within 16 bars, `struct_cap [0.5, 2.5] ATR`, full `TP=2.5R`):
    - `TRAIN`: `n=2,223`, `fill=69.1%`, `48.7%` L, `win=33.11% +- 1.00%`, `gross=+0.1588 +- 0.0349 R`, `excess=+0.1489 R`, `net_1x=+0.1106 R`, `net_2x=+0.0624 R` (`6/9` markets > `0`).
    - **`HOLDOUT (2026)`**: `n=1,016` (`47.3%` L), `fill=71.3%`, `win=33.27% +- 1.48%`, **`gross=+0.1644 +- 0.0518 R`** (`z=+3.17`), `ctrl_dir=+0.0159 R`, **`excess=+0.1484 R`** (zero OOS decay!), **`net_1x=+0.1263 R`**, **`net_2x=+0.0882 R`**. Positive on **both** sides (`long_net1=+0.0801`, `short_net1=+0.1678`) and **`8/9` markets positive at `1x`** (`NAS100 +0.285`, `XAGUSD +0.366`, `BTCUSD +0.226`, `XAUUSD +0.178`, `GBPUSD +0.111`, `DAX +0.075`, `US30 +0.045`, `SPX500 +0.002`; `USDJPY -0.100`) and **`7/9` positive at `2x`**.
  - **Other Frozen Candidates on 2026 HOLDOUT**:
    - `C2b_1h_FVG_MIT_rvol15_obsmc_zone_edge_struct_cap_TP2.5` (`rvol[t] >= 1.5`, `struct_cap [0.6, 2.8]`): `n=803`, `44.3%` L, `fill=68.5%`, `win=32.63% +- 1.65%`, `gross=+0.1420 +- 0.0579 R`, `excess=+0.1241 R`, **`net_1x=+0.1053 R`**, **`net_2x=+0.0687 R`** (`L +0.0826 / S +0.1235`; `7/9` 1x, `6/9` 2x).
    - `C1_4h_FVG_MIT_all_zone_edge_struct_cap_TP2.0`: `n=584`, `47.8%` L, `fill=78.6%`, `win=36.30% +- 1.99%`, `gross=+0.0890 +- 0.0597 R`, `excess=+0.0824 R`, `net_1x=+0.0687 R`, `net_2x=+0.0483 R` (`8/9` 1x, `6/9` 2x; `GBPUSD -0.3510`).
    - `C3_1h_FVG_MIT_htf_fvg_zone_edge_struct_cap_TP2.5`: `n=529`, `52.6%` L, `fill=79.7%`, `win=31.76% +- 2.02%`, `gross=+0.1115 +- 0.0709 R`, `excess=+0.0989 R`, `net_1x=+0.0690 R`, `net_2x=+0.0265 R` (`4/9` markets > `0`).
    - `C4_1h_FVG_MIT_all_zone_edge_struct_cap_TP2.5`: `n=1,724`, `50.1%` L, `fill=75.3%`, `win=31.38% +- 1.12%`, `gross=+0.0983 +- 0.0391 R`, `excess=+0.0841 R`, `net_1x=+0.0564 R`, `net_2x=+0.0145 R` (`6/9` 1x, `5/9` 2x).
  - **Secondary Pine-UX Split Exits (`50% @ 1.5R + 50% @ TP2`)**: Consistently degrade expectancy (`C2a`: `noBE` `win=44.19%`, `net_1x=+0.0965`, `net_2x=+0.0584`; `BE` `win=43.54%`, `net_1x=+0.0611`, `net_2x=+0.0222`).
  - **TRAIN `TP1.5 / 2.0 / 2.5` Target Sensitivity (`orderflow_vp_results.csv`, `FVG_1h_fvg_mit_rvol15_zone_edge_struct_cap`)**:
    - `TP1.5`: `n=2,584`, `fill=69.0%`, `win=43.42% +- 0.98%`, `gross=+0.0855 +- 0.0244 R`, `net_1x=+0.0362 R`, `net_2x=-0.0132 R` (`mkts>0`: `6/9` 1x, `3/9` 2x).
    - `TP2.0`: `n=2,392`, `fill=69.3%`, `win=37.63% +- 0.99%`, `gross=+0.1288 +- 0.0297 R`, `net_1x=+0.0801 R`, `net_2x=+0.0315 R` (`mkts>0`: `6/9` 1x, `6/9` 2x).
    - `TP2.5` (`C2a`): `n=2,230`, `fill=69.4%`, `win=33.05% +- 1.00%`, `gross=+0.1567 +- 0.0349 R`, `net_1x=+0.1084 R`, `net_2x=+0.0601 R` (`mkts>0`: `6/9` 1x, `6/9` 2x).
- **Conclusion (Phases 1–5 Complete)**: **`C2a` (`1h` `FVG_MIT` + `rvol15` (`max(rvol[t], rvol[t-1]) >= 1.5`), `zone_edge` limit within 16 bars, `struct_cap [0.5, 2.5] ATR`, full `TP=2.5R`)** has a Pine v6 draft in `qss_fvg.pine`. In the Phase 1–5 evaluation snapshot, it was the sole tested candidate passing `+0.10 R` net `1x` on both TRAIN (`+0.1106 R` in `holdout_eval.py` / `+0.1084 R` in `orderflow_vp_lab.py`) and its 2026 HOLDOUT (`+0.1263 R` 1x, `+0.0882 R` 2x), with `8/9` markets positive. This result is specific to that candidate and evaluation; it does not validate later Phase 6–7 variants or the uncompiled/unreconciled TradingView scripts. The research snapshot reported `~33.3%` winners at `2.5R` (`~4.7` trades/market/month), not the aspirational 55% at 2:1.
- **Phase 6 — 5m / MTF High-Frequency C2a & Empirical Literature Patterns (TRAIN 2024-2025 ONLY; 2026 holdout untouched for Phase 6)**:
  - **Track A — MTF `1h -> 5m` & Cost-Gated `15m`/`30m` `C2a` (`m5_mtf_c2a_lab.py`, 84 variants, `ALL9` vs `CORE5 = NAS100, US30, DAX, XAUUSD, BTCUSD`)**:
    - `ALL9`: `48 / 84` positive at `net_1x`, `25 / 84` at `net_2x`, **`0 / 84` `>= +0.10 R` at `net_2x`**. Top `P1H_5m_passive_TP2.5` (`n=2,321`, `10.75/mkt/mo`, `68.0%` fill, `win=33.52%`, `gross=+0.1732 +- 0.0343 R`, `net_1x=+0.1255 R`, `net_2x=+0.0778 R`, `per_parent_net_2x=+0.0528 R`, `7/9` mkts `>0` 2x); `GPT_1h_5m_reclaim_TP2.5` (`n=1,586`, `41.8%` fill, `net_2x=+0.0756 R`, `per_parent_net_2x=+0.0315 R`).
    - `CORE5`: clears `+0.10 R` at `net_2x` via parent `1h` setups: `GPT_1h_5m_reclaim_TP2.5` (`n=933`, `7.78/mo`, `41.6%` fill, `gross=+0.2567 +- 0.0550 R`, `net_1x=+0.2148 R`, `net_2x=+0.1730 R`, `4/5` mkts `>0`, **but `per_parent_net_2x=+0.0720 R` vs `+0.1109 R` for `P1H_5m_passive_TP2.5`** (`n=1,358`, `11.32/mo`, `67.4%` fill, `gross=+0.2526 +- 0.0455 R`, `net_1x=+0.2087 R`, `net_2x=+0.1647 R`, `5/5` mkts `>0`, `2024 +0.1954 / 2025 +0.1340`)), matching `C2A_1h_TP2.5` (`n=1,287`, `10.72/mo`, `net_2x=+0.1545 R`, `5/5` mkts).
    - `CLAUDE_1h_5m_sweep` (`ALL9` best `+0.0060 R` net `2x`; `CORE5` `+0.0265 R`; `_5m_sweep_cg_` max `-0.0209 R`), cost-gated `30min`/`15min` `C2a` (`30min_cg_TP2.0` `-0.0411 R` `ALL9` / `-0.0356 R` `CORE5`; `15min_cg_TP2.5` `+0.0033 R` `ALL9` / `-0.0080 R` `CORE5`), and `5m` micro-FVG (`M5_m5_micro_htf_c2a_cg_TP2.5` `+0.0177 R` `ALL9` / `+0.0140 R` `CORE5`) all fail to beat or match parent `1h C2a`.
  - **Track B — 5m Literature & Chart Patterns (`m5_patterns_lab.py`, 230 strategy + 59 controls)**: `net_1x_R > 0`: `22 / 230`; `net_2x_R > 0`: `8 / 230`; **`net_2x_R >= +0.10`: `0 / 230`** (max `net_2x_R = +0.0347 R`).
    - **Gao et al. (2018) Intraday Momentum** (`SPX500, NAS100, US30, DAX`): raw `15:30->16:00 ET` `RAW_gao_r1_vol125` (`n=506`, `gross=+0.0856 +- 0.0442 R`, `net_1x=+0.0343 R`, `net_2x=-0.0169 R`, `yr24 -0.1296 / yr25 +0.0755`); `0 / 48` bracket variants `> 0` even at `net_1x_R` (best `-0.0656 R` net `2x`).
    - **Cash-Open Failed Range Break (`FRB`)**: ungated NY loses (`-0.2197 R` net `2x`); `1.5x` clock-median ATR (`VG15`) yields `8 / 28` > 0 at `2x` on tiny `n=122-125` (`1.30/mo`), peaking at `FRB_NY_0930_0945_VG15_noCG_TP1.5_T60m` (`gross=+0.1163 +- 0.1040 R`, `net_1x=+0.0755 R`, `net_2x=+0.0347 R` vs `ctrl_dir=+0.0113 R`, `yr24 +0.1193 / yr25 -0.0181`); London `03:00-03:15` had `0 / 28` > 0 at `2x` (best `-0.0110 R`).
    - **Raschke "Holy Grail" & `5m` NR7 Pullback**: `0 / 120` > 0 at `net_2x_R` (best `S3_1h_nr7_stop_VG15_CG_TP2.0`: `n=285`, `gross=+0.1158 +- 0.0860 R`, `net_1x=+0.0574 R`, `net_2x=-0.0010 R`, `yr24 +0.1148 / yr25 -0.0675`).
  - **Phase 6 Verdict**: Neither compressing `C2a` onto `5m`/`15m`/`30m` nor `5m` literature/chart patterns survives `2x` costs or matches parent `1h C2a` (`CORE5` `~11/mo`, `+0.15-0.17 R` net `2x`, `5/5` markets positive).
- **Phase 7 — Zone Retest Module Evaluation & Cross-Examination vs `C2a` (`zone_retest_lab.py`, TRAIN 2024-2025 ONLY; 2026 holdout untouched for Phase 7)**:
  - **Group 1 — Faithful `zone_retest_module.pine` Draft (`G1_PINE_DRAFT`, 18 variants)**: **`0 / 18` positive at `net_1x_R` or `net_2x_R`** across both `ALL9` and `CORE5`. Best `ALL9` (`G1_pine_4h_rt_next_open_TP2.0`, `n=3,920`, `18.15/mo`): `win=33.80%`, `gross=+0.0140 +- 0.0227 R`, `excess=+0.0179 R`, `net_1x=-0.0833 R`, `net_2x=-0.1806 R` (`0/9` mkts `>0`); `G1_pine_4h_zr_close_TP2.0` (`n=6,541`, `gross=-0.0355 +- 0.0173 R`, `net_2x=-0.3553 R`). `CORE5` best (`G1_pine_4h_rt_next_open_TP2.0`, `n=2,214`): `gross=+0.0298 +- 0.0303 R`, `net_1x=-0.0544 R`, `net_2x=-0.1386 R` (`0/5` mkts `>0`). `stopLookback=5 + 0.10*ATR_5m` is far too tight for `5m` spread+slippage.
  - **Group 2 — Structural Improvements (`G2_IMPROVED`, 68 variants)**: **`0 / 68` reach `+0.10 R` at `net_2x_R`** (`ALL9`: `2/68 > 0` net `2x`; `CORE5`: `4/68 > 0` net `2x`). Best (`G2_mz4_4h_atr2_15m_cg_rv15_ny930_TP2.5`: `K=4` `4h` zones + `2.0*ATR_15m` stop + `stop >= 12.5*cost_1x` + `RVOL >= 1.5` + `NY 9:30-11:30`): `ALL9 n=524` (`2.43/mo`, `win=32.25%`, `gross=+0.1288 +- 0.0715 R`, `net_1x=+0.0780 R`, `net_2x=+0.0272 R`, `4/9` mkts `>0` 2x); `CORE5 n=360` (`3.00/mo`, `win=33.61%`, `gross=+0.1764 +- 0.0873 R`, `net_1x=+0.1280 R`, `net_2x=+0.0796 R`, `y24 +0.0964 / y25 +0.0657`, `3/5` mkts `>0`). Only `~2.0 SE` gross across 68 trials and low frequency — does not clear multiple-testing or `2x` edge bars.
  - **Group 3 — Head-to-Head & Fusion vs `C2a` (`G3_C2A_CROSS`, 36 variants)**: `G3_C2a_passive_TP2.5` dominates every `zone_retest_module` and fusion variant (`CORE5 n=1,358`, `11.32/mo`, `win=35.79%`, `gross=+0.2526 +- 0.0455 R`, `excess=+0.2386 R`, **`net_1x=+0.2087 R`**, **`net_2x=+0.1647 R`**, `y24 +0.1954 / y25 +0.1340`, **`5/5` mkts `>0`**; `ALL9 n=2,321`, `net_1x=+0.1255 R`, `net_2x=+0.0778 R`, `7/9` mkts `>0`). Fusion degrades `C2a`: gating `5m ZR/RT` with `1h C2a` yields `CORE5` best `net_2x=+0.0573 R` (`1.30/mo`), and filtering `C2a` with `4h/1h` S/R or `ZR/RT` cuts frequency `~85-90%` (`0.93-1.75/mo`) while dropping `CORE5 net_2x` from `+0.1647 R` to `+0.0347-+0.0718 R`.
  - **Phase 7 Verdict**: Keep `zone_retest_module.pine` strictly as a discretionary/research scaffold — **do not adopt** its mechanical `ZR/RT` rules standalone or inside `1h C2a` (`CORE5`).

## 7. Next steps
1. ~~Make scripts take data paths as arguments (remove the symlink dependence).~~ (Done)
2. ~~Split data: build/tune on 2024-2025, hold out 2026 until the end. Log every variant tried and report n and standard errors (multiple-testing risk).~~ (Done)
3. ~~Feature audit: for each score component, measure forward movement (signed, in ATR units, over several horizons) and bucketed hit rates; drop components that do not predict.~~ (Done on 5m & 15m)
4. ~~Test entries and exits: golden zone pullback (limit) entries, stop 1 to 3 ATR, target grid, partials and break-even, time stops.~~ (Done)
5. ~~Add spread/slippage per instrument and next-bar-open entries.~~ (Done)
6. ~~Test BTCUSD, USDJPY, GBPUSD.~~ (Done)
7. ~~Test 15m QSS, pullback-in-trend, and mean-reversion/fade variants on 5m & 15m.~~ (Done)
8. ~~Test Phase 3 (`sr_orb_lab.py`, `ob_smc_lab.py`, `htf_lab.py`) and Phase 4 (`orderflow_vp_lab.py`, `ict_lab.py`) on 2024-2025 TRAIN.~~ (Done)
9. ~~Run frozen zero-tuning 2026 Holdout validation (`holdout_eval.py`).~~ (Done; `C2a` validated at `+0.1263 R` net `1x` / `+0.0882 R` net `2x`, `8/9` markets positive)
10. ~~Port `C2a` into a clean Pine v6 indicator (`qss_fvg.pine`) and Strategy Tester script (`qss_fvg_strategy.pine`) with `IDLE->PENDING->OPEN` bar-confirmed state machine, fail-closed volume guard, preserved Golden Zone + TP1/TP2 UX, and `$10k` `0.5%` risk sizing.~~ (Done)
11. ~~Test Phase 6 5m MTF `1h->5m` `C2a`, cost-gated `15m`/`30m` `C2a`, and 5m empirical literature/chart patterns (`m5_mtf_c2a_lab.py`, `m5_patterns_lab.py`) on 2024-2025 TRAIN.~~ (Done; 2026 holdout untouched for Phase 6; parent `1h C2a` was the strongest candidate in these TRAIN-only comparisons (`CORE5` `+0.15-0.17 R` net `2x`); these results are exploratory, not holdout evidence)
12. ~~Evaluate `zone_retest_module.pine` standalone, structurally improved, and fused with `C2a` (`zone_retest_lab.py`) on 2024-2025 TRAIN.~~ (Done; 2026 holdout untouched for Phase 7; `0/18` Pine draft variants > 0 net `1x`, `0/68` improved >= `+0.10 R` net `2x`, fusion degrades `C2a` — keep `zone_retest_module.pine` strictly as a discretionary/research scaffold)
13. Load `qss_fvg_strategy.pine` and `qss_fvg.pine` (upgraded with `ticker.standard`, `signal_tf="60"`, `fill_orders_on_standard_ohlc=true`, and optional `5m Reclaim Confirm`) onto TradingView `5m` charts (works visually on Heikin Ashi too, using feeds with tick volume like `CAPITALCOM:US100`, `OANDA:NAS100USD`, `OANDA:XAUUSD`, `COINBASE:BTCUSD`) and verify Strategy Tester results + signal parity against `m5_mtf_c2a_lab.py` (`P1H_5m_passive_TP2.5`).

## 8. Rules for agents
- Do not change the golden zone drawing logic unless the user asks.
- Do not tune on the 2026 holdout.
- Update PROGRESS.md and this file at the end of every session; commit and push (or ask the user to).
- A private project page called "Trading Indicator Project: Combine, Stress Test & Ship" exists in the user's Notion with the full results history.

## Update 2026-12-17 (AI strategy-building video research & cross-chat workflow)

### Shared learning / continuity protocol
- The user is deliberately using this repository as a portable project handoff across multiple chats and AI tools. Do not assume conversation history transfers. Before doing new project work, read `HANDOFF.md`, `PROGRESS.md`, and recent `git log`; consult the referenced code/results as needed. At the end of each substantive project session, record the new decisions, artifacts, verified results, caveats, and next action in both handoff documents. Keep this factual and brief enough to scan; link conclusions to the relevant script, lab, result file, or source video. Do not treat a video claim or a single backtest as independently verified evidence.
- In this chat we consumed three YouTube resources: Jooviers Gems’ zone/SR lessons and trade breakdowns; AI Pathways’ 3-hour Claude trading-system course; and Michael Automates’ TradingView/Pine/AI strategy workflow. These are research inputs, not authoritative strategy specifications.

### Jooviers Gems: zone-retest concept carried forward
- User identifies five-minute support/resistance break-and-retest trading as a favorite concept and wants it remembered as a separate idea, even if it is not merged into the current QSS indicator.
- Jooviers’ described discretionary process: draw broad support/resistance areas primarily from higher timeframes (daily/4h/1h); prefer clear multiple rejections or a strong rejection; after a break, consider the old zone as a possible opposite-role zone; do not enter on touch alone—wait for price-action/participation confirmation; stops go beyond invalidation/protection, targets often use the next opposing zone. His examples sometimes use footprint/volume delta, which the current OHLC-only rule set does not reproduce. His exact zone drawing and confirmation formulas are not specified in the videos.
- Repo artifact: `zone_retest_module.pine`, with `README_zone_retest_module.md`; Phase 7 lab is `zone_retest_lab.py` with aggregate/per-market CSVs. Read those files for exact mechanics and results rather than relying on a chat summary.
- Evaluation boundary/result: Phase 7 is a Python faithful-port research run on Dukascopy 5m data, nine markets, TRAIN 2024–2025; 2026 holdout remains untouched. Faithful draft: 0/18 variants positive after 1x/2x costs; best ALL9 4h RT was -0.0833R net 1x and -0.1806R net 2x. 68 structural variants produced no +0.10R net 2x result; strongest nominal cell was sparse and did not clear the trial/robustness bar. Fusion with C2a degraded expectancy and cut trade frequency. Current repo verdict remains research/visual scaffold only—do not integrate mechanical ZR/RT into C2a based on these results.

### AI Pathways course: system-building lessons
- Source: [How To Actually Build an AI Trading Bot With Claude (3 Hour Course)](https://www.youtube.com/watch?v=gJLKVsIqiTE), AI Pathways, ~3h08m. The presenter’s ALPHA outline is Architecture, Logic, Proof, Hardening, Adapt.
- Architecture: use an organized local project, explicit instructions/rules, separate code/data/results/logs/reports, and keep broker credentials out of AI prompts (use a protected local environment file). Distinguish a single signal-generating bot from a system that also validates data, checks risk, places orders, logs, alerts, and reviews behavior.
- Logic: specify market, timeframe, data provenance, strategy conditions, sizing, costs, and execution assumptions precisely. AI should implement a stated hypothesis; it should not be expected to invent a durable edge from a vague request.
- Proof: validate the backtester itself using known/synthetic cases; separate tuning data from a genuinely untouched holdout; avoid look-ahead; include costs and slippage; use adequate samples, controls, neighboring-parameter checks, and post-trade evaluation. Do not repeatedly tune against a holdout after viewing it.
- Hardening/adaptation: test paper execution against the backtest, enforce risk limits and broker-position reconciliation, alert on failures, review performance on a schedule, and define in advance when a strategy is paused or retired. AI may help review or analyze information as a constrained layer; the speaker cautions against an untestable AI black-box making discretionary buy/sell calls.
- Application here: maintain a deterministic zone-retest rule spec and evaluate its implementation separately from conversational AI reasoning. Preserve the established TRAIN/HOLDOUT boundary and realistic cost discipline.

### Michael Automates: Pine iteration lessons and limitations
- Source: [All Steps to Creating a GREAT Trading Strategy with AI (TradingView + PineScript + ChatGPT o3)](https://www.youtube.com/watch?v=PIc8yzBm4yo), Michael Automates, ~29m, published 2025-12-17. It is a TradingView UI demonstration using a Williams Alligator trend idea on crypto, not a zone-retest strategy.
- Demonstrated loop: choose an indicator/idea; state explicit entry/exit conditions; ask AI to convert it into a Pine `strategy`; compile in TradingView and feed back exact errors; inspect plotted trades and individual losses/missed winners; propose one change at a time (e.g., stop loss or altered exit condition); rerun and compare; try unchanged rules on other assets; explicitly check for repainting before considering automation.
- The presenter stresses human judgment in filtering individual bad trades and identifying missed opportunities. This can overfit specific historical examples. Applying unchanged settings to several correlated crypto assets is only a preliminary robustness check, not a locked out-of-sample test. The video shows large reported cumulative returns alongside roughly 42–50% drawdowns in the BTC example and much higher drawdowns for some other coins; these are the presenter’s chart results, not independently verified performance. The repaint check is recommended but not demonstrated in detail. The automation-service segment is promotional.
- Application here: use AI for code translation, compiler repair, chart diagnostics, and controlled implementation of a hypothesis. Do not turn visual cherry-picking into a rule change without logging the trial and validating against fresh data. Preserve exact current Pine source, compare chart behavior and fills, account for costs, and separate strategy logic from broker/alert automation.

### Current working principle
- Keep the zone-retest module as a separate favorite research idea, while respecting the Phase 7 evidence. If revisited, first write a revised hypothesis and rule definitions, log it as a new experiment, and use training data for development. A changed definition is a new strategy and must not be presented as a rescue of the prior losing variant. Do not touch the locked 2026 holdout without a deliberate, preregistered validation decision.

## Update 2026-12-17 (Beginner product gap research: TradingView/Pine tutorials & indicators)

### Research scope and source quality
- Compared the current repo/scripts with the previously reviewed Jooviers Gems, AI Pathways, and Michael Automates videos; searched YouTube for TradingView/Pine strategy and beginner tutorials; reviewed TradingView's current official Pine v6 docs on strategies, repainting, alerts, risk sizing, and non-standard charts.
- Useful references:
  - [TradingView Pine strategy concepts](https://www.tradingview.com/pine-script-docs/concepts/strategies/) — simulated fills, performance report, validation cautions, selection bias and overfitting.
  - [TradingView repainting concepts](https://www.tradingview.com/pine-script-docs/concepts/repainting/) — historical vs real-time behavior, higher-timeframe `request.security()`, pivots, and specific questions users should ask about signal timing.
  - [TradingView alerts concepts](https://www.tradingview.com/pine-script-docs/concepts/alerts/) and [alerts FAQ](https://www.tradingview.com/pine-script-docs/faq/alerts/) — alert trigger types, dynamic vs fixed messages, and the fact that alert creation snapshots the script, settings, and chart context.
  - [TradingView strategy FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies/) — percent-risk sizing, non-standard chart limitations, Bar Replay/Deep Backtesting, and one-symbol-at-a-time limits.
  - [TradingView Strategy Tester tutorial](https://www.youtube.com/watch?v=FKICHC0kF3o) — beginner orientation to trade list, P&L, drawdown, and Strategy Tester.
  - [TC Trading: Backtest a Trading Strategy on TradingView (Avoid Fake Results)](https://www.youtube.com/watch?v=iEhxmkYdmjw) — AI-generated strategy as a draft, inspect actual fills/trades, know the plan/data limits, and include realistic execution assumptions.
  - [Michael Automates: All Steps to Creating a GREAT Trading Strategy with AI](https://www.youtube.com/watch?v=PIc8yzBm4yo) — prompt-to-Pine loop; chart-based inspection of bad exits/missed moves; warns to check overfitting and repainting, though the demonstrated cross-crypto check is not a locked holdout.
- Public buy/sell-indicator videos commonly advertise exact entries, stop/target levels, dashboards, filters, or “accuracy” claims. Treat those as examples of user expectations and presentation conventions only. View counts, marketing claims, creator backtests, and screenshots do not establish a profitable edge. Prefer source-code/rule transparency and independently repeatable results over creator-stated win rates.

### Current product gap: strong research foundation, thin beginner operating layer
- Existing strengths already in `qss_fvg.pine` / `qss_fvg_strategy.pine`: 1h FVG + relative-volume rule; deterministic state handling; standard OHLC handling for Heikin Ashi view; Golden Zone and TP/SL visuals; status dashboard; risk estimate; alert events; a separate Strategy Tester script; and substantial Python research with cost stress, controls, and a protected 2026 holdout.
- Main mismatch with the stated audience (novice or first-time chart user): the files expose implementation language and choices (`FVG`, `RVOL`, ATR lengths, signal timeframe, reclaim band, “structural cap,” risk percent, contract/lot multiplier, etc.) without an on-chart/plain-language teaching layer. Dashboard values show state/levels but do not fully answer “what happened?”, “why is it waiting?”, “what would cancel it?”, or “what should I do next?” The top-level distinction among a setup being detected, an order being armed, a limit being filled, and an actual strategy position is easy for a beginner to misunderstand.
- Missing user deliverables: one-page start guide; chart/timeframe/symbol compatibility matrix; glossary; annotated long/short/expired/no-trade examples; quick-start defaults; explanation of alerts and the need to recreate an alert when script inputs/chart context change; and a clear explanation that Pine signals/strategies do not themselves place exchange orders. TradingView says alerts are server snapshots and strategy/indicator integrations require alert/broker setup outside the script.
- Risk and trust gap: position size is only an estimate, and broker contract value/minimum lot/quantity step are symbol-specific. A novice may interpret a calculated size as executable or guaranteed max loss. The UI should report assumptions and estimated cash risk clearly, flag unsupported/unverified sizing, and avoid suggesting financial safety. The strategy can be research-positive without being a beginner-proof profit guarantee.
- Evidence gap: Python backtests establish a useful research case for C2a, but they are not TradingView real-time / Strategy Tester parity or paper-forward results. Current next step in repo still includes chart parity checks. Need verify behavior on target TradingView feeds, standard and Heikin Ashi views, alert timings, live bar behavior, order-fill semantics, and realistic costs before claiming the product is ready for novice use.
- Metric mismatch to keep explicit: prior aspiration of `>=55%` win rate at `>=2R` does not describe the validated C2a profile (~33% wins at 2.5R). Do not distort the strategy to optimize a headline hit rate. Explain expectancy, loss size, drawdown, frequency, sample size, and costs together; explain that a high reward/risk system can have many losses.

### Recommended build order (keep model and product layers separate)
1. **Next: user journey + acceptance spec before more strategy changes.** Define the first-time flow: add script → select supported chart/symbol preset → interpret current state → understand risk/invalidations → create alert (if desired) → replay/paper-test. Specify every label, state, warning, and no-signal explanation in ordinary language. Design a simple/default mode and an advanced/custom mode; keep validated C2a defaults fixed and make deviations visible.
2. **Beginner-facing indicator pass.** Add plain-language status (`No setup`, `Setup forming`, `Entry waiting`, `Filled`, `Target reached`, `Stopped`, `Expired`) with one-line reason/next condition; show signal timeframe, chart timeframe, confirmation timing, planned entry/stop/targets and estimated risk assumptions; explain `FVG` and `RVOL` in help text/legend; flag missing volume or unsupported sizing loudly. Keep chart drawings sparse, readable, colorblind-safe, and distinguish setup, fill, stop, and target.
3. **Setup/education package.** Write `START_HERE` usage instructions and an FAQ covering chart type, timeframe, recommended symbols/feeds, why signals may be absent, signal vs order vs alert, alert recreation, risk-size verification, and simulated-vs-live limits. Include annotated examples of long, short, expired, and invalidated setups.
4. **Verification gate before calling it beginner-ready.** Establish exact expected behavior for each state; compile/run the Pine scripts; compare Python vs TradingView bar-by-bar for designated feeds/timeframes; replay realtime transitions; verify no future-leaking or misleading back-plotted signals; validate alerts from a fresh snapshot; test sizing against each target symbol's point value and broker contract rules; then paper-forward and compare actual alert/fill logs with assumptions. Keep unsealed holdout discipline for any strategy edits.

### Product principle
- Optimize first for correct interpretation and safe operation, not signal volume or a glamorous hit-rate claim. Give a beginner a small number of clear states, explain why the tool is waiting or invalidating a setup, and make every risk/execution assumption visible. Preserve the validated model as the evidence-backed engine; improve the teaching, configuration, and verification shell around it. Any material rule change becomes a new experiment and must be independently validated.


## Beginner-first product spec — draft v0.1 (2026-12-17)

### Product goal
Build a clear decision-support and learning tool around the researched C2a setup. A novice should be able to tell what the indicator has detected, what it is waiting for, what would invalidate the idea, what the displayed risk estimate assumes, and what action is still theirs to take. The indicator cannot remove trading risk, guarantee an outcome, determine suitability, or place an exchange order by itself. The product should make its limits as visible as its setup drawings.

Keep the C2a signal rules and research evidence unchanged during this UX phase. Any change to signal, entry, stop, target, or filters is a separate experiment with a new identifier and a sealed holdout.

### What the current script actually does
The Pine v6 indicator currently:
- Evaluates a 1-hour three-candle Fair Value Gap using a minimum gap of 0.30 of the 1-hour ATR, a middle-candle direction check, and relative volume (RVOL) of at least 1.5. Its default RVOL is the larger of the current and previous 1-hour readings; missing volume fails closed.
- Uses standard OHLC prices for its calculations, including when displayed on a Heikin Ashi chart. It requires a confirmed chart bar before arming or processing events.
- Moves through three internal states: IDLE, PENDING, and OPEN. A pending setup uses a passive limit by default, and can expire after 16 signal-timeframe bars or be invalidated by the modeled price path. The alternative is a 5-minute reclaim confirmation.
- Draws the setup/entry area, stop, a TP1 reference line, and a primary TP2 target at 2.5R by default. The current compact dashboard shows plain-language state, next condition, entry, stop, targets, stop distance, an estimated size/cash risk, volume status, glossary/price-basis help, alert boundary, and research caveat. It no longer displays chart-history counts.
- Emits separate armed, filled, TP2, and stop alert conditions. An armed alert means a setup is waiting; it is not evidence that an order was filled.
- Estimates units from account size, risk percentage, stop distance, symbol point value, a user multiplier, and lot step/minimum. The text “verify” already signals that symbol/broker rules must be checked, but the interface does not yet teach a beginner how to do so.

Current presentation state confirmed from the code and guide: the idle dashboard reports the latest confirmed up/down gap sizes against the minimum, the corresponding middle-candle green/red condition, and the RVOL status (pass, below threshold, off, or unavailable). Pending state reports the entry condition and remaining signal bars; open state says it is a modeled fill, not a broker order, and the guide explains the stop/target display and same-bar OHLC convention. The guide explains broker-dependent sizing and alert snapshots. Remaining evidence gaps are visual fit on common chart sizes and grayscale, first-time-user comprehension, exact symbol/feed compatibility messaging, and live/replay confirmation that every message matches the runtime state. These are UX/verification gaps, not proof that signal logic is wrong.

### First-use journey and required behavior
1. **Choose a chart.** Guide the user to a supported symbol/feed and a standard 5-minute chart, explain that the setup is evaluated on the 1-hour signal timeframe, and identify unsupported or unverified combinations. Explain that Heikin Ashi candles are only a display view here: the indicator uses standard OHLC calculations.
2. **Understand the screen before a signal.** Show a short “How to read this” panel: what a price gap (FVG) is in this strategy, what relative volume compares, why the 1-hour condition is checked while viewing a 5-minute chart, and what green/red/neutral drawings mean. Never require color alone to convey direction or state.
3. **Explain waiting.** Replace an unexplained idle state with an honest plain-language status and a reason where the script can establish one: “No confirmed setup yet”; “Volume data unavailable; setup filter is paused”; “A setup is waiting for price to reach the marked entry”; “This setup expired”; or “The setup was invalidated before entry.” Do not invent a causal reason when the code cannot know it; use “No qualifying setup on this bar” rather than claiming a market explanation.
4. **Explain an armed setup.** State direction, signal timeframe, entry style, exact planned entry, stop, target, remaining validity, and the event that would change state. Explicitly say “setup armed / waiting” instead of “buy” or “sell.” Distinguish the FVG zone from the narrower entry line/area.
5. **Explain a fill and trade plan.** Show whether the fill is modeled by the indicator or is an actual broker execution (it is not), current entry, stop, target, and the estimated cash loss if the stop is reached under stated assumptions. Explain that gaps, slippage, spread, fees, and broker execution can make realized loss differ.
6. **Explain finish and alert setup.** Use separate plain-language outcomes for target reached, stop reached, expired, and invalidated. Explain that TradingView alerts are created separately, that each alert uses a saved script/settings/chart snapshot, and that the user must recreate it after changing relevant settings. Provide a short, stepwise “create an alert” guide.
7. **Practice before live use.** Include replay/paper-use instructions and a checklist for confirming the selected symbol, timeframe, volume availability, broker contract value, lot step, and alert message. Avoid language that implies a backtest or paper result guarantees future performance.

### Acceptance criteria for a beginner-facing release
- A person unfamiliar with FVG, RVOL, ATR, or R can explain the current dashboard state and next possible transition after reading the on-screen help once. Test this with first-time users; target at least 4 of 5 completing that task without verbal coaching.
- Every visible state answers “What happened?”, “What is the indicator waiting for?”, and “What price/event changes the state?” when that information is knowable. No internal enum (IDLE, PENDING, OPEN) is the only explanation.
- Signal, armed setup, simulated/model fill, TradingView alert, and broker order are named distinctly in UI and documentation.
- Risk display includes the currency amount at risk, stop distance, sizing assumptions, and a conspicuous “estimate—verify with your broker” label. It warns when required price/volume/contract data is missing or when estimated size is below the configured minimum. No size is presented as guaranteed maximum loss.
- Defaults remain locked to the researched C2a profile during this pass. Signal rules, timeframe, entry, stop, target, and volume changes are marked CUSTOM when they depart from the researched configuration. Display-only changes do not alter that profile; sizing inputs change the estimate and must remain visibly broker-dependent. Do not imply that a custom strategy combination inherits baseline research.
- The screen remains readable on common chart sizes and in grayscale/color-vision simulation; every plotted direction/status also has text, shape, or line-style encoding.
- Help text and the setup guide disclose the evidence boundary: Python research is not TradingView parity or forward results, and the roughly one-third win rate at 2.5R is not a promise or a target. Report costs, drawdown, frequency, sample size, and markets alongside return metrics.
- Before any “ready for beginners” label: audit higher-timeframe confirmation/repainting behavior on realtime and historical bars; compare Pine events and prices with the Python reference bar by bar on named feeds; validate size against broker contract rules for each supported market; verify all alert types from fresh alerts; and complete a paper-forward comparison. Record failures and limits.

### Current evidence ledger — static source and documentation review only

| Requirement | Current evidence | Status |
|---|---|---|
| Explain chart setup and basic terms | `START_HERE.md` has a chart primer, default 5m/1h setup, OHLC price basis, FVG/RVOL/ATR/R definitions, and warnings for custom intervals. | Written; user comprehension not observed. |
| Explain why the latest setup did or did not qualify | Dashboard reports latest confirmed gap size/minimum, middle-candle direction, and RVOL state. | Source implemented; Pine compile, display fit, and bar-by-bar diagnostic correctness not verified. It is a latest-bar diagnostic, not a history of every rejected setup. |
| Explain armed, modeled fill, and finished states | Pending dashboard shows entry wait, bars remaining, exact zone-edge/extension cancellation prices, and labels the planned post-fill stop separately. Guide explains pending fill/cancellation OHLC ordering, modeled fill, expiry, invalidation, stop, and target. | Source/documented; replay through every transition not verified. |
| Keep model events distinct from alerts and broker actions | Dashboard and guide say alerts are messages and do not place orders; guide separates external automation and broker acknowledgement. | Written; alert snapshots/event delivery not verified with fresh TradingView alerts. |
| Explain cash-risk estimate and assumptions | Indicator displays an intended budget and conditional size/stop-loss estimate; unavailable FX conversion disables sizing; guide says pre-cost and broker rules must be checked. | Source/documented; broker symbol specifications and live account sizing not verified. |
| Preserve research profile / flag custom inputs | Dashboard compares the default C2a profile and chart interval; custom settings are flagged. Dashboard and indicator alert messages show exchange-prefixed symbol identity. | Source implemented. Identity helps users distinguish feeds but does not detect or certify exact symbol/feed compatibility; guide calls the tested market list a research scope, not a support guarantee. |
| Remain readable and accessible | 12-row compact panel and text labels/shapes; guide carries detail. | Not verified on desktop/small chart or grayscale/color-vision simulation. |
| Make honest claims about evidence | Indicator panel states “Historical simulation only; Pine/Python parity and live results unverified”; Strategy Tester labels trade count and net P&L as simulated; guide/report retain scoped historical metrics and distinguish evidence types. | Wording implemented/documented; runtime remains unverified and no verified live or customer record exists. |
| Meet runtime/parity/forward gates | HTF data now uses previous completed signal bars in source; Python timing correction is documented. | Not complete: no current Pine compile/render, event/price parity replay, fresh alert check, broker sizing validation, or paper-forward comparison. |
| Demonstrate beginner usability | Acceptance target is at least 4 of 5 first-time users explaining state/next transition without coaching. | Not complete: no novice sessions have been conducted. |

### Recommended implementation sequence
1. Turn this spec into a compact “Beginner mode” screen map and exact state/reason wording, including what can and cannot be determined from current calculations.
2. Implement the minimal plain-language dashboard/help layer without changing the C2a engine; make unsupported data or chart context visible.
3. Write START_HERE and an FAQ with chart setup, terminology, state examples, risk sizing, alerts, paper practice, and known limitations.
4. Run the verification gate above. Only after the screen explains itself and the calculations/alerts pass parity checks should the team decide whether a new signal feature is warranted.

### Research sources informing this draft
- TradingView, [The Technical Analysis Essentials with TradingView](https://www.youtube.com/watch?v=x9-2Nq8adek): frames chart reading around simple questions (trend, activity, possible reaction) and demonstrates the platform in context. Used as an information-architecture cue, not a trading edge claim.
- The Art of Trading, [The only video about REPAINTING in Pine Script you need to see](https://www.youtube.com/watch?v=3c4SpLElJBQ): distinguishes historical and real-time behavior and motivates a concrete repaint/realtime audit instead of a vague “non-repainting” badge.
- Humbled Trader, [I Built an AI Trading System With Claude + TradingView](https://www.youtube.com/watch?v=IqvnryFzZD4): emphasizes that AI is a coding/planning aid rather than a source of trading expertise or guaranteed profitability; useful as a caution on workflow and automation claims.
- Michael Automates’ strategy-building lesson and AI Pathways’ Claude course are recorded in the prior research section. Their workflow ideas support explicit rules, staged coding, proof, hardening, and careful adaptation; creator performance claims are not independent evidence.
- TradingView Pine documentation: [Strategies](https://www.tradingview.com/pine-script-docs/concepts/strategies/), [Repainting](https://www.tradingview.com/pine-script-docs/concepts/repainting/), [Alerts](https://www.tradingview.com/pine-script-docs/concepts/alerts/), [Alert FAQ](https://www.tradingview.com/pine-script-docs/faq/alerts/), and [Strategy FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies/). Use these as implementation references for simulation, realtime behavior, alert snapshots, and sizing/execution caveats.


## Beginner UX implementation pass — 2026-12-17

### Changed on main
- Replaced the dashboard's internal-only IDLE/PENDING/OPEN labels with plain-language status and next-condition text. It distinguishes an idle/no-setup state, missing volume under fail-closed settings, a waiting long/short setup, a model-detected fill, expiry, invalidation, same-bar fill/stop, stop, and main target outcomes.
- Made chart and signal timeframes read as minutes/hours/days (for example 5m / 1h) instead of TradingView's raw period values.
- Renamed dashboard fields, explained the FVG, relative-volume, ATR, R, TP1, and TP2 terms, and disclosed that calculations use standard OHLC even on Heikin Ashi charts.
- Clarified the size and cash-risk display as estimates, shows an estimated loss at the stop before costs when the calculated size meets the configured minimum, and notes that an alert does not place an order.
- Replaced the indicator's bare win-rate display with an evidence status: historical simulation only; Pine/Python parity and live results unverified. The scoped research figures remain in START_HERE and the research report.
- Added START_HERE.md with first-chart setup, state reading, glossary, risk-estimate checks, alert instructions, paper/replay guidance, and evidence limits.
- Trading rules, C2a thresholds, entry/stop/target logic, and alert conditions were not changed. The formatted size string also appears in dynamic alert messages, so the message now calls the quantity an estimate.

### Verification boundary and next work
- Changes were committed to main in commits 541f7b5 (dashboard), ea2e96e / c471974 (dashboard wording and escaped line break), 2d4b545 (readable timeframe labels), and f7bbfaa (START_HERE.md).
- No tests were run and the Pine script was not compiled or rendered in TradingView during this pass. Treat the UI as an implementation draft until the Pine Editor confirms it compiles and the table is visually checked at 5m on desktop and a smaller chart.
- The dashboard is explanatory and currently has 12 rows after compacting the first-use view. Verify that the cells still fit on desktop and small/mobile chart displays; TradingView notes that table content can be unavailable if a table exceeds display space. The quick-start guide and input tooltips carry the expanded explanations.
- Next: verify compile/render and every state string in TradingView replay; add chart-timeframe and symbol/feed compatibility warnings; compare indicator event/price sequences with the Python reference on named feeds; verify broker-specific sizing and fresh alerts; paper-forward. Keep this separate from any C2a rule experiment and do not claim beginner readiness before those gates.


### Compatibility warning added
- The dashboard now marks whether the chart timeframe is 5m and the signal timeframe is 1h, the C2a default timeframe pair. Other combinations are labeled custom with a note that baseline research may not apply. The script still runs on custom intervals; this is a warning, not a blocking guard or proof that the current market/feed is supported.


### Input help added
- Added beginner-oriented tooltips to core signal, entry-mode, expiry, target, and risk-sizing inputs in qss_fvg.pine. They explain key terms and the effect of changing a setting, including that the 16-bar pending timeout counts signal-timeframe bars.
- START_HERE.md now tells users to read the setting explanations before editing inputs. Defaults and calculation expressions remain unchanged.


### Research-profile flag
- The dashboard's top banner now compares the chart timeframe and signal/volume/entry/stop/target/overlap inputs with the C2a default profile. It displays “C2a research settings” only when those values match and the chart is 5m; otherwise it flags CUSTOM and says the baseline may not apply.
- Account-size, risk-percent, contract multiplier, minimum-unit, and lot-step settings affect the estimate rather than the signal profile. Tooltips and the risk rows explain these as configurable broker-dependent assumptions; they are not part of the C2a signal-profile comparison.


### Compact dashboard pass
- Reduced the dashboard from 16 rows to 12 by merging the size/risk summary, combining glossary with price basis, and removing historical chart counts from the first-use panel. Kept status, next condition, entry/stop/targets, stop distance, volume, research caveat, and alert/no-order explanation.
- TradingView's [table documentation](https://www.tradingview.com/pine-script-docs/concepts/tables/) notes that table content may not be accessible when the table exceeds available display space. A visual fit check on desktop and small/mobile layouts remains required.


## Critical HTF confirmation audit finding — 2026-12-17

- Current qss_fvg.pine and qss_fvg_strategy.pine call request.security() on the configured higher timeframe with the unoffset tuple returned by f_htf_fvg() and default lookahead behavior. The surrounding barstate.isconfirmed check confirms the chart bar; it does not confirm the requested higher-timeframe bar.
- TradingView's current Pine docs state that HTF request.security() can return developing/unconfirmed values on realtime bars. Their stable HTF pattern offsets requested expressions by one HTF bar and uses barmerge.lookahead_on together; the two parts are interdependent and produce the prior confirmed HTF value.
- The Python C2a parent builder in m5_mtf_c2a_lab.py explicitly activates each 1h zone after that 1h bar closes (active_ts = HTF bar timestamp + 1h). This creates a concrete Pine/Python event-timing parity question, not a proven result that every current signal repaints.
- The dashboard and START_HERE.md now disclose that Pine/HTF parity is pending. Current historical research metrics must not be represented as verified performance of this exact Pine runtime.
- Next critical engineering task: make confirmed-HTF behavior explicit in both Pine scripts using an offset-safe tuple/request pattern; ensure alerts arm only from completed signal bars; align the Python event timestamp; then verify bar-by-bar events/prices on known feeds and update results under a new version. Keep 2026 holdout sealed for any selection or tuning. Until this gate passes, do not call the scripts non-repainting, parity-matched, or live-ready.
- Primary reference: [TradingView Pine Script repainting documentation](https://www.tradingview.com/pine-script-docs/concepts/repainting/) and [Other timeframes and data FAQ](https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes/).


### Exact same-bar execution mismatch
- The Phase 6 Python simulator maps a completed 1h parent to the first 5m bar at or after its close (s5) and, for parent_passive, scans fills starting at s5. The Pine indicator arms on s5 but explicitly requires bar_index > armed_bar before evaluating a pending fill, so it cannot model a fill during the arming bar and begins checking at s5 + 1.
- This makes the current Phase 6 Python passive-entry metrics optimistic relative to the Pine state machine for setups touched during that first 5m bar. It also compounds the unresolved higher-timeframe request behavior.
- Required parity work: shift the Python candidate's fill eligibility to the first bar after arming (and make the completed HTF data mapping explicit), then recalculate affected TRAIN variants and the frozen HOLDOUT candidate without tuning on HOLDOUT. Compare timestamps, event types, fill prices, stop/target prices, and costs. Do not reuse old results as evidence for the revised Pine runtime.


### Initial timing sensitivity run (superseded)
- An initial scratch comparison shifted each parent's start index by one bar, which also shifted its max_j timeout by one bar and changed overlap scheduling. It was a rough sensitivity scenario, not a pure one-bar eligibility comparison.
- Do not use the earlier table in this section as the final timing-sensitivity figure. The full Phase 6 TRAIN rerun below uses the updated lab: it starts entry scans at s5 + 1 while retaining the original end boundary, matching the intended arming-bar delay.

## Updated Phase 6 TRAIN rerun — 2026-12-17
The updated m5_mtf_c2a_lab.py was run from a temporary copy with the local 2024–2025 TRAIN datasets. It recalculated all 84 Phase 6 variants across ALL9 and CORE5. The generated CSVs remain in temporary output and were not committed; existing repository CSVs, if present, are stale for this updated entry timing.

For the default parent-passive, TP2.5 variant:

| Scope | Trades | Trades / market / month | Win rate | Net 1x cost (R) | Net 2x cost (R) | Markets positive at 2x |
|---|---:|---:|---:|---:|---:|---:|
| ALL9 | 2,319 | 10.74 | 33.76% | +0.1334 | +0.0851 | 7/9 |
| CORE5 | 1,356 | 11.30 | 35.91% | +0.2126 | +0.1681 | 5/5 |

The pre-correction scratch reference for ALL9 was 2,321 trades, 33.52% wins, +0.1255R net 1x, and +0.0778R net 2x. The updated timing caused a small aggregate change and changed per-market results; it did not remove the low hit rate or establish TradingView parity. GPT reclaim also tested near the passive result (ALL9 +0.0830R, CORE5 +0.1789R net 2x), but the ranking is from the same TRAIN sweep and is not a new holdout conclusion.

This run uses completed Python 1h candles and the updated next-5m-bar execution eligibility. It does not compile or execute Pine, does not model realtime request.security behavior, and does not compare Pine event/price traces. Treat it as updated TRAIN research only. The sealed 2026 holdout remains untouched.
## HTF and arming-bar draft remediation — 2026-12-17

- Updated both Pine scripts so the HTF function returns the previous signal-timeframe bar's tuple values and request.security() uses lookahead_on. Together these implement TradingView's documented confirmed-HTF pattern. Added a runtime error when chart timeframe is equal to or higher than signal timeframe.
- Updated the dashboard wording to show “C2a inputs • Python parity pending”; the research line now says Pine/Python parity is pending. This keeps the original metrics from reading as verification of the current script.
- Updated m5_mtf_c2a_lab.py so the three 1h-parent-to-5m entry modes (passive, reclaim, sweep/reclaim) begin scanning on the 5m bar after the parent is armed. This matches the Pine state machine's no-fill-on-arming-bar rule.
- The scripts and lab were not compiled or rerun after these changes. Existing CSV/result files and prior reported metrics still reflect the earlier lab behavior; do not treat them as results for the updated execution timing.
- Next: compile both Pine scripts; replay confirmed HTF transitions and the first 5m bar after arming; regenerate Phase 6 TRAIN results from the updated lab; then run the pre-registered 2026 holdout once without tuning on it; compare Pine alert/event timestamps, fill/stop/target prices, and order timing. If parity fails, correct and repeat on TRAIN before touching the holdout.


## Update 2026-12-17 (Curated broader TradingView/Pine/AI tutorial review)
- Added `TRADINGVIEW_AI_RESEARCH.md`, a transcript-based comparison of AI Pathways' three-hour system course, Michael Automates' strategy-building walkthrough, TC Trading's backtest tutorial, and The Art of Trading's repainting tutorial. It records what each source can teach, its limits, current QSS coverage, remaining gaps, and the recommended sequence.
- Main transferable lesson: build a deterministic, testable system around explicit rules, data checks, realistic costs, risk refusal, runtime verification, and monitoring. AI can help implement and inspect a hypothesis; it cannot supply evidence that the hypothesis has edge.
- The highest-priority disconnect remains the unverified TradingView runtime: both Pine scripts need compilation and replay; Pine/Python events, prices, timing, fills, stops, targets, expiry, and alerts need comparison before relying on backtest numbers. Current confirmed-HTF and arming-bar changes are still draft/uncompiled.
- Beginner-specific follow-up: the dashboard explains the broad idle state but does not diagnose all reasons a candidate was rejected (e.g. gap-size gate versus RVOL gate). Assess this in a novice comprehension review after the runtime gate; avoid adding panel detail blindly.
- Next sequence: finish compile/replay/parity on the frozen default, regenerate TRAIN, evaluate the sealed 2026 holdout once without tuning, verify symbol-specific sizing and alert snapshots, paper-forward, then do a novice usability review. Keep zone retest separate; Phase 7 evidence remains negative after costs.
- Research is curated, not exhaustive. Search results and promotional claims were not treated as evidence. Sources and transcript timecodes are in `TRADINGVIEW_AI_RESEARCH.md`.


## Source-audit correction 2026-12-17 (Strategy Tester copy)
- Static review found stale confidence/account labels in the current Pine scripts: the Strategy Tester exit option said “Validated Default,” its risk group said “$10k Funded Account,” and the indicator header comment called the C2a profile “Validated.”
- Changed these to “C2a research default” and “Example Account,” and corrected this handoff's current-file description to state Pine/Python parity is pending. These are wording-only changes; no strategy logic or sizing formulas changed.
- The code remains uncompiled and unverified in TradingView. Continue to describe this as a research draft until the compile, replay, parity, and execution gates pass.


## Strategy Tester leverage/cost audit — 2026-12-17
- Official TradingView declaration documentation states that `margin_long=0` / `margin_short=0` simulate effectively infinite leverage and can produce misleading results. The strategy declaration was using zero for both.
- Changed the Strategy Tester default to 100% margin (1:1), which is a conservative generic baseline; users may override it only to model the leverage available on the exact broker/account. Commission and slippage remain user-set in Strategy Properties because costs vary by instrument and broker, and both default to zero when unset.
- Added an on-chart reminder and expanded `START_HERE.md` to explain the example $10k initial capital, margin, fee/slippage settings, and simulated-fill limits.
- This changes the Strategy Tester’s default simulation constraints. It does not change the signal or exit rules, but can change which trades the simulator accepts. No compile, replay, or strategy results were run after the change. Recheck the tester after the runtime gate; do not compare its output with prior results until settings are matched.
- Source: [TradingView Pine declaration statements](https://www.tradingview.com/pine-script-docs/language/declaration-statements/) and [strategy concepts](https://www.tradingview.com/pine-script-docs/concepts/strategies/).


## Reclaim-mode entry/bracket mismatch — 2026-12-17
- Static audit of `qss_fvg_strategy.pine` found that 5m Reclaim Confirm computes `r_sl`, `r_tp1`, and `r_tp2` from `std_c` of the signal bar, then submits a market `strategy.entry()`. The strategy uses `process_orders_on_close=false`, so TradingView's broker emulator can first fill that order at the next bar's open. A gap can make the bracket distances differ from the actual simulated entry.
- Added an input tooltip and a `START_HERE.md` warning that this optional Strategy Tester mode is experimental; the passive-limit research default is not changed.
- Required before relying on reclaim-mode results: define the intended execution semantics, calculate/attach protective levels consistently with the actual fill, and replay/compare entry, stop, target, and same-bar behavior. Do not treat the tooltip as a fix or as validation.
- Reference: [TradingView strategy order timing](https://www.tradingview.com/pine-script-docs/concepts/strategies/#process_orders_on_close) documents that with `process_orders_on_close=false`, orders created at bar close can fill at the next bar's open.


## Strategy Tester minimum-size risk gate — 2026-12-17
- Static review found that the Strategy Tester risk-sizing path forced `min_lot` whenever the calculated size rounded below the broker minimum unless the user enabled a default-off skip option. This can make exposure exceed the displayed risk budget.
- Changed the default to skip undersized trades, added an input tooltip explaining why forcing the minimum can exceed budget, and made the dashboard's event row show `SKIP: below configured minimum size` when a detected setup is not submitted.
- `START_HERE.md` now explains this behavior. This changes which Strategy Tester trades are submitted; no signal rules changed. The UI and code remain uncompiled/unreplayed, and results have not been regenerated. Verify the skip behavior and align symbol-specific minimum/step settings before interpreting performance.


## Beginner idle-state diagnostic — 2026-12-17
- Added an idle-state explanation when the latest confirmed signal-timeframe RVOL is below the configured threshold: the dashboard shows the observed multiple and required multiple, and explicitly says a qualifying gap is also required.
- The message appears only when the volume filter is enabled and available data is below threshold; unavailable data retains its existing fail-closed warning. A prior TP/SL/expiry result remains visible rather than being replaced by the low-volume status.
- Updated `START_HERE.md` with the same wording. This is display/documentation only; setup eligibility and trade rules are unchanged. No compile/render/replay was run, so the longer dashboard text still needs visual-fit review.


## Strategy Tester sizing tooltips — 2026-12-17
- Added input explanations for risk percentage, fixed versus compounding equity base, contract multiplier, minimum lot, and lot increment in `qss_fvg_strategy.pine`.
- The tooltips state that risk percentage is a sizing budget rather than a maximum-loss guarantee and require symbol-specific broker contract/minimum/step verification. No calculations changed.
- Tooltips have not been checked in the TradingView UI and the script remains uncompiled.


## Strategy Tester rule-setting tooltips — 2026-12-17
- Added concise help to the signal, volume, entry, expiry, stop, target, exit-mode, overlap, history-display, and date-filter inputs in `qss_fvg_strategy.pine`.
- The text defines FVG/RVOL/ATR/R in context, notes which choices depart from the C2a research default, distinguishes display-only settings, and marks Reclaim Confirm as experimental.
- No input defaults or calculations changed. Pine compilation and visual review of tooltip truncation remain pending.


## Alert setup clarity — 2026-12-17
- Clarified in `START_HERE.md` that TradingView offers named event conditions and the `Any alert() function call` path. The latter carries the detailed dynamic messages for arm, fill, TP2/stop, expiry, and invalidation; enabling both paths for the same event can duplicate notifications.
- No alert code changed. The guide still requires recreating alert snapshots after relevant script/input/symbol/timeframe changes and testing alerts in replay/paper use.



## Wider-scope AI/TradingView workflow review — 2026-12-17
- Added a bounded review of Humbled Trader's *I Built an AI Trading System With Claude + TradingView* to `TRADINGVIEW_AI_RESEARCH.md`. TubeAlfred transcript access was unavailable for this follow-up, so the transcript was checked through a public-caption mirror; the note links both the original video and mirror and identifies that limitation.
- The workflow contributes a useful pattern: begin with a trader-defined setup, express it as explicit scanner conditions, then connect scanning, Pine simulation, broader Python checks, and notifications.
- The video's reported 14-trade single-stock result and later 30-day/32-stock example are provisional demonstrations. The presenter flags the first as limited and based on 100% equity per trade, and says broader testing was still in progress. The transcript does not provide a fully reproducible cost/slippage specification.
- Product implications: expose condition-level reasons; attach dataset, feed, dates, sample size, sizing and cost assumptions to every result; emphasize expectancy/drawdown/losing streaks beside win rate; distinguish detection, simulated fill, and broker execution.
- Current critical gate remains unchanged: Pine compile, TradingView replay, and bar-by-bar event/price parity with Python on matching data, followed by frozen holdout and novice comprehension review. No Pine edits or tests were made in this research update.



## Repeated-search / selection-bias note — 2026-12-17
- The project records many hundreds of variants across repeated strategy labs on 2024–2025 TRAIN. Some feature audits use Benjamini–Hochberg false-discovery control; an experiment-wide correction across all later variant searches is not documented in the handoff.
- Added a caveat and safeguard recommendations to `TRADINGVIEW_AI_RESEARCH.md`, with TradingView's strategy documentation and Bailey et al.'s *The Probability of Backtest Overfitting* as references.
- The existing frozen Phase 5 holdout is evidence only for its preregistered candidate set. Keep 2026 sealed for the later Phase 6–7 candidates until one exact candidate and its evaluation criteria are frozen. A top TRAIN cell is exploratory evidence, not proof.
- No strategy rules, results, or source code changed in this note.



## Static beginner-UX audit — 2026-12-17
- Read current `qss_fvg.pine` and `START_HERE.md` on `main`. Existing strengths include explicit pending/model-open states, next-condition guidance, risk-size estimate, volume diagnostics, glossary, standard-OHLC note, alert-versus-order disclaimer, and a banner that admits Pine/Python parity is pending.
- Main unverified comprehension gap: the idle dashboard reports that it is waiting for a confirmed gap and volume check, but does not show what the gap scan measured against the minimum or distinguish no pattern from a candidate failing gap size. A novice may not know whether the script is waiting, filtering, or malfunctioning.
- This is a static text/code review only; dashboard fit/rendering has not been checked in TradingView. Consider a compact “Why no setup?” diagnostic only if a first-use review confirms the confusion; do not add noise speculatively.
- Next product step after compile/replay and parity: have an unfamiliar user explain the armed/fill/stop/target/expiry/size/alert states without coaching; revise only observed comprehension failures. No Pine behavior changed.



## Backtest-to-paper execution case study — 2026-12-17
- Added Humbled Trader's *Claude + IBKR API: Complete AI Trading Bot Guide* to `TRADINGVIEW_AI_RESEARCH.md`. The creator's original video and a public transcript mirror are linked. TubeAlfred was not used for this follow-up transcript.
- Creator reports the API demonstration began in a paper account and later says bot results were “very meh” compared with the backtest; cited limited symbol/timeframe tests and discretionary execution decisions not fully specified as code. Treat this as a self-reported case study, not independent performance evidence.
- Added a four-gate QSS framework: research evidence -> Pine/Python parity -> TradingView simulated execution -> paper-forward alert/order reconciliation. Passing one stage does not establish the next.
- QSS Pine compile/replay/parity and paper-forward reconciliation remain unverified. The indicator remains a chart/alert tool; do not treat connectivity, a marker, a modeled fill, or Strategy Tester output as proof of a broker fill or edge.
- No Pine code or trade rules changed.



## Proposed novice-release gates — 2026-12-17
- `TRADINGVIEW_AI_RESEARCH.md` now contains a six-gate acceptance table: Pine compile/replay; Python/Pine parity; Strategy Tester assumptions; frozen evidence and variant registry; visual and novice comprehension; and paper-forward event reconciliation.
- All are explicitly marked against current evidence. Compile/replay and parity are pending; visual fit/usability and paper-forward reconciliation are not evidenced. Treat the scripts as research drafts until the relevant gates pass.
- This is a documentation/specification change. No code or results changed and no tests were run.



## Static Pine label correction — 2026-12-17
- Source review found both dashboard scripts exposed a configurable signal timeframe while hard-coding the risk/volume row labels to “1h.” Changed those display strings to use a timeframe label derived from `signal_tf`.
- The indicator already had the label helper; the Strategy Tester copy now uses the same display formatting. Signal rules, values, orders, and sizing calculations are unchanged.
- This is a static display correction only. Pine compilation and TradingView layout review are still required.



## Fill-bar exit timing question — 2026-12-17
- Static review of `qss_fvg.pine` found that the passive-entry fill bar checks for a same-bar stop, then moves to OPEN if that stop was not hit. The TP2 check is only in the later open-trade branch, so TP2 is not reported on the fill bar.
- OHLC does not resolve the order of the entry touch and target touch. Specify behavior for fill-bar stop, TP2-only, both stop and TP2, and entry/exit gaps; then make Python and Pine follow the same stated execution model.
- Do not call this a demonstrated backtest discrepancy yet; no parity run has been made. Static code review only.



## First-use chart orientation — 2026-12-17
- Added an introductory chart-reading section to `START_HERE.md` for people new to candlesticks and chart timeframes. It explains the axes, candle body/wicks, default 5m chart versus 1h signal, and QSS states from idle to modeled exit.
- Repeats that a setup, line touch, modeled fill, or alert is not a broker order, and recommends following one setup in replay/paper observation before creating alerts.
- Added the change and remaining novice-comprehension caveat to `TRADINGVIEW_AI_RESEARCH.md`. This is documentation only; no user study or TradingView layout review has occurred.



## Passive-limit better-fill parity question — 2026-12-17
- Static source comparison: the indicator models a limit crossed at the bar open at that better open price, then recalculates its stop/targets from the modeled fill. The Strategy Tester submits the passive limit at `eff_lim` with exits calculated from that requested price; the passive branch does not visibly rebase the bracket from the later average fill.
- TradingView's broker emulator can fill limit orders at the requested price or better, and price orders crossed across an opening gap can fill at the bar open. Linked official docs and line-level context are in `TRADINGVIEW_AI_RESEARCH.md`.
- Before parity can be claimed, select the planned-price or actual-fill bracket rule, align both implementations and sizing semantics, and replay long/short opening gaps. This is static analysis, not a measured mismatch or revised performance result.


### Python baseline comparison
- Follow-up source inspection confirmed `m5_mtf_c2a_lab.py` also records a passive opening-gap fill at the bar open, calculates risk distance from that fill, and derives targets from the fill price in `_resolve_trade()`. This makes the Strategy Tester bracket anchoring the distinct implementation; it remains a source-level difference until matching-bar replay quantifies its impact.


## Handoff accuracy update — 2026-12-17
- Updated the opening notes to reflect the connected GitHub workflow and the current cross-chat source-of-truth documents.
- Reframed the 55% win-rate target as unmet; replaced unqualified “undefeated” language with the scope and limits of the Phase 5 candidate result.
- Added the current code-level parity decisions and novice-release gate status above.



## Update 2026-12-17 (AI-assisted candidate search workflow)

- Reviewed AI Pathways' *How To Actually Find A Profitable Strategy With Claude* from its YouTube auto-caption transcript via a public transcript mirror. TubeAlfred returned insufficient credits, so it could not supply this transcript during this pass. Source, transcript limitation, and relevant sections are recorded in `TRADINGVIEW_AI_RESEARCH.md`.
- Transferable method: define market/timeframe/data and exact rules up front; log every candidate; use a sealed newer test window, realistic costs, and no-lookahead execution; then check a distinct stress era and nearby parameter/family consistency. For a portfolio, include correlation, sizing, leverage caps, and explicit shutoff conditions.
- The video's roughly 3% survival rate and displayed portfolio results are self-reported and not independently reproducible from the presented details. Filtering many candidates does not eliminate selection bias.
- QSS already has a TRAIN/HOLDOUT split, multi-market studies, and cost scenarios. Current priority remains fixing and verifying Pine/Python event and fill parity before scoring any new candidate or using later holdout evidence. Zone retest stays separate; its tested mechanical variants and fusions were negative after costs.



## Update 2026-12-17 (Price-action / ICT strategy research)

- Reviewed AI Pathways' *Claude Tested Over 25,000 ICT Strategies* using the video's YouTube auto-captions through a public transcript mirror; TubeAlfred could not return the transcript because the connected account had zero credits. The detailed source review and limits are in `TRADINGVIEW_AI_RESEARCH.md`.
- Transferable methods: parameterize subjective concepts (sweep, gap size, entry, stop, bias, session); use same-risk random baselines; account for searching many variants; test transfer to another instrument without retuning; and lock a final evaluation window.
- The video reports that a sweep/reversal plus one-minute FVG was the useful core in its NQ/ES sample, while several extra rules did not help. This is a separate research hypothesis from C2a's HTF FVG+RVOL and the pivot-zone retest module.
- The creator also acknowledges the result's key limitations: favorable rising holdout regime, highly tuned best configuration, and optimistic touch-limit fills that may miss winners while keeping stop-through losses. It is not independently verified and does not establish QSS performance.
- Do not add these rules to C2a or reopen the failed zone-retest rules based on this video. If explored later, use a distinct preregistered candidate after the current Pine compile/replay and Pine/Python parity gate; keep the sealed holdout untouched.



## Update 2026-12-17 (Strategy-family review and alert lifecycle)

- Reviewed AI Pathways' *Claude Tested Over 9,000 Trading Strategies* from YouTube auto-captions via Prepublish. The creator describes a 30-asset, 15-year, multi-filter research funnel with walk-forward splits, costs, multiple-search correction, bootstrap checks, and regime context, and reports that many good-looking in-sample candidates failed out of sample. These claims are self-reported, not independently reproduced; details and scope limits are in `TRADINGVIEW_AI_RESEARCH.md`.
- Added a seventh novice-release gate for alert lifecycle and the order boundary. Official TradingView docs say strategy alerts run a server-side snapshot, only notify for realtime broker-emulator fills, and require recreation after relevant changes. Pine strategies do not directly submit orders through TradingView integrated brokers or built-in paper trading.
- Expanded `START_HERE.md` to distinguish QSS/model event → TradingView notification → any separate automation → broker or paper acknowledgement. This prevents a simulated fill notification from being mistaken for a real fill.
- No Pine behavior or strategy rules changed. No tests or TradingView runs were performed; alert delivery and any end-to-end bridge remain unverified.



## Update 2026-12-17 (Cross-asset strategy-family study)

- Reviewed AI Pathways' *Claude Tested Over 9,000 Trading Strategies* from YouTube auto-captions via Prepublish and added the scope, reported validation methods, and evidence limitations to `TRADINGVIEW_AI_RESEARCH.md`.
- The creator reports a 30-asset, roughly 15-year study with walk-forward scoring, costs, a multiple-search correction, bootstrap trade-sequence stress, and regime context. He reports that 524 of 9,000+ configurations survived and that only 44% of strong in-sample results stayed strong out of sample. These numbers and the reported positive mean-reversion family average are not independently reproduced.
- Added the key interpretation: a broad family average or surviving configuration is not a ready-to-use trading product and does not validate QSS. Do not replace C2a with mean reversion based on this video.
- Updated `START_HERE.md` to explain that a Strategy Tester report represents the active chart symbol/feed and chart timeframe, not pooled multi-market performance; users must compare instruments separately under matching assumptions.
- No Pine signal logic changed; no tests or TradingView runs were performed.



## Update 2026-12-17 (Public TradingView model and selection-process review)

- Reviewed PineTester's study and code examples for eight open-source TradingView strategies. It compares hindsight-best parameter settings with settings selected on prior data and tested on subsequent windows. The full source review, model examples, methods, and limits are in `TRADINGVIEW_AI_RESEARCH.md`.
- The report describes a Hull/Kaufman/Supertrend cloud breakout and an RSI+EMA mean-reversion model among its examples. Across eight models on BTC/USDT 4h, PineTester reports hindsight-best settings averaging about +108%, but walk-forward selected settings averaging about +2%; five of eight lost and none beat same-period buy-and-hold. The report has only nine walk-forward windows and is vendor-authored, so treat this as a cautionary, single-market study rather than independent proof.
- Product lesson: show the result of a realistic selection process separately from the after-the-fact best cell; include the benchmark over the exact same dates, capital assumptions, and costs. QSS's current high-priority step remains Pine/Python parity; after that, freeze the candidate-selection protocol before any new holdout scoring. Do not tune Phase 6–7 against the sealed 2026 holdout.
- No Pine rules or results changed. No tests or TradingView runs were performed.



## Update 2026-12-17 (Large public Pine strategy screen)

- Reviewed CopyOrders' public screen of 600+ TradingView strategies. It reports 47,242 coin/timeframe runs across 13 Bybit spot coins, a zero-fee initial filter, then a 0.12% per-side long-only replay and per-cell credibility checks. Full methodology caveats and specific model examples are recorded in `TRADINGVIEW_AI_RESEARCH.md`.
- Key novice lesson: a strategy reported green on all 53 tested cells still cleared 0 quality cells because the sample was too small. A breakout model had positive after-fee cells on many intervals but its 5-minute slice was only 0/2; its 4-hour slice was 12/13. Do not extrapolate higher-timeframe crypto findings to QSS's 5m CFD/FX markets.
- The screen is a commercial desk's own code translation/replay, not independent replication, and reports long-only on one venue/window. Treat it as a structured catalog and UX evidence, not an endorsement or ready model.
- The QSS dashboard/research should keep sample count, costs, side tested, symbol/feed/timeframe, concentration, and out-of-sample status visible with any performance claim. The existing quality gate covers most of these; visibly label insufficient sample as inconclusive.
- No QSS signal rules or metrics changed. No tests or TradingView runs were performed.



## Update 2026-12-17 (Beginner explanation of backtest metrics)

- Expanded `START_HERE.md` to tell new users to read trade count, net profit after costs, profit factor, and drawdown together; win rate alone can mislead, and a small sample remains inconclusive even when every tested market ends green.
- This wording reflects the public-script screening lesson that positive cells can fail credibility checks on sample size and trade concentration.
- Documentation only; no code or performance figures changed, and no tests or TradingView runs were performed.



## Update 2026-12-17 (Public support/resistance and sweep model comparison)

- Examined three more strategy pages from CopyOrders' public Pine screen that resemble QSS concepts; the specific rules and numbers are recorded in `TRADINGVIEW_AI_RESEARCH.md`.
- A pivot support/resistance model bought near support on a pivot-low recross and sold near resistance on a pivot-high recross; its after-fee long-only median was approximately flat across 27 cells, 9/27 positive, and 1/27 passed its quality screen. A large EMA/sweep/BOS model had 3/31 positive cells and 1/31 passing; a simple RSI 30/70 long-only model had 31/67 positive but a negative median. Each is a different model; none is a direct reproduction of QSS zone retest.
- The audit's fee pass was long-only Bybit crypto. The sweep strategy page's code-derived exit summary includes undefined fields, which means the text report alone is insufficient to reproduce its execution logic exactly.
- Reinforces: do not merge a public “zone retest,” sweep, or SMC label into QSS based on its name or green cells. Keep the existing module separate, and when reporting results show the exact model, side, timeframe, costs, trade count, and sample limitations.
- No QSS signal rules or performance results changed. No tests or TradingView runs were performed.


## Update 2026-12-17 (TradingView publication quality review)

- Read TradingView's current official Strategy Publishing Rules and Script Publishing Rules and added a sourced summary to `TRADINGVIEW_AI_RESEARCH.md`.
- Captured external quality expectations relevant to QSS: realistic costs and capital use, no repaint/lookahead or misleading chart types, sample-size context (100 trades is a floor, not proof), transparent defaults and performance claims, self-contained newcomer instructions, and a clear purpose for every combined module.
- Clarified that publication moderation is not an endorsement of profitability. QSS remains a research draft; compile/replay, Pine/Python parity, realistic execution, novice comprehension, alert lifecycle, and paper-forward gates remain open.
- No Pine code, rules, or metrics changed. No TradingView compile, replay, or tests were performed.


## Update 2026-12-17 (Three-way fill and same-bar source audit)

- Re-read current qss_fvg.pine, qss_fvg_strategy.pine, and m5_mtf_c2a_lab.py on main; documented the two concrete source-level differences in TRADINGVIEW_AI_RESEARCH.md.
- Indicator and Python model better opening-gap fills and re-anchor the structural stop/targets to the modeled fill; the Strategy Tester pre-attaches stop/target orders at the requested limit price.
- Indicator/Python prioritize a pending limit touch over same-bar intrabar invalidation, then apply stop-first on the fill bar and defer target eligibility until the next bar. Strategy Tester instead uses a bar-wide invalidation check before representing the limit fill.
- Checked official TradingView guidance: calc_on_order_fills makes average fill available sooner but post-fill historical execution can inspect final OHLC and become misleading. Do not enable it as a casual fix; any use requires a carefully gated implementation and TradingView replay.
- These are source-level differences, not measured performance discrepancies. No Pine or Python behavior/results changed; no compile/replay/test was run.


## Update 2026-12-17 (Bar Magnifier plan constraint)

- Cross-checked TradingView's current Bar Magnifier guide: it uses lower-timeframe prices (30 seconds inside a 5-minute chart) for more granular historical fills, but is available on Premium and higher.
- The handoff records a Free plan, so validation cannot require Bar Magnifier. Keep a documented OHLC fill convention as the baseline; treat Bar Magnifier as an optional future comparison only.
- Bar Magnifier does not automatically solve bracket anchoring or establish live fills. No code/results changed and no TradingView test was run.


## Update 2026-12-17 (Idle gap-size diagnostic)

- Added up/down gap size measurements, in signal-timeframe ATR units, from the latest completed signal candle to the existing idle "Next condition" row in qss_fvg.pine.
- The line also displays the configured minimum and says candle-direction and volume filters still apply; it is a diagnostic snapshot, not a future signal.
- Updated START_HERE.md to explain the new message and its limits.
- No setup/entry/exit rule changed. Pine compilation, live rendering, text fit, and higher-timeframe behavior remain unverified; no tests or replay were run.


## Update 2026-12-17 (Quote-currency sizing audit)

- Compared both current Pine sizing formulas with TradingView's docs for syminfo.currency, syminfo.pointvalue, request.currency_rate(), and strategy.convert_to_account().
- Found the scripts used point value times stop distance without converting quote-currency risk into account currency. Added automatic symbol-currency-to-USD conversion to qss_fvg.pine; unavailable FX data now disables the indicator size estimate.
- Added Strategy Tester account-currency conversion before quantity sizing in qss_fvg_strategy.pine. Unavailable conversion now skips the candidate regardless of the below-minimum override. P&L/capital labels use the selected account currency.
- Clarified that the manual multiplier represents broker contract/lot units, not an FX rate. Updated START_HERE.md.
- Static source change only. No Pine compile, TradingView test/replay, or backtest was run. Broker point value, multiplier, and lot rules remain feed/broker-specific.


### Currency conversion edge case

- TradingView documents that syminfo.currency may be NONE for non-monetary datasets and that request.currency_rate(..., true) returns na when it cannot convert.
- Current sizing logic uses that missing value to disable indicator sizing; Strategy Tester sizing also requires a valid converted amount. Treat “unavailable” as no estimate, never as zero risk.
- This is a source/docs check only; TradingView compile and runtime behavior remain unverified.


## Update 2026-12-17 (Confirmed higher-timeframe zone data and next milestone)

- Static review found the zone module requested the current higher-timeframe pivot state and ATR with `lookahead_off`; these values can change while the source bar is forming and may differ after reload.
- Updated `zone_retest_module.pine` to return the previous completed source-timeframe bar's pivot values and ATR with `lookahead_on`, following TradingView's documented confirmed-HTF pattern. Added a clear runtime guard requiring the zone source timeframe to be higher than the chart timeframe.
- Updated `README_zone_retest_module.md` with the intentional timing, limitation, and novice-first workflow goals. Expanded `TRADINGVIEW_AI_RESEARCH.md` with the source audit, evidence boundaries, and a proposed sequence: compile/replay, execution parity, state-by-state novice UX, alert lifecycle, paper-forward reconciliation.
- TubeAlfred's broader tutorial search returned zero available credits and did not run. Existing video/model research remains in the research report; this latest audit used official TradingView documentation.
- No tests, Pine compile, chart replay, performance run, or user-comprehension review was run. The zone script remains a research draft; the HTF source change may shift historical signal timing, so future evaluation must record this revision.


## Update 2026-12-17 (Full idle setup-gate explanation)

- Static review found the C2a dashboard said direction also mattered but did not show whether the FVG middle candle had the required direction.
- Updated the existing idle “Next condition” row to report the latest confirmed up/down gap size versus minimum, middle-candle green/red check, and RVOL status (passes, below threshold, off, unavailable). The actual setup conditions, trade rules, and sizing were not changed.
- Updated `START_HERE.md` and `TRADINGVIEW_AI_RESEARCH.md`. This makes the current no-setup state more explainable; it is not a full history of rejected candidates or a signal improvement.
- Text fit, Pine compile, chart replay, and novice comprehension remain unverified. The next evidence-producing step is compile/render/replay on the intended 5m chart with 1h signal timeframe, followed by a novice walkthrough of idle, pending, fill, invalidation, expiry, stop, and target states. Do not widen the model or tune it during that review.


## Update 2026-12-17 (Document indicator same-bar price assumption)

- Added to `START_HERE.md` that historical OHLC bars do not reveal the true intrabar order of touches; the indicator model resolves stop/target on one bar by counting the stop first and does not credit a target on the fill bar.
- Recorded this distinction in `TRADINGVIEW_AI_RESEARCH.md`. It applies to the indicator state machine only; Strategy Tester and broker execution remain separate and unverified.
- No trade logic or results changed. No compile, replay, or tester parity check was run.


## Update 2026-12-17 (Pending setup invalidation made visible)

- Static comparison against the beginner spec found that a pending setup could be cancelled at a zone-edge or price-extension level, but the dashboard only described waiting for entry and expiry. Those pre-fill cancellation levels were not visible, and the displayed planned trade stop could be confused with cancellation.
- Updated the indicator dashboard to display both exact pre-fill cancellation prices in the pending “Next condition” message, preserve bars remaining for expiry, and label the separate planned stop “Stop if filled.” No setup, fill, invalidation, expiry, or exit logic changed.
- Updated `START_HERE.md` to explain the open-first and entry-touch-priority convention and distinguish pre-fill cancellation from the post-fill stop.
- This closes a source/document visibility gap only. Text fit, Pine compile, replay through cancellation/tie cases, and novice comprehension remain unverified.


## Update 2026-12-17 (Pine input-help completeness pass)

- A static scan found several indicator settings without explanations: minimum/maximum stop-distance clamping, pending-signal replacement, and display preferences. Added help to those and the remaining visual controls in both Pine scripts.
- Static source scan now finds help text on all 29 `input.*` declarations in `qss_fvg.pine` and all 34 in `qss_fvg_strategy.pine`. The new explanations distinguish signal-affecting risk/overlap settings from drawing-only controls and clarify that hiding the Strategy Tester TP1 line does not disable its partial exit.
- No defaults, signal rules, order logic, or results changed. Pine compilation and actual tooltip rendering/readability in TradingView remain unverified.


## Update 2026-12-17 (Exchange-prefixed symbol identity)

- The dashboard previously showed only `syminfo.ticker`, omitting the exchange/feed prefix. This made different TradingView data feeds for the same market harder for a novice to distinguish.
- Both Pine dashboards now show `syminfo.tickerid`; QSS indicator alert messages use the exchange and ticker, via `syminfo.tickerid` or TradingView placeholders. The quick-start guide explains that this identifies the chart dataset but does not validate its suitability.
- Official TradingView docs define `syminfo.ticker` as the symbol without the exchange prefix and `syminfo.tickerid` as the ticker identifier with the prefix and potentially other dataset modifiers. Alert placeholders `{{exchange}}:{{ticker}}` are supported. References: [chart information](https://www.tradingview.com/pine-script-docs/concepts/chart-information/) and [alert placeholders](https://www.tradingview.com/support/solutions/43000531021-how-to-use-a-variable-value-in-alert/).
- Display/message-only change. Exact feed support remains unverified; no compile, alert delivery check, or visual fit review was run.


## Update 2026-12-17 (Separate simulated evidence from live records)

- Broader review of strategy-verification models confirmed that a historical backtest, a platform-recorded live account, and an independent financial audit are different evidence types. A verified account proves what was recorded on that account for that period; it does not establish that a customer's setup/feed will match or predict future results. For example, Botsoto's seller page links broker-synced FX Blue records, but also states these are the seller's own accounts and that reported returns are gross of the software price and broker trading costs. Treat vendor claims as examples of disclosure, not independent proof of the strategy's portability.
- Removed the indicator panel's bare 33–36% win-rate figure. It now says “Historical simulation only; Pine/Python parity and live results unverified.” Detailed prior results remain in START_HERE and the research report with caveats.
- Renamed Strategy Tester dashboard rows to “Simulated trades” and “Simulated Net P&L” so hypothetical results are less easily mistaken for account performance.
- Sources: [backtested vs verified vs audited](https://www.darwinexzero.com/blog/backtested-verified-audited-trading-results) (platform-provider explainer; not an independent standard-setting source) and [Botsoto's linked track-record disclosure](https://botsoto.com/track-record) (seller-authored, figures shown there dated 2026-08-19, gross of several buyer costs).
- Display/documentation wording only. No trade logic or metrics changed. No Pine compile, render, Strategy Tester run, alert check, or forward-trade evidence was generated.


## Beginner practice workflow: Bar Replay — 2026-12-17

The first-use guide now gives a no-order walkthrough for rehearsing QSS states in TradingView Bar Replay. It tells a novice to use the intended 5m chart and exact exchange-prefixed feed; select a historical start; advance candle by candle; record dashboard state, entry/cancellation/stop/target/expiry levels, and each state transition; stop at the first terminal outcome; include no-setup and losing/cancelled cases; and return to the real-time chart when finished. A compact per-example observation table is included. The text distinguishes manual historical observation from live server-side alerts and paper/broker orders.

TradingView's [Bar Replay guide](https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/) says replay advances one step at a time, new server-side alerts cannot be created during replay, and Paper Trading/broker orders execute using real-time data. The walkthrough therefore avoids implying that replay can validate alert delivery or execute live/paper orders against historical candles. Replay availability and historical depth can vary by symbol, timeframe, and plan; use only the data TradingView makes available for the selected chart.

This improves instruction, not the signal or evidence. No Pine compile, chart replay, order simulation, test, or user-comprehension review was run. The next concrete quality gate is a supervised first-use comprehension/replay review after Pine compile/render and fill/event rules have been reconciled.


## Beginner cost/fill assumptions — 2026-12-17

Static inspection found `qss_fvg_strategy.pine` does not declare commission or slippage, so the Strategy Tester starts at zero for both until the user configures them under Properties. Its dashboard previously said only “Set fees/slippage”; it now explicitly says those costs default to zero. `START_HERE.md` now asks the beginner to record capital/currency/margin, commission/slippage, limit-fill mode, execution delay, and standard OHLC assumptions before interpreting a result. TradingView's [Broker Emulator guide](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/) documents these controls and their effect on simulated fills.

This does not select correct broker costs or guarantee realistic fills. Costs are symbol-, venue-, order-, and size-dependent, and settings remain unverified until viewed in TradingView. No compile, chart render, Strategy Tester run, or fill comparison was performed. Next: runtime-check the dashboard fit and match a few controlled bar sequences against the documented Python/indicator contract after the common fill rules are frozen.


## Reproducible Strategy Tester records — 2026-12-17

Added BACKTEST_RUN_TEMPLATE.md, based on the AI-assisted TradingView tutorial workflow and QSS's cross-chat handoff need. It records exact source revision, symbol/feed, chart and signal timeframes, tested dates, inputs, Strategy Properties, fills/cost assumptions, trade list, report metrics, per-market results, parity, unknown evidence, and a skeptical review outcome. It avoids requiring screenshots when values can be transcribed and warns against committing sensitive account data. START_HERE.md links it for each future Strategy Tester run.

The referenced [TraSignal tutorial](https://www.youtube.com/watch?v=ExMAvhWmvms) was discovered through its indexed companion page, not directly consumed in full; use it only as process inspiration. Its workflow reinforces the distinction between a compiling strategy and an evidence-backed result. No TradingView run or test was performed for this update.


## First-use guide sequencing — 2026-12-17

A static read of `START_HERE.md` found its first-use paragraph directed readers to Bar Replay before the guide explained how to install `qss_fvg.pine` on a chart. Reordered the sections so chart setup comes before the replay walkthrough, and clarified that the user should complete setup, rehearse first, and only then create alerts. This removes a novice dead-end without changing the signal or test behavior.

No chart/UI test or novice walkthrough was run. Verify the page flow with a first-time reader when the runtime review is available.


## Candidate-search history in run records — 2026-12-17

Updated `BACKTEST_RUN_TEMPLATE.md` to capture candidate/family ID, number of variants explored, selection method, when and where the rule set was frozen, the role of the evaluation period, and whether that period or its outcomes influenced earlier design. This addresses a known QSS multiple-search risk: a well-documented final backtest can still be selected from many attempts or use previously viewed holdout data. See `TRADINGVIEW_AI_RESEARCH.md` → “Follow-up source audit: selection bias across repeated strategy searches” and the new run-record refinement.

This addition cannot retroactively unseal/reseal data or correct prior selection bias. Mark unknown exposure honestly; do not describe Phase 5 or later candidate evaluations as untouched without candidate-specific evidence. No tests or new performance runs were performed.


## First-session quick path — 2026-12-17

The 3,355-word START_HERE reference had no short route at the top for a beginner who just wanted to put the indicator on a chart and learn the basic states. Added a five-step first-session summary: pick the exact exchange/feed, use the intended 5m standard-candle chart, load the indicator with defaults, interpret the top-level dashboard states, then practice in no-order Bar Replay before alerts. It points chart novices to the chart-literacy section and sends readers to the full reference for detail.

This reduces the first-use reading burden; it is not evidence that an actual novice understands the terminology or interface. A comprehension review and runtime chart inspection remain outstanding.


## Beginner state-flow diagram — 2026-12-17

Added a compact Mermaid map to `START_HERE.md` connecting no setup → waiting → modeled fill → model exit, with cancellation/expiry returning to no setup. The modeled-fill node explicitly says it is not a broker order. The diagram is labeled as a simplified map and points to the detailed OHLC/cancellation explanation so it does not replace the exact rules.

This is a documentation visualization. Its rendered appearance and novice comprehension have not been checked in the target interface; no Pine/runtime test was run.


## Split beginner quick start from full reference — 2026-12-17

Static review found `START_HERE.md` had grown to roughly 3,575 words, so the quick route and the technical reference competed for the same first-use page. Created `QSS_REFERENCE.md` to preserve the full explanations, limitations, glossary, sizing, alerts, Strategy Tester guidance, and learning links. Replaced `START_HERE.md` with a concise first-session path, dashboard-state explanation, simplified flow diagram, top safety/evidence limits, and links into the detailed reference and run-record template.

This reduces first-use reading load while preserving the deep documentation. Static fetch confirms both files exist; internal links and the Mermaid rendering should still be checked in GitHub/TradingView, and novice comprehension is untested. No Pine/runtime test was performed.
