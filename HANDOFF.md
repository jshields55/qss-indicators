# QSS Algo: Handoff for any AI agent

Last updated: 2026-12-15 by Claude (chat). Read this file first, then PROGRESS.md and `git log -n 10`.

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
- `qss_backtest.py`: Python port of both models plus trade builder and stats. `vix_flags()` builds a daily-VIX approximation (prior day's Cboe close, 10-day average, 3-day change; no look-ahead).
- `diag.py`: win rate vs target size compared with random entries using the same stops.
- `session_test.py`: first-2-hours NY (9:30-11:30 ET) / Asia (19:00-21:00 ET) windows and RVOL filters. Pooled over US30, SPX500, NAS100, XAUUSD.
- `confl.py`: Refined signals confirmed by an Ultimate setup within 6 or 12 bars (US30, SPX500).
- `vix_test.py`: VIX on/off, six markets. Final baseline.
- Scripts read short names (`data_us30.csv`, `data_spx.csv`, `data_nas.csv`, `data_dax.csv`, `data_xau.csv`, `data_xag.csv`, `data_vix.csv`). These are symlinks into `data/` (gitignored). Recreate with `ln -sf data/<long name> data_<short>.csv`.
- Assumptions: Dukascopy bid prices, entry at signal-bar close, script's own SL, TP1 1.5R, TP2 2.5R, SL assumed first if SL and a target hit in the same bar, no spread/slippage/commission, 30m trend uses last completed 30m bar, VWAP resets 17:00 ET. The Python port has NOT been compared bar-by-bar with TradingView.

## 5. Environment and data
- Python: `python3 -m venv .venv && source .venv/bin/activate && pip install pandas numpy`
- 5m data, 2024-01-01 to 2026-12-14, from `npx dukascopy-node -i <id> -from 2024-01-01 -to 2026-12-14 -t m5 -f csv -v -dir ./data` with ids `usa30idxusd`, `usa500idxusd`, `usatechidxusd`, `deuidxeur`, `xauusd`, `xagusd`, `usdjpy`, `gbpusd`, `btcusd`. The `-v` flag adds volume.
- VIX daily: `curl -L -o data/vix_daily.csv https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv`
- BTCUSD, USDJPY and GBPUSD data exist but have NOT been tested.

## 6. Results so far (break-even win rate with zero edge is 40.0% at 1.5R and 28.6% at 2.5R)
- US30 alone: Refined 40.5% / 28.5%; Ultimate 40.1% / 30.1%; random entries with the same stops 40.2% / 28.4%.
- Six markets pooled (US30, SPX500, NAS100, DAX, XAUUSD, XAGUSD), VIX off: Refined 40.3% / 28.9% (11,766 trades); Ultimate 39.8% / 29.1% (7,645).
- With daily VIX: Refined 40.4% / 29.0%; Ultimate 39.6% / 29.1%. Ultimate with VIX on is almost all longs (4,245 long vs 118 short).
- First 2h NY/Asia + RVOL >= 1.5 + VIX: Refined 40.0% / 28.0%; Ultimate 38.3% / 28.4%.
- Refined confirmed by Ultimate (US30, SPX500): about 40% / 29%.
- Per market at 1.5R (Refined, VIX off): NAS100 42.7%, DAX 41.1%, XAUUSD 41.5%, US30 40.5%, SPX500 39.4%, XAGUSD 37.5%. All within about 2 standard errors of 40%.
- Win rate at every target size from 0.5R to 3R is within about 1 point of random.
- Conclusion: across about 11,800 signals, neither script beats random entries at a 2 ATR stop, and the filters (session, volume, VIX, confluence) did not create an edge. A 55% win rate at 1:2 would mean about +0.65R per trade, far above anything seen; treat any backtest that easily shows it as suspect.

## 7. Next steps
1. Make scripts take data paths as arguments (remove the symlink dependence).
2. Split data: build/tune on 2024-2025, hold out 2026 until the end. Log every variant tried and report n and standard errors (multiple-testing risk).
3. Feature audit: for each score component, measure forward movement (signed, in ATR units, over several horizons) and bucketed hit rates; drop components that do not predict.
4. Test entries and exits: golden zone pullback (limit) entries (zone = entry +/- 0.3R), stop 1 to 3 ATR, target grid, partials and break-even, time stops.
5. Add spread/slippage per instrument and next-bar-open entries.
6. Test BTCUSD, USDJPY, GBPUSD.
7. Merge surviving pieces into one Pine script; verify signals on TradingView against the Python port on specific bars.
8. Realistic success criterion: expectancy of at least +0.1R after costs on the 2026 holdout across several instruments. The 55% at 1:2 target is the user's aspiration.

## 8. Rules for agents
- Do not change the golden zone drawing logic unless the user asks.
- Do not tune on the 2026 holdout.
- Update PROGRESS.md and this file at the end of every session; commit and push (or ask the user to).
- A private project page called "Trading Indicator Project: Combine, Stress Test & Ship" exists in the user's Notion with the full results history.
