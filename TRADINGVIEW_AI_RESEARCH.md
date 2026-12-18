# TradingView, Pine Script, and AI strategy research

Updated: 2026-12-17  
Purpose: identify what is still missing before QSS can be a dependable learning and decision-support tool for a novice. This is a curated review of selected videos and transcripts, not a claim to have reviewed every trading tutorial or verified any creator's performance.

## Sources reviewed

| Video | Transcript sections used | What it contributes | Limits |
|---|---|---|---|
| [AI Pathways — How To Actually Build an AI Trading Bot With Claude (3 Hour Course)](https://www.youtube.com/watch?v=gJLKVsIqiTE) | ~6:13–6:55 (data/rule checks and risk veto); ~14:44 (cost/slippage assumptions); ~35:28 (drawdown); ~37:39 (fees) | Treat the bot as a system with distinct data checks, deterministic rules, tests, risk checks, execution, and monitoring. Explicitly model costs and define when the system should refuse an order. | Architecture and automation instruction is not evidence of a profitable trading rule. Course performance examples are not independently verified. |
| [Michael Automates — All Steps to Creating a GREAT Trading Strategy with AI](https://www.youtube.com/watch?v=PIc8yzBm4yo) | ~1:13–2:40 (state expectations and desired chart behavior); ~5:16–5:35 (inspect the indicator rather than ask AI to invent an edge); ~22:26 (try the unchanged idea on other coins); ~24:55 (check repainting) | Start from a human-defined hypothesis, translate it into explicit rules, inspect its chart behavior, and make controlled iterations. | Manually choosing examples and changing exits after looking at trades can overfit. Several correlated crypto symbols are not a locked holdout. The video’s return claims are not independent evidence. |
| [TC Trading — How to Backtest a Trading Strategy on TradingView (Avoid Fake Results)](https://www.youtube.com/watch?v=iEhxmkYdmjw) | ~13:31–13:49 (commission, slippage, execution assumptions); ~16:11 (curve fitting and repainting); ~18:49–19:19 (historical/realtime difference) | A backtest needs costs and plausible execution assumptions; suspiciously strong results call for curve-fit and repaint audits. | The tutorial demonstrates platform workflow. A creator's selected result is not a substitute for our own controlled validation. |
| [AI Pathways — Claude Tested Over 25,000 ICT Strategies (Here's What Works)](https://www.youtube.com/watch?v=KML09tRtHM8) | YouTube auto-caption transcript via [Prepublish](https://prepublish.ai/youtube-transcript/KML09tRtHM8): ~4:30–7:35 methodology/funnel; ~10:59–11:40 component ablation; ~14:23–15:30 holdout/fill caveats; ~17:05–18:05 summary | Convert discretionary language into explicit parameters; compare against a same-risk random baseline; correct for searching many variants; test transfer to another market and a locked period; report order-fill limitations. | Creator-reported 25,000-config study is not independently reproduced here. It excludes gold/forex and several ICT concepts, and explicitly acknowledges optimistic touch fills and a favorable recent holdout regime. Its reported claims do not establish a QSS edge. |
| [The Art of Trading — The only video about REPAINTING in Pine Script you need to see](https://www.youtube.com/watch?v=3c4SpLElJBQ) | ~4:17 (wait for a confirmed signal); ~15:04 and ~23:07 (higher-timeframe lookahead handling); ~24:41–26:40 (lookahead bias and historical OHLC bar simulation) | Define signal confirmation timing and test historical and realtime behavior separately. Historical chart output can conceal future leakage or intrabar ambiguity. | General tutorial; it does not establish that the current QSS scripts compile or behave correctly. |
| [AI Pathways — Claude Tested Over 9,000 Trading Strategies (Here's What Works)](https://www.youtube.com/watch?v=nLQhKkjkuWI) | YouTube auto-caption transcript via [Prepublish](https://prepublish.ai/youtube-transcript/nLQhKkjkuWI): ~2:32 methods; ~9:23 survivor families; ~11:21 mean-reversion examples; ~17:17 robustness and regime layer | Compare many explicit strategy families/settings across assets and time; use walk-forward splits, multiple-search correction, costs, bootstrap/order sensitivity, and regime stress before deciding what survives. Treat a surviving base signal as a foundation for risk sizing and regime context, not a complete novice product. | The creator's 9,000-test/30-asset/15-year results, 44% out-of-sample survival claim, and mean-reversion family conclusions are self-reported and not independently reproduced here. The aggregate does not prove that any specific signal, including QSS, has edge. |
| [TraSignal — ChatGPT Built This TradingView Strategy — 180-Trade Backtest](https://www.youtube.com/watch?v=ExMAvhWmvms) | Indexed companion-page chapter list and description (the direct video/transcript was not available through this research session) | Describes a complete AI-to-Pine workflow: explicit rules, separate model review, compile in TradingView, configure costs, inspect report sections and individual trades, export the trade list, ask AI for skeptical diagnosis, then use replay and paper observation. The companion page says its initial backtest was unprofitable, illustrating that compilation and a report are not evidence of edge. | Creator-authored tutorial; I did not directly consume its full video or independently reproduce its data/results. Treat as process inspiration, not a validated model. |
| [AI Pathways — How To Actually Find A Profitable Strategy With Claude](https://www.youtube.com/watch?v=Fb7G5SNpaes) | Auto-caption transcript via [Prepublish transcript mirror](https://prepublish.ai/youtube-transcript/Fb7G5SNpaes): ~2:35 data/costs; ~6:07 candidate generation; ~8:48 test design; ~11:56 results; ~19:02 bot/controls | Freeze exact rules before testing; use suitable data, costs, next-bar execution/no lookahead, a sealed newer window, a different-era stress test, nearby-setting/family checks, and portfolio correlation/risk controls. | Creator-reported 155 ideas/roughly 3% survivors and strategy/portfolio returns are not independently verified; key full performance/benchmark details are not enough to establish durable profitability. This is process inspiration, not proof of an edge. |

| [AI Pathways — Claude Tested Over 9,000 Trading Strategies (Here's What Works)](https://www.youtube.com/watch?v=nLQhKkjkuWI) | YouTube auto-caption transcript via [Prepublish](https://prepublish.ai/youtube-transcript/nLQhKkjkuWI): ~2:32 methods; ~9:23 survivor families; ~11:21 mean-reversion examples; ~17:17 robustness and regime layer | Compare many explicit strategy families/settings across assets and time; use walk-forward splits, multiple-search correction, costs, bootstrap/order sensitivity, and regime stress before deciding what survives. Treat a surviving base signal as a foundation for risk sizing and regime context, not a complete novice product. | The creator's 9,000-test/30-asset/15-year results, 44% out-of-sample survival claim, and mean-reversion family conclusions are self-reported and not independently reproduced here. The aggregate does not prove that any specific signal, including QSS, has edge. |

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
4. **Beginner comprehension:** test whether a first-time chart user can explain what the indicator is waiting for, what cancels a setup, what each line means, and whether an alert is an order. The idle dashboard displays the latest confirmed up/down gap sizes versus the minimum, middle-candle direction, and the RVOL result. A static UX audit found that low/missing RVOL previously hid the gap/direction details; the dashboard now keeps all three checks visible together. Pine render fit and novice comprehension remain unverified.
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



## Follow-up source audit: AI-assisted scanner, Pine backtest, and automation workflow

### Source and scope

Added Humbled Trader's *I Built an AI Trading System With Claude + TradingView* (June 6, 2026), reviewed through the original video and a public-caption transcript mirror because TubeAlfred transcript access was unavailable during this follow-up. The transcript mirror is a secondary caption source; details below are attributed to the video and should be read with possible caption errors in mind. This expands the curated sample; it is not a review of every TradingView strategy or a verification of the creator's live trading.

- [Original YouTube video](https://www.youtube.com/watch?v=IqvnryFzZD4)
- [Public-caption transcript mirror](https://youtube2text.diguardia.org/v/i-built-an-ai-trading-system-with-claude-tradingview-IqvnryFzZD4)

### What the workflow usefully demonstrates

The video starts from a trader-defined setup and turns it into explicit scanner criteria: run after 10 a.m.; price above the previous day's high; previous close above the 200-day moving average; price above premarket high; and price above the current high of day. It then connects candidate discovery, Pine Strategy Tester review, a Python expansion across a watchlist, scheduled scans, and phone/Telegram notifications. The useful design lesson is to write down the human rule first, make each condition inspectable, and automate repeatable checks and notifications.

The creator also repeatedly frames AI as an assistant to existing trading knowledge rather than a source of automatic profitability. This matches the QSS design direction: deterministic, visible rules, with AI assisting research and explanation rather than making opaque trade decisions.

### What the presented numbers do not establish

The transcript reports approximately $1,200 P&L and 2.48 profit factor over 14 trades for one stock, using $1,000 starting capital; the presenter explicitly notes that the displayed test assumes 100% equity per trade and is limited. The next TradingView screen is a selected set of large technology stocks on a 15-minute chart; the presenter says the strategy is selective, the tested ticker set is limited, and testing across the full watchlist is still in progress. A later Python example spans 32 tickers but only the last 30 days, with a reported 54% win rate on a $10,000 account.

These are workflow demonstrations and provisional snapshots, not proof of a stable profitable model. The very short period, small or changing sample, concentration in related technology stocks, all-equity sizing in the initial example, and no independently reproducible cost/slippage specification in the transcript leave important uncertainty. A win rate alone also cannot establish expectancy without the loss size, payoff distribution, trade overlap/capital assumptions, fees, slippage, and drawdown. The presenter’s own caveats should be retained alongside any metrics.

### Design implications for QSS

1. **Make the rule legible before showing the score.** A beginner should be able to tell which conditions passed, which are still pending, and which condition prevented a setup. The dashboard shows latest signal-bar gap size, middle-candle direction, and RVOL together, including when RVOL blocks. This explains the current signal checks but is not proof that novices understand the wording or that the table fits at common screen sizes.
2. **Keep the research evidence attached to each result.** Record timeframe, exact symbol/feed, date range, sample size, position sizing, commission, slippage, margin, and execution assumptions with every Strategy Tester export. Compare identical settings across feeds and instruments.
3. **Separate candidate discovery from evidence of edge.** A scanner that correctly identifies the coded pattern establishes rule implementation; it does not establish profitability. Keep a frozen configuration and time-based holdout, and do not promote a candidate because it looks good on a short curated watchlist.
4. **Measure more than win rate.** Include expectancy after costs, profit factor, drawdown, losing streaks, trade frequency, return dispersion by market and year, and baseline/control comparisons. Report per-market outcomes as well as pooled totals so a few correlated symbols cannot hide failures.
5. **Treat a strategy report as a simulation.** TradingView says each Pine strategy runs on one symbol at a time and its broker emulator infers fills from chart data; default intrabar path assumptions can affect entry/exit outcomes. Exported, reproducible multi-market research and bar-by-bar runtime checks remain necessary. See [TradingView strategy concepts and broker-emulator assumptions](https://www.tradingview.com/pine-script-docs/concepts/strategies/) and [TradingView strategy FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies/).
6. **Keep automation and order execution as separate product stages.** Alerts should clearly say whether they represent a detected setup, a modeled fill, or an exit condition. The video itself distinguishes Pine backtesting from a separate broker-API automation layer. QSS remains an educational charting/research tool until live/paper execution, alert delivery, and reconciliation are separately designed and verified.

This strengthens the current gap diagnosis: QSS has deeper historical research than the video’s showcased snapshots, but beginner readiness depends on completing the unverified TradingView compile/replay/parity gate and first-use comprehension review. Adding more filters or an AI-generated strategy is not the next quality step.




## Follow-up source audit: selection bias across repeated strategy searches

A broader quality audit has to count the experiments used to arrive at a candidate, not just the final candidate's reported result. The QSS handoff records many hundreds of parameter, entry/exit, filter, timeframe, and structure variants evaluated on the 2024–2025 TRAIN window. Some component audits use Benjamini–Hochberg false-discovery control, but the current handoff does not document a single experiment-wide correction that covers every strategy search and all later decisions based on those results.

This matters because even a plausible idea can look strong by chance after enough parameter combinations or variants have been tried on the same data. TradingView's own [strategy documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/) calls out selection bias, lookahead bias, overfitting, and the use of in-sample versus out-of-sample data. The academic paper [The Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) explains how repeated configuration search can produce apparently high-performing backtests by chance.

### How this applies to QSS

- The train/holdout split and the frozen one-time Phase 5 holdout are useful safeguards for the candidates that were registered for that evaluation. They do not automatically validate candidates developed later, especially when those candidates were researched on the same TRAIN data.
- The Phase 6 and Phase 7 notes say the 2026 holdout was left untouched for those phases. Keep it sealed until a concrete candidate and its exact rules, data, costs, and decision criteria are preregistered. Do not use earlier holdout outcomes to justify a new candidate or silently redefine the evaluation set.
- Record every variant tested, including unsuccessful branches, along with the reason for testing it. For each promoted candidate, preserve the original hypothesis, allowed parameter ranges, selection rule, sample counts, cost assumptions, and untouched evaluation window.
- When hundreds of trials are explored, describe the best TRAIN cell as a hypothesis for further testing, not as proof. Report the total search size and any correction/control that applies to that search. Where possible, favor simpler, stable parameter regions and results that hold across genuinely different periods and markets rather than a single best cell.
- After choosing one frozen candidate, one previously untouched holdout evaluation can provide a more honest estimate, but still cannot guarantee future performance. Forward paper observation then measures a different question: whether the implemented rules behave consistently with the simulated specification under current data and alert conditions.

This does not invalidate the useful exploratory labs. It changes how strongly their top-ranked results may be described and reinforces the need to protect holdout data. No strategy calculations or historical results were changed in this audit.




## Static current-script audit: what the novice sees while waiting

I checked the current `qss_fvg.pine` and `START_HERE.md` on `main` after the external workflow review. The indicator already has useful novice-facing elements: distinct pending and modeled-open states; a “Next condition” row; entry, stop, reference/main target, and approximate size/risk; a volume-data warning and low-RVOL explanation; plain-language term definitions; an explicit standard-OHLC explanation; and a reminder that alerts are messages rather than orders. The research-profile banner also says Pine/Python parity is pending.

The idle "Next condition" row now reports the last completed signal-timeframe candle’s upward and downward gap sizes in ATR units, the configured minimum, and a reminder that direction and volume filters also apply. The separate volume row reports unavailable or below-threshold volume. This closes the specific gap-measurement blind spot found in the earlier static review. It does not identify every rejection reason: for example, it does not say whether the middle-candle direction check passed, and a novice may still not know whether the script is waiting for the next completed bar or a particular filter failed. The pending row states the entry wait; a first-use walkthrough should still check whether “armed” is understood as “waiting,” not “entered.”

This remains a static source/document review. The diagnostic text has not been rendered in TradingView, so fit/readability at common chart sizes is unknown. Do not add more dashboard text until a render and novice review show the need. The dashboard and copy should describe measured state, never infer trade probability or imply that passing a filter predicts a win.

### What this makes the next product step

After the TradingView compile/replay and Pine/Python parity gate, run a short first-use comprehension review with someone unfamiliar with the project. Ask them to explain (without coaching): what the tool is waiting for; what “armed” and “modeled fill” mean; what the entry/stop/targets represent; what makes a setup expire or invalidate; how much of the sizing number is an estimate; and whether an alert places an order. Record where they hesitate, then make the smallest display or guide changes that solve observed confusion. Do not alter signal criteria as part of a comprehension fix.




## Follow-up source audit: from TradingView backtest to broker-paper workflow

### Source

Added Humbled Trader's *Claude + IBKR API: Complete AI Trading Bot Guide* (June 20, 2026). The original [YouTube video](https://www.youtube.com/watch?v=UgWQtQ3MEVE) is linked here; the specific outcome details below were checked against a public transcript mirror ([transcript mirror](https://xttv.app/videos/2124765408058339335/)), not TubeAlfred. This is a creator's demonstration and self-report, not an independent execution audit.

### What the video reveals

The tutorial carries the Trend Join Long rules from the preceding TradingView/Pine demo into Python rules, a stock scanner, Interactive Brokers API orders, stops/partials, scheduled cycles, and Telegram reports. The creator says the first API connection and order were tested in an IBKR paper account and that real-money use should wait until the system has run cleanly for weeks. Later, when describing the bot results, the creator calls them “very meh” versus the TradingView backtest, says the strategy was tested on a limited number of tickers and timeframe, and says the discretionary decisions in manual trading had not all been fully expressed in code. The presenter says manual results were still better and the system was unfinished.

That account is not proof that this particular strategy or broker integration would fail elsewhere. It is a direct, useful example of why a high backtest report and a functioning order connection are separate claims. The execution pipeline can be technically connected while the coded behavior still does not fully reproduce the human setup or the backtest's assumptions.

### QSS implication: four separate gates

1. **Research evidence:** Does the written rule show repeatable net results under realistic costs, controls, and untouched data?
2. **Implementation parity:** Does the TradingView Pine version match the Python definition bar by bar for setup, arm, fill, cancellation, stop, target, and event timing?
3. **Execution behavior:** Do TradingView's broker-emulator fills and alert timing match the documented model under gaps, spread, slippage, contract rules, and same-bar ambiguity?
4. **Paper operations:** When a human observes the frozen setup in real time or paper trading, do the signals, alerts, sizing assumptions, skipped orders, and broker acknowledgements reconcile? Record discrepancies and pause conditions.

Passing one gate does not prove the next. In particular, an API connection or successful test order proves connectivity, not profitable strategy logic. QSS currently has historical Python research and Pine drafts, but Pine compilation/replay parity and paper-forward reconciliation remain unverified. The indicator should remain a chart study and alerting aid until those gates are completed; any future broker automation would be a distinct project with its own safety and execution review.

For a beginner, the practical lesson should appear in the product language: a setup marker is not an order; an indicator's modeled fill is not a guaranteed broker fill; and a Strategy Tester result is not a forecast. The existing dashboard already says the first two in important places, but these statements still need a first-use comprehension review.




## Proposed beginner-release acceptance gates

These are proposed checks derived from the source review and current QSS gaps; they are not claims that the project has passed them. Freeze and identify the exact source revision, settings, symbol/feed, and data before each run.

| Gate | Evidence required to pass | Current status |
|---|---|---|
| 1. Pine behavior | Both Pine v6 scripts compile in TradingView. Replay a scenario set covering confirmed higher-timeframe boundaries, long/short setup arming, missing/low volume, passive entry touch, reclaim mode if retained, expiry, invalidation, stop, target, gaps, and same-bar stop/target ambiguity. Reload after realtime observation and confirm the documented signals do not move or appear in the past. | Not verified; compile/replay not yet recorded. |
| 2. Research-to-Pine parity | On identical symbol/feed bars and frozen settings, export or log setup, arm, fill, cancel/expiry, stop, and target timestamps and prices from Python and Pine. Explain every mismatch; require exact event agreement and documented price tolerance before calling the port aligned. Include losing/no-trade windows, not only attractive charts. | Not verified; handoff says parity is pending. |
| 3. Strategy Tester assumptions | Record chart type, symbol/feed, dates, initial capital/currency, sizing, margin, commission, slippage, session, and fill settings with every result. Reconcile broker-emulator assumptions and same-bar/gap fills with the model. Re-run reported performance only after the simulation settings are fixed. | Some defaults and warnings improved; run-specific settings and fill parity remain unverified. |
| 4. Evidence quality | Keep a dated registry of all variants and selection decisions. Freeze a candidate before an untouched evaluation; disclose the number of experiments, per-market outcomes, sample size, trade frequency, expectancy after costs, drawdown and losing streaks, and comparisons to appropriate controls. Preserve failures and do not turn a single favorable cell into a profitability claim. | TRAIN research and a Phase 5 holdout exist; cumulative search-adjustment and later-candidate evaluation need explicit handling. |
| 5. Beginner comprehension | Render at typical chart sizes and conduct an uncoached first-use review. A novice must distinguish waiting, armed, modeled fill, stop/target, expiry/invalidation, and alert versus order; explain that size is an estimate before costs and not a guaranteed loss cap; and find what condition is currently blocking a setup. Record questions and revise only observed failures. | Guide/code are detailed; visual fit and user comprehension are not verified. |
| 6. Paper-forward reconciliation | Observe the same frozen revision and inputs in paper use. Reconcile every alert and model event to the chart and broker-paper acknowledgement; cover the documented event paths and record missed/duplicate/delayed events, sizing differences, and pause conditions. Do not infer edge from a short quiet period. | Not started or evidenced in the repository. |
| 7. Alert lifecycle and order boundary | Verify the alert's script/input/symbol/timeframe snapshot; recreate it after relevant changes; confirm only realtime events notify; distinguish a Pine/model/emulator fill from an actual broker order or broker-paper acknowledgement; and document any external bridge separately. For a beginner, the setup guide must state these limits at the moment alerts are configured. | Snapshot and alert-vs-order wording exist; official semantics and full notification path have not been end-to-end verified. |

Until Gates 1–5 pass, describe QSS as an unverified research/learning draft. Gates 6–7 are needed before describing its operational alert workflow as dependable. TradingView documents that strategy alerts run a server-side copy of the script/settings from alert creation, trigger only for realtime broker-emulator order fills, and must be recreated after relevant changes. Pine strategies cannot directly submit orders through TradingView's integrated brokers or built-in paper trading. Therefore, a simulated strategy fill, an alert notification, and a broker acknowledgement are three different events. These gates assess correct behavior, evidence quality, and comprehension; passing them still cannot promise future trading profits.




## Static source correction: configurable timeframe labels

A source-to-dashboard review found that the input allowed a custom signal timeframe while the risk ATR and volume rows remained labeled “1h.” That mismatch could teach a beginner the wrong timeframe after customization. Both dashboards now render those row labels from the selected signal timeframe. This changes display text only; calculations, signals, orders, and defaults are unchanged. The source edit is not yet compiled or visually checked in TradingView.



## Static fill-bar behavior that must be fixed in the parity specification

In the indicator's passive-entry branch, once the entry is modeled as filled, the code checks whether the stop was touched during that same chart bar. If not, it moves to the open-trade state; the TP2 check is only reached on later confirmed bars. Therefore a TP2 level touched on the fill bar is not reported as reached by the indicator on that bar.

This is not automatically a false result: OHLC alone cannot reveal whether the bar's high/low sequence touched TP2 before or after the resting entry filled. It is an execution-model choice that must be stated. Before parity is claimed, define how the indicator and Python lab handle: (a) fill-bar stop only; (b) fill-bar TP2 without stop; (c) both stop and TP2 on the fill bar; and (d) a gap through the entry or exit. Decide whether conservative lower-timeframe sequencing is available for the target TradingView use case, or whether the model will conservatively defer ambiguous exits. Match and document the same rule in both implementations. Relevant code: [indicator fill-bar logic](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg.pine#L274-L324).

This was a read-only static finding, not a backtest result. The Pine and Python behavior on these cases remains unverified.



## First-use chart literacy gap

The original quick-start explained settings and indicator terms but began with TradingView setup instructions, which assumes a new user already understands a candlestick chart. Added a plain-language orientation to `START_HERE.md`: time and price axes, what a candle summarizes, how the default 5m chart relates to the 1h signal interval, and the difference between idle, armed, entry level, modeled fill, and model exit levels.

This helps explain the tool but is not usability evidence. It has not been reviewed by novice users or rendered in TradingView. Keep the first-use comprehension gate open and verify that readers do not mistake a setup marker, line touch, model fill, or alert for a broker order.



## Static comparison: passive limit fill price and bracket anchoring

A source-to-source comparison found another parity question for a passive limit entry:

- In `qss_fvg.pine`, if a long limit is crossed at the bar open, the indicator models the fill at `std_o` (and does the symmetric behavior for shorts). It then recalculates the stop and targets around that modeled fill price.
- In `qss_fvg_strategy.pine`, the entry is submitted with `limit=eff_lim`, while `strategy.exit()` receives stop/target levels calculated around `eff_lim`. The passive-order path does not visibly replace those bracket levels with levels derived from `strategy.position_avg_price` after a better simulated fill. By comparison, `m5_mtf_c2a_lab.py` records a better opening fill in `fpx`, calculates risk distance from that actual fill, and `_resolve_trade()` derives TP prices from `fill_px`. This confirms a source-level contract difference among the Strategy Tester and the Python/indicator model, although no bar-by-bar trade mismatch has been measured.
- TradingView documents that its broker emulator may fill a limit at its requested price or a better price; if the opening gap crosses a price-based order, it may fill at the bar open. See [TradingView strategy broker-emulator and limit-fill behavior](https://www.tradingview.com/pine-script-docs/concepts/strategies/#broker-emulator).

Thus, in a better-price opening fill, the indicator and Strategy Tester can show different stop distance, target distance, and realized R. This is a static code comparison, not evidence that a specific historical trade differed. Before calling the versions equivalent, choose and document one bracket rule: keep the bracket anchored to the planned limit in both, or rebase it to the actual modeled/simulated fill in both. Then verify the order timing needed to implement the selected rule without introducing historical/realtime mismatch. Include both long and short opening gaps in the parity scenarios.



## AI-assisted candidate search: process lessons and evidence boundary — 2026-12-17

The AI Pathways video is now reviewed from its YouTube auto-caption transcript. TubeAlfred returned an insufficient-credits response for this request, so the transcript was read through a public mirror that identifies the text as YouTube's original generated English captions. Treat the timecodes and wording as approximate caption evidence; refer to the original video for the visuals and demonstrations.

The most transferable parts of the creator's described workflow are methodological:

1. Pick the market, timeframe, data source, and operational constraints before asking an AI to propose candidates. The video stresses that data quality, especially for intraday or tick-level work, constrains what a backtest can establish.
2. Write down the candidate's exact rules and pass/fail criteria before running it. Keep a record of every idea and variant so the final winner is understood in the context of the full search.
3. Separate development data from a newer, sealed scoring window. Include transaction costs and slippage, and only act on information available at the time; the video describes using a next-open execution assumption after a prior close signal.
4. Require more than survival on one split: test a distinct market era, nearby parameter settings, and consistency across a strategy family. A single sharp optimum is a curve-fit warning.
5. For a multi-strategy system, inspect correlation, position sizing, portfolio risk, leverage limits, and explicit shutoff rules. The creator recommends paper trading before live automation.

The video says its search began with about 155 ideas and that roughly 3% survived its filters, then presents a small portfolio and performance figures. Those are the creator's self-reported results. The caption transcript and displayed walkthrough do not provide enough independently auditable detail to reproduce the complete data, assumptions, costs, drawdown, benchmark comparison, and portfolio path. A very low survival rate is evidence of filtering, not by itself evidence that the surviving result is robust; repeatedly testing and choosing among candidates still creates selection bias.

### What this changes for QSS

QSS already has explicit hypotheses, a 2024–2025 TRAIN / 2026 HOLDOUT structure, multi-market research, logged variants, and 1x/2x cost scenarios in its Python work. The current gap is to finish the higher-priority implementation contract before treating newer experiments as evidence: reconcile confirmed-HTF and fill timing, define passive better-fill brackets and fill-bar exit ordering, compile/replay both Pine scripts, and match Pine events and prices to Python. Only after the exact profile and scoring rules are frozen should any still-sealed holdout or further robustness evaluation be used.

The broader stress-test, parameter-neighborhood, and portfolio-correlation ideas are useful future research questions, not reasons to keep tuning the current candidate or to combine the zone-retest module into C2a. The pre-correction zone-retest experiment remains a separate scaffold with negative standalone/fusion results after costs. The source later received a guard that excludes same-bar retests; no updated performance run exists, so the earlier result is historical evidence about the earlier implementation only.



## Price-action / ICT large-search case study — 2026-12-17

Reviewed AI Pathways' *Claude Tested Over 25,000 ICT Strategies (Here's What Works)* using the original video's YouTube-generated English captions through Prepublish. TubeAlfred was unavailable for transcript retrieval in this session because its account had zero credits; the source limitation is recorded above. The video is a creator-reported research walkthrough, not an independent reproduction.

The most relevant part for QSS is how the creator turns subjective language into testable dials: what qualifies as a liquidity level and sweep, how large an FVG must be, where entry and stop go, what time window is active, and whether a higher-timeframe bias is required. The presenter says the test sampled 25,000 configurations of a much larger parameter space, charged commissions and stop slippage, used a conservative same-minute stop/target rule, compared results with same-risk random entries, applied a multiple-search luck correction, transferred survivors to ES without retuning, and kept the final two years locked until scoring. Those are useful design features for a transparent research harness.

As described in the video, the strongest incremental component was a liquidity-sweep requirement followed by a fade/reversal entry into a one-minute FVG. The creator reports that several popular additions (including fixed time windows and a 15-minute bias) did not improve the tested setup. This is not the same rule as QSS C2a (higher-timeframe FVG plus RVOL), nor the same as the existing zone-retest module (pivot-derived support/resistance break/retest and rejection). Similar vocabulary does not make their entry logic or evidence interchangeable.

The caveats materially limit the headline result. The creator states the locked two-year period was a favorable rising market for dip-buying/sweep-reversal behavior, describes the best configuration as highly tuned, and acknowledges the backtest assumes a limit is filled whenever price touches it. That can keep losing stop-through fills while over-crediting winners that would not have queue priority. The test covered NQ and ES futures, not gold or forex, and it did not cover several named concepts such as order-block entries, sub-hour macro windows, news-day filters, or cross-asset validation. The reported performance and methodology have not been independently audited here.

### Implication for the QSS roadmap

This case supports one general requirement: before testing a discretionary concept, define it mechanically enough that two implementations can produce the same timestamped signals and order events. Then model touch-versus-gap fills, same-bar stop/target ambiguity, slippage, and selection across all attempted variants. It does not justify adding liquidity-sweep/ICT conditions to C2a or reviving the failed mechanical zone-retest rules.

If a sweep/FVG reversal is explored later, keep it as a separately named, preregistered research candidate with one clear hypothesis, feed-appropriate data, a bounded parameter set, and a frozen validation plan. First finish the existing Pine compile/replay and Pine/Python parity gate; do not consume or tune against the sealed holdout in the meantime.



## Broad cross-asset strategy-family study — 2026-12-17

Reviewed AI Pathways' *Claude Tested Over 9,000 Trading Strategies (Here's What Works)* from YouTube's generated English captions via Prepublish. The creator describes a search across 30 assets and about 15 years, with walk-forward evaluation, a multi-filter funnel, multiple-testing correction, costs, robustness checks, bootstrap resampling, and regime context. He reports 524 of more than 9,000 configurations surviving the funnel, says only 44% of strong in-sample candidates remained strong out of sample, and reports mean-reversion as the only family positive on average in the sampled bare-bones tests. These are creator-reported results, not independently reproduced here.

The useful lesson is process: expect many attractive historical candidates to fail out of sample; evaluate whole neighborhoods and trade-order sensitivity; segment by regime; and treat a base entry as only one layer before sizing and portfolio context. The reported family-level average does not imply that every mean-reversion strategy works, or that C2a's FVG+RVOL hypothesis should be replaced. The creator's asset universe and bar frequency differ from QSS's tested scope, and a channel video is not a reproducible validation package.

### TradingView strategy-alert boundary — official docs

TradingView's current [strategy-alert guidance](https://www.tradingview.com/support/solutions/43000481368-strategy-alerts/) says a strategy alert runs a server-side copy independent of the chart copy; chart setting changes do not update it, so the alert must be recreated. It also says strategy order-fill alerts are realtime only and reflect fills from TradingView's broker emulator. The official [Pine strategies FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies/) says the Strategy Tester reports hypothetical simulated trades; Pine strategies cannot directly submit orders through TradingView's integrated brokers or built-in paper trading. The [broker emulator documentation](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/) exposes assumptions for commission, slippage, limit fills, execution delay, and standard OHLC on Heikin Ashi charts.

The current START_HERE alert section already says alerts use a snapshot and should be recreated after changes, and that model alerts are not broker confirmation. It did not clearly state that a strategy fill alert is only a realtime broker-emulator event or that Pine itself cannot send orders to an integrated broker/paper account. Added this as a seventh release gate and clarified the guide. A future alert walkthrough must distinguish: signal/model event → TradingView notification → any external automation/bridge → broker/paper acknowledgement. Do not imply these are interchangeable.



| [CopyOrders — over 600 TradingView strategies screened across crypto](https://copyorders.com/research/the-screen/) | Public Pine strategy library and per-model pages; 47,242 script/coin/timeframe runs, then selected after-fee long-only replay and six per-cell credibility gates | Reads community code into plain-language entry/exit rules; reports every cell and fees, trade counts, drawdowns, and concentration checks. Example: Kinetic Kalman Breakout; simple SMA-based envelope breakout. | Commercial desk's own Python compilation and backtests; one Bybit window/universe, only long-side in fee pass, selection funnel and translation can exclude details; not independent validation or a QSS-relevant multi-asset result. |
| [PineTester — 8 TradingView Strategies: +108% Afterwards, +2% in Real Time](https://pinetester.io/blog/tradingview-strategies-hindsight-vs-real-time) | Public open-source Pine models; PineTester report: 24-month selection windows rolled every 6 months, costs, buy-and-hold and random-setting comparisons | Tests the result a person could select at the time against the hindsight-best setting; reports rules, input grids, fees, drawdowns, and model limitations. | Vendor-authored test of 8 BTC/USDT 4h strategies over one market; only 9 walk-forward windows; not independently reproduced here. All selected walk-forward results trailed buy-and-hold; not proof no strategy can work. |

## Broad strategy-family study: 9,000 tests — 2026-12-17

Reviewed AI Pathways' *Claude Tested Over 9,000 Trading Strategies (Here's What Works)* using YouTube-generated English captions via Prepublish. The creator reports a study across 30 assets and about 15 years, using a walk-forward setup and a multi-filter validation funnel. The walkthrough describes out-of-sample scoring, transaction costs, multiple-search correction, bootstrap resampling of surviving trade sequences, and regime context. The creator reports 524 of more than 9,000 configurations survived and says only 44% of strong in-sample results remained strong out of sample. He also reports mean-reversion as the only broad family positive on average in the tested stripped-down versions. These are creator-reported figures and have not been independently reproduced here.

The transferable point is not “use mean reversion.” It is that a broad family average, a surviving configuration, and a tested tradable product are different evidence levels. The video itself treats risk sizing and regime context as later layers and says other families may be situational. Its universe, strategies, and sampling differ from QSS; nothing in the report verifies C2a or zone retest. It also illustrates why we need to preserve full candidate counts and negative outcomes rather than report only the surviving shortlist.

### TradingView report scope for a novice

TradingView's [strategy FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies/) says each Pine strategy evaluates one chart dataset at a time; users must switch symbols or export reports to compare instruments. It also describes Strategy Tester results as hypothetical broker-emulator simulations, not executed broker trades. Added a plain-language note to `START_HERE.md`: a Strategy Tester report applies to the current chart symbol/feed and chart timeframe, not a pooled multi-market result or a broker-confirmed return.



## Open-source TradingView models: hindsight versus selectable results — 2026-12-17

Reviewed PineTester's study of eight open-source TradingView strategies, including full model rules and code for examples such as the Hull/Kaufman/Supertrend cloud and RSI mean-reversion. In the cloud model, a long entry occurs when the high crosses above the highest of three lines (Kaufman adaptive average, Hull average, Supertrend); it exits when price crosses below the cloud floor. The RSI example buys an oversold RSI only above an EMA trend filter, with fixed stop and target settings. These are concrete, mechanically describable model templates, not independently verified profitable recommendations.

The report tested unchanged strategy rules across input grids on Binance BTC/USDT 4h bars, April 2020 to November 2026, with 0.1% commission per order and two ticks of slippage. The eight best settings selected after seeing the full period averaged about +108%; the walk-forward settings selected using only the prior 24 months and applied to the following six months averaged about +2%, five of eight lost, and none beat buy-and-hold over the same months. The author notes only nine six-month windows, so statistical power is limited. PineTester is a commercial research product; its study and calibration are vendor-authored, and its Python runtime may differ slightly from TradingView.

This directly answers the “what models do successful-looking public indicators use?” question with an important boundary: familiar model families and complex indicator stacks are easy to find, and full Pine code can make their rules reproducible, but selecting the best historical settings can dominate the apparent return. A rule template alone does not establish edge. Any comparison needs the exact code, all input ranges, timing, costs, fills, capital sizing, a realistic selection process, and a same-period benchmark. The [published methods](https://pinetester.io/methodology/walk-forward-monte-carlo) explicitly distinguish a single walk-forward path from a forecast and disclose limits such as few windows and single-market scope.

### Application to QSS

QSS already tracks variants, uses cost scenarios, and preserves TRAIN/HOLDOUT separation. The high-value addition after Pine/Python parity is a frozen, reproducible candidate-selection report that distinguishes: (1) the best setting chosen after seeing the entire history; (2) the setting that could have been selected at each historical decision point; and (3) the same-period benchmark and risk. Keep 2026 sealed for newer candidates until the rule set and scoring criteria are fixed. This is a research/reporting gate, not a request to add more indicator filters or to optimize C2a against the holdout.



## Broad public Pine strategy screen — evidence and novice-facing lessons — 2026-12-17

Reviewed CopyOrders' publicly downloadable / per-script screen of more than 600 open-source TradingView strategies. The study says it ran 47,242 strategy × coin × timeframe cells on 13 Bybit spot coins over approximately October 2021–June 2026. After a broad zero-fee screen, it replayed 273 candidates with 0.12% per-side fees, long-only, and applied six per-cell credibility gates. Its published quality floor required at least 50 trades, net positive after fees, a bounded profit factor and drawdown, no single trade contributing more than half the total profit, and mark-to-market drawdown no more than four times closed-trade drawdown. It reports that only 22 candidates cleared its separate robustness floor.

Two concrete model pages show why a novice product should explain evidence quality, not just “how many markets were green”:

- **Holy Grail**, an SMA trend-following Pine strategy, reportedly ended above zero on all 53 tested cells after fees, with a +13.8% median. Yet it cleared **0/53** quality checks, largely because the median cell had only 22 trades; the publisher warns the apparent result is unstable and its code translation may omit details. A 53/53 positive count is not sufficient evidence of a robust rule.
- **Kinetic Kalman Breakout**, a channel-breakout rule, reportedly had 41/61 fee-adjusted long-only cells positive, median +4.2%, and 19/61 passing that study's quality screen. Results differed by chart interval: the page reports 0/2 positive 5-minute cells, compared with 12/13 on four-hour. Since QSS's intended execution chart is 5 minutes, higher-timeframe crypto results cannot justify assuming similar behavior on QSS's 5-minute markets.

This is a commercial research desk's own compilation/replay, not independent replication. Its authors disclose the one venue and period, the long-only fee replay, and that compiling a script can lose details. The study's broad filter and within-sample quality checks do not replace a locked future test, cross-provider feed test, or proof that a script executes in TradingView exactly like the Python translation. The source is useful as a structured catalog and an example of explicit evidence labels, not as a list of profitable strategies to copy.

### Product gap confirmed

QSS's research checklist already asks for per-market outcomes, sample size, frequency, expectancy, drawdowns, controls, and honest failed candidates. This screen strengthens one novice UX requirement: do not let a simple green-cell count or aggregate return stand alone. Show how many trades support each cell, the costs and side tested, instrument/feed/timeframe, whether the model is long-only, how concentrated returns are in a few trades, and the state of out-of-sample validation. Use “insufficient sample” visibly when a cell cannot support a conclusion. These are reporting requirements; no QSS signal rules changed.



### Direct comparison models for zone retest and liquidity-sweep ideas

The same library contains closer conceptual relatives, but none is the same implementation as QSS's 5-minute zone-retest module:

- **Dynamic Support and Resistance Pivot Strategy:** buys “near support” when the close crosses above a pivot low from two bars earlier; shorts near resistance when the close crosses below a pivot high. The published defaults use a 0.4% proximity distance, 10% stop, and 26% target. CopyOrders reports a −0.0% median across 27 cells after a long-only 0.12%-per-side replay, with 9/27 positive and only 1/27 clearing its quality check. Its 15-minute slice was 0/4 positive. That tests a particular pivot + wide fixed-bracket model, not all support/resistance retests.
- **13 EMA Breakout + Liquidity Sweep + BOS Confirmation:** a complex strategy with Previous Day High/Low sweep logic, ATR/tick thresholds, pivot conditions, EMA and session gates, and many more options. The public page's extracted exit expressions contain “undefined,” so the summary alone is not a complete executable spec. CopyOrders reports a −0.3% median across 31 long-only fee-replayed cells, 3/31 positive and 1/31 clearing its quality check; 15-minute was 0/7 positive. This is an example of why impressive “A+ / institutional” names and extensive filters do not replace a clear, independently replayable rule set.
- **30-70 RSI Strategy with Colored Bar:** a simpler long-only mean-reversion example, RSI(14) below 30 to enter and above 70 to exit. The study reports a −2.0% median across 67 long-only fee-replayed cells, 31/67 positive, and 11/67 passing the within-sample quality check. The 5-minute slice was 0/2, too small for a stable conclusion.

The screen's only after-fee replay is long-only, uses Bybit crypto spot, and is not an independent rerun of these models in TradingView. These examples do not establish how the same ideas perform on QSS's CFD/FX feeds or on 5-minute execution. They reinforce two specific decisions: leave QSS's already-tested zone-retest module separate unless a new hypothesis is formally specified, and report execution timeframe, trade count, costs, and side tested beside each result.



## Follow-up source audit: TradingView publication quality and novice accessibility

TradingView's current official publication guidance is useful as an external product-quality checklist, but it is a moderation/publication standard, not evidence that an indicator is profitable. Its strategy rules call for realistic market-matched parameters, enabled or clearly justified commission, at least 100 trades (with more expected on shorter timeframes), adequate capital use, no repainting/performance manipulation, and a clear match between the strategy's stated purpose and outcomes. The general script rules ask authors to explain what a script does, how to use it, why it is original, and its limitations in a self-contained description. They also caution against purposeless indicator mashups, misleading performance claims, non-standard chart signal scripts, and lookahead bias. See [Strategy publishing rules](https://www.tradingview.com/support/solutions/43000764681-strategy-publishing-rules/) and [Script publishing rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/).

### Implications for QSS

- Treat the 100-trade requirement as a minimum publication criterion, not proof of statistical reliability. A short-timeframe result can need substantially more observations, and sample count does not correct for repeated parameter searches, correlated trades, regime concentration, or poor execution assumptions.
- For each module, write down its job in one plain sentence and define which displayed element, filter, alert, or order behavior serves that job. Keep zone retest, FVG, and any future filters separate unless an independently tested experiment shows a specific useful contribution.
- A beginner-facing guide and eventual TradingView description must be self-contained: state the setup, confirmation time, invalidation/expiry, simulated entry/exit assumptions, chart/timeframe expectations, risk-size assumptions, alert meaning, known limitations, and evidence scope without making the reader infer them from code.
- Before considering public release, check standard OHLC behavior, repaint/lookahead, actual costs and margin assumptions, trade count and timeframe context, defaults matching the report, chart clarity, and honest performance language. Moderation acceptance or public popularity would still not certify future returns.
- Current status: QSS is a research draft and has not been checked against these rules through TradingView publication review. Existing gaps remain compile/replay, event/price parity, execution assumptions, alert lifecycle, beginner comprehension, and paper-forward reconciliation.

This is a documentation/research addition only. No Pine logic, settings, or performance results changed; no TradingView run or test was performed.


## Follow-up source audit: actual-fill and same-bar parity across the three implementations

A fresh read of the current qss_fvg.pine, qss_fvg_strategy.pine, and m5_mtf_c2a_lab.py confirms two distinct implementation gaps:

1. **Passive limit fill and bracket anchoring.** The indicator and Python parent-passive model use the bar open when price opens through the limit; otherwise they model a touch at the limit. Both derive stop distance and targets from that modeled fill relative to the structural stop anchor (bounded by the configured signal-ATR minimum and maximum). The Strategy Tester submits the passive limit and pre-attaches exits calculated from the requested limit price. It does not visibly recalculate these exits from the broker emulator's average fill price.
2. **Pending bar touching both entry and invalidation.** The indicator and Python model inspect the open first, then give the limit touch priority over same-bar intrabar invalidation; if the fill bar reaches the structural stop, they count the stop, and TP is eligible only from the following bar. The Strategy Tester instead checks the entire pending bar for any invalidation touch before representing the passive order fill, so a bar containing both a valid limit touch and an invalidation extreme can be cancelled without the corresponding fill/stop sequence.

These are source-level findings, not quantified differences in trade count or P&L. No matching-bar TradingView replay has been performed. The indicator and Python behavior is an explicit OHLC sequencing convention; OHLC alone cannot reveal the true intrabar order of touches.

A tempting fix is to enable calc_on_order_fills=true and rebuild the Strategy Tester bracket from strategy.position_avg_price. TradingView's [strategy FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies/) and [strategy execution documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/) explain that this enables immediate recalculation and exposes updated average entry price, but also warn that historical post-fill recalculations can see final OHLC values unavailable at the time and can yield unrealistic/misleading results. Therefore it must not be enabled as a blanket parity fix without gating every post-fill path and proving behavior in TradingView.

### Required parity decision

Before claiming the Strategy Tester represents the same C2a model as the indicator/Python, explicitly choose and implement one common contract for (a) opening-gap limit fills, (b) structural stop distance after a better fill, (c) entry-bar stop/target ordering, and (d) a bar touching both limit and invalidation. Preserve the current indicator/Python convention unless an evidence-backed change is chosen; do not compare their results to the present Strategy Tester as if execution is identical. Then compile/replay identical bars and compare event timestamps, entry prices, stop/target prices, exits, and size assumptions.

This audit changed no Pine code, Python logic, trade rules, or metrics. No compile/replay/test was run.


### Bar Magnifier and the user's plan constraint

TradingView's current [Bar Magnifier guide](https://www.tradingview.com/support/solutions/43000669285-what-is-bar-magnifier-backtesting-mode/) says its lower-timeframe inspection can refine historical fill sequencing; for a 5-minute chart it uses 30-second bars. The same guide says this feature requires Premium or a higher plan. The current handoff records a Free plan, so a QSS validation method must not depend on Bar Magnifier being available. Treat it as an optional comparison if the user's plan changes; preserve an explicit standard-OHLC fill convention that can be understood and reproduced on the current plan. The feature may improve intrabar path detail but does not by itself resolve the current requested-price vs actual-fill bracket difference or prove live execution.



## Follow-up UX change: show the latest confirmed gap measurement

Static review found that the beginner dashboard said it was waiting for a confirmed higher-timeframe gap but did not expose the latest completed candle's measured upward/downward gap sizes against the configured minimum. Added those two ATR-normalized values to the existing idle-state "Next condition" message. This makes the price-pattern scan more inspectable without adding a new chart row or changing entry filters.

The message uses offset values from the completed signal-timeframe candle. It explicitly says the candle-direction and volume checks also apply and does not predict the next candle. The user guide now explains that this is a snapshot, not a guarantee. RVOL warnings remain separate.

This is a display-only source change. Pine compilation, runtime output, and table fit remain unverified; no tests or replay were run.


## Follow-up source audit: quote-currency conversion in risk sizing

TradingView documents that syminfo.pointvalue is a multiplier for the instrument price expressed in the chart symbol's currency, and that syminfo.currency identifies the quote/price currency. Its strategy documentation says account-currency risk values must be converted, and the Pine manual provides request.currency_rate() for conversion and strategy.convert_to_account() for strategy calculations. See [chart information](https://www.tradingview.com/pine-script-docs/concepts/chart-information/), [currency conversion](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/#currency), and [strategy currency](https://www.tradingview.com/pine-script-docs/concepts/strategies/#currency).

Static review found both QSS sizing formulas previously multiplied stop distance by syminfo.pointvalue and the manual multiplier but did not convert the resulting currency amount to the account currency. The user-facing multiplier could have been misread as an FX conversion override, although it is meant to represent broker contract/lot sizing. This matters whenever a chart's price currency differs from the account currency; exact currency depends on the selected feed/symbol.

Implemented:
- The indicator converts the point-value risk from syminfo.currency to USD using TradingView's daily currency rate. If the rate is unavailable, it disables the size estimate and says why.
- The Strategy Tester uses strategy.convert_to_account() before deriving quantity. If conversion is unavailable, it skips the order even when the optional "skip below minimum" setting is off.
- Tooltips now distinguish the broker contract/lot multiplier from FX conversion. Strategy Tester P&L and capital labels use its selected account currency.

This does not remove broker-specific uncertainty: point value, multiplier, lot minimum/step, conversion timing, spread, fees, and execution still need verification. TradingView's daily reference rate may differ from a broker's conversion. Pine compile, runtime behavior, and USD/non-USD symbol sizing have not been checked in TradingView; no tests or backtests were run. Treat this as a risk-display/sizing draft until verified.


### Currency-conversion failure behavior checked against Pine docs

TradingView documents that syminfo.currency can be "NONE" for datasets whose prices do not represent currency amounts, and that request.currency_rate(..., ignore_invalid_currency=true) returns na when it cannot calculate a rate rather than halting the script. The indicator's current size formula propagates that na and displays “USD conversion unavailable ...; size estimate disabled.” The Strategy Tester also gates order quantity on a valid converted loss-per-unit. This is a source-level safety check; actual Pine runtime behavior remains uncompiled and unverified. Reference: [chart information](https://www.tradingview.com/pine-script-docs/concepts/chart-information/) and [request.currency_rate](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/#requestcurrency_rate).


## Next-step product audit: confirmed HTF inputs and beginner workflow — 2026-12-17

A static review of `zone_retest_module.pine` found its `request.security()` call returned the current source-timeframe pivot state and ATR with `lookahead_off`. TradingView's current Pine documentation explains that an unconfirmed higher-timeframe request can fluctuate in realtime and differ after reload; its documented stable pattern offsets the requested expression by one higher-timeframe bar and pairs it with `barmerge.lookahead_on`. The zone draft now returns the prior completed source bar's latest confirmed pivot values and ATR with that pattern, and it raises a runtime error when the selected source timeframe is not strictly above the chart timeframe. See [TradingView's other-timeframe FAQ](https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes/) and [repainting guide](https://www.tradingview.com/pine-script-docs/concepts/repainting/).

This is a source-level correction. The delay is intentional: the zone is based on information available from a closed source-timeframe bar. The code was not compiled or replayed in TradingView, so syntax/runtime and exact plotted timing still need validation. This change can affect event timestamps versus prior research results; any subsequent evaluation must use the updated Pine rule and document the version used.

### What the wider review says is missing for a novice

QSS has substantial research notes, separate indicator/strategy implementations, risk-size messaging, and prior test harness work. That is useful for the builder, but it does not yet give a beginner a complete guided experience. The next product artifact should specify a simple on-chart state path: (1) no valid zone/setup yet; (2) price approaching or touching a zone; (3) break/retest armed and expiry/invalidation; (4) confirmation received; (5) hypothetical entry, stop, target, and account-risk estimate; (6) alert sent and the separate action needed at an external broker. Each state should say the next required condition in plain language and avoid suggesting that a signal is a recommendation or a guaranteed fill.

Before more filters are added, prioritize: compile and chart replay; historical/realtime confirmation for HTF data; agreement on actual entry/fill, same-bar exit, stop/target, gap, and cost rules; beginner comprehension of each state; then alert lifecycle and paper-forward reconciliation. The latest literature and public strategy screens also support reporting trade count, symbol/feed, timeframe, costs, direction, drawdown, benchmark, concentration, and out-of-sample status together. Model popularity, complex filter stacks, and a profitable-looking historical cell are not adequate substitutes.

### Research access note

The TubeAlfred YouTube search request for broader Pine/backtesting tutorials returned `insufficient_credits` (zero available credits), so that query did not run. The current expansion used TradingView's official documentation and the existing repository's video/model research instead. Resume TubeAlfred-specific tutorial discovery if its connection has credits again; do not describe the failed query as a completed video review.

No performance claims or test results changed. No tests, compilation, replay, or user-comprehension session were run.


## Beginner diagnostic refinement: explain the full latest-bar setup gate — 2026-12-17

A source review of the live `qss_fvg.pine` dashboard found that its idle explanation showed the measured gap and said direction and volume checks also applied, but did not tell a novice whether the middle candle met the required direction. The FVG condition is the three-candle separation plus a direction check on the middle candle; the enabled volume gate is a separate requirement. The idle `Next condition` text now reports, for the latest confirmed signal-timeframe evaluation, the up/down gap versus the configured ATR minimum, whether the middle candle has the required green/red direction, and the RVOL state (pass, below threshold, off, or unavailable). The signal and trade rules did not change.

The quick-start guide now describes those checks and says all enabled checks must pass. This makes the waiting state easier to inspect without adding another table row. The diagnostic describes the latest completed evaluation, not a full history of every rejected candidate, and it is not a prediction. Its text fit and novice comprehension are not verified; no Pine compile, chart render, or user session was run. TradingView's [table guide](https://www.tradingview.com/pine-script-docs/concepts/tables/) notes that table size and available chart space affect whether text remains visible, so visual fit remains a required UI gate.

The next concrete verification remains Pine compile/render plus replay of the idle and pending states; then review the text with a novice and check that every reported gate matches the code on supported feeds. Keep the existing C2a rules fixed during that review. This is a usability explanation, not an edge improvement.


## Beginner documentation: indicator OHLC same-bar convention — 2026-12-17

The quick-start guide now explicitly says historical chart candles do not reveal the order of intrabar touches. In the indicator state machine, a bar that reaches both the stop and main target is resolved stop-first; the modeled fill bar checks for a stop but does not credit a target until a subsequent chart bar. This documents the indicator's current OHLC convention only. The separate Strategy Tester implementation still has its own broker-emulator timing and parity limitations documented above; this statement must not be generalized to it or to broker execution.

No signal logic or reported performance changed. The guide explains an existing model assumption. No Pine compile, chart replay, Strategy Tester comparison, or user-comprehension review was run.


## Beginner state-path audit: pending cancellation levels — 2026-12-17

Comparing the live indicator and quick-start guide with the beginner product spec revealed one hidden state transition: while pending, the model can cancel if price reaches either its zone-edge invalidation (`inv_sl_px`) or its extension invalidation (`inv_tp_px`) before entry. The dashboard showed entry, planned stop, target, and expiry countdown, but did not display those two pre-fill cancellation levels; the planned stop could be mistaken for the cancellation threshold.

The dashboard now includes the exact zone-edge and extension prices in the pending “Next condition” text and labels the planned post-fill stop “Stop if filled.” The guide explains the model's open-first check and its intrabar convention: if the bar opens past a cancellation level, it cancels; otherwise, if the bar touches entry and cancellation in the same candle, the model prioritizes the entry touch. This is an OHLC ordering rule, not a claim about the true path. Setup/fill/trade rules were not changed.

This resolves the missing explanation in source and guide, but does not establish that the longer dashboard cell fits common chart layouts or that novices understand the cancellation hierarchy. Pine compile, visual render, replay of open-through and dual-touch cases, and comprehension review remain outstanding. There is no user-visible runtime proof until those checks are performed.


## Beginner feed identification: show exchange prefix — 2026-12-17

The dashboard previously displayed only `syminfo.ticker`, which omits the exchange/feed prefix. That made two data feeds for the same market look alike in the indicator panel. TradingView documents `syminfo.tickerid` as the chart dataset's ticker identifier, including the exchange prefix and potentially dataset modifiers; its alert placeholders support `{{exchange}}:{{ticker}}`. The indicator and Strategy Tester headers now use `syminfo.tickerid`, and the indicator's named and dynamic alert messages include exchange/feed identity. The quick-start says this identifies the chart data source but does not certify it as validated for QSS. References: [TradingView chart information](https://www.tradingview.com/pine-script-docs/concepts/chart-information/) and [alert placeholders](https://www.tradingview.com/support/solutions/43000531021-how-to-use-a-variable-value-in-alert/).

This closes an identification gap, not a compatibility gap. No allowlist or empirical feed validation is implied. The change affects only display/message text; alert configuration and delivery have not been tested, and no Pine compile or visual review was performed.


## Broader strategy evidence: simulated, verified, audited, and customer outcome — 2026-12-17

A comparison of public strategy-verification material adds an important evidence ladder for a beginner-facing indicator:

- **Historical backtest:** rules applied to past bars using modeled fills and costs. It can test whether rules are mechanically coherent on that sample, but no order was executed.
- **Platform-verified account record:** trade history is synced/recorded from an account, so the figures describe what happened in that account over that period. It still does not show that another customer, broker feed, sizing model, or future period will match.
- **Independent audit:** a separate professional examination of records within a defined scope and standard; verification labels should not be called an audit unless that work actually occurred.
- **Customer result:** actual customer fills and costs under their broker/account conditions; a bot seller's own track record does not prove the customer's result.

Darwinex Zero's provider-authored explainer distinguishes backtest, verified track record, and formal audit, while noting that none substitutes for the others. Botsoto's seller-authored track-record page provides a concrete disclosure case: it presents FX Blue broker-synced records for the seller's own accounts, but also says returns are gross of software price, spread, commission, swap, and slippage and warns customer results will differ. Its page listed an Apex EUR/USD model described as trend/momentum and a Meridian XAU/USD model described as breakout/volatility; it does not provide their executable rule sets, so these are not reproducible model candidates for QSS. This is an example of how to distinguish evidence classes and disclose scope, not independent proof that those bots will be profitable for users. References: [Darwinex evidence types](https://www.darwinexzero.com/blog/backtested-verified-audited-trading-results) and [Botsoto's track-record disclosures](https://botsoto.com/track-record).

### QSS product implication

The indicator previously displayed a bare “~33–36% wins at 2.5R” line beside the chart. Even with a research label, that short number omitted the dataset, costs, market aggregation, and status of the exact Pine implementation. Replaced the row with: “Historical simulation only; Pine/Python parity and live results unverified.” The strategy panel now calls its count “Simulated trades” and its return “Simulated Net P&L.” The guide/report retain detailed research results with their scope and caveats. These text changes do not validate any result; they keep a visible performance label aligned with the current evidence.

This review reinforces a product rule: every displayed performance figure should identify its evidence class, period, symbol/feed, timeframe, sample, costs, account assumptions, drawdown, benchmark, and whether it represents simulation, paper, verified account, or audited results. Do not present a seller's verified account statistics as expected QSS or customer performance. No source reviewed establishes that any QSS setup has a verified live record.


**Source-access boundary:** I opened the linked FX Blue Apex and Meridian account pages, but their dynamic statistics did not render in this research interface. I therefore did not independently inspect those account-level values. The seller's page itself says the top-line figures were read on 19 August 2026; those are a dated seller-page snapshot, not a current-value audit. The evidence comparison above is limited to the seller's own descriptions/disclaimers and the evidence categories explained by the platform provider.


## Official Strategy Tester controls and a visible zero-cost default — 2026-12-17

TradingView's current [Broker Emulator guide](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/) documents the controls that determine how simulated trades appear: commission on entry and exit, slippage on market/stop fills, requested-price versus one-tick-through limit fills, order execution delay, margin/leverage, and whether Heikin Ashi charts use standard or synthetic OHLC. The official [Pine strategy declaration reference](https://www.tradingview.com/pine-script-docs/language/declaration-statements/) also explains that limit verification changes whether and when a limit order is considered filled. These controls are part of the strategy being evaluated, not cosmetic report options.

Static inspection of the current `qss_fvg_strategy.pine` declaration found no commission or slippage values set, so TradingView's default zero-cost assumptions remain until the user changes Strategy Settings → Properties. Its dashboard warned “Set fees/slippage,” but did not state they begin at zero. The panel now says that fees/slippage default to 0 and tells the user to enter actual costs. `START_HERE.md` now has a preflight to record account currency/capital/margin, commission/slippage, limit fill mode, order delay, and standard OHLC assumptions before interpreting or comparing a report.

This is a novice-facing guardrail, not a cost model: actual fees and slippage vary by venue, instrument, order type, time, and size. The interface cannot infer the user's broker costs, and a stricter one-tick limit setting is only a stress scenario. There is no claim that these settings reproduce real fills. TradingView's official [Strategy Tester tutorial video](https://www.youtube.com/watch?v=FKICHC0kF3o) is useful for basic navigation and reading common metrics, but it dates to 2021; current documentation should govern the newer broker-emulator settings and current UI labels.

No Pine compile, render, Strategy Tester run, fill comparison, or novice comprehension review was performed. The panel wording and quick-start edits are unverified for fit and runtime display.


## AI-assisted TradingView tutorial: preserve a reproducible run record — 2026-12-17

A recent [TraSignal Pine Script v6 tutorial](https://www.youtube.com/watch?v=ExMAvhWmvms) has an indexed companion page that outlines a full workflow: define objective rules, have a second model inspect the draft, compile it in Pine Editor, configure capital/commission/slippage, inspect Overview/Performance/Trades, inspect individual trades, export the List of Trades CSV, ask an AI reviewer to challenge the evidence, and continue with Bar Replay and paper observation. Its companion page describes the first strategy result as unprofitable. That is useful process framing, not evidence that the creator's code or reported sample is independently validated; the direct video and full transcript were not accessible through this session, so the exact chapter outline is attributed to the indexed companion page.

### What is still missing in QSS's cross-chat research workflow

The repo has a long-lived handoff and a detailed research report, but it did not yet provide one standardized record for the exact Pine revision, symbol/feed, timeframe, date range, input values, Strategy Properties, costs, fills, trade list, and interpretation associated with each TradingView report. Without that, a screenshot, a number copied into chat, or an AI summary can lose the assumptions that gave the result meaning. Added BACKTEST_RUN_TEMPLATE.md as a repeatable record. It asks the reviewer to label unknown values as missing, separate facts from inference, record evidence locations, and avoid tuning during the review. It also warns against committing private account credentials or identifiers.

This is a reproducibility aid, not an edge improvement or a test result. It does not require uploading screenshots; record available report values and keep/export the trade-list CSV where appropriate. The next eventual TradingView run should use this template before its results are interpreted or passed between chats.


## Run-record refinement: search size and holdout exposure — 2026-12-17

A second audit of `BACKTEST_RUN_TEMPLATE.md` against QSS's own repeated-search history found that the initial template captured the final run's trades and settings but not the number of candidate variants that led to it or whether the test window had already influenced selection. That omission would make a single attractive result look more independent than it is. The existing source review cites TradingView's strategy documentation and Bailey et al.'s [Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) for this multiple-search concern.

The template now records the candidate/family ID, total variants explored, selection method, frozen-spec time/revision, evaluation role (development/validation/sealed holdout/forward), and whether the run window or its outcomes were previously viewed during strategy development. This makes the record useful for distinguishing a candidate chosen before evaluation from one selected after inspecting many results. Unknown history must be marked unknown; it cannot be retroactively called untouched.

This is a research-process guardrail only. It does not repair prior exposure or change results, and no new backtest/holdout was run.


## Static alert-language audit: distinguish model events from broker fills — 2026-12-17

A source review found that the indicator dashboard labeled an entry as a “Modeled fill (not broker),” but several named and dynamic alerts said simply “Limit Filled,” “FILLED LONG/SHORT,” “TP2 HIT,” or “SL HIT.” A novice could read the notification without the dashboard context and mistake a model event for an actual order execution.

Updated the indicator's named alert titles/messages and dynamic messages to label setup-arm events as model events, fills as “MODELED FILL (NOT BROKER),” and exits as model-detected target/stop events. `QSS_REFERENCE.md` now explains the language and reminds users that existing TradingView alerts retain their creation-time script snapshot; recreate them to use the current wording. No signal, fill, exit, or order logic changed.

This is a wording safety change only. Pine compilation, alert configuration, notification delivery, and rendered title/message length remain unverified. It does not transform the model event into a broker confirmation.


## Script-selector clarity: make the Strategy Tester role explicit — 2026-12-17

A static first-use audit found that the Strategy Tester declaration used the short title `QSS FVG`, the same short name as the chart indicator. Its full title said “Strategy,” but did not say “simulation only.” This makes it easier for a beginner to select the wrong script or confuse a broker-emulator event with an order-entry tool.

Renamed the Strategy Tester title to `QSS FVG C2a Strategy Tester [Simulation Only]` and its short title to `QSS Sim`, then added a source comment that it does not send orders to a broker. The quick-start and full guide now use that visible identity and explain its role. No strategy conditions, orders, or outputs changed.

This improves naming/expectation-setting only. The title's actual display/truncation and Pine compilation have not been checked in TradingView. The script can still produce broker-emulator simulated order-fill alerts; those are not broker confirmations.


## Broader evaluation workflow: what the next step actually is — 2026-12-17

The additional source check supports a practical distinction between “the strategy report looks complete” and “the tool is ready to guide a beginner”:

- TradingView's current [strategy FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies/) says that Pine strategies run on one symbol dataset at a time; cross-market comparison requires separate runs and exported results. It also says Pine does not submit orders to integrated brokers or TradingView Paper Trading, and describes historical/realtime differences and higher-timeframe data as repainting risks. Its troubleshooting guidance says a report may need a reasonable sample (it gives 100 simulated trades as an ideal), but this is a platform heuristic, not a universal statistical pass threshold.
- TradingView's [Broker Emulator guide](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/) lists commission, slippage, limit-fill verification, execution delay, and Heikin Ashi fill mode as explicit simulation controls. A beginner can easily compare two charts while accidentally changing the experiment through these properties.
- A large historical study of 888 Quantopian algorithms found that familiar backtest summary metrics, including Sharpe ratio, had little power to predict out-of-sample performance in that sample, while the amount of backtesting was associated with a larger in-sample/out-of-sample gap. This does not directly quantify QSS, but it supports recording search history and judging the whole distribution of outcomes rather than celebrating the best cell. See [Wiecki et al., “All That Glitters Is Not Gold”](https://community.portfolio123.com/uploads/short-url/3WHpAUOzhCG8QAUez71HpoWnA62.pdf).

### Updated next step for QSS

Do not add another filter or optimize another signal family yet. The highest-value next work is to freeze one shared execution contract for the existing C2a setup across the Pine indicator, Strategy Tester, and Python lab, then prove the event-by-event parity on the exact same standard-OHLC bars. The contract must settle opening gaps and better-price passive fills, bracket anchoring, bars that touch both entry and invalidation, and bars where stop and target are both reachable. A passing script compile alone will not settle these behaviors.

Once the contract is written, the sequence is: compile the two Pine drafts; replay a small named boundary-case matrix; reconcile Pine and Python timestamps/prices; only then regenerate TRAIN results under recorded per-symbol costs and settings. Preserve the previously inspected holdout. After that technical gate, test whether a novice can explain the chart states, current blocking condition, estimated risk, and the difference between a model alert and an order. Keep paper-forward observation and any broker automation as later, separate stages.

This is a curated gap analysis of selected videos, papers, official docs, and public model examples. It is not exhaustive coverage of every tutorial, and it cannot establish that an outside model or QSS is profitable. TubeAlfred's transcript access was unavailable during this latest pass, so no claim is made that new videos were directly consumed. No Pine compile, replay, backtest, or novice study was run for this update.


## Source-to-source contract audit — 2026-12-17

Created [EXECUTION_CONTRACT_DRAFT.md](EXECUTION_CONTRACT_DRAFT.md) as a proposed single reference for standard-OHLC C2a event timing and order handling. It is explicitly a draft: its proposed planned-limit bracket convention and OHLC path handling are not adopted as verified behavior until TradingView replay and Pine/Python comparison show they can be implemented consistently.

The source comparison identifies three concrete parity gaps: (1) the indicator and Python passive-fill branches do not traverse the full inferred intrabar path when entry and invalidation levels share a bar, while the Strategy Tester submits a resting limit and later cancels on a bar-range invalidation; (2) indicator/Python risk brackets rebase around the better opening fill, while Strategy Tester quantity and brackets are calculated from the planned limit; and (3) Python resolves stop before target per bar, whereas TradingView's default broker emulator follows an inferred OHLC path. The strategy's experimental reclaim mode has a separate next-open bracket-timing mismatch.

These are static source findings, not measured trade discrepancies. The draft proposes one deterministic standard-OHLC event order and a planned-level bracket basis because the Strategy Tester can place its bracket at arm time without recalculation-on-fill. That proposal may need revision if TradingView replay cannot demonstrate the same sequence. No Pine code was changed; no compile, replay, backtest, or parity test was run.


## Beginner diagnostic refinement: keep all signal checks visible — 2026-12-17

A source review found an inconsistent idle-state explanation: if RVOL was missing or below its threshold, the next-condition row omitted the latest up/down gap sizes and middle-candle directions. Updated `qss_fvg.pine` so those values remain visible alongside RVOL even when volume blocks. A follow-up wording pass labels each gap as pass, below minimum, or no gap and states whether the required middle candle color is present.

No signal or trade logic changed. This is a source-level wording/layout change only. Pine compilation, rendered fit, and novice comprehension remain unverified.


## Beginner diagnostic wording: show pass/fail in plain labels — 2026-12-17

Refined the idle dashboard checks to show each directional gap as `pass`, `below min`, or `no gap`, and each required middle-candle color as `yes` or `no`. The RVOL label uses `pass`, `below min`, `off`, or `unavailable; blocks`. This reduces the need for a new chart user to infer what a ratio means. The message is longer; visual fit and comprehension remain unverified. No signal/trade logic or historical results changed.


## Official publishing guidance: report sample context — 2026-12-17

TradingView's current [script-publishing guide](https://www.tradingview.com/pine-script-docs/writing/publishing/) recommends a realistic starting capital, nonzero commission/slippage approximations, sustainable risk, and a reasonable dataset with ideally 100 or more simulated trades. It also says authors should verify the report, explain default properties, and resolve report warnings before publication. Its [publishing rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/) prohibit unsubstantiated performance claims and require realistic descriptions of strategy behavior.

QSS already states the default 0-cost assumption and asks users to enter their actual fees/slippage. Broker cost defaults cannot be set generically without inventing a broker assumption, so the Strategy Tester dashboard continues to display the zero-cost warning. A static UX update adds sample context: fewer than 100 closed trades is labeled small; 100 or more is still explicitly labeled simulation. TradingView's “ideally 100+” is educational guidance, not a universal statistical sufficiency test or evidence of edge.

No Pine compile, Strategy Tester run, visual-fit review, or publication check was performed. QSS is still a research draft; these recommendations do not imply it is ready to publish.


## Recent public AI-indicator comparison: a discovery lead, not verified evidence — 2026-12-17

A recent FXStreet video, [“I Tested 7 FREE TradingView AI Indicators: Do Any Actually Work?”](https://www.youtube.com/watch?v=r5zdogDG7Ko), appeared in current YouTube search results. Its indexed description says the presenter used ChatGPT Astra to translate indicator code into testable rules and tested seven free indicators on two years of EUR/USD 4h data; the indexed summary says one reportedly remained profitable after trading costs. Search-indexed FXStreet social copy reports a 38.65% win rate for its named ML Momentum Oscillator example and explicitly frames costs and win rate as important. These are publisher/creator claims only.

**Access/evidence limit:** TubeAlfred returned insufficient_credits (0 available), and the web reader could not open the video or expose its full transcript. The underlying Pine code, trade list, exact cost/slippage values, position sizing, date boundaries, instrument feed, selection history, and independent reproduction were not available in this pass. Therefore none of the performance figures should be treated as verified, comparable to QSS, or proof that a model is profitable.

**Useful process lesson, with that caveat:** translate each indicator into explicit entry/exit rules, compare them under common symbol/timeframe/date/cost assumptions, and evaluate expectancy/distribution rather than choosing by win rate. This is consistent with QSS's run template and cost-aware research practice, but adds no candidate signal to QSS. To use this case more strongly, the full video/transcript and exact trade-level assumptions would need review and reproduction; no such test was run here.


### Indexed model-name detail — access-limited

The indexed video description lists seven names: Machine Learning: Lorentzian Classification; SuperTrend AI; kNN-based Strategy; AI Channels; Machine Learning Momentum Oscillator; Machine Learning Moving Average; and Machine Learning: Logistic Regression. The titles suggest a mix of classifier, trend, channel, and oscillator/average approaches, but that family labeling is only inferred from names. The Pine source, complete rules, fills, individual trade list, and comparison settings remain unavailable; do not treat the list as a technical review of those models.


## Engineering case study: Lorentzian Classification parity discipline (2026-12-17)

### What was inspected

Reviewed the public AI Edge Lorentzian Classification repository and its validation policy. The repository describes the TradingView model as a nearest-neighbor classifier using Lorentzian distance: it compares the current bar's feature vector with historically similar bars. The project explicitly says this is a classifier, not deep learning and not an autonomous trading agent. Its Python, Rust, Lean, and MQL5 implementations are ports of the Pine reference; the project's stated purpose here is reproducibility across implementations, not evidence that the model makes money. See the [project overview](https://github.com/artificial-intelligence-edge/lorentzian-classification) and [validation policy](https://github.com/artificial-intelligence-edge/lorentzian-classification/blob/main/docs/validation.md).

### The transferable quality practices

- Pin the reference source and its revision, then record the port revision, market/feed, timeframe, date range, exact settings, compared output fields, known platform differences, reviewer, and date.
- Treat exported TradingView/Pine series as a named reference fixture. Compare each output column under a stated contract: numeric features can use an explicit tolerance; discrete directions and event flags should match exactly when the same data and semantics allow it.
- Save mismatch tables and reproducible settings with the fixture. A screenshot can help explain a mismatch, but raw event-series comparison is stronger evidence.
- Include non-default settings in the coverage plan. A matching default run does not establish that toggles, alternate thresholds, or other supported combinations behave correctly.
- When platforms differ in feeds, bar construction, precision, or order timing, explain and isolate the difference instead of silently relaxing parity.

These practices are engineering inspiration, not a claim that this third-party model or its strategy is profitable. A highly reproducible model can still have negative expectancy; popularity, open source, and implementation parity do not establish an edge.

### QSS application

QSS's immediate quality bottleneck is still runtime verification. Before interpreting results for beginners, establish one shared C2a event contract and a reference run that records the exact Pine revision, symbol/feed, timeframe, date window, inputs, chart type, commission, slippage, margin, and order-processing assumptions. Export confirmed setup, fill, cancellation, expiry, stop, and target events with timestamps and prices. Compare Pine indicator, Strategy Tester, and Python outputs on the same bars; use exact equality for discrete event identity and a documented price tolerance only where platform precision or tick rounding requires it. Keep a mismatch ledger with the first divergent bar and its explanation.

After one default configuration matches, add a small, predeclared matrix for the inputs QSS intends to support. Do not imply exhaustive coverage if some combinations are not checked. Preserve the 2026 holdout boundary: establish and freeze the implementation and settings using permitted development data, then treat the holdout as a one-time evaluation, not a tuning surface. If mismatches require changing rules or execution semantics, update the contract and restart the affected verification; do not compare unlike systems and call it parity.

The beginner-facing payoff is practical: visible dashboard states can be backed by evidence that each label corresponds to an actual rule event, that the documented modeled fill agrees with the tested fill convention, and that the risk display uses the same stop and size assumptions as the simulation. This is a path toward trustworthiness, not a promise of profitability.

### Current status and next action

This review inspected public repository documentation only. It did not compile Pine, reproduce that project's tests, inspect every internal algorithm detail, test QSS, or run a new QSS backtest. QSS's Pine compile, chart replay, rendered dashboard, and Pine/Python event-price parity remain pending. The next step is to resolve the open items in `EXECUTION_CONTRACT_DRAFT.md`, then build the first same-data QSS reference export and mismatch ledger before using Strategy Tester numbers as product evidence.


## Follow-up source audit: C2a execution semantics (2026-12-17)

A static line-by-line review of the current indicator, Strategy Tester, and Python exit helper confirmed that the execution contract is not ready to freeze. The current sources differ in four material ways:

1. **Pending cancellation versus limit fill.** The indicator checks opening invalidation before a marketable opening fill. The Strategy Tester has already submitted a resting limit; at bar close, it enters its open-position branch if the emulator filled during the bar, so its pending-cancel logic no longer runs. A 5m bar opening through both the limit and invalidation can therefore be treated differently. Range bars with both entry and invalidation also cannot be given a “first intrabar event wins” claim from the current code.
2. **Better-price fill risk.** The indicator rebases stop/target distances around the modeled fill. The Strategy Tester sizes and attaches brackets from planned limit levels when the setup arms. A better fill can increase or decrease actual stop distance depending on direction and structure. Quantity is fixed before the fill, so the two versions have different realized account risk and R basis.
3. **Same-bar exits.** The indicator checks for a stop on the fill bar but does not check target-only outcomes on that bar. Strategy Tester brackets can fill on that bar under TradingView's inferred OHLC path. The Python `_resolve_trade()` checks stop before target and does not traverse that path. Win/loss outcomes can diverge even if entry detection agrees.
4. **Reclaim mode.** The indicator and Strategy Tester both model a next-bar market entry after a reclaim, but their bracket calculations are anchored to different moments (actual next open versus signal-bar close); keep this mode out of parity claims until separately defined.

The draft execution contract now lists three viable design paths for the pending-invalidation ambiguity: accept fill-wins-per-bar and update the indicator/Python, redesign timing to confirm before a later-bar entry, or explicitly flag and exclude ambiguous bars from parity/performance claims. It also labels the planned-level bracket approach as an unresolved design choice rather than a settled recommendation.

This review supports the diagnosis that implementation consistency is the main disconnect before beginner-facing claims. It does not establish that any alternative is more profitable. No Pine compile, replay, parity export, or backtest was run. The next gate is to choose and freeze the semantics, change all affected implementations, then verify them against TradingView before reading more into performance. See `EXECUTION_CONTRACT_DRAFT.md` for the replay matrix and detailed run identity requirements.

## Proposed next implementation experiment: emulator-aligned parity (2026-12-18)

Given the current C2a source and the user-facing goal, the recommended first experiment is to preserve the FVG/RVOL hypothesis and passive-limit entry while making the chart indicator and Python trace match the Strategy Tester broker emulator on standard 5m OHLC. This keeps the researched signal concept intact and improves comparability without pretending OHLC path inference is actual tick history. The draft proposes flagging same-bar entry/invalidation conflicts as emulator-assumed chronology, displaying planned sizing risk beside actual fill-to-stop distance, running one-tick limit verification as a separately recorded sensitivity, and keeping reclaim mode out of this parity pass. This remains a proposal: no code or results have changed, and TradingView compile/replay remains unverified. See EXECUTION_CONTRACT_DRAFT.md and its [TradingView strategy](https://www.tradingview.com/pine-script-docs/concepts/strategies/) and [broker-emulator](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/) references.


## Broader public-model audit: what the “AI” label hides (2026-12-18)

This is a source/description review of the seven model names surfaced by an indexed “AI indicator” comparison. TubeAlfred's search/transcript call still returns zero-credit errors, so these are not claims that the videos themselves were watched. The LuxAlgo findings below use its own public indicator descriptions; the capissimo/ChartPrime details use accessible public Pine source copies. No model backtest was run or independently reproduced for this report.

| Model family | What the accessible material says it does | Useful design lesson | Why it is not evidence of edge |
|---|---|---|---|
| **Lorentzian Classification** | Nearest-neighbor classifier compares current features to similar historical bars; the source project says it is a classifier, not deep learning or an autonomous agent. | Pin the reference and verify every port against exported signal series. | Classification/reproducibility does not establish profitable entries or fills. |
| **SuperTrend AI (Clustering)** | Runs a chosen ATR-factor range of SuperTrend variants, tracks recent performance, groups the scores with three-cluster k-means, and uses the selected cluster's average factor for the displayed stop. | Explain the base indicator, the parameter sweep, the performance-memory window, and what any score measures. A label score is not a probability. | It adaptively selects settings based on recent performance; the selected factor may be regime-sensitive and needs causal walk-forward evaluation. A selected “best” cluster is not an independent test. |
| **kNN-based Strategy (capissimo)** | Public Pine source describes storing feature/direction histories and classifying by nearby feature values (including RSI/ROC/CCI/volume options). Its source comments explicitly warn that signals repaint. | Clearly label classifier output and confirmation timing; audit live-bar and reload behavior before treating historical markers as stable. | The source's own repaint warning rules it out as a drop-in confirmed signal. No costs or independent profitability proof were found in the reviewed materials. |
| **AI Channels (Clustering)** | LuxAlgo describes rolling k-means over recent prices, using low/high cluster centroids for channel edges and dispersion zones. | Distinguish a descriptive zone/context layer from a trade trigger; show how the band boundaries are formed. | A clustered channel describes recent price distribution; it does not itself prove breakout expectancy or order execution quality. |
| **Machine Learning Momentum Oscillator (ChartPrime)** | The accessible source copy uses smoothed momentum-style features, historical arrays, a neighbor count, a smoothed prediction line, and bands/visual coloring. | Provide a plain-language explanation of what the oscillator, smoothing line, and bands each mean, and avoid implying predictive certainty from color. | The reviewed copy was not independently validated or tested. An ML label and oscillator display are not performance evidence. |
| **Machine Learning Moving Average (LuxAlgo)** | LuxAlgo describes a Gaussian-process-regression adaptive average with bands; its own notes say a higher forecast can make it more responsive but can overshoot. | State the forecast horizon and show how responsiveness changes; name the failure mode when the user increases responsiveness. | An adaptive fitted centerline can lag or overshoot; the description is not a results audit. |
| **Machine Learning: Logistic Regression (capissimo)** | Public Pine source describes per-bar gradient-descent retraining of a binary classifier and explicitly warns that signals repaint. | State the label/target horizon, retraining schedule, data used, and whether a signal is confirmed. | A classifier retrained on the chart's history needs a causality/repaint audit and a strict future holdout; the source warning prevents using its historical arrows as proof. |

Primary/accessible references: [LuxAlgo SuperTrend AI description](https://www.luxalgo.com/library/indicator/supertrend-ai-clustering/), [LuxAlgo AI Channels description](https://www.luxalgo.com/library/indicator/ai-channels-clustering/), [LuxAlgo Machine Learning Moving Average description](https://www.luxalgo.com/library/indicator/machine-learning-moving-average/), [capissimo kNN source copy](https://forexr.com/pine-scripts/machine-learning-knn-based-strategy-capissimo), [ChartPrime momentum oscillator source copy](https://alpha-radar.infiniti.website/script/37d463faa5b34083a394b3f3fd28f283), and [capissimo logistic-regression source copy](https://forexr.com/pine-scripts/machine-learning-logistic-regression-capissimo-2). The latter three are accessible public source reproductions; their hosting sites are not the authors. The independent SuperTrend source walkthrough is [Taught to Trade's code-level explanation](https://taughttotrade.com/supertrend-ai-clustering), not a performance study.

### What this means for QSS

The gap is not a missing “AI” model. QSS already has a deterministic, explainable signal hypothesis. The useful ideas from the public examples are transparency and careful state presentation: show the rule or feature that caused a state, define what a score means, expose the settings that alter responsiveness, and show when an output is unconfirmed or may change. Do not add adaptive clustering, a classifier, or an oscillator as confluence until the base C2a runtime, fills, risk display, and event parity are validated; otherwise extra filters can hide the existing mismatch and multiply the number of choices a novice must understand.

The stronger product sequence remains: (1) make TradingView, indicator, Strategy Tester, and Python agree under a named emulator contract; (2) validate the frozen candidate with costs and time-separated evidence; (3) test dashboard comprehension with a novice; and (4) only then evaluate a separately preregistered model or regime-context experiment. Popularity, likes, open source, and developer descriptions of adaptive behavior do not satisfy any of those gates.


## Beginner-product gap audit and recommended roadmap (2026-12-18)

The cross-video and public-model review suggests that QSS's main gap is not another indicator formula. It is the missing proof and product layer between a researched signal and a dependable learning tool. The examples are useful as design/process references: write rules in observable language, make each condition inspectable, test cost and fill assumptions, compare across markets/time, and separate signal detection from automation. Their creator-reported returns, short selected samples, and attractive charts do not establish an independently verified edge for those products or for QSS.

### Where the reviewed models differ—and what to borrow

- **Rule and parameter adaptation:** performance-scored SuperTrend clustering chooses among tested parameter values; it is not a forward-looking guarantee. Borrow visible settings and a plain explanation of what the adaptation selects. Do not borrow the “AI” label as evidence of forecast skill.
- **Classification and regression:** Lorentzian, kNN, and logistic examples classify or score features; accessible code copies warn that some repaint. Borrow explicit feature/label definitions, prediction horizon, confirmation timing, and a visible repaint status. Do not add a classifier before a deterministic baseline and non-repainting event stream are verified.
- **Price clustering and smoothing:** AI channels and Gaussian-process moving averages summarize price structure or fit a smooth estimate. These can help orientation, but do not by themselves define a complete entry/exit policy or demonstrate net returns. Borrow a clear distinction between chart context and trade instruction.
- **Workflow tutorials:** stronger process examples start with a trader-defined hypothesis, translate it into explicit checks, inspect chart examples, include costs and realistic execution, compare instruments/time windows, and treat alerts/automation as a later stage. Borrow the sequence and record keeping; independently retest every performance claim.

### Ranked gaps before novice use

1. **Truth of the displayed events (release blocker):** both Pine drafts still need TradingView compilation. The indicator, Strategy Tester, and Python disagree in statically identified pending-fill/invalidation order, bracket anchoring, and same-bar exits. No metric or beginner explanation can compensate for a model that has not passed compile and event-by-event parity.
2. **Honest entry/exit timing:** choose and document one executable bar-based contract, including the standard-OHLC path, opening gaps, limit verification, same-bar entry/invalidation overlap, stop/target ordering, and expiry. Label any event that depends on inferred OHLC chronology as assumed. A chart bar is not tick history; simulated fills are not broker fills.
3. **Risk clarity at the decision point:** show planned sizing risk and actual modeled fill-to-stop distance separately when they diverge. Explain quantity assumptions (feed, point/contract value, account currency, lot minimum/step), commissions and slippage, and gap exposure. Never present calculated size as a guaranteed maximum loss.
4. **Understandable “why” states:** for each setup, show passed/failed checks, the current state, the next condition, and the exact cancel/expiry reason in ordinary language. Teach candles, timeframe, feed, support/resistance/imbalance, and risk before asking a beginner to interpret labels. Preserve textual labels so color is not the only carrier of meaning.
5. **Small-screen and first-use evidence:** inspect chart overlays and dashboard at the user's common screen sizes and normal zoom, then run an uncoached first-time walkthrough. Ask the learner to explain what the tool is waiting for, what invalidates it, what each line means, what the alert does, and what could make the modeled result differ from a real trade. Record errors before changing copy/layout.
6. **Research evidence attached to every result:** bind metrics to a source revision, feed, timeframe, date range, costs, order assumptions, size, sample count, per-market/per-year distribution, drawdown, and search history. Keep the preserved time holdout sealed until rules/code/costs are frozen. Report failed markets and negative results alongside aggregates.
7. **Operational boundary:** prove alert snapshot/update behavior and paper-forward model events before discussing automation. Keep indicator event, alert delivery, broker acceptance, and account fill as four distinct states. Define pause and reconciliation steps before any live execution design.

### Recommended delivery gates

| Gate | Deliverable | Exit condition |
|---|---|---|
| A. Freeze semantics | Resolve EXECUTION_CONTRACT_DRAFT.md choices without changing the C2a signal hypothesis. | Each ambiguous event has one written rule and each excluded mode is named. |
| B. Verify runtime | Compile indicator and Strategy Tester in TradingView on standard candles; replay the named boundary matrix. | No compile/runtime issue; screenshots/exports and exact settings identify the tested revision. |
| C. Match implementations | Compare event identity/time, fill, stop/target, quantity, planned and realized risk, and R across Pine and Python on identical bars. | Every mismatch is explained and either fixed or explicitly excluded. Regenerate metrics only after this. |
| D. Validate risk/evidence | Add realistic per-feed cost and contract assumptions; run only the predeclared training/holdout procedure. | Results include negative cases, costs, drawdown, frequency, search count, and no holdout retuning. |
| E. Validate beginner experience | Review chart fit, accessibility of labels, setup/cancel reasons, and the START_HERE.md path with an uncoached novice. | Novice can correctly describe the state, risk caveat, and no-order boundary; observed confusion is logged. |
| F. Paper-forward | Freeze script/settings and compare alerts/model events against chart and paper observations. | Reconciliation and pause conditions work for a defined observation window before automation is considered. |

**Recommended immediate move:** finish Gate A with the proposed standard-OHLC emulator-parity approach in EXECUTION_CONTRACT_DRAFT.md, then enter Gate B using a separate unsaved test script and standard-candle 5m chart. This is a recommendation, not an approved code change. A TradingView UI check on 2026-12-18 found the visible Pine Editor toggle did not open; no script was pasted, saved, published, or compiled. The saved layout was not intentionally saved or altered. Compile remains outstanding and the chart session must be reopened through a working editor view before claiming verification.

**Do not add an AI classifier, filter, or signal to C2a as the next step.** First prove the current deterministic behavior, improve the user-facing explanations without altering rules, then preregister any new model as a separate experiment. That protects interpretability and keeps the current holdout meaningful.


## Source-backed audit of the current QSS product (2026-12-18)

Inspected the current main-branch sources: qss_fvg.pine (blob 0e97c398a4d33ce88e453f4d4fbd02f962cd8d80), qss_fvg_strategy.pine (blob 277c32cd74970d82c7b9fb83c813727cefe1919c), START_HERE.md, QSS_REFERENCE.md, and BACKTEST_RUN_TEMPLATE.md. This was a static source/document review only; it does not establish compiler behavior, chart fit, correct fills, or novice comprehension.

### Strengths already present in the draft

- The indicator explicitly requests standard OHLC via ticker.standard and returns prior, completed signal-timeframe values through an offset HTF expression with lookahead_on. TradingView's current guidance describes this offset-plus-lookahead pattern as the robust way to keep HTF values confirmed and stable. It still needs a TradingView compile, realtime/reload check, and chart review.
- The dashboard goes beyond a colored buy/sell marker: it states current status, next condition, entry, stop, targets, stop distance, risk/size estimate, volume, basic terms/price basis, no-order alert status, and an evidence caveat. It includes explicit gap/middle-candle/RVOL pass states and custom-settings warning.
- The onboarding docs explain candle bodies/wicks, timeframe/feed, the setup lifecycle, risk-size assumptions, standard-OHLC price basis, and no-order replay practice. The strategy source labels itself simulation-only, uses 1:1 margin by default, warns that costs default to zero, and skips a trade below configured minimum size by default.
- Alerts distinguish modeled events from broker orders, and the run template records revision, candidate count, selection history, feed, costs, fill assumptions, negative outcomes, and parity evidence.

These are meaningful design foundations. The evidence does not yet show that the UI fits or that a novice can use it unaided.

### Code-level gaps that matter to a beginner

1. **Indicator versus Strategy Tester risk basis:** the indicator calculates the planned quantity display and then recalculates bracket/risk levels around the modeled fill; the strategy sizes and attaches its exits from the planned limit when it arms. On price-improved or marketable fills the user can see a different stop/risk picture from the simulated strategy result. This is an implementation/parity blocker, not a copywriting issue.
2. **Intrabar chronology:** indicator logic gives a valid same-bar limit touch priority after checking opening invalidation and may stop a newly modeled fill on that candle; Strategy Tester delegates fills to a broker emulator and later evaluates pending invalidation at bar close. Historical OHLC does not reveal the actual order of touches. The drafts must select and implement one shared model, expose ambiguous bars, or exclude them from parity claims.
3. **Unverified presentation load:** the indicator dashboard is a 12-row, two-column table, and rows can contain long prose. The chart can be viewed with many user-set inputs. No render inspection at ordinary chart sizes, narrow/mobile display, or novice usability session has been recorded. A tutorial-like copy can still overwhelm a first-time chart user.
4. **Performance summary salience:** the custom Strategy Tester table highlights trade count, win rate, and simulated net P&L with sample context and a zero-cost reminder; expectancy, average win/loss, drawdown, and profit factor live in the broader TradingView report and reference guide rather than that compact table. A beginner should be directed to the complete report and should not be left with win rate or gross/zero-cost P&L as the headline.
5. **Setting discipline:** the defaults and dashboard warn when settings depart from the research profile, but the strategy exposes research alternatives (reclaim, partial exits, replacement, date filters, compounding) near the normal workflow. Usability testing should establish whether novices can keep to the documented defaults and understand that custom values invalidate direct comparison with the baseline.
6. **Feed/contract specificity:** size calculation depends on broker multiplier, point value, currency conversion, lot minimum and step; tick volume varies by feed. The code documents these, but there is no verified per-symbol profile or account-level reconciliation. Displayed stop distance and size are estimates, not a hard-loss cap.

### New research control: log the search, not only the selected result

The existing run template already records the candidate count and whether selection followed result inspection. Preserve this. Bailey and López de Prado's Deflated Sharpe Ratio work explains that trying many candidates creates selection bias and inflates apparent performance; their method adjusts for the number of trials and non-normal returns. This does not make a small trading sample trustworthy, nor does it certify a model. For QSS, at minimum preserve every tested variant, define a frozen candidate before evaluation, and report the number of experiments and failed results. If the sample and return series support it, an appropriate multiple-testing-aware statistic can supplement—not replace—locked holdout, per-market reporting, realistic costs, and economic reasoning.

Source: [Bailey & López de Prado, The Deflated Sharpe Ratio](https://papers.ssrn.com/sol3/Delivery.cfm/SSRN_ID2460551_code87814.pdf?abstractid=2460551). TradingView references: [confirmed higher-timeframe data](https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes/), [repainting](https://www.tradingview.com/pine-script-docs/concepts/repainting/), [broker emulator and conservative limit fills](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/), and [strategy properties](https://www.tradingview.com/support/solutions/43000628599-strategy-properties/).

### Updated immediate product decision

Do not add a new model yet. The highest-value next sequence remains: (1) choose shared fill/bracket/exit semantics, (2) compile both scripts and verify the confirmed-HTF behavior in TradingView, (3) replay and reconcile events/prices/size against Python, (4) only then interpret performance, and (5) test the 12-row dashboard and default-settings path with a novice. This review found a strong explanation layer in source, but no runtime or user evidence to claim high-quality beginner readiness.

TubeAlfred search was retried on 2026-12-18 and again returned insufficient credits (0 available); those requests did not run. This addition relies on current public Pine documentation and statistical literature plus static repository review. It does not claim the additional tutorials were directly watched.


## Broader product and bot benchmark: what a strong report should reveal (2026-12-18)

### Evaluation dashboard pattern — Universal Signal Backtester

LuxAlgo's Universal Signal Backtester is a useful interface example: it accepts predefined or user-supplied indicator signals, simulates configurable TP/SL ladders, and reports P&L, win rate, Sharpe, profit factor, recovery, stagnation, and a time heatmap. Its published documentation explains what drawdown/profit factor mean and warns that high win rate alone is not enough. Borrow the metric explanations and full risk summary, not its claimed results or optimization loop. Its own library page says cost simulation is off by default; the tutorial describes a Suggested TP metric and filters. Per-day/hour slices and target optimization can become another large parameter search, so they must be recorded and validated out of sample rather than used to cherry-pick a favorable session. LuxAlgo also documents that its internal optimizer can disagree with TradingView's strategy engine because their order-opening logic differs—direct confirmation that even a convenient on-chart dashboard needs an execution-parity check.

Sources: [Universal Signal Backtester description](https://www.luxalgo.com/library/indicator/universal-signal-backtester/), [LuxAlgo performance metric guide](https://docs.luxalgo.com/platform/charts/strategies/performance), [LuxAlgo optimizer limitation](https://luxalgo.netlify.app/backtesting-system/s-o/optimization/).

### Trade-by-trade replication pattern — Pine to MT5

A published Pine-to-MT5 comparison report (Funded Engineering, October 2026) is a useful engineering format, not a profitability example. It records exact Pine source/data/settings, compares every trade, and categorizes mismatches. Its report says a direct port matched 280/637 TradingView trades; a later build matched 520/637, while the remaining differences were attributed to explicit rule differences, feed, spread/ticks, and warm-up. The report further notes that TradingView bars opened at :02 while the other platform used :00; this changed which bar closed above a channel. Its one-month Python replication matched 35/35 trades using TradingView's own bars, but the full cross-platform run was a strategy tester, not live/demonstration performance, and the author sells migration services. Borrow its mismatch ledger and exact data identity; do not treat its service claims as independent evidence of a trading edge.

Source: [From TradingView to MT5, trade by trade: verification report](https://fundedengineering.com/reports/fundedengineering-pine-to-mt5-report.pdf).

### Performance disclosure example — Gold AI report

Gold AI Research published a technical report that reports a 316-trade TradingView/OANDA XAUUSD backtest, a 45.9% win rate, PF 1.91, average +0.52R, and 23.1% maximum drawdown; it also names 13 consecutive losses, a stronger recent three-year period, and weaker long-run periods. It describes about 2% risk per trade and daily/total loss stops. The report is published by the strategy's own provider under the label “Independent Verification”; its rules are proprietary, so this is not a genuinely independent audit of the strategy or a reproducible proof of profits. It also says swap and reopen spread spikes/order delay were excluded. Treat it strictly as a disclosure-format example: win rate, payoff, drawdown, streaks, regime concentration, costs, exposure controls, and omissions should appear together. Do not borrow its risk limits or performance expectation.

Source: [Gold AI Research technical report GAR-2026-11](https://goldai.site/report.pdf).

### Additional release requirements for any future bot

A single-symbol Pine strategy cannot, by itself, reliably police account-wide exposure across other charts, positions, and manual orders. The examples reinforce that “risk per trade” is not the whole safety layer. If the project later moves from a decision-support indicator to an automated bot, separately specify and test portfolio position caps, daily/overall loss pauses, duplicate-alert/idempotency handling, stale/missed alert behavior, broker acknowledgements/partial fills, reconnect/retry behavior, manual intervention, and reconciliation to actual broker positions. TradingView's current documentation says alerts are created separately from the script and store a snapshot of script/inputs/chart context; changing code or chart settings does not update the running alert. Its docs also distinguish indicator alert() events from strategy broker-emulator order-fill alerts, and explicitly say webhook alerts are not designed as a broker execution guarantee. The current QSS indicator is simulation/notification only, so these bot controls are a later, separate gate.

Sources: [TradingView alert snapshot and setup](https://www.tradingview.com/pine-script-docs/faq/alerts/), [indicator vs strategy alert events](https://www.tradingview.com/pine-script-docs/concepts/alerts/), [TradingView webhook guidance](https://www.tradingview.com/support/solutions/43000722015-using-credentials-for-webhooks/).

### What this changes in the QSS roadmap

- Keep the main indicator dashboard focused on current setup state and risk; do not turn it into a performance-optimization heatmap. Keep the Strategy Tester result review separate and guide beginners to net results after costs, profit factor, max drawdown, expectancy/average win-loss, trade count, and loss streaks.
- Add a trade-by-trade difference ledger to the parity evidence: exact bar timestamp/session alignment, source revision, symbol/feed, event type, prices, size/risk basis, close reason, and a single evidence-backed cause for each mismatch. Record warm-up/data range and any lower-timeframe data used.
- Treat account-wide circuit breakers and alert-to-broker reconciliation as a bot project after the indicator's alert/model parity is proven. Never let a high win rate or on-chart heatmap stand in for those controls.

These additional examples did not alter any Pine rules or the C2a research conclusion. Full videos were not accessed through TubeAlfred because its zero-credit limit prevented requests; the LuxAlgo official library/docs and public technical reports were reviewed as written sources.


## Additional verified source notes (2026-12-18)

The following examples were found through public descriptions/reports because TubeAlfred search is still out of credits; none are represented as videos watched in this follow-up.

- LuxAlgo's official Universal Signal Backtester page describes configurable signals, targets/stops, costs, and a richer dashboard (P&L, win rate, Sharpe, profit factor, recovery, stagnation, heatmap). Its official performance guide explains the metrics and cautions that win rate alone is incomplete. However, that tool's own page says simulated costs are off by default, and its optimizer documentation says its internal engine may differ from TradingView's Strategy Tester. Useful as a metric-explanation UX reference; not proof of a signal's profitability or an execution model to copy blindly. [Official indicator description](https://www.luxalgo.com/library/indicator/universal-signal-backtester/), [performance guide](https://docs.luxalgo.com/platform/charts/strategies/performance), [optimizer caveat](https://luxalgo.netlify.app/backtesting-system/s-o/optimization/).
- Funded Engineering's October 2026 Pine-to-MT5 case report is useful as a trade-by-trade parity evidence format, not a profitable-model claim. It documents source/data/settings and labels causes of mismatches; the report gives 520 identical trades out of 637 and attributes remaining differences to design, feed, spread/ticks, and warm-up. It also shows how bar-boundary offsets (:02 vs :00) affect signal construction. It is vendor-authored, not live-performance evidence. [Report](https://fundedengineering.com/reports/fundedengineering-pine-to-mt5-report.pdf).
- Gold AI Research's November 2026 XAUUSD report reports win rate, profit factor, average R, drawdown, long losing streak, regime performance, transaction-cost assumptions, and missing swap/reopen-spread effects. The strategy provider authored it, rules are proprietary, and “independent verification” refers to reimplementation on TradingView/OANDA rather than an external audit. Use only as a disclosure-format example, not verified profit evidence or a risk template. [Report GAR-2026-11](https://goldai.site/report.pdf).
- TradingView's current Alert documentation says alert triggers do not create running alerts by themselves; the user creates alerts separately, which save a snapshot of script, inputs, symbol, and timeframe. It distinguishes indicator script events from strategy broker-emulator fill events, and its webhook credential guide says alerts are not designed as automated trading. QSS's messages correctly mark modeled events, but alert setup/recreation and delivery still need paper-forward verification. [Alert FAQ](https://www.tradingview.com/pine-script-docs/faq/alerts/), [alert event types](https://www.tradingview.com/pine-script-docs/concepts/alerts/), [webhook guidance](https://www.tradingview.com/support/solutions/43000722015-using-credentials-for-webhooks/).

### Revised priority from the external examples

The next evidence artifact after choosing the execution contract should be a **trade-by-trade mismatch ledger** that includes exact source hash, feed, session/bar-open timestamps, warm-up range, event/time, entry/exit/stop/target, planned and realized risk, and one verified cause per difference. Aggregate P&L agreement is insufficient. For user-facing performance, keep the active-state dashboard distinct from the full Strategy Tester performance report; teach net-after-costs, profit factor, drawdown, expectancy/average win-loss, sample size, and losing streaks. Do not put an optimizer/heatmap in front of novice users without search-history and holdout controls. If the product later becomes a bot, add account-wide exposure limits, loss pauses, duplicate/stale alert handling, broker acknowledgement/partial-fill tracking, and reconciliation as a separate system gate.


## Beginner-facing performance disclosure: regulator and investor-education lens (2026-12-18)

This section uses U.S. regulator and investor-education guidance as a product-design reference, not a legal determination about QSS. Applicability depends on the product, market, claims, and who distributes it; this project has not been reviewed for legal compliance.

CFTC educational material warns that simulated trading may not reflect actual market conditions, trader loss tolerance or margin capacity, spread/slippage, liquidity, or commissions, and that cherry-picked periods can make a system look stronger. Investor.gov says backtests are hypothetical, past performance is not a forecast, and good/bad market conditions should both be visible. FINRA's auto-trading advisory flags unsupported returns, “beginner-friendly” or risk-free claims, and vague AI claims as risks for retail users. NFA's hypothetical-performance guidance—applicable to specified member promotions—requires assumptions and limitations to be presented prominently near the results, illustrating a sound UI principle even where those specific rules may not apply.

Product requirements derived from these sources:
1. Put “simulation” and its test window/feed/cost assumptions beside every Strategy Tester result summary. Keep the caveat at similar visual prominence to P&L or win-rate text; a link to a distant handbook alone is inadequate.
2. Show the drawdown and longest losing streak with win rate/P&L when space allows; explain that simulated stops may fill differently, that losses can cluster, and that the stated per-trade risk estimate does not establish account-level suitability.
3. Label results by evidence type (historical simulation, paper forward, broker-verified) and never use these labels interchangeably. Show negative markets/periods and the benchmark, not only the strongest examples.
4. Describe any AI feature by its actual method and output. QSS's C2a core is deterministic; do not label it “AI-powered” or imply prediction/profit optimization based on the use of AI during coding.
5. For future automation, explain what account context is not considered by a single-symbol script (other positions, manual orders, personal financial circumstances) and require explicit human oversight/reconciliation before any execution layer.

Sources: [CFTC commodity trading system advisory](https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/fraudadv_tradingsystem.html), [Investor.gov performance claims bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-47), [FINRA auto-trading risks](https://syndication.finra.org/content/know-risks-auto-trading-services-offered-unregistered-entities), and [NFA hypothetical performance notice](https://www.nfa.futures.org/rulebooksql/rules.aspx?Section=9#9025).

**QSS comparison:** the current draft labels the Strategy Tester as simulation-only, identifies 1:1 margin, zero fees/slippage by default, sample count, and model-vs-broker uncertainty; the indicator dashboard also identifies modeled fills and its unverified evidence status. These are positive foundations. Remaining work is to verify the visual prominence and fit in TradingView, ensure the active setup and performance result panels display the assumptions where the user needs them, and test comprehension without guidance. No compile or visual inspection has been completed.


## Documented systematic strategy family: trend following / time-series momentum (2026-12-18)

The broader model search found a more useful benchmark than another “AI bot” sales video: peer-reviewed research on simple time-series momentum in futures and managed-futures trend following. Moskowitz, Ooi, and Pedersen (Journal of Financial Economics, 2012) studied 58 liquid equity-index, currency, commodity, and bond futures/forwards over more than 25 years. They report that a market's own past return predicts returns over approximately 1–12 months, with partial longer-horizon reversal; the paper studies a diversified portfolio. Hurst, Ooi, and Pedersen's AQR research extends a hypothetical trend-following study to 1880–2013, combining 1-, 3-, and 12-month signals across up to 67 markets, volatility-sizing positions, targeting portfolio risk, and subtracting estimated transaction costs and modeled fees. The authors explicitly disclose that cost assumptions are estimated and that results are hypothetical.

These are stronger process/model references than a sales page because the idea, asset universe, horizon, portfolio construction, risk scaling, costs, and limitations are published. They still do not establish a live audited account or validate QSS. The authors are partly affiliated with a commercial manager, data and historic market structure differ from a modern retail 5-minute chart, and the method is not a directly transferable Pine entry rule. Do not port their signal or risk target into QSS.

What is useful for QSS:
- A high-quality strategy can have a lower win rate if average wins, losses, turnover, and costs produce favorable expectancy; don't tune only to a 55% win-rate goal or label the 2.5R target as an achieved reward:risk.
- Risk per trade and profitability are separate from portfolio risk. A single-symbol indicator does not capture correlated exposure across several charts, so multi-market deployment later needs portfolio-level sizing and loss controls.
- Diversification, risk targeting, and low turnover are structural characteristics that deserve separate tests; they are not filters to add by intuition. A QSS extension would need a registered hypothesis and comparison against the frozen baseline.
- Report model horizon and rebalancing assumptions in plain language. Monthly trend evidence should not be presented as direct evidence for five-minute FVG/zone signals.

Sources: [Moskowitz, Ooi & Pedersen (2012), Time Series Momentum](https://fairmodel.econ.yale.edu/ec439/mosk.pdf), [Hurst, Ooi & Pedersen (2014), A Century of Evidence on Trend-Following Investing](https://www.trendfollowing.com/whitepaper/Century_Evidence_Trend_Following.pdf), and [Hurst, Ooi & Pedersen (2020), You Can't Always Trend When You Want](https://www.aqr.com/-/media/AQR/Documents/Journal-Articles/JPM-You-Cant-Always-Trend-When-You-Want.pdf?sc_lang=en).

This broadens the model survey to include a documented systematic strategy family. It remains a literature review, not a new QSS strategy experiment; Pine rules and backtest results were not changed.


## Reclaim-mode source audit: distance and expiry semantics (2026-12-18)

A line-level comparison of the current indicator and Strategy Tester found additional reclaim-mode differences beyond the previously documented bracket timing. This is a static source audit only; no TradingView replay or measured trade comparison was performed.

- In `qss_fvg.pine`, a touched bar arms reclaim if it closes past the limit. The configured distance band is checked on the next bar's standard open; a qualifying modeled entry is priced at that open. The expiry condition only runs while reclaim is not armed, so the already-armed state can persist beyond the maximum wait count until the next open qualifies or invalidates.
- In `qss_fvg_strategy.pine`, the touched bar's close must itself be within the reclaim band before it submits a market order. Its stop and targets are calculated from that close, while the order fills on a later tick/open. Before entry, it can expire at the configured HTF wait count when the current bar does not touch the limit.
- Therefore the optional branches can differ on which setups qualify, whether an aged setup remains pending, the entry price, and the stop/target/R basis. Similar names and default inputs do not imply parity.

**QSS consequence:** Keep reclaim mode out of shared indicator/Strategy Tester/Python performance comparisons and out of beginner-facing recommendations until one common state machine is chosen, implemented across each version, and replayed. Either unify (a) whether the band applies to the touch-bar close or next-bar open, (b) expiry after reclaim arming, and (c) bracket/quantity basis, or label the branches as separate experiments. Current source anchors: [indicator reclaim block](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg.pine#L234-L260), [indicator pending expiry](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg.pine#L335-L351), [Strategy Tester reclaim/expiry block](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg_strategy.pine#L270-L352). The details are also in [EXECUTION_CONTRACT_DRAFT.md](EXECUTION_CONTRACT_DRAFT.md).

## Full tutorial transcript review: workflow lessons and evidence limits (2026-12-18)

### What was reviewed

TubeAlfred was unavailable for this pass: both requested video queries returned an insufficient-credits response (0 credits available). I instead opened the public YouTube pages and reviewed their English auto-generated transcript exports directly. Captions can contain transcription errors, so the timestamped videos remain the primary references:

- [AI Pathways — How To Actually Build an AI Trading Bot With Claude (3 Hour Course)](https://www.youtube.com/watch?v=gJLKVsIqiTE), published 2026-11-07; the video is approximately 3 hours 8 minutes. Relevant chapters in the creator's description: Architecture (5:36), Logic (34:24), Proof & Backtesting (1:10:53), AI Layer (1:49:21), Harness (1:56:46), Risk & Safety (2:07:46), Adapt (2:25:14), and review/bonus material (2:34:30 onward).
- [Michael Automates — All Steps to Creating a GREAT Trading Strategy with AI (TradingView + PineScript + ChatGPT o3)](https://www.youtube.com/watch?v=PIc8yzBm4yo), published 2025-07-02; approximately 29 minutes.

This is a review of the teaching content and workflow, not an audit of either creator's code, data, broker fills, or performance. Both videos include community, product, or service promotions. Treat their performance numbers as creator-reported examples, not independent evidence that the systems are profitable.

### AI Pathways: the transferable system workflow

The course organizes development as **ALPHA**: Architecture, Logic, Proof, Harness, Adapt. Its strongest transferable lesson is that a trading bot is a system around a strategy, not just a signal generator. The course explicitly separates market data, exact rules, test harness, risk checks, execution, logs/alerts, and ongoing review.

Useful practice to carry into QSS:

1. **Architecture:** keep settings, rules, data assumptions, code, test records, logs, and change history explicit. Ask for reproducible outputs that can be compared with stated expectations. Never treat a prompt or generated Pine code as proof that a rule is correct.
2. **Logic:** define the instrument, timeframe, data source, setup, filters, entry timing, exit, invalidation/stop, and size before coding. In the course's vocabulary these are the parts of a rule, not details for the AI to invent. For QSS, each chart event should say what condition occurred, what price/time is used, what cancels the setup, and what a plotted risk level means.
3. **Proof:** check the test mechanism itself with known-answer examples, include fees/slippage from the start, use feasible execution timing, set minimum sample and robustness checks, record all tried variants, and preserve a genuinely unseen evaluation period. A holdout ceases to be unseen once results influence changes. Use walk-forward or new forward data after that point.
4. **Harness:** compare the intended event and fill with what the platform or broker actually records; detect stale/missing data and duplicate actions; log why an event was accepted, rejected, expired, or changed. The tutorial uses the backtest-to-paper comparison as an operational check, not as a substitute for a good strategy.
5. **Adapt:** define review and kill criteria before observing outcomes, keep rule changes in a proposal/test path, and preserve a change log. Separate code maintenance from a discretionary change to the trading hypothesis.

The course's **alert → approve → automate** ladder is especially relevant to a future beginner product: a clear signal and explanation should come before any execution automation. QSS is currently a TradingView indicator/Strategy Tester project, not a broker bot; the course's account plumbing, API operations, and automated-order controls are future scope, not features to imply today.

### AI Pathways: limits in the demonstration

The creator reports strong historical returns for a long-term ETF/core-plus-sleeves portfolio, but the reviewed video is not independent verification. Its advertised “locked test” framing is not enough on its own: the course also explores many candidate strategies, filters, and refinements, and later discusses results on test periods. Any period repeatedly inspected to select ideas is research data, even if it was initially named a holdout. A later untouched period or prospective forward sample is needed for a clean final check.

The course describes testing more than a thousand filter combinations and a large candidate funnel. This is useful as an example of logging search breadth, but selection across many trials creates multiple-testing and selection-bias risk. Neighboring parameter checks and a cost stress test help; they do not erase a search process that reused the evaluation data. Creator-reported P&L, drawdown, thresholds, and sample counts are not imported into QSS as target metrics.

The AI/news layer is presented as an optional qualitative overlay on a slow-moving core. The creator acknowledges model variation and that the AI decisions are not cleanly backtestable. For QSS, keep the signal engine deterministic and explainable. An AI assistant can help describe or review a setup, but should not silently change a signal, fabricate a historical decision, or be presented as a proven trading edge.

One security lesson needs stricter handling than the tutorial's prompt-based setup: an instruction telling an AI agent not to read a secrets file is not a technical access boundary when that agent can access the folder. If QSS ever adds broker connections, secrets need actual isolation, least-privilege keys, and withdrawals disabled where supported. No credentials or automated brokerage behavior are part of the present QSS work.

### Michael Automates: useful interaction design, weak evidence if copied literally

The tutorial starts by marking desired entries/exits on a chart, then selects a baseline indicator, spells out entry/exit logic, converts source to a strategy with AI, and inspects individual trades. That “show the intended behavior first, then compare” pattern is valuable for QSS because it makes disagreements visible to a learner and reviewer.

The transcript also demonstrates why visual inspection must be paired with predeclared rules. The creator manually examines large losing trades and iterates on filters and exit conditions. That is a legitimate hypothesis-generation activity, but changing rules after studying individual losers is a classic path to fitting historical noise. Every such change should be recorded as a new hypothesis and evaluated on fresh data; the same sample used to invent the filter cannot independently validate it.

The creator applies unchanged settings to several crypto symbols and describes this as a simple overfitting check. Cross-market testing is useful, but a profitable result on a few related crypto assets does not establish generality: assets share market regimes, and the demonstration reports very large drawdowns on some symbols. The transcript says the strategy is not repainting, but defers the actual check to the viewer and a separate video. The backtest screenshots and reported returns are therefore not independent validation of repaint safety or execution quality.

### What this means for QSS's novice-facing quality bar

The videos reinforce process quality more than signal novelty. They do not reveal a validated indicator model that should simply be added. For a person new to charts, the missing product work is to make every state understandable and every claim auditable:

- A **setup lifecycle** in plain language: what created the zone/setup, what “waiting” means, what counts as a confirmed break or retest, when it expires, and what cancels it.
- **Separate event, order, and fill concepts.** A plotted trigger is not a guaranteed fill. Show the trigger bar/time and modeled fill convention; disclose spread/slippage, same-bar ambiguity, gaps, and any dependence on Heikin Ashi versus standard OHLC.
- **Risk that is tied to the actual entry basis.** Label planned versus realized entry, stop, target, and R. Do not imply a stop caps losses through gaps or fast markets. Keep account-level exposure distinct from per-signal risk.
- **Reasons and non-signals.** Explain in plain text why a setup is active, rejected, expired, or filtered, and provide a calm “no setup / wait” state. Novices need to distinguish no signal from a broken chart or missing data.
- **A truthful evidence panel and onboarding.** State symbol/feed/timeframe, sample dates/trade count, costs, fill assumptions, mode, and validation status. Walk a first-time user through the chart without implying profitability or personalized advice.
- **Parity before breadth.** The existing QSS reclaim-mode source audit already found behavior differences between the indicator and Strategy Tester. A polished explanation cannot compensate for inconsistent semantics. First settle the execution contract, then compile/replay known cases and reconcile indicator, Strategy Tester, and Python event records before extending the model.
- **Formative novice observation.** Use the existing NOVICE_VALIDATION_PLAN.md only after the chart/script state is stable. Record where beginners misunderstand a trigger, fill, risk unit, waiting state, or historical result; revise the interface around observed errors.

### Recommended order from this review

1. Review and settle the existing EXECUTION_CONTRACT_DRAFT.md, with explicit event, fill, bracket, expiry, and invalidation definitions.
2. Implement only the agreed parity corrections; validate by compilation and the named replay cases when that work is authorized. Compare Pine indicator, Strategy Tester, and Python event logs on identical data.
3. Then refine onboarding, state labels, risk explanations, and the no-signal experience around that stable behavior.
4. Run the planned formative novice sessions; fix critical misunderstandings before adding further filters or combining zone retest with C2a.
5. Treat each additional rule as a pre-registered hypothesis with logged trials, realistic costs, robust nearby settings, untouched evaluation data, and later forward observation.

No Pine code or trading rules were changed from this transcript review. No compilation, replay, backtest, broker test, or novice study was run. Current public TradingView documentation also warns that strategy settings and intrabar assumptions affect historical/live behavior; see [Strategies FAQ](https://www.tradingview.com/pine-script-docs/faq/strategies), [strategy execution concepts](https://www.tradingview.com/pine-script-docs/concepts/strategies/), and [repainting concepts](https://www.tradingview.com/pine-script-docs/concepts/repainting/).

## Third tutorial benchmark: Zerodha trade-log workflow (2026-12-18)

### Source and review depth

Reviewed the public [video and chapter description](https://www.youtube.com/watch?v=K31xH-6g9Vc) for *How to Backtest a Trading Strategy (Step-by-Step Guide)* by In The Money by Zerodha, plus the creator's detailed [companion article](https://inthemoneybyzerodha.substack.com/p/how-to-backtest-a-trading-strategy). The source material is a practical TradingView + Claude walkthrough; this note reviews its article and chapter outline rather than claiming an independent audit of the video's code, data, or reported performance.

### Concrete practices worth adopting

The tutorial's most valuable step is not the AI-generated Pine code. It is the reconciliation step after exporting TradingView's List of Trades: ask the model to extract recent rows, then manually match timestamps, direction, prices, and P&L with the corresponding chart markers before allowing further analysis. For QSS, this becomes a provenance check: every aggregated report must trace back to the underlying event rows, and discrepancies stop the analysis.

It then demonstrates using a trade ledger for cumulative P&L, drawdown, year/month breakdowns, and other custom statistics. This can help beginners see time clustering and changing behavior that a single total-P&L figure hides. For QSS, retain the *questions* these reports answer (when did losses cluster, how long did recovery take, did long/short or session cohorts behave differently) and use deterministic calculations with formulas and reproducible inputs. An LLM can summarize/export the results, but generated metrics need independent arithmetic checks.

The article also makes a useful boundary explicit: standard TradingView strategy reports are per symbol; they do not by themselves provide a combined portfolio test. QSS's cross-market Python harness is therefore important for aggregate equity, combined drawdown, and exposure. Per-symbol Strategy Tester results cannot establish portfolio risk, especially when the markets move together.

### Limitations and QSS safeguards

The author recommends trying multiple timeframes and modifying parameters. This is useful exploratory work but can create a hidden search across variants. For QSS, every timeframe, threshold, filter, and stop variant should be logged before selection; choosing the best-looking row after seeing results makes that same sample part of model selection. Repeatedly slicing by year/month also creates many opportunities to cherry-pick a flattering subgroup. Treat subgroup views as diagnostics, not as fresh validation.

The article says TradingView does not offer a native in-sample/out-of-sample or walk-forward workflow in the described context, and suggests splitting periods and analyzing them separately. A manual split is useful only when dates are predeclared and the holdout is not reused to change the rules; after any adjustment based on the holdout, another untouched period or forward observation is required.

The tutorial's walkthrough uses bar-close execution settings in at least one example. That choice can be appropriate only if the modeled order timing corresponds to the intended real execution. TradingView documents that a close-generated order normally fills on the next available tick (commonly the next bar's open), while same-close processing changes that assumption. It must be stated and separately justified, not copied as a convenience. See TradingView's [strategy execution documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/) and [strategy properties](https://www.tradingview.com/support/solutions/43000628599-strategy-properties/).

The article's continuous-futures section is not directly applicable to QSS's current OANDA CFD / spot-symbol comparisons, but it is a clear future data-quality requirement if futures are added: understand roll stitching and adjustment because they can alter price history and backtest signals.

### QSS changes reinforced by this example

- Retain trade/event-level outputs so each reported trade can be matched to its chart event and modeled fill.
- Keep the Python harness as the portfolio view; identify the symbol, feed, and sample on any per-market result.
- Add reproducible time-slice and cohort summaries only as diagnostics, with all slices/searches recorded.
- Require an independent calculation path for summary metrics rather than trusting an AI-generated report.
- Keep the execution contract ahead of strategy search; a trade-log match cannot rescue inconsistent event/fill semantics.

This reinforces, rather than changes, the existing next action: settle the execution contract, then compile/replay its cases and reconcile Pine indicator, Strategy Tester, and Python records. No Pine code or results changed in this source review.

## Focused zone-retest benchmark: the pattern is a hypothesis, not an edge (2026-12-18)

This section is directly relevant to the separate zone-retest module and the user's interest in break-and-retest setups. The reviewed examples show that “support/resistance retest” covers materially different algorithms, and their results do not establish that waiting for a retest improves expectancy.

### A transparent multi-market comparison: breakout versus retest

BacktestingMax publishes a [support/resistance breakout study](https://www.backtestingmax.com/backtests/support-and-resistance-breakout) with explicit rules and a two-period selection process. Its rule defines pivot highs/lows using three completed candles on each side and says the pivot is only available three bars later. It groups at least two pivots from the last 100 bars if adjacent levels are within 0.5 ATR, with zones extending 0.25 ATR either side. A close beyond the zone triggers an entry at the next bar's open. It tests a retest variant that waits up to ten bars for price to come back to the far boundary and close back outside the zone; it enters next open, uses the zone as invalidation, and targets 2R.

The publisher reports 10 markets (FX pairs, gold, S&P/Nasdaq, DAX) on 1h, 4h, and daily data, January 2014–December 2025, with spreads/costs included. It selected changes on 2014–2021 and checked 2022–2025 separately. In its report, the breakout baseline made money in both periods in 5/30 market-timeframe cells, with 3 cells passing all four of its quality checks. Waiting for the retest made money in both periods in 2/30 cells and passed 0/30 checks. The retest variant produced the same aggregate win share (33.5%) while taking fewer trades. The 1h baseline lost money on all ten markets, and **the study includes no 5m test**. These are the publisher's reported results, not an independent rerun. Still, the explicit same-rule comparison is a valuable counterexample to the assumption that a retest automatically improves a breakout.

The main QSS lesson is not “drop retests.” This is a different zone definition, entry, stop, target, asset/feed set, and time horizon. The lesson is to compare a clearly specified retest rule against its matched breakout/rejection baseline with the same dates, costs, risk basis, and sample. Treat the retest as its own hypothesis; do not choose it because it looks cleaner on selected charts.

### A popular-looking public implementation: audit the headline

A public GitHub project, [Breakout Strategy Backtester](https://github.com/abTuring13/breakout-tester), advertises 588 trades, 56.1% wins, and +72R at 1:1 over 60 days of 15m bars across eight instruments. Its README describes a support/resistance breakout, return into the broken level, a stop entry above/below the breakout candle, and a stop beyond the retest wick. This gives a concrete visual pattern and candidate state sequence.

A static read of its [Python source](https://github.com/abTuring13/breakout-tester/blob/main/backtest.py) finds material limits to that headline:

- The source downloads only 60 days of 15-minute bars with yfinance; the README says its Nasdaq and DAX series are ETF proxies. It does not model spread, commissions, or slippage. The “+72R” is therefore a short-sample gross estimate on mixed proxies, not a comparable net return or verified broker result.
- Pivot detection uses highs/lows from bars on both sides of the candidate pivot, so the right-side bars are needed to confirm a swing. Yet the scanner starts after the pivot's bar index (last_touch + 1) rather than after that right-side confirmation window. In a causal simulation, a level cannot be used before enough subsequent bars have printed to confirm its last pivot. The source therefore has a potential future-information leak around level availability. This is a static source observation; I did not run or repair the code.
- For outcome simulation, the source checks stop/target only from the bar after the entry-trigger bar. It does not resolve a same-bar stop/target outcome on the entry-trigger bar. That can omit material risk when entry and stop levels are both crossed within a single 15m candle.
- The report aggregates trade outcomes into a single total but does not show a predeclared holdout or cost-adjusted results.

This is an example of why a clear signal sequence and an attractive multi-symbol win rate still need causal timing, same-bar handling, realistic costs, more history, and a genuine evaluation split before being treated as evidence.

### What empirical S/R research supports—and what it does not

The paper [“Evidence and Behaviour of Support and Resistance Levels in Financial Time Series”](https://arxiv.org/abs/2101.07410) reports statistically significant temporary reversal/bounce behavior for its discovered intraday levels; more prior bounces were associated with higher bounce probability, and predictive behavior decayed with time. It uses a particular heuristic and a limited set of series, and studies bounce probability rather than a fully costed QSS-style trading strategy. An older empirical study of horizontal S/R on US equities reported that support levels helped predict interruptions but did not produce excess returns versus buy-and-hold. These results can coexist: a price feature may have conditional predictive information without yielding an executable net edge after costs, timing, and risk.

Thus, touch count and zone age are reasonable **registered variables to study**, not rules to hard-code as “stronger level” or “stale zone” filters without QSS-specific evidence. Keep the zone boundaries frozen at the time they become knowable; record confirmed touch count, zone age, break distance, retest depth, close/hold confirmation, and whether price returns through the far boundary. Evaluate those definitions separately so that a failure of one retest style is not mistaken for failure of all S/R methods.

### Direct comparison with QSS's own module evidence

QSS's separate rough zone-retest module had a recorded Python study before the same-bar-retet correction. That earlier exact draft did not produce a positive net cell across its tested markets/timeframes at the stated costs; an upgraded multi-zone/wider-stop/RVOL/session configuration had only a small and statistically weak positive CORE5 result in its best cell, while C2a remained materially stronger in that pre-correction research. These figures are historical outputs for the earlier implementation, not live validation and not performance evidence for the corrected source. The corrected later-bar rule has not been rerun. This third-party review does not justify fusing the module into C2a.

### Recommended QSS experiment, only after the current parity gate

When work reaches a new zone-retest experiment, pre-register matched candidates rather than search loosely:

1. Baseline: trade the confirmed zone breakout or zone rejection without a post-break retest wait.
2. Retest A: close through zone, revisit a defined boundary within a fixed bar limit, close back on the breakout side, then enter at the next available price.
3. Retest B: same setup, but require a separate stop trigger at a defined price after the retest.
4. Matched controls: identical level engine, market/feed, dates, cost, stop/risk basis, session, and maximum holding period. Change only the retest rule.
5. Log failures too: no retest before expiry, invalidated by close through the zone, stop entry never triggered, and ambiguous same-bar stop/target.
6. Report per-market trades/month, net expectancy in R, PF, drawdown, cost sensitivity, holding time, missed-breakout count, and the exact train/holdout exposure. Keep 5m results separate from 1h/4h research.

The existing immediate next step does not change: first resolve and verify the C2a execution contract and implementation parity. Do not expand zone scope before that foundation is stable. This review performed no QSS backtest and did not run the external GitHub script.


## Zone-module source-to-document audit: confirmed HTF pattern and moving zone width (2026-12-18)

A static read of the current zone_retest_module.pine, its README, and zone_retest_lab.py found two documentation corrections and one chart-UX issue:

- The Pine source returns latestHigh[1], latestLow[1], and srcAtr[1] from its HTF helper and calls request.security(..., lookahead=barmerge.lookahead_on). TradingView documents the one-bar expression offset plus lookahead_on pattern as the standard way to request confirmed HTF values without historical/realtime repainting. The README's limitations incorrectly said the code used lookahead_off, and the lab docstring made the same inaccurate claim. Both descriptions have been corrected. This remains a source-level assessment, not a TradingView compile/replay verification.
- The pivot center and zone width have different update rules. The center is the most recent confirmed pivot high/low; the width uses ATR of the latest completed source-timeframe bar. The zone therefore expands/contracts as ATR changes even while its pivot center is unchanged. The retest state freezes the band edges at the break, but the chart plots only the current active bands; no separate frozen pending band, “waiting” label, expiry counter, or invalidation line is plotted. If ATR or the latest pivot changes during the wait, what the user sees can differ from what the state machine is evaluating.
- This is an important novice gap: the chart needs to identify the exact pending retest band and its state. The candidate improvement is a frozen visual overlay plus explicit waiting/age/expiry/invalidated/triggered status after the rule contract is settled. Do not infer or modify the rule from the new drawing requirement alone.

The code also remains a dual-path draft (same-bar OHLC rejection and close-confirmed break → later overlap/rejection), uses the latest pivot per side rather than clustered multi-touch zones, sets process_orders_on_close=true, leaves commission at zero, and uses stop-lookback/ATR padding with an R-multiple target. These choices are explicit placeholders and differ from the externally reviewed multi-touch next-open retest rules. They should not be merged simply because both are described as “break and retest.”

The source correction is in README_zone_retest_module.md and the lab docstring. No signal logic changed; no compile, replay, or backtest was run. Relevant references: [Pine source](https://github.com/jshields55/qss-indicators/blob/main/zone_retest_module.pine), [module README](https://github.com/jshields55/qss-indicators/blob/main/README_zone_retest_module.md), [Python research port](https://github.com/jshields55/qss-indicators/blob/main/zone_retest_lab.py), and [TradingView HTF data documentation](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/).


## Zone-module same-bar retest defect corrected; prior metrics stale (2026-12-18)

A fresh static source-to-source audit found that both zone_retest_module.pine and its Python port armed a break-and-retest state and then evaluated the retest predicate on the same bar. A common breakout candle that closes beyond the zone while its wick overlaps that zone could therefore satisfy both the break and the retest on one bar. This contradicted the README's explicit “later bar” sequence and the code comment's intended role reversal.

The Pine and Python paths now require bar_index/index > the saved breakout bar before a retest can qualify. The Pine draft also plots the pending band's frozen edges in cyan/orange and displays a WAIT RT+ / WAIT RT- badge at the latest bar while waiting. Current active zone bands remain distinct and can change width with completed-source-bar ATR. This is an implementation correction to match the stated rule and make the armed state visible, not evidence that the rule performs better.

**Research consequence:** all previously recorded zone_retest_lab results were generated before this later-bar guard. They remain valid as historical findings about that earlier code, but they are not performance results for the corrected draft. Exact-draft, rejection-only, retest-only, multi-zone, and C2a comparisons must be rerun on the corrected frozen code before reuse. No run was performed in this documentation/code update. The script has not been compiled or visually checked in TradingView. See the updated README_zone_retest_module.md and zone_retest_lab.py.


## Beginner workflow gap: historical report versus live-condition practice (2026-12-18)

A current TradingView first-steps guide recommends learning the chart tools and using Paper Trading to develop and refine a strategy before connecting a broker. TradingView's Demo Features documentation describes Strategy Report as a historical testing surface with results such as net profit, profit factor, win rate, drawdown, run-up, Sharpe/Sortino, and individual trades; it describes Paper Trading as simulated practice in live market conditions. These are complementary stages, not interchangeable proof: a historical report tests a model under its backtest assumptions, while paper trading helps a user practice and observe live-condition behavior without risking capital. Neither, by itself, validates that this QSS indicator, Strategy Tester, and any real broker order will behave identically.

**Product gap:** onboarding should explicitly teach a beginner to distinguish (1) a chart setup/model event, (2) the Strategy Tester’s historical broker-emulator fill, (3) an alert notification, (4) a Paper Trading order they manually place, and (5) a broker order. The current docs explain several distinctions, but they do not yet present a staged, observable first-use path that takes a novice from reading one chart state through a historical example and then a paper-trading practice session. Add that path only after source/render parity is established; otherwise onboarding could teach inconsistent behavior. It should require the user to state the symbol/feed, timeframe, signal status, planned entry, stop, target, stated risk assumptions, and whether an event is simulated or real before acting.

**Important limitation:** TradingView's product documentation describes its available features, not evidence that QSS is profitable or that paper fills match live fills. Keep the use sequence educational and simulation-first. Do not use a high win rate, a single Strategy Report, or a successful paper session as an edge claim. Any future report should show trade count, net expectancy, profit factor, drawdown, costs, sample period, market/feed, and the exact revision/settings together.

Sources: [TradingView first steps](https://www.tradingview.com/support/solutions/43000756695-the-first-steps-in-trading-on-tradingview/); [TradingView demo features: Strategy Report and Paper Trading](https://www.tradingview.com/support/solutions/43000754966-demo-features-on-tradingview/); [TradingView paper trading functionality](https://www.tradingview.com/support/solutions/43000516466-paper-trading-main-functionality/); [Pine strategy and emulator behavior](https://www.tradingview.com/pine-script-docs/concepts/strategies/).


## Beginner-critical distinction: Bar Replay, Replay Trading, and live-data orders (2026-12-18)

A fresh check of TradingView's current support pages surfaced a distinction the QSS first-use guide did not explain explicitly:

- **Bar Replay** advances historical chart bars so a learner can inspect how an indicator appeared over time. During ordinary replay, TradingView says orders from Paper Trading or connected brokers are still executed on real-time data; new server-side alerts cannot be created in replay.
- **Replay Trading** is a separate feature for manually placing simulated orders against historical data. TradingView says the trade data and overall result are available only in that replay session and are not saved as Paper Trading history.
- **Paper Trading** uses simulated orders with live market conditions. It is not the same as replaying past candles and is not a QSS order; the QSS indicator and alert flow do not submit it.
- **Strategy Tester** is a separate historical strategy/broker-emulator report. It runs the Pine strategy's code and assumptions, not the user's manual decisions and not the indicator's visual state unless those are reconciled.

**Why this matters:** A novice can select an old candle in Bar Replay, assume their connected Paper Trading account is following that candle, and accidentally send a simulated order against the live market. The current QSS routine is explicitly a no-order chart-reading exercise, so its interface guidance should tell users to avoid the order panel while replaying. If a later release teaches manual historical order practice, name Replay Trading separately, explain that its results are session-only, and do not treat it as a persistent Strategy Tester or Paper Trading record.

This update is a product-documentation correction based on TradingView support pages; it does not alter the QSS signal or execution model and does not establish profitability. Sources: [Bar Replay controls and live-data order behavior](https://www.tradingview.com/support/solutions/43000474024-how-do-i-turn-bar-replay-on/); [historical Replay Trading](https://www.tradingview.com/support/solutions/43000691889-learn-to-trade-on-historical-data/); [Bar Replay learning guide](https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/); [Paper Trading functionality](https://www.tradingview.com/support/solutions/43000516466-paper-trading-main-functionality/).


## Open-source bot workflow benchmark: Freqtrade validation controls (2026-12-18)

This is a documentation/source-policy review of the official Freqtrade strategy-development material and its companion strategy example repository. It is a Python crypto-bot framework, not a TradingView indicator, so its command-line tools do not directly validate Pine. The value for QSS is its explicit separation of implementation checks from performance claims.

### Practices the official workflow makes concrete

- **Backtest is a filter, not a promise.** Freqtrade's strategy quickstart warns that historical results can be distorted. It recommends comparing the same strategy's signals and outcomes in a real-time dry run, while acknowledging that dry-run fills can differ because of delay, liquidity, or unfilled limits. It specifically says not to expect identical ROI/stop/trailing outcomes when entry rates differ.
- **Lookahead gets a dedicated perturbation check.** `lookahead-analysis` runs a baseline and separate checks for entry/exit signals, then compares indicator values and moved signals. Its own caveat is useful: a signal family that never triggers is not verified, so a clean result can be a false negative if test coverage is incomplete. Some analysis settings also alter normal order behavior. Treat this as a detector with coverage limits, not a proof stamp.
- **Indicator warm-up gets a separate stability check.** `recursive-analysis` varies startup candle counts and compares indicator values. The docs explicitly state this does not test the strategy's resulting trades; analysts must judge whether the value variance changes entries/exits.
- **Public bot strategies are labeled as examples.** The official `freqtrade-strategies` repository says examples are educational starting points, performance depends on pair/timeframe/date range, and users should reproduce the chosen setup themselves. Its broad visibility and downloadable code are not evidence that its models are profitable.

### Application to current QSS source

Both current C2a Pine files calculate signal-timeframe ATR with `ta.rma(ta.tr(true), atr_len)` and volume average with `ta.sma(volume, vol_len)`, then use confirmed HTF values via a one-bar offset and `lookahead_on`. That is a good static HTF pattern, but it does not establish stability across different available-history/warm-up lengths or prove every signal branch is covered in replay.

Add a named warm-up sensitivity case to the C2a verification record: hold symbol/feed, event-window timestamps, timeframe, and settings fixed; load enough data before the window; then increase the available pre-window history and compare ATR/RVOL values, gap pass/fail, signal timestamps, and subsequent event timestamps. Exercise bullish and bearish setups, low/unavailable volume, and no-gap cases. Record any signal changes and whether they occur only in the initial warm-up region. This is separate from the existing HTF boundary / reload test.

For eventual paper-forward comparison, compare whether the confirmed signal and state transitions appear on the same intended bars; separately log order acceptance, actual fill, latency, spread, and exit. Do not demand identical P&L when the execution systems have different data resolution and fill behavior. The Strategy Tester is an OHLC broker-emulator history, not a live exchange fill oracle.

Sources: [Freqtrade strategy quickstart](https://www.freqtrade.io/en/stable/strategy-101/), [lookahead analysis](https://www.freqtrade.io/en/latest/lookahead-analysis/), [recursive analysis](https://www.freqtrade.io/en/latest/recursive-analysis/), and [official sample strategy repository](https://github.com/freqtrade/freqtrade-strategies). QSS source inspected on `main`: [indicator](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg.pine) and [Strategy Tester](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg_strategy.pine). No Freqtrade code was run and no QSS compile, replay, or backtest was performed for this note.


## Five-minute technical-rule evidence: costs and data snooping (2026-12-18)

A directly relevant academic benchmark tests the same broad family as many TradingView scripts at a five-minute horizon. Marshall, Cahan & Cahan (2008) tested 7,846 specifications across filter, moving-average, support/resistance, channel-breakout, and on-balance-volume rules using 5-minute SPDR data from 2002–2003. Some top rules looked significant before adjustment, but none of the rule families retained a statistically significant profitable rule after bootstrap/data-snooping correction. The paper is old and covers one S&P 500 ETF and a two-year market period; it does not prove modern QSS or every intraday rule unprofitable.

Two FX studies reinforce the cost/regime lesson, with different samples. Neely & Weller (2003) selected intraday rules through genetic-programming and linear-forecasting methods, then found no excess returns with realistic costs and normal trading-hour restrictions. Frömmel & Lampaert (2016) examined more than 8,000 rules on ten years of tick-by-tick RUB/USD data using observed, time-varying bid/ask costs; most apparent profits disappeared after costs, with evidence limited to a specific exchange-rate-stabilization regime. These findings support cost-aware, out-of-sample testing; they do not establish a universal no-edge theorem.

**Implication for QSS:** a five-minute label, classic indicator, or win-rate screenshot cannot show edge. Every candidate needs a named feed/instrument and current costs; an explicit family-wide search log and multiple-testing control; and validation on data not used to choose the rules. Tests must include the actual rule family, not just one selected attractive parameter cell. The current C2a FVG/RVOL idea differs from those historical rule families and must be measured on its own; it is not rescued or disproved by this literature.

Sources: [Marshall, Cahan & Cahan (2008), *Does intraday technical analysis in the U.S. equity market have value?*](https://www.sciencedirect.com/science/article/abs/pii/S0927539807000588) (5-minute SPDR, 7,846 rules, bootstrap/data-snooping corrections); [Neely & Weller (2003), *Intraday technical trading in the foreign exchange market*](https://doi.org/10.1016/S0261-5606(02)00101-8); [Frömmel & Lampaert (2016), *Does frequency matter for intraday technical trading?*](https://www.sciencedirect.com/science/article/abs/pii/S1544612316300587).

## Recent 5-minute Nasdaq model case study: robust process, concentrated outcome (2026-12-18)

Reviewed Algovibes' public video *A Viewer Built a Day Trading Strategy I Couldn't Break* (uploaded 2026-12-06) using its public YouTube description and a third-party transcript mirror. TubeAlfred still has no available credits, so this is not described as a TubeAlfred retrieval. The video recounts a community-submitted 32-page strategy document that is not publicly available; the creator says he independently rebuilt the stated rules on Nasdaq futures rather than using the original code/data. Treat all reported results as creator claims: underlying code, raw trade list, and the original research document were not available for independent reproduction here.

The five-minute intraday trend-breakout concept requires the following (some implementation details remain underspecified in the public summary): price above a rising 16-period average; close above the prior 8-bar high; a 20-bar efficiency ratio above 0.40; price outside a time-of-day “noise band” based on the move from the open at that time slot over the previous 14 sessions; and a 9:40–15:00 New York entry window. The reported exits are a 2×ATR(14) initial stop, a 3.5×ATR(14) trailing stop, and a forced flat at 15:55. This is a separate, NQ futures trend/continuation hypothesis, not a break/retest or FVG model.

The creator reports 1,020 NQ trades, +197R, PF 1.40, and positive results in every year from 2020 through late 2026, with one tick plus commission. The video describes a rebuild close to the submitter's 2020–2025 result using a different NQ data source, random-direction controls, 80 nearby settings, four-times-cost stress, and exit ablations. This is a useful example of trying to falsify a model rather than showing a lone equity curve. It is still creator-reported and selected after the strategy was submitted; the original document/code, exact complete fills, and prior-search decision trail are not public here.

The risk profile is more informative than its PF: the creator reports about 40% winners, median trade −0.44R, losing money after removing its best 5% of trades (about 50 trades), a 12-trade losing streak, and 304 days between equity highs. The random-direction control reportedly still earned a median +60R under the same stop/exit structure, indicating that exit design and Nasdaq's directional drift contribute materially; the result beats the tested random-direction set, but that control does not isolate the signal's causal contribution by itself. A simpler exit reportedly improved both total R and drawdown, showing the proposed trailing stop was not necessary for the observed result.

**Cross-market claims need a source check:** the video description reports +135R on S&P 500, +47R on Dow, and −104R on Russell 2000; the available transcript narration characterizes S&P as “basically a coin flip” and Dow as weak. Do not copy the S&P figure or claim a universal index edge until that discrepancy is reconciled against the original chart/code/report. Both sources agree the Russell result is substantially negative. This is a concrete example of why the run record should preserve the raw report and not rely on a creator's title or short video summary.

**QSS lessons:** (1) present tail dependence, longest losing streak, and time-under-water alongside win rate/PF; (2) compare the entry signal against the same exit structure with a baseline/random control; (3) report each instrument separately, including failures; (4) test costs and nearby parameter ranges before selection; and (5) keep this NQ trend model as an independent future hypothesis, not a filter for C2a until the current C2a contract/parity gate is cleared. Its 5-minute timing, futures contract, regular-session logic, and trend-day dependence do not transfer automatically to QSS's 1-hour FVG + 5-minute model across CFD/spot feeds.

Sources: [Algovibes video](https://www.youtube.com/watch?v=vP9YNnrftiA); [creator's video/description and stated metrics](https://www.youtube.com/watch?v=vP9YNnrftiA); [third-party transcript mirror reviewed](https://sozai.app/transcript/viewer-built-day-trading-strategy-couldnt-break/). The transcript/description disagreement on S&P performance remains unresolved; no code or data from the presenter was run.


## Broad indicator and exit benchmark review (2026-12-18)

### Algovibes: 362 indicator signals across U.S. stocks

Reviewed the public listing for [I Tested All of Technical Analysis on 17,768 Stocks](https://www.youtube.com/watch?v=KsymcEPU7hQ). The listing says the creator evaluated 362 signals across 32 indicator families on 17,768 Nasdaq-listed U.S. stock histories from May 2018 through October 2026, including delisted companies, using roughly 12 million daily bars. Signal was read at the close, entered at the next open, and held for two weeks; one-week and one-month holding periods were also checked. The listing advertises an indicator lab, a random-twin comparison, and a look-ahead test, with the analysis code/infrastructure available through the creator's paid community.

TubeAlfred has zero credits and rejected the search, video-detail, and transcript requests before running. I therefore reviewed the public YouTube listing only; I did not consume the full video or obtain the result tables/transcript in this pass. No precise claim about which of its 362 signals won or lost is recorded here. The public listing is useful as a model for breadth, survivorship-aware coverage, next-open timing, and explicit placebo/look-ahead controls, but those are creator-described methods and not independently reproduced QSS results.

### Companion: 152 exit rules and a corrected placebo

The public transcript mirror for [I Tested 152 Exit Strategies on 17,768 Stocks](https://www.youtube.com/watch?v=0RRXFUA-72M) describes 100,000 randomly chosen stock/day entries over the same 17,768 U.S. names and 2018–2026 daily sample. It compares 152 exits, entering at the next open and exiting at the next open after a rule fires, or after one year if it never fires. The creator says historical results included modeled costs. The companion [transcript](https://sozai.app/transcript/tested-152-exit-strategies-17768-stocks/) reports an important methodological failure: an initial benchmark shuffled holding durations across trades. Random sell signals then appeared to beat that benchmark by up to 0.8% per trade, exposing a stock/delisting-duration mismatch. The creator replaced it with a within-stock, same-signal-count timing randomization. Under that corrected comparison, 81/152 rules beat their random timing, the typical difference was 0.03% per trade, and no individual rule survived the stated correction for testing 152 rules.

The transcript says the creator's after-the-fact grouping of exits into “sell into strength” and “sell into weakness” produced a tentative contrast, but explicitly says it needs fresh data. It reports that the grouping was made after seeing results, so it is a hypothesis for preregistered follow-up, not a discovered default for QSS. The result is daily U.S. single-stock evidence; it does not test intraday futures, CFDs, crypto, QSS's FVG entries, or a zone-retest system.

### Concrete requirements carried into QSS research

1. **Validate the benchmark before trusting the strategy.** Add a placebo or negative control that should land at the expected null. If it appears profitable, stop and repair the comparison before reading the strategy result. For zone retest, preserve a matched breakout-only or rejection baseline with the same markets, dates, risk basis, exit logic, cost model, and eligibility constraints.
2. **Match the comparison to the process that generated the signals.** Random controls should preserve relevant structure such as instrument, signal count/frequency, and holding-time or exposure distribution. A generic shuffled return series can create a biased control.
3. **Count and disclose all searched variants.** Correct inference for the entire family/parameter search; do not promote a category selected after seeing results without a fresh validation sample.
4. **Make negative controls and null results visible.** A false positive in the first benchmark is useful evidence about the harness, not a result to omit.
5. **Keep the indicator study's scope attached to its result.** Large daily-stock universe breadth and delisting coverage do not establish transfer to five-minute index CFDs, spot crypto, futures, or another broker feed.

These additions strengthen the existing testing workflow. They do not change the C2a or zone-retest rules, and they do not establish profitability.

Sources: [Algovibes indicator-study listing and data/method description](https://www.youtube.com/watch?v=KsymcEPU7hQ); [Algovibes exit-study listing](https://www.youtube.com/watch?v=0RRXFUA-72M); [public exit-study transcript mirror](https://sozai.app/transcript/tested-152-exit-strategies-17768-stocks/). The video-description evidence is limited to the listing; reported exit-study details are transcript-derived and creator-reported, not independently replicated.


## Zone retest lab parity audit: moving boundary (2026-12-18)

This section documents the earlier moving-band implementation and the Pine/Python comparison it prompted. The Python port was corrected to compare the previous close with the current edge, matching Pine's series expression. A follow-up source revision changed the lifecycle: each confirmed pivot now retains the ATR measured on its pivot bar, and the bar that installs a new pivot cannot itself arm a break-and-retest. Thus the old concern about a changing ATR boundary is resolved in source for the current draft; a replacement pivot can still move the center/edge at its confirmation boundary by design.

The current source has not been compiled/replayed in TradingView or matched event by event against Python. Earlier result metrics predate the frozen-band revision and do not test this current rule. The next gate is event/series parity, not a performance interpretation.

## Zone module beginner-readiness audit (2026-12-18)

The current `zone_retest_module.pine` is a strategy scaffold rather than a beginner-ready indicator workflow. Static inspection: it does not calculate risk-based quantity; because no `qty` is supplied and no `default_qty_*` values are declared, TradingView's documented defaults make each entry one fixed unit/share/lot/contract. Commission is 0% in the declaration, and unspecified slippage defaults to zero ticks. The omitted margin setting currently defaults to 100% (1:1). The code has no plain-language state table/cancel-price guidance and no 5m chart guard; it only enforces that the zone timeframe exceeds the chart timeframe.

This matters because a beginner can read Strategy Tester orders as meaningful risk-sized trades even though quantity is one unit and costs are zero. Do not turn these results into a performance claim. Before novice use, specify the intended feed/timeframe, instrument-specific sizing and minimum-size behavior, visible state/invalidations, and cost/slippage assumptions; then compile/render/replay in TradingView. TradingView's current defaults are documented in [declaration statements](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#default_qty_type-and-default_qty_value), [margin settings](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#margin_long-and-margin_short), and [slippage settings](https://www.tradingview.com/pine-script-docs/concepts/strategies/#slippage-and-unfilled-limits). No source logic was changed in this audit.


## Zone retest: R statistics do not validate order acceptance (2026-12-18)

Static review of `zone_retest_lab.py` shows it resolves candidate trades in normalized R and deducts a point-based modeled cost; it does not simulate TradingView's fixed one-unit default order size, the strategy's $10,000 initial capital, symbol-specific contract value/point value, quantity step/minimum, or margin/capital rejection. The Pine draft, by contrast, submits a Strategy Tester entry with no `qty`, so its order size comes from TradingView Properties (currently the default fixed one unit unless overridden).

This means lab signal/outcome parity and Strategy Tester order acceptance are separate questions. For an exact comparison, log each candidate signal, intended quantity, whether the emulator accepts it, and the currency risk/return under the same named feed and account settings. A normalized R result can be retained for hypothesis comparison, but must not be presented as an executable account return. This is a static methods audit; no data or backtest was run.


## Zone retest lab: signal parity is not exit parity (2026-12-18)

Further static comparison found two differences that can survive a correct signal-state port. The Pine draft skips a trade when stop distance is less than or equal to `syminfo.mintick`; the lab only requires distance > 0. The lab's shared `_resolve_trade` always gives stop priority when stop and target both occur within one bar, while TradingView's broker emulator uses its inferred OHLC path. These differences can change trade eligibility, exit order, and R outcomes. Marked the lab's current zone results as a signal-port comparison plus conservative stop-first R approximation; exact outcome parity remains unproven. See [TradingView broker-emulator rules](https://www.tradingview.com/pine-script-docs/concepts/strategies/#broker-emulator).

## Zone ATR formula and seed alignment (2026-12-18)

Static source review found that the zone lab used the shared `qb.rma`, implemented as a pandas EWM starting from the first value, for ATR. Pine's `ta.rma` uses an SMA seed over the first full window and then Wilder recursion. Because the frozen zone width uses ATR at the pivot bar and the stop pad uses chart ATR, this warm-up difference can alter the zone bands and stop levels. Added a zone-local SMA-seeded RMA and applied it to the source-TF, 5m, and 15m ATR series. The formula is now closer to Pine's documented RMA behavior; this is not a measured Pine/Python parity result. Previously generated zone results predate the frozen-band and ATR-seed changes and cannot validate this version. See [Pine's ta.rma reference](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rma).

## Public TradingView performance and bot benchmarks: what can actually be verified (2026-12-18)

This update adds a broader evidence comparison: an open-script multi-market grid, a large public-signal video backtest, a vendor-posted forward record, and TradingView's own publication standards. These are useful process examples; none establishes that a particular indicator is profitable for QSS or for a new user.

### Quantzee: seven public Pine strategies, re-coded and cost-tested

Quantzee reports re-coding seven open Pine strategies into a Python bar-by-bar simulator, then running 56 strategy/market/timeframe combinations and repeating each at zero cost for 112 runs. Its disclosed setup uses 10% equity sizing, 0.1% commission per order, one tick of slippage, no pyramiding, Yahoo daily/hourly data, and explicit warm-up, fill, and open-trade accounting. The write-up says every candidate loses on hourly BTC-USD after costs and shows a MACD example changing from PF 1.02 / +0.69% with zero friction to PF 0.72 / -11.53% with 0.1% commission plus one tick. It also warns that a large return can be driven by an open position omitted from closed-trade win rate/PF.

This is a relatively reproducible comparison, but it is still vendor-authored research and a Python port rather than a TradingView run. The author calls out possible data-vendor, indicator-seed, and fill differences and invites spot checks in TradingView. The code/data are linked from the page, but this is not peer review or independent broker verification. The practical takeaway for QSS is the disclosure design: exact properties, costs-on/off sensitivity, open P&L visibility, trade count, and a same-market buy-and-hold context should appear together. Source: [Quantzee's methodology and complete seven-strategy grid](https://quantzee.com/tradingview-pine-scripts-seven-strategies-tested/).

### TradeIQ: broad 52-indicator sweep and ranked “top 15” video

The indexed video description and its mirrored description page say TradeIQ tested 52 free buy/sell indicators, about 1.43 million signal events and 4.34 million simulated trades, on 11 markets at 1h/4h plus 16 markets daily from 2021 through October 2026. The stated rule enters at the next open after the signal candle, uses a 2×ATR stop, exits on the opposite signal, and includes fees/financing. It ranks the top 15 with each indicator's best timeframe and a confirming condition. The advertised trade-by-trade sheet is part of a paid channel membership. The description also states the public Pine logic was re-coded at default settings and **not** compared candle-by-candle with live TradingView charts.

TubeAlfred remains at zero credits and YouTube pages were not directly accessible during this review, so this is a review of indexed/mirrored metadata and methods, not a claim that the video was watched or its underlying workbook audited. The large signal/trade counts are not independent observations when they reuse the same markets and historical periods. Ranking the best timeframe and a confirmation after a large search is a selection step that needs its full search family, untouched holdout, matched baselines, and complete per-candidate results before a winner can be treated as evidence. The listed top performers are candidate ideas, not recommendations to copy. Sources: [TradeIQ video](https://www.youtube.com/watch?v=tqLlyUUkuEY), [mirrored description, chapters, and methodology disclosure](https://forex.tube/watch/tqLlyUUkuEY/top-15-most-profitable-buy-sell-indicators-on-tradingview-tested).

A related FXStreet/Trade Edge Alpha search result for [“I Tested 7 FREE TradingView AI Indicators”](https://www.youtube.com/watch?v=r5zdogDG7Ko) describes seven EUR/USD 4h AI-indicator tests over two years and claims one stayed profitable after costs. This remains a discovery lead only: no transcript or trade ledger was accessible, so the rule port, cost assumptions, search protocol, and holdout cannot be audited here. It must not be represented as direct video review or independent profitability proof.

### QuantVue: a vendor-posted backtest-to-forward record

QuantVue's ATS performance page describes eight configurations, a backtest segment followed by forward results from March 2026, a monthly publication cadence, and downloadable daily P&L. It reports the two regimes separately and publishes losing months and drawdown figures. For example, its displayed Zeus Gold four-lot forward segment reports +$31,787 with a maximum drawdown of -$29,722 for March–September 2026; that illustrates why net P&L must be shown beside drawdown and configuration size. The same page notes a legacy NQ configuration used a 1-to-16 contract martingale ladder and excluded commissions through February 2026.

This is a valuable *reporting-format* benchmark, not independent verification: the records, logs, strategy engine, and marketing claims are published by the vendor; the systems are proprietary and their account/trade records are not independently audited in this review. Do not infer that the displayed results are independently certified, replicable in QSS, or suitable for a novice. The product lesson is to separate simulated and forward periods visibly, preserve each configuration, include losing months, drawdown and size, state excluded costs, and make raw event records available. Sources: [QuantVue performance page](https://www.quantvue.io/ats-program-performance), [vendor methodology/record summary](https://www.quantvue.io/ats-demo-replay-quantvue-v2).

### Platform rule and QSS design consequence

TradingView's current [script-publishing rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/) prohibit unrealistic or unsubstantiated performance claims, require a reasonable strategy setup and its settings to be described, and warn against non-standard charts and future-data leakage. Its [invite-only script guidance](https://www.tradingview.com/support/solutions/43000615189-private-invite-only-scripts/) tells users not to equate popularity, a high win rate, or a paid/closed script with quality; closed code cannot be checked for lookahead from source.

**Updated QSS conclusion:** the apparent missing ingredient is not another popular signal or ML label. It is traceable evidence across source revision → chart event → simulated order/fill → cost and risk report → novice interpretation. The current artifacts cover much of that specification, but the zone retest has not yet shown an observed break/pending/retest lifecycle, the minimum-tick guard remains unexercised, and Pine/Python parity is unresolved; C2a still needs its own TradingView compile/render and event contract. Keep any performance claim behind those gates. Do not use a large number of correlated indicator events, a vendor dashboard, or a green Strategy Tester screenshot as a substitute.


### TradingView's own strategy-validation guidance (Firecrawl review, 2026-12-18)

Firecrawl search and a live scrape of TradingView's official Pine Script v6 [Strategies documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/) add a useful primary-source checklist to the public-strategy comparison. TradingView explicitly warns that default historical fills are inferred from chart OHLC: the broker emulator assumes an intrabar price path, treats prices within a bar's range as reachable for price-based orders, and handles interbar gaps using the next bar's open. By default, historical orders are processed after bar close and a market order fills on the next available tick. Bar Magnifier can use lower-timeframe OHLC to add historical detail when available, but it remains an emulator, not a real order book or tick-by-tick broker record.

The docs also state that commission is zero unless configured, and that omitting realistic costs can overstate historical profitability. Strategy Tester properties expose commission, slippage, order sizing, leverage, and related assumptions; reports can show commissions and open P&L alongside net results. For QSS, every comparison should therefore publish the exact fill model, commission/slippage inputs, symbol/feed, chart type, timeframe, and test range, and should inspect whether open P&L contributes to the headline result. A zero-cost/default-fill screenshot is a diagnostic, not a cost-adjusted result.

For tuning, TradingView specifically identifies selection bias from cherry-picking instruments, timeframes, or test periods and overfitting from tailoring parameters to a dataset. Its recommended safeguards are diverse datasets and an untouched out-of-sample segment that is not retuned after inspection; forward testing can add evidence about current conditions and costs but has limited sample size. QSS should freeze a candidate and its rules before opening holdout results, preserve failed instruments/periods and the full candidate count, then report in-sample, holdout, and forward evidence separately. These are validation requirements, not a promise of future profitability.

**QSS application:** Add an execution-model/cost manifest to every backtest cell; label OHLC-emulated fills and any Bar Magnifier use; freeze candidate rules before holdout; retain all tested variants and weak markets; and keep code compile, visual event replay, trade parity, and profitability as separate gates. This strengthens the existing evidence-chain conclusion without changing any Pine rule or claiming new performance. Source: [TradingView Pine Script v6 Strategies documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/).


### Open-source strategy tools as a novice-design benchmark (Firecrawl review, 2026-12-18)

Firecrawl's developer search found two inspectable Pine v6 repositories that are useful as **product and validation examples**, not as proof of profitable signals. The [SignalCheckerHQ TradingView scripts repository](https://github.com/signalcheckerhq/tradingview-scripts) publishes source for a strategy template, call/bot checkers, a parameter robustness tool, and a random-entry comparison. The repository author says results include fees and documents a conservative stop-first convention when stop and target order cannot be determined from a candle. Its [method page](https://signalcheckerhq.org/how-we-count/) discloses default 0.1% fees per fill, data sources, timeframe limitations, and 1-minute inspection for some ambiguous hourly exits. These are the author's own rules, not an independent audit.

The transferable design ideas are unusually relevant to novice traders: show open-position P&L alongside closed-deal/grid profit; compare a backtest with the same-size buy-and-hold baseline; show the break-even win rate implied by stop/target payoff; stress whether ordinary price movement would hit a proposed stop; explain liquidation before stop under leverage; and compare a signal against an explicit null. Its public **Robustness Lab** runs a 33-cell EMA-length grid with fees/slippage, selects on the first 60% and reports the remaining 40% as out-of-sample, and shuffles the chosen strategy's closed trade sequence to display drawdown sensitivity. This is a useful teaching pattern for separating search from holdout and showing path risk; it does not correct for a researcher revising the grid after seeing the holdout, shared market regimes, or broad repeated experimentation.

The **Edge vs Random** source gives each random set the same number of entries and holding period and includes fees, which is a useful negative-control prompt. Code inspection shows random bar indices are sampled with replacement from the tested window. That can overlap trades and does not preserve the signal's time clustering, market regime, exposure path, or serial dependence; its “beat this share of random sets” display is a descriptive comparison, not a statistical p-value or multiple-testing correction. QSS should keep its null/baseline protocol stricter: match symbol/feed, period, holding/exposure and fill/cost assumptions, preserve the full candidate search, and retain a clean holdout.

A separate [beginner EMA-crossing example](https://github.com/jayadevrana/free-pine-script-indicators/blob/main/scripts/first-strategy.pine.txt) uses a 50-period EMA, a 2% stop, 4% target, 10% equity sizing, 0.05% commission and 2 ticks of slippage. The author presents it as a learning example. It contains no evidence that the rule is profitable, and its percentage-distance bracket is a teaching choice rather than a recommendation for QSS. It illustrates a useful tutorial pattern: label the entry condition, position guard, bracket, and cost settings directly in the code.

**QSS takeaway:** borrow the transparency and risk-literacy features, not their signal rules or headline interpretations. Highest-value novice additions are clear open-versus-closed P&L; realistic editable costs; payoff-aware win-rate context; visible stop-vs-noise and gap caveats; a matched baseline and conservative ambiguity handling; and a short plain-language explanation for each displayed result. The C2a compile/replay/parity gate still comes first, and no Pine behavior or performance result changed in this research update.


## Transcript-backed follow-up: AI Pathways and Michael Automates (Firecrawl, 2026-12-18)

Firecrawl's live scrape of both public YouTube pages returned transcript text. I reviewed that text and the creator-provided descriptions; I did not independently inspect the videos' spreadsheets, raw trades, or underlying code. This upgrades the earlier chapter/description-only notes to transcript-based review, but does not independently verify any result.

### AI Pathways: the course's actual system and its proof checklist

The course's worked example is a **daily-bar portfolio rotation and bot-operations project**, not a five-minute Pine indicator. The transcript describes a QQQ/gold core using a 200-day average, a larger universe of 23 ETFs plus Bitcoin, and short-term “sleeves” selected from 44 candidate ideas. It says seven sleeves passed a sequence including after-cost profitability, a minimum-trade filter, profit factor above 1.3, profitable nearby settings, and a final period the presenter calls locked. It reports a 28.7% annualized result for the combined example. These figures and the claimed lock are the creator's account; the extracted transcript does not include an auditable per-trade ledger or independent reproduction. The course is much slower-frequency and uses a different data/execution stack than QSS's 5m C2a or zone module.

The strongest transferable validation detail is a **planted-edge test** for the backtest engine: the presenter describes artificial data where a known +1% move follows a planted signal and checks that the harness measures the expected result after costs. The course also describes explicit fill timing (signals after the daily close, orders at the next open), survivorship/look-ahead checks, logging failed candidates, nearby-parameter checks, double-cost stress, walk-forward reselection, shuffled-trade drawdown ranges, and paper comparison. This is a useful checklist for a test system, not confirmation that the presented candidate edge persists. In particular, the presenter describes adapting/reselecting sleeves over time and using drawdown-derived “kill” thresholds; QSS should not copy those policy choices without its own predeclared, risk-based rationale and prospective evidence.

**QSS action:** before relying on Python performance output, add deterministic known-answer cases to the research harness (planted long/short returns, fees, next-bar entry, stop/target precedence, gaps, and empty/no-trade cases). The expected outputs must be hand-calculable and independent of the strategy's historical result. Keep harness correctness, Pine compile, event parity, and trading edge as separate claims. This is a proposed engineering check; it has not yet been implemented or run.

### Michael Automates: transcript confirms a hypothesis-generation demo, not an overfit proof

The tutorial's process is to draw desired entries on historical charts, choose a baseline indicator (the transcript uses Williams Alligator), translate visual rules into a strategy with AI, inspect trades, and then modify filters/exits after seeing losing examples. That is a reasonable way to generate a hypothesis. The transcript then treats success on several crypto assets with unchanged settings as a simple overfitting check, while also giving very large creator-reported returns and drawdowns (including a 93% drawdown on one asset). It asserts the code is not repainting but points viewers to another tutorial rather than demonstrating a replay/reload audit in this video. The extracted transcript and description do not disclose a defined untouched holdout or explicit commission/slippage assumptions for those displayed numbers.

**QSS action:** use marked-up examples only to define and communicate the intended setup before coding; freeze objective rules before selecting filters; record each post-loss change as a new candidate; test on a still-unseen period and related but distinct markets; include costs and full drawdown/losing-streak context; and directly verify repainting by comparing confirmed signals before/after reload and across live higher-timeframe boundaries. A visually appealing chart or broad symbol list cannot establish these properties.

### Revised combined lesson

AI is most useful here for expressing a hypothesis, reviewing implementation, generating deterministic harness cases, and summarizing verified logs. It should not choose and silently modify the live rule based on the same outcomes later used to claim success. The source pages are [AI Pathways' three-hour course](https://www.youtube.com/watch?v=gJLKVsIqiTE) and [Michael Automates' TradingView/Pine tutorial](https://www.youtube.com/watch?v=PIc8yzBm4yo). No QSS Pine rule or performance result changed; the C2a compile/replay/parity gate remains first.
