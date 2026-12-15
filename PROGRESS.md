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
