# QSS Algo: Handoff for any AI agent

Last updated: 2026-12-15 by Antigravity swarm. Read this file first, then PROGRESS.md and `git log -n 10`.

## 1. Who and how to work with them
- The user trades TradingView indicators on a Mac (zsh, Homebrew, Terminal). TradingView is on the free plan.
- They want short answers and exact copy-paste Terminal commands. Ask which folder a file is in before assuming. Do not give long multi-step explanations; they get frustrated with complexity.
- They want honest feedback. Do not promise results. Flag overfitting and noise.
- Chat-based Claude cannot access GitHub (write), Terminal or the Mac. It can only read files the user uploads, and read this repo when it is public. Agents with terminal access (for example Antigravity) should do the git work.

## 2. Goal
Combine two TradingView Pine v6 indicators into one finished, sophisticated indicator that works for inexperienced traders.
Targets: backtested win rate of at least 55% with risk-to-reward of at least 1:2 (ideally 1:2.5) across several instruments, validated on data the model was not tuned on. The golden zone drawing logic is considered good and must not be edited.
How they trade: 5m chart (sometimes 15m), mainly the first 2 hours of the New York and Asia sessions, check that volume supports the signal and that the VIX is not spiking.
Instruments: US30, NAS100, SPX500, DAX, XAUUSD, XAGUSD, USDJPY, GBPUSD, BTCUSD.

## 3. The two scripts (repo root)
- `qss_ultimate.pine`: original. Additive score; signal when score >= 10. Long max 13.5 (has a squeeze-fire bonus), short max is exactly 10.0 (no short squeeze term), so shorts need every factor and no VIX penalty. SL = lower of (close - 2 ATR) and EMA20 with NO cap on stop distance, so the stop, zone height and targets blow out when price is far from EMA20 (likely cause of the NAS100/US30 golden zone distortion). Not bar-confirmed; setups are built on the first tick of a new bar.
- `qss_refined.pine`: newer. Normalized 0-1 scores (trend, momentum, volume, regime, risk) with weights, dynamic thresholds, quality filters, cooldown, same-side lockout until SL or TP2 is touched, stop cap (min 0.6 / max 2.8 ATR). Stops are always 2 to 2.8 ATR, so TP1 (1.5R) and TP2 (2.5R) sit roughly 3 to 7 ATR away.
- Neither has a session filter or position sizing. Volume on index/metal/FX CFDs is tick volume. VWAP resets daily.

## 4. Backtest harness (repo root)
- `qss_backtest.py`: Python port of both models, trade builder, stats, central dataset resolver (`DATASETS` mapping all 9 markets + `vix_daily.csv`), zero-lookahead `resample_ohlcv(df, rule="15min")` (`label="left", closed="left"`, `--tf {5min,15min}` CLI flag), and strict `split_train_holdout`/`select_split` helpers (`TRAIN` = `2024-01-01`..`2025-12-31` UTC, `HOLDOUT` = `2026-01-01+` UTC). `vix_flags()` builds a daily-VIX approximation (prior day's Cboe close, 10-day average, 3-day change; no look-ahead). Fixed `atr_s`/`rng` `clip(lower=0.01)` bug to `EPS = 1e-9` for FX/low-price pairs (`GBPUSD` median 5m ATR `0.000387`).
- `diag.py`, `vix_test.py`, `session_test.py`, `confl.py`: all updated to accept `--data-dir`, `--markets`, `--split` (default `train`), removing the `data_*.csv` symlink dependency.
- `feature_audit.py`: evaluates every individual signal/score component and filter on 5m across all 9 markets strictly on TRAIN (`2024-2025`), using Newey-West HAC t-stats, sequential 2.0 ATR SL trade win rates, and BH FDR control.
- `entry_exit_lab.py`: tests 198 entry/exit/filter variants on 5m across all 9 markets strictly on TRAIN (`2024-2025`) with realistic 1x and 2x per-instrument spread/slippage, Golden Zone pullback limits (zero intra-bar look-ahead), stop/target grids, partials+BE, time stops, and matched random controls.
- `tf_mr_audit.py`: evaluates 15m QSS features/filters, 24 pullback-in-trend variants (5m & 15m), and 40 mean-reversion/fade variants (5m & 15m) across all 9 markets strictly on TRAIN (`2024-2025`) with matched random controls, Newey-West HAC t-stats, and BH FDR control.
- `pivot_lab.py`: tests 748 variants across all 9 markets (`6,732` runs) strictly on TRAIN (`2024-2025`): 15m QSS (`Q15_`, 74 variants), pullback-in-trend (`PB_`, 216 variants), and mean-reversion/fade (`MR_`, 390 variants) plus matched controls with 1x/2x spread/slippage.
- Assumptions: Dukascopy bid prices, `htf_trend` uses last completed 30m bar (`shift(1)`), VWAP resets 17:00 ET, conservative SL-first intra-bar tie-breaking. The Python port has NOT yet been diffed bar-by-bar against TradingView (`qss_ultimate.pine` uses `barstate.isnew` tick rather than bar close).

## 5. Environment and data
- Python: `python3 -m venv .venv && source .venv/bin/activate && pip install pandas numpy`
- 5m data, 2024-01-01 to 2026-12-14, from `npx dukascopy-node -i <id> -from 2024-01-01 -to 2026-12-14 -t m5 -f csv -v -dir ./data` with ids `usa30idxusd`, `usa500idxusd`, `usatechidxusd`, `deuidxeur`, `xauusd`, `xagusd`, `usdjpy`, `gbpusd`, `btcusd`. The `-v` flag adds volume.
- VIX daily: `curl -L -o data/vix_daily.csv https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv`
- All 9 markets are now wired into `qss_backtest.py` and tested on TRAIN (`2024-01-01`..`2025-12-31`). The `2026-01-01+` holdout remains untouched.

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
- **Conclusion**: Across **946 total variants** (`entry_exit_lab.py` 198 + `pivot_lab.py` 748) and 5m/15m feature audits (`>1.34M` 5m bars, `>446k` 15m bars) on 2024-2025 TRAIN, **no variant of QSS Refined, QSS Ultimate, pullback-in-trend, or mean-reversion/fade on 5m or 15m achieves a deployable net edge after realistic spread/slippage**, nor reaches `+0.10 R` net (let alone 55% at 1:2R). **The 2026 holdout remains strictly untouched.** Building a positive-expectancy system requires pivoting to an uncorrelated signal family or higher timeframe (`1h`/`4h` swing structure where spread/ATR `< 0.05 ATR`, or order-flow/session-breakout features outside QSS).

## 7. Next steps
1. ~~Make scripts take data paths as arguments (remove the symlink dependence).~~ (Done)
2. ~~Split data: build/tune on 2024-2025, hold out 2026 until the end. Log every variant tried and report n and standard errors (multiple-testing risk).~~ (Done; 2026 holdout strictly untouched)
3. ~~Feature audit: for each score component, measure forward movement (signed, in ATR units, over several horizons) and bucketed hit rates; drop components that do not predict.~~ (Done on 5m & 15m)
4. ~~Test entries and exits: golden zone pullback (limit) entries, stop 1 to 3 ATR, target grid, partials and break-even, time stops.~~ (Done across 946 variants)
5. ~~Add spread/slippage per instrument and next-bar-open entries.~~ (Done)
6. ~~Test BTCUSD, USDJPY, GBPUSD.~~ (Done)
7. ~~Test 15m QSS, pullback-in-trend, and mean-reversion/fade variants on 5m & 15m.~~ (Done; `0 / 748` clear 2x costs or `+0.10 R` net)
8. Do NOT burn the 2026 holdout on marginal `+0.02-0.03 R` noise. Before any Pine merge/TradingView diff, research an uncorrelated signal family / higher timeframe (`1h`/`4h` where spread/ATR `< 0.05 ATR`) on TRAIN (`2024-2025`) with realistic costs.
9. Only evaluate the `2026-01-01+` holdout once a candidate clears `+0.1R` net after costs across multiple instruments on TRAIN.

## 8. Rules for agents
- Do not change the golden zone drawing logic unless the user asks.
- Do not tune on the 2026 holdout.
- Update PROGRESS.md and this file at the end of every session; commit and push (or ask the user to).
- A private project page called "Trading Indicator Project: Combine, Stress Test & Ship" exists in the user's Notion with the full results history.
