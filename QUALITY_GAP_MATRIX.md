# QSS Quality Gap Matrix

**Updated:** 2026-12-18  
**Purpose:** Turn the accumulated strategy research, TradingView/Pine lessons, existing QSS design, and beginner-use goal into a traceable build and evidence plan. This is a research/quality plan, not a claim of profitability, readiness, or financial advice.

## Executive finding

QSS already has a meaningful beginner-facing foundation: a short getting-started route, a full chart reference, plain-language dashboard states, modeled-fill labels, an alert explanation, a run-record template, a separate Strategy Tester, a separate zone-retest scaffold, and a substantial source review. The main gap is no longer a shortage of indicator ideas. It is proving that the user-facing chart study, Strategy Tester, and research results refer to the same well-defined events under stated data and fill assumptions, then checking that a new user can understand those events.

The work has two separate paths. The user's favored zone-retest concept is the next foundation research path; C2a is the existing core indicator path. Do not combine their signals or results.

1. **Zone-retest foundation:** settle the zone lifecycle and boundary rule (recommended: freeze edges from pivot-bar ATR once confirmed); ensure the same rule in Pine/Python; compile/render/replay and reconcile events; then run the corrected research against matched breakout/rejection baselines, realistic costs, and a null placebo.
2. **C2a core product:** freeze a precise event/execution contract; compile/replay the indicator and Strategy Tester; reconcile their events with Python on identical bars/settings.
3. Review rendered workflows with a novice, once behavior is verified.
4. Run preregistered, cost-aware robustness and forward observation only after implementation parity.
5. Consider fusion or automation only after the separate evidence gates pass.

Adding another model, filter, or optimizer before steps 1–3 risks improving a backtest for behavior that the chart tool does not actually implement.

## Evidence labels

- **Present in source/docs:** The code or written instructions contain the behavior or explanation.
- **Static finding:** Identified by reading source; not verified in TradingView.
- **Unverified:** Needs compile, render, replay, data comparison, or user observation.
- **Research result:** Applies only to the stated historical dataset, revision, and assumptions.
- **Missing gate:** A required control or proof artifact does not yet exist.

## Quality matrix

| Priority | Quality requirement | Current evidence | Gap / status | Proof required to clear |
|---|---|---|---|---|
| P0 | One canonical definition of a setup, arm, fill, cancel, expiry, stop, target, and R | `EXECUTION_CONTRACT_DRAFT.md` proposes the C2a 1h FVG + RVOL / standard 5m OHLC scope and calls out open design choices. | **Draft only.** Planned-limit versus realized-fill bracket/R basis, same-bar entry/invalidation precedence, stop/target ordering, and exact emulator assumptions are not approved or replay-verified. | Choose and document each convention; link it to the observable TradingView broker-emulator behavior; version the contract with the script revision. Keep ambiguous OHLC-path cases explicitly labeled. |
| P0 | Pine compiles and actually renders in the intended chart context | `qss_fvg.pine` and `qss_fvg_strategy.pine` have not been compiled/rendered in TradingView. `zone_retest_module.pine` blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0` compiled and showed its title/zones on unsaved standard-candle 5m BATS:AAPL; ZR+ markers also appeared on unsaved 5m OANDA:XAUUSD Bar Replay. | **Core C2a compile/render remains unverified.** The zone module clears syntax/basic-render only; sampled replay did not exercise a confirmed pending retest or minimum-tick stop guard. | Compile/render both C2a files on the intended standard-candle 5m feed and record exact revision/settings. For zone, capture a valid confirmed close-through, pending state, later retest or invalidation/expiry, and the min-tick blocked-entry case; reconcile those events with Python. |
| P0 | No look-ahead, warm-up sensitivity, or historical/realtime signal drift | Source review records confirmed higher-timeframe values using prior HTF values with `lookahead_on`; docs say the HTF candle must be complete. The Pine engine uses recursive ATR (`ta.rma`) and finite-window volume averaging (`ta.sma`). | **Static review only.** Historical/realtime behavior after reload, available-history/warm-up sensitivity, and coverage of each signal type at 1h-to-5m boundaries are not replay-verified. | Replay across HTF boundaries, then reload and compare signal timestamps/values. Hold the event window/settings fixed and increase pre-window history; compare ATR, RVOL, gap gates, and event timestamps after warm-up. Exercise bullish/bearish, low/unavailable volume, and no-gap branches so a clean result cannot simply reflect untriggered cases. Record feed, timezone/session, warm-up depth, and bar timestamps. |
| P0 | Indicator, Strategy Tester, and Python describe the same trade | Research notes identify differences: indicator brackets/risk recalculate around modeled realized fill while Strategy Tester sizing/exits use planned limit; pending invalidation/entry precedence differs; same-bar exit treatment differs. | **Known static conflicts.** Prior Python studies are not proof of current Pine parity. | Use one frozen input dataset/revision. Compare every event’s signal/arm/fill/cancel/exit timestamp, side, planned and actual fill, stop, targets, quantity, planned and realized risk, R, and exit reason. Classify every mismatch; do not summarize as parity until unexplained differences are zero or explicitly bounded. |
| P0 | Beginner can tell a model event from a real order | `START_HERE.md` and `QSS_REFERENCE.md` explain “modeled fill,” stops/targets, alerts, and no broker order. Indicator alert text labels modeled events. | **Present in docs/source; fit and comprehension unverified.** Existing alerts retain their creation-time snapshot. | Render on the intended chart; confirm labels are legible without zoom hunting. Have a first-time chart user explain what each state does and does not mean without coaching. Recreate and inspect alerts after wording changes. |
| P1 | New user can set up a chart and make sense of “nothing happening” | `START_HERE.md` gives a first-session route; `QSS_REFERENCE.md` covers candles, chart setup, states, conditions, and no-order Bar Replay. TradingView documents distinct Bar Replay, Replay Trading, Paper Trading, and Strategy Report workflows. | **Written onboarding exists; usability test missing.** The product needs to keep chart-only historical replay distinct from historical order simulation and live-data paper/broker orders. During ordinary Bar Replay, orders in Paper Trading or connected brokers execute on real-time data. The docs now explain this, but novice comprehension remains untested. | After Pine parity/render review, observe a novice completing chart setup, identifying signal state/entry/stop/target and stated risk assumptions, reading one historical trade, and explaining how Bar Replay, Replay Trading, Paper Trading, and a broker order differ. Log misunderstandings; fix the highest-impact confusion and repeat with a fresh user. Do not present a report or paper session as proof of edge. |
| P1 | Performance is interpretable, reproducible, and not sold by headline win rate | `BACKTEST_RUN_TEMPLATE.md` records revision, feed, costs, fill assumptions, search size, holdout exposure, and results. Strategy Tester says simulation-only and notes zero-cost defaults; small-sample context is surfaced in source/docs. | **Good disclosure foundation; rendered prominence and reproducibility unverified.** The 55% winners at 2:1 aspiration is not established and must not be tuned into a requirement. `BACKTEST_RUN_TEMPLATE.md` now requests tail contribution and time-under-water measures, but no current report/dashboard populates or visually emphasizes them; rendered prominence and reproducibility remain unverified. | Report net expectancy/R, profit factor, drawdown, losing streaks, longest time below an equity high, trade count, and the return contribution of the best 1%/5% of trades (with the corresponding result when excluded), alongside costs, period, feed, and all attempted variants. Preserve negative windows and selection history. Rerun from the run template against a frozen revision. |
| P1 | Costs, gaps, and instrument units are handled honestly | Docs state zero commission/slippage defaults and that size is an estimate. Existing research shows material feed and gap differences in earlier instruments. | **Default costs can make results optimistic; live fill and contract-size behavior are unverified.** Cross-symbol point value, minimum size, tick size, spread, and session behavior can differ. | Use realistic instrument/feed-specific spread, commission, slippage, point value, minimum quantity, and session settings. Inspect gap-through-stop cases and compare planned loss to modeled realized loss. Never describe a plotted risk amount as a guaranteed maximum loss. |
| P1 | Strategy edge is tested against a valid null and a matched baseline | Existing run template records search breadth, costs, holdout exposure, and negative results; zone research already calls for matched breakout/rejection comparisons. | **Placebo/negative-control behavior and benchmark matching are not yet mandatory fields for each new experiment.** A recent public exit study reports that its first random benchmark showed a false edge until its timing comparison was repaired. | Before interpreting any candidate: define a benchmark preserving relevant signal count, instrument, exposure/holding distribution, and execution assumptions; include a null placebo expected to produce no edge; fix any failed placebo before evaluating results; register the full search family and correct for it. For zone retest, compare with matched breakout-only and rejection baselines under identical risk, dates, costs, and exits. Treat random-entry ranks or shuffled closed-trade drawdowns as exploratory diagnostics only: sampling with replacement can overlap trades and does not preserve signal clustering/regime, exposure paths, or correct for multiple testing. |\n| P1 | Alerts are dependable as notifications | Alert messages are documented as model events, not broker orders; existing alerts snapshot the script at creation. | **Delivery and lifecycle untested.** A user may have stale alert logic/message or misunderstand webhook reach. | Create test alerts for each event type, verify trigger timing and payload, recreate after script changes, test duplicate/stale handling in a non-trading destination, and document failure behavior. |
| P1 | Evidence survives strategy selection and multiple testing | The research report records many strategy variants, train/holdout boundaries, negative results, and source caveats. Deflated Sharpe / selection bias is discussed. | **Research discipline is documented, but future experiments can still leak or overfit.** Previously inspected periods are not fresh holdouts. | Preregister hypothesis, parameter grid, market set, train/validation/holdout dates, costs, and pass/fail rule before runs. Preserve every variant. Use untouched forward data for any final evaluation; adjust inference for search breadth. |
| P2 | AI/ML adds value beyond a simple baseline | Research surveys retail model families (for example, classifiers, nearest-neighbor, adaptive filters, and regime approaches) and academic time-series momentum/trend following. | **No reviewed model has independent evidence of profitability for QSS.** The academic examples are mostly diversified, longer-horizon futures systems and do not transfer directly to intraday 5m rules. QSS C2a itself is deterministic; do not call it AI-powered. | Keep the baseline deterministic. If proposing a model, specify inputs, target, training window, leakage controls, latency, retraining, and failure states. Compare against a simple baseline out of sample after costs and report ablations. |
| P2 | Zone-retest remains a valuable separate learning/research path | `zone_retest_module.pine` and its README capture HTF zones, rejection, and role-reversal retests as a rough scaffold. | **Not validated; pre-correction mechanical draft results were weak after costs and fusion reduced frequency/performance in the recorded study.** A later-bar guard has since changed the source; corrected results have not been rerun. OHLC pivots do not recreate discretionary level selection, footprint/delta, or targeting. | Keep separate from C2a. Only reopen with a separately preregistered hypothesis, clear multi-zone rules, realistic stop/cost assumptions, and independent out-of-sample evidence. Do not merge because it is a favorite concept. |
| P3 | Automation is safe and observable | Current docs say alerts do not place or manage broker orders. | **Missing for a real bot:** account-wide exposure, daily/overall loss locks, position reconciliation, partial fills, rejects, stale/duplicate alerts, reconnect behavior, kill switch, and human override. | Treat broker automation as a separate project after chart and strategy parity. Build a paper-trading adapter with idempotent event IDs, broker acknowledgements, position reconciliation, hard risk limits, logs, and manual shutdown; test outages and rejected orders. |

## What the broader model review actually contributes

The useful inspiration from tutorials and existing model families is the workflow around a model, not a magic indicator name:

- Write down what is observable, what triggers a decision, and when that information becomes available.
- Keep signal generation, execution assumptions, risk sizing, user explanation, and performance reporting distinct.
- Compare against a simple baseline and account for costs, market coverage, sample size, and parameter search.
- Treat a backtest result as conditional evidence, not a promise. Historical studies of trend following provide examples of explicit market universes, horizons, diversification, volatility scaling, and costs; their monthly futures findings do not validate this 5m intraday setup.
- Make failure states visible: no signal, waiting, invalidated, modeled fill, model exit, alert delivery, and broker state are different things.

Retail “AI” labels and vendor screenshots are ideas to inspect, not proof. A model is not ready for QSS because it is popular or marketed as profitable.

## Recommended sequence and completion artifacts

### Gate 1 — Freeze behavior
Resolve the decisions in `EXECUTION_CONTRACT_DRAFT.md`. Deliver an approved event table and a named replay matrix. Do not optimize rules during this stage.

### Gate 2 — Verify the Pine implementation
Compile both scripts and inspect the rendered standard 5m chart. Replay the contract’s HTF boundary, pending-order, gap, fill, invalidation, expiry, stop/target, and alert cases. Save exact source revision and settings.

### Gate 3 — Prove parity
Run the same bars through Pine, Strategy Tester, and Python. Produce a trade-by-trade difference report with unexplained mismatches called out. Correct behavior before interpreting performance.

### Gate 4 — Test novice use
Use the onboarding docs as the task script. Have a novice select the feed/timeframe, interpret the dashboard, and rehearse one setup in Bar Replay without placing an order. Improve confusing language/layout and repeat.

### Gate 5 — Evaluate the strategy
Freeze candidate rules before evaluating new periods. Include realistic costs and instrument details, negative periods, market variation, risk and drawdown, and sample/search context. Observe forward paper signals before any claim of dependable operation.

### Gate 6 — Expand carefully
Only then decide whether to test zone-retest separately, add a model filter, or prototype bot execution. Each addition gets its own hypothesis and evidence record. The signal must justify its complexity.

## Source map

- Product and execution source of truth: `HANDOFF.md`, `PROGRESS.md`, `EXECUTION_CONTRACT_DRAFT.md`, `BACKTEST_RUN_TEMPLATE.md`.
- Beginner path: `START_HERE.md`, `QSS_REFERENCE.md`.
- Current indicator and Strategy Tester: `qss_fvg.pine`, `qss_fvg_strategy.pine`.
- Separate zone research: `zone_retest_module.pine`, `README_zone_retest_module.md`.
- Video, model-family, TradingView mechanics, execution, and evidence source review: `TRADINGVIEW_AI_RESEARCH.md`.

The research report links the primary source pages and labels vendor-authored, hypothetical, or indirect evidence. TubeAlfred searches previously returned zero credits, so do not describe inaccessible videos as freshly watched.


## Current next-step clarification (2026-12-18)

The repo's `EXECUTION_CONTRACT_DRAFT.md` already contains a proposed first parity contract: mirror the standard-OHLC TradingView broker emulator, keep planned bracket levels for the initial parity pass while distinguishing planned from realized risk, test the one-tick limit-fill setting separately, and exclude reclaim mode from parity until separately specified. A fresh check of TradingView's current strategy documentation confirms the documented OHLC path, favorable limit-price behavior, interbar gap fills at the next open, and the one-tick limit verification setting. The exact-distance OHLC path tie remains unspecified by the cited public docs. Therefore the immediate next action is to review that existing recommendation and verify each named replay case, not to invent a new strategy rule. None of these code behaviors has been compiled or replay-verified in QSS.


## Novice research protocol (2026-12-18)

Added [NOVICE_VALIDATION_PLAN.md](NOVICE_VALIDATION_PLAN.md) so the novice gate is a repeatable qualitative study rather than a vague “get user feedback” task. It includes neutral first-use tasks, five representative participants for formative problem discovery (not statistical claims), task-level observation fields, critical/major/minor severity, and concrete rules for iterating on misunderstandings between modeled fills, broker orders, alerts, risk estimates, and historical results. **No sessions have been run.** Until the actual rendered chart is stable and the Pine behavior is verified, the study is not ready to execute.


## Additional static parity finding: reclaim mode (2026-12-18)

A fresh line-level read of `qss_fvg.pine` and `qss_fvg_strategy.pine` found that optional “5m Reclaim Confirm” diverges in more than bracket timing. The indicator arms after a close past the limit, checks the distance band at the next bar's open, and suspends expiry once armed; the Strategy Tester checks the band on the touch bar's close and may expire an unfilled watcher at the configured HTF age. Their stop/target anchors also differ because one models fill at next open and the other computes from the reclaim close before a later market fill. These are **static source findings**, not replay-confirmed outcomes. The contract now records each difference. Keep reclaim outside parity and beginner-facing performance claims until one common state machine is specified and replayed.

## Tutorial review: workflow lessons, not validated edges (2026-12-18)

Direct transcript review of [AI Pathways' three-hour course](https://www.youtube.com/watch?v=gJLKVsIqiTE) and [Michael Automates' Pine strategy walkthrough](https://www.youtube.com/watch?v=PIc8yzBm4yo) supports the existing priority order rather than a new indicator model. Both teach useful exact-rule and iterative-development practices. Their performance demonstrations are creator-reported and do not constitute independent validation.

The key gap exposed by the comparison is process discipline around iteration: inspecting individual losses and changing filters can generate ideas, but those same trades cannot validate the revised rule. Similarly, cross-testing a few related crypto symbols is a useful stress check, not a substitute for a fresh evaluation period. The long course's reported holdout is not clean evidence after broad variant selection or repeated inspection of those years.

**Action:** resolve the already drafted event/fill/risk contract first, then validate indicator/Strategy Tester/Python parity before novice onboarding sessions or further signal additions. Preserve an explanation of “waiting / rejected / expired / triggered” states, distinguish a plotted event from a modeled fill, and make planned versus realized risk visible. See the detailed transcript analysis and recommended order in TRADINGVIEW_AI_RESEARCH.md. No code, strategy, or test results changed in this review.

## Additional tutorial benchmark: validate exported trade records (2026-12-18)

The In The Money by Zerodha backtesting walkthrough adds a useful operational check: match exported trade rows (timestamps, direction, prices, P&L) against chart markers before asking AI to aggregate them. It also recommends year/month summaries, which can reveal drawdown timing but can become cherry-picking if many subgroups are searched after results are visible.

**QSS implication:** preserve the event-level ledger and make summaries reproducible; AI-generated metrics require independent arithmetic validation. Keep portfolio-level risk in the Python harness because TradingView's Strategy Tester is a single-symbol report. Log every timeframe/parameter tried and reserve any holdout from rule selection. The companion article's multiple-timeframe/parameter exploration is exploratory, not proof. See the full review and sources in TRADINGVIEW_AI_RESEARCH.md.

## Zone-retest evidence check (2026-12-18)

Two additional sources argue against treating “break and retest” as automatically profitable. A transparent 10-market, 1h/4h/daily breakout study reports its retest variant made money in both the earlier and later period in 2/30 cells, versus 5/30 for breakout-only, and passed none of its four stated quality checks; it includes no 5m results. This is a different system and is not proof that all retests fail. It does mean QSS should compare a retest entry with a matched baseline rather than assume the retest improves expectancy. [Study and rules](https://www.backtestingmax.com/backtests/support-and-resistance-breakout)

A public 15m “56.1% / +72R” S/R retest repo uses only 60 days of Yahoo data, ETF proxies for some indices, and no stated costs. Static source review also found its symmetric pivots are used from one bar after the pivot index despite requiring bars to the right for confirmation, and outcome scans omit same-bar stop/target resolution on the entry-trigger bar. Treat the headline as an implementation example, not valid evidence of performance. [README and results](https://github.com/abTuring13/breakout-tester) · [Python source](https://github.com/abTuring13/breakout-tester/blob/main/backtest.py)

Empirical support/resistance studies suggest bounce probability can depend on prior touches and decay over time, but that does not prove a profitable net trading rule. Touch count/zone age are possible registered variables to study after parity. Full comparison and proposed matched test are in TRADINGVIEW_AI_RESEARCH.md. Keep zone retest separate from C2a until evidence is stronger.


## Zone-module chart-state audit (2026-12-18)

The earlier audit found that the pending retest band was hidden and the active zone width moved with completed higher-timeframe ATR. The current draft has since added separate frozen pending-band plots and a latest-bar WAIT RT+ / WAIT RT- badge, and the active pivot band now freezes its center and half-width from ATR at the pivot bar. A new pivot replacement cannot itself trigger a break. Pending-state age, expiry countdown, and exact invalidation level are still not displayed, and first-time-user comprehension remains untested.

The Pine file uses prior-source-bar values with barmerge.lookahead_on, the documented confirmed-HTF pattern. The Python port now uses an SMA-seeded Wilder RMA for its zone and stop ATR series. These are static source changes; TradingView compile/replay, historical/realtime reload comparison, and event-by-event Pine/Python parity remain open. See TRADINGVIEW_AI_RESEARCH.md and README_zone_retest_module.md.


## Zone retest state-machine correction (2026-12-18)

A static audit found the Pine strategy and Python port could count the breakout candle itself as the retest because the state was armed before retest evaluation on that bar. Both now enforce a later bar than the breakout for the retest predicate. The Pine chart also shows the exact frozen pending band and a latest-bar WAIT RT+ / WAIT RT- badge.

This changes the set of qualifying entries. Prior zone_retest_lab result cells describe the pre-correction implementation and cannot be used as current-draft performance evidence. The corrected script is not compiled or replay-verified, and its result metrics have not been rerun. See the source review in TRADINGVIEW_AI_RESEARCH.md and the detailed zone README.


## Zone retest code-to-port audit (2026-12-18)

Historical audit: Pine compares the prior close with the current active zone boundary when detecting a break, and the Python port was corrected to match that expression. The later frozen-pivot revision resolved the lifecycle choice: ATR at the pivot bar sets the band width, and a pivot replacement bar cannot itself count as a breakout. The source rule is now consistent by design; compile/replay and exact event parity remain unverified. Do not interpret pre-revision results as evidence for the frozen-band version.


## Zone module: novice readiness audit (2026-12-18)

The separate `zone_retest_module.pine` is a strategy scaffold, not yet a novice-facing indicator experience. Static source review finds: no risk-based quantity calculation; omitted order-size arguments mean TradingView's default fixed 1 unit/share/lot/contract per entry; commission is explicitly 0 and unspecified slippage defaults to zero; no plain-language setup-state dashboard/cancel-price explanation; and no explicit 5m chart guard (only a guard requiring the zone timeframe to exceed the chart timeframe). TradingView documents these defaults in its [Pine declaration reference](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#default_qty_type-and-default_qty_value) and [strategy execution reference](https://www.tradingview.com/pine-script-docs/concepts/strategies/#slippage-and-unfilled-limits). The omitted margin argument currently defaults to 100% (1:1), per the [margin documentation](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#margin_long-and-margin_short).

Before novice use, define instrument-specific sizing and minimum-size behavior, show the assumptions for commission/slippage and model risk, specify the intended chart timeframe, and add a readable state/cancellation explanation. Then compile, render, and replay on a named feed. Do not present the current one-unit Strategy Tester results as a user's chosen risk amount. These are requirements, not an endorsement of any particular risk percentage or broker setting. No Pine logic changed in this audit.


## User-prioritized zone-retest foundation track

Keep the zone-retest module as a distinct foundational hypothesis. Before testing another parameter grid, settle how a zone is created, when it becomes active, how its band remains stable, what exact event counts as a break, what retest confirms it, and what invalidates/expires it. The current moving-width boundary plus Python/Pine comparison mismatch is a known blocker. Recommended next draft: freeze zone center and edges at pivot confirmation using ATR at the pivot bar, and ensure a boundary update by itself cannot trigger a break. This is a clarity/reproducibility recommendation, not a profitability hypothesis.

After that definition is reflected identically in Pine and Python: compile and render; replay the pivot-confirmation, break, retest, expiry, invalidation, and gap cases; compare event bars/prices; then rerun the corrected draft with the same-market/same-risk/same-cost breakout-only and rejection baselines plus a null placebo. Keep any 2026 holdout sealed. Only then assess the novice state/risk dashboard. C2a remains the current core indicator track and keeps its separate execution-contract/parity gate; do not fuse the two modules based on these studies.


## Zone result normalization versus Strategy Tester orders

The Python zone lab reports R-normalized outcomes and point-cost deductions, but does not model the Pine Strategy Tester's one-unit default order size, initial capital, contract/point value, broker size increments, or capital/margin rejection. The Strategy Tester may therefore accept or reject trades differently under a chosen symbol's contract specification. Add an order-eligibility/quantity reconciliation before treating Pine and Python as one result; report normalized R separately from account-currency performance. No current evidence clears this gate.


## Zone lab exit and tick-size parity gate

The current zone lab imports `_resolve_trade`, which prioritizes stop before target on any bar containing both. TradingView's broker emulator instead follows its inferred standard-OHLC path. The lab also accepts positive stop distances below `syminfo.mintick`, while Pine skips those. This can produce different exits and entries even when signal timestamps match. Add instrument-specific tick size and use/reconcile an emulator-path resolver before claiming Strategy Tester outcome parity. Refer to [TradingView's broker emulator documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/#broker-emulator).

## Zone ATR seed parity requirement

The Python zone lab now uses a local SMA-seeded Wilder RMA for source, 5m, and 15m ATR rather than the shared EWM helper that starts at the first value. This better matches Pine ta.rma during warm-up, but exact ATR values and resulting bands/stops remain unverified on identical TradingView bars. Compare the full relevant series after a named warm-up window before clearing ATR/event parity. Results generated before this formula change are stale for the frozen-band draft.

## Zone Retest module novice-study gate (2026-12-18)

The general novice plan has been extended with zone-specific tasks for reading support/resistance bands, interpreting a rejection marker, distinguishing breakout arming from a later retest, identifying expiry/invalidation, and explaining modeled risk/fill limitations. This extension is explicitly deferred until the zone draft compiles/renders and Pine/Python events have been replay-reconciled. The pending state currently lacks visible age/countdown and exact invalidation price, so the study must treat that as an interface defect if it prevents uncoached understanding. See [NOVICE_VALIDATION_PLAN.md](NOVICE_VALIDATION_PLAN.md). No participant sessions have been run.


## Zone Pine/Python parity: independent active sides

Static code comparison found the Python port previously required both latest pivot zones on each 5-minute bar before evaluating anything. Pine gates support and resistance conditions independently and continues expiry/invalidation checks for armed retests each bar. The port has been corrected to mirror that shape. This matters near warm-up and whenever one side lacks a confirmed pivot; previous Python metrics used a signal set that could omit one-sided events. Required evidence remains an event-by-event TradingView replay on named data, including support-only and resistance-only availability and pending expiry while the opposite zone is absent. No runtime comparison has been performed.


## Zone Pine/Python parity: accepted-entry state clearing (2026-12-18)

Static source review found that Pine clears an armed retest only after the strategy is flat and its stop distance passes the symbol minimum-tick check. The Python signal port clears the pending state as soon as it emits a one-sided signal and does not receive position or order-eligibility state. This can affect later events when an entry is blocked by an open position or a too-tight stop. Add exact replay cases for each applicable blocked-entry path, compare subsequent pending flags/signals, and define the port's position-state contract before trusting new zone results. No runtime mismatch or performance effect has been measured.

## Zone module compile/render gate (2026-12-18)

The current Pine source compiled when added to a fresh, standard-candle 5-minute BATS:AAPL chart with the default 240-minute zone source. The strategy title and active zone plots appeared, and no compile/runtime error was shown. Script and chart were not saved. This clears only the syntax/basic-render gate for this exact blob and chart context; it does not clear replay, Python/Pine event parity, order acceptance, performance, or novice-comprehension gates. Next tests should target the separately documented position/minimum-tick pending-state mismatch and zone lifecycle boundaries.

## Zone module replay evidence update (2026-12-18)

The current zone source compiled and rendered in an unsaved standard-candle 5m TradingView chart on BATS:AAPL (240m zone source); this is separate from replay inspection. On unsaved standard-candle OANDA:XAUUSD 5m Bar Replay with default inputs, ZR+ markers appeared in sampled Dec 16 and Dec 18 windows. On Dec 16, the active default support band was 3,644.193–3,660.677 and the displayed decline low was 3,648.060, so the far-edge close-through needed to arm a short retest was not demonstrated. No unambiguous RT+/RT− marker or pending retest band was observed. A temporary narrow-band sensitivity pass (0.01 width, 1-bar stop lookback, zero ATR pad) still did not yield a clearly observed pending state; inputs were restored. The min-tick order guard was not deliberately tested at or below one tick. No Strategy Tester report was inspected, no orders were placed, and the chart/source were not saved or published.

Next zone evidence target: find a historical segment that demonstrably closes beyond the active frozen zone edge, then follow every later bar through pending age, expiry/invalidation, and retest confirmation; separately produce a controlled order candidate with stop distance at or below the symbol's minimum tick. Compare the exact Pine state/events with the Python port. Until then, compile/rejection-marker evidence must not be described as pending-state, trade-outcome, parity, or performance validation.


## Public strategy/bot benchmark update (2026-12-18)

`TRADINGVIEW_AI_RESEARCH.md` now compares three public evidence examples: Quantzee's seven-open-strategy cost grid, TradeIQ's 52-indicator ranked sweep, and QuantVue's vendor-posted backtest/forward record. The comparison separates reproducible-but-Python-reimplemented tests, large search-and-rank results, and self-published live-forward logs. It does not treat any as independent proof of future profitability. Key product requirements carried into QSS: show exact source/revision and settings, costs, trade count, open-position contribution, benchmark, full search/selection history, and separate backtest/forward results; never promote a win-rate or vendor claim as evidence by itself.

TubeAlfred's latest search remained unavailable at 0 credits. The TradeIQ/FXStreet materials were inspected only through indexed or mirrored descriptions; they were not directly watched and their workbook/trade ledgers were not independently inspected. New external research and its evidence limits are recorded in [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md). The zone module still lacks observed pending-retest and minimum-tick cases; C2a still lacks its own compile/render and event-parity verification. The immediate build priority remains evidence and state clarity, not adding another model.


## Primary-source backtest evidence requirements (2026-12-18)

Firecrawl live-scraped TradingView's official Pine Script v6 Strategies documentation. The platform describes historical order fills as broker-emulator estimates using chart OHLC and assumed intrabar movement; interbar gaps may fill at the next bar open, and market orders normally fill on the next available tick. Bar Magnifier can add lower-timeframe OHLC detail where available, but does not turn the backtest into exchange tick/order-book data. TradingView also warns that no commission setting means no commission is charged, which can overstate historical results, and identifies cherry-picked instruments, timeframes, and ranges as selection bias. It recommends diverse datasets and a separate OOS segment that is not retuned after inspection; forward testing adds evidence but has limited sample size.

QSS backtest release gate: record symbol/feed, chart type, timeframe and date range; historical fill model and Bar Magnifier status; commission, slippage, sizing/leverage, and open-P&L treatment; number of attempted configurations; all weak/failed datasets; and frozen candidate rules before holdout evaluation. Label platform emulator results as simulated. Keep compile/render, event-level replay, Pine/Python parity, costed backtest, OOS, and forward evidence as distinct gates. Source: [TradingView Pine Script v6 Strategies documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/).


## Open-source strategy-tool design benchmark (2026-12-18)

Firecrawl inspection of public Pine v6 source from SignalCheckerHQ found useful novice-facing patterns: fees/slippage shown in tool settings; open-position profit beside closed-deal/grid profit; matched buy-and-hold comparison; payoff-implied break-even win rate; stop-vs-normal-noise and liquidation-vs-stop explainers; conservative stop-first handling for ambiguous OHLC; and an explicit in-sample/out-of-sample display. These are design inspirations from the authors' own tools, not independently audited profitability evidence.

The repository's random-entry comparison samples bar indices with replacement. It is useful as a prompt to test a null, but can create overlapping trades and does not preserve signal clustering/regimes or correct for the number of strategies tried. QSS's null and benchmark gate must preserve matching exposure/holding, market/feed, dates, costs, and execution assumptions and retain the full search family. Do not present a random-percentile display as a p-value or evidence that a signal is profitable. Sources and code-level limits are recorded in [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md).


## Tutorial transcript evidence and harness-quality gap (2026-12-18)

Firecrawl obtained transcript text from the public AI Pathways and Michael Automates YouTube pages. Their numbers remain creator-reported; no underlying trade ledger or independent reproduction was inspected. One useful engineering pattern from AI Pathways is a planted-edge test: feed known artificial signal/price outcomes into the backtest engine and confirm hand-calculable results before trusting historical strategy metrics. The current QSS docs propose Pine/Python event parity, but there is not yet a dedicated suite of independent known-answer harness cases covering returns after fees, next-bar timing, stop/target precedence, gaps, and empty/no-trade inputs. Add and run those only as explicit test work; do not conflate a passing harness with a profitable strategy. Michael Automates' historical visual-marking / AI-rule iteration is hypothesis generation; same-sample loss-driven changes and a handful of correlated crypto markets cannot establish a clean holdout or non-repainting behavior.

The course sources and detailed caveats are documented in [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md). No QSS signal logic or performance conclusion changed.
