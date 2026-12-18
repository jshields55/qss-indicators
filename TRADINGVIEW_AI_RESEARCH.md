# TradingView, Pine Script, and AI strategy research

Updated: 2026-12-17  
Purpose: identify what is still missing before QSS can be a dependable learning and decision-support tool for a novice. This is a curated review of selected videos and transcripts, not a claim to have reviewed every trading tutorial or verified any creator's performance.

## Sources reviewed

| Video | Transcript sections used | What it contributes | Limits |
|---|---|---|---|
| [AI Pathways — How To Actually Build an AI Trading Bot With Claude (3 Hour Course)](https://www.youtube.com/watch?v=gJLKVsIqiTE) | ~6:13–6:55 (data/rule checks and risk veto); ~14:44 (cost/slippage assumptions); ~35:28 (drawdown); ~37:39 (fees) | Treat the bot as a system with distinct data checks, deterministic rules, tests, risk checks, execution, and monitoring. Explicitly model costs and define when the system should refuse an order. | Architecture and automation instruction is not evidence of a profitable trading rule. Course performance examples are not independently verified. |
| [Michael Automates — All Steps to Creating a GREAT Trading Strategy with AI](https://www.youtube.com/watch?v=PIc8yzBm4yo) | ~1:13–2:40 (state expectations and desired chart behavior); ~5:16–5:35 (inspect the indicator rather than ask AI to invent an edge); ~22:26 (try the unchanged idea on other coins); ~24:55 (check repainting) | Start from a human-defined hypothesis, translate it into explicit rules, inspect its chart behavior, and make controlled iterations. | Manually choosing examples and changing exits after looking at trades can overfit. Several correlated crypto symbols are not a locked holdout. The video’s return claims are not independent evidence. |
| [TC Trading — How to Backtest a Trading Strategy on TradingView (Avoid Fake Results)](https://www.youtube.com/watch?v=iEhxmkYdmjw) | ~13:31–13:49 (commission, slippage, execution assumptions); ~16:11 (curve fitting and repainting); ~18:49–19:19 (historical/realtime difference) | A backtest needs costs and plausible execution assumptions; suspiciously strong results call for curve-fit and repaint audits. | The tutorial demonstrates platform workflow. A creator's selected result is not a substitute for our own controlled validation. |
| [The Art of Trading — The only video about REPAINTING in Pine Script you need to see](https://www.youtube.com/watch?v=3c4SpLElJBQ) | ~4:17 (wait for a confirmed signal); ~15:04 and ~23:07 (higher-timeframe lookahead handling); ~24:41–26:40 (lookahead bias and historical OHLC bar simulation) | Define signal confirmation timing and test historical and realtime behavior separately. Historical chart output can conceal future leakage or intrabar ambiguity. | General tutorial; it does not establish that the current QSS scripts compile or behave correctly. |
| [AI Pathways — How To Actually Find A Profitable Strategy With Claude](https://www.youtube.com/watch?v=Fb7G5SNpaes) | Search result only; transcript unavailable in this review | Candidate for a later source review. | Not counted as consumed evidence. |

TubeAlfred returned auto-caption transcripts for the first four videos. Timecodes above point to the relevant portions; captions can contain recognition errors. We searched more broadly for Pine backtesting, walk-forward analysis, repainting, alerts, and AI strategy creation. Results with titles such as “profitable,” “best,” or “god mode” are discovery leads, not proof of edge.

## What QSS already has

- A deterministic, stated C2a hypothesis and a separate five-minute zone-retest research module.
- Historical research across multiple markets, explicit 1x/2x cost modeling in the Python labs, and a train/holdout discipline. The zone-retest work remains a failed standalone mechanical candidate after costs; it should remain a separate study scaffold.
- A beginner-oriented chart dashboard and `START_HERE.md` that distinguish setup, waiting, modeled fill, alerts, and broker orders; explain terminology and sizing assumptions; and disclose the low hit rate and evidence limits.
- An explicit confirmed-higher-timeframe draft and a correction to the Python arming-bar eligibility. These changes still have not passed TradingView compilation, replay, or event-by-event parity.

## The remaining disconnect

The research process is more mature than the TradingView runtime and first-use experience. A novice-facing tool cannot rely on a plausible backtest or readable dashboard while its actual script behavior is unverified. The next gaps are:

1. **Runtime truth:** compile both Pine scripts; replay confirmed higher-timeframe boundaries, setup arming, fills, expiry, invalidation, same-bar stop/target ambiguity, and alerts. Compare Pine and Python event timestamps and prices on identical symbol/feed data.
2. **Execution realism:** verify Strategy Tester order settings, commission/slippage, gap handling, chart type, broker contract value, account currency, lot minimum, and size increments. Display risk as an estimate with assumptions; do not imply a hard loss cap.
3. **Evidence quality:** keep the candidate and parameter set frozen before opening the 2026 holdout. Report sample count, expectancy after costs, drawdown, frequency, market/year consistency, and comparison controls. A cross-asset check is useful, but not a replacement for untouched time-based validation.
4. **Beginner comprehension:** test whether a first-time chart user can explain what the indicator is waiting for, what cancels a setup, what each line means, and whether an alert is an order. The current idle message says it is waiting for a confirmed gap and volume check, but does not diagnose every rejection reason (for example, gap size versus volume threshold). Decide whether more diagnostic detail helps without making the panel unreadable.
5. **Operational safety:** verify alert creation and snapshot behavior after settings changes; paper-forward the exact frozen configuration; document pause conditions and reconciliation steps before discussing automation. Keep broker credentials and order placement outside the AI/code workflow.

## Recommended sequence

1. Finish the current technical gate on the frozen default: compile, replay, Pine/Python event and price parity, then regenerate TRAIN metrics. Preserve the 2026 holdout until the rule, code, costs, and candidate are frozen.
2. Run the pre-registered holdout once; record the result even if it fails. Do not retune against it.
3. Check symbol-specific sizing and alert setup, then paper-forward the exact script/profile.
4. Run a small novice usability review against `START_HERE.md` and the dashboard. Fix comprehension failures without changing the trading rule.
5. Only after these gates, decide whether to conduct another separately registered strategy experiment. Keep zone-retest separate unless new evidence justifies a new experiment.

High quality here means the script's signals, fills, risk display, and alerts agree with their documented behavior and a beginner can understand their limits. Popularity or claimed profits in tutorial videos do not establish that standard.


## Follow-up source audit: Strategy Tester leverage and costs

A static review after the tutorial comparison found that `qss_fvg_strategy.pine` had `margin_long=0` and `margin_short=0`. TradingView's current declaration documentation says zero margin simulates effectively infinite leverage and can make results misleading. The draft now defaults to 100% margin (1:1) and displays a reminder to set fees and slippage in Strategy Properties. `START_HERE.md` explains those assumptions.

This is a safer generic simulation default, not a broker-specific leverage recommendation. Users must change it to match the actual account only after understanding the implications. TradingView commission and slippage remain zero unless set in Properties. This edit can change accepted orders and Strategy Tester results; no new results have been generated, and the scripts still need compile/replay and parity checks.

Reference: [TradingView Pine declaration statements](https://www.tradingview.com/pine-script-docs/language/declaration-statements/) documents the zero-margin and commission/slippage behavior.


## Follow-up source audit: reclaim-mode bracket timing

The Strategy Tester’s optional `5m Reclaim Confirm` branch calculates stop and target prices from the signal bar’s close, then submits a market entry. The script has `process_orders_on_close=false`; TradingView documents that a market order created on the closing tick can fill at the next bar’s open. A gap can therefore make the bracket distances differ from the actual simulated entry.

The input tooltip and `START_HERE.md` now disclose this and mark the mode experimental. The passive-limit C2a default and signal rules were not changed. The reclaim branch still needs an explicitly defined fill/bracket rule and replay verification before its Strategy Tester results can be relied on. See [TradingView strategy order timing](https://www.tradingview.com/pine-script-docs/concepts/strategies/#process_orders_on_close).


## Follow-up source audit: minimum-size risk handling

The Strategy Tester previously forced the configured broker minimum lot when the calculated risk-based quantity was smaller, unless a default-off skip option was enabled. Forcing the minimum can exceed the intended risk budget. The draft now defaults to skipping the setup in that case, explains the consequence in the input tooltip, and shows a dashboard skip reason. `START_HERE.md` documents the behavior.

This changes which Strategy Tester setups produce orders; it does not change the signal criteria. The behavior and chart display remain uncompiled and unverified. Broker minimum size and step still require symbol-specific confirmation.


## Follow-up UX change: explain the confirmed volume gate

The idle dashboard now surfaces the most recent confirmed signal-timeframe RVOL and the configured threshold when volume is the known blocking filter. It also says that a qualifying price gap is still required. If the feed volume is unavailable under fail-closed settings, the existing feed warning remains. This is a display-only change, and the longer text needs a visual-fit check in TradingView.
