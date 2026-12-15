# QSS Algo — Progress & Handoff

**Repo:** https://github.com/jshields55/qss-indicators  
**Local workspace:** `/Users/jayshields/qss-algo`

> **Workflow:** Before switching between Claude and Antigravity, update **Current State** and **Next Steps** below, commit, and `git push`. When picking up in the other tool, pull latest and read this file + `git log -n 5`.

---

## Current Files

- `qss_ultimate.pine` — TradingView Pine Script v6 (`Quant-Scored Scalper [Ultimate]`).
- `qss_refined.pine` — TradingView Pine Script v6 (`Quant-Scored Scalper [Refined Manual Edge]`).
- `qss_backtest.py` — Python backtest porting Refined and Ultimate logic onto Dukascopy 5m CSVs, with central `DATASETS`/`resolve_markets`/`resolve_vix` mapping (all 9 instruments + `vix_daily.csv`), strict `split_train_holdout`/`select_split` (`TRAIN` 2024-2025, `HOLDOUT` 2026+), and `EPS = 1e-9` ATR/range floor for FX.
- `diag.py`, `vix_test.py`, `session_test.py`, `confl.py` — Diagnostic, VIX, session/RVOL, and confluence test scripts with `--data-dir`, `--markets`, `--split` CLI flags (default `train`).
- `feature_audit.py` — Component-by-component signal and filter audit across all 9 markets on TRAIN (`2024-2025`) with Newey-West HAC t-stats, sequential trade win rates, and BH FDR control.
- `entry_exit_lab.py` — 198-variant entry/exit/filter lab on TRAIN (`2024-2025`) across all 9 markets with next-bar-open, Golden Zone limit entries, stop/target grids, partials+BE, time stops, matched random controls, and 1x/2x spread/slippage.
- `data/` *(gitignored)* — Dukascopy 5m CSVs (`2024-01-01` to `2026-12-14` for `btcusd`, `deuidxeur`, `gbpusd`, `usa30idxusd`, `usa500idxusd`, `usatechidxusd`, `usdjpy`, `xagusd`, `xauusd`) plus `vix_daily.csv`.

---

## Current State

- `.venv/` created with `pandas` and `numpy` (gitignored).
- Symlink dependency removed across all scripts; `qss_backtest.py` resolves all 9 markets + VIX directly under `data/` and enforces strict `TRAIN` (`2024-01-01`..`2025-12-31` UTC) vs `HOLDOUT` (`2026-01-01+` UTC) isolation.
- Fixed FX `clip(lower=0.01)` bug on `atr_s` and `rng` (`EPS = 1e-9`), enabling accurate `GBPUSD` and `USDJPY` evaluation.
- Completed 3 untested markets baseline on TRAIN, full 9-market `feature_audit.py` on TRAIN, and 198-variant `entry_exit_lab.py` on TRAIN (all verified independently). **2026 holdout remains untouched.**

---

## Next Steps

- [x] Remove `data_*.csv` symlink dependence and add CLI args (`--data-dir`, `--markets`, `--split`).
- [x] Add strict 2024-2025 TRAIN / 2026+ HOLDOUT split and fix FX ATR/range clipping bug.
- [x] Run baseline on TRAIN for `BTCUSD`, `USDJPY`, `GBPUSD`.
- [x] Complete 9-market component audit (`feature_audit.py`) and 198-variant entry/exit + cost test (`entry_exit_lab.py`) on TRAIN.
- [ ] Research new alpha hypotheses on TRAIN (e.g. fading 5m breakout mean reversion or higher-timeframe structure) since current QSS triggers show zero deployable edge after costs.
- [ ] Keep 2026 holdout untouched until a candidate achieves >= +0.1R net after costs across multiple instruments on TRAIN.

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
