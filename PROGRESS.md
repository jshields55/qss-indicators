# QSS Algo — Progress & Handoff

**Repo:** https://github.com/jshields55/qss-indicators  
**Local workspace:** `/Users/jayshields/qss-algo`

> **Workflow:** Before switching between Claude and Antigravity, update **Current State** and **Next Steps** below, commit, and `git push`. When picking up in the other tool, pull latest and read this file + `git log -n 5`.

---

## Current Files

- `qss_ultimate.pine` — TradingView Pine Script v6 (`Quant-Scored Scalper [Ultimate]`).
- `qss_refined.pine` — TradingView Pine Script v6 (`Quant-Scored Scalper [Refined Manual Edge]`).
- `qss_backtest.py` — Python backtest porting both Refined and Ultimate logic onto Dukascopy 5m CSVs.
- `diag.py` — Win-rate diagnostic comparing Refined and Ultimate against a random-entry control with matched stop geometry.
- `data/` *(gitignored)* — Dukascopy 5m CSVs (`2024-01-01` to `2026-12-14` for `btcusd`, `deuidxeur`, `gbpusd`, `usa30idxusd`, `usa500idxusd`, `usatechidxusd`, `usdjpy`, `xagusd`, `xauusd`) plus `vix_daily.csv`.

---

## Current State

- Pine indicators (`qss_ultimate.pine`, `qss_refined.pine`) and Python backtest/diagnostic scripts (`qss_backtest.py`, `diag.py`) are in place.
- `qss_backtest.py` currently runs with the VIX filter OFF, bid prices only (no spread/slippage/commission), entry on signal-bar close, and conservative intra-bar SL-first tie-breaking.
- `data/vix_daily.csv` is present locally alongside the 5m instrument CSVs (not yet wired into `qss_backtest.py`).
- `diag.py` currently points to `"data_us30.csv"` (update to a path under `data/`, e.g. `data/usa30idxusd-m5-bid-2024-01-01-2026-12-14.csv`, when running).

---

## Next Steps

- [ ] Run baseline backtests across the datasets in `data/` and record benchmark metrics here.
- [ ] Wire `data/vix_daily.csv` into `qss_backtest.py` to test the VIX regime filter.
- [ ] Update `diag.py` input path to use `data/usa30idxusd-m5-bid-2024-01-01-2026-12-14.csv` (or take a CLI argument).
- [ ] Evaluate spread/slippage and next-bar-open entry sensitivity.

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
