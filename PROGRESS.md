# QSS Algo — Current Progress

**Repo:** [jshields55/qss-indicators](https://github.com/jshields55/qss-indicators)  
**Local workspace noted in prior sessions:** `/Users/jayshields/qss-algo`  
**Updated:** 2026-12-18

> For chat-to-chat continuity, update this short file and [HANDOFF.md](HANDOFF.md) when meaningful work is committed. The full former progress log is preserved in [PROGRESS_ARCHIVE.md](PROGRESS_ARCHIVE.md). Curated research, caveats, and release gates are in [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md).

## Latest training and pending-state audit

A training-only reproduction and independent C2a state model reviewed nine markets over 2024–2025. The single-zone 4h both-pattern next-open result was −0.3492R at 2x assumed costs on ALL9, with 0/9 positive markets. The selected multi-zone configuration reached +0.0658R on CORE5 with 3/5 positive markets.

The Phase 7 C2a 2.5R CORE5 result was +0.1647R at 2x. A one-bar-only delay produced +0.1681R. The independent chronological model produced +0.0494R on CORE5 and −0.0379R on ALL9. In a controlled diagnostic, releasing waits early with knowledge of future non-fills raised CORE5 to +0.1687R. This shortcut is unsuitable for live decisions. The independent state implementations matched on all nine markets and both targets.

The portable research kit and detailed limits are in HANDOFF.md. These are exploratory simulations with fixed costs and UTC source bars. No 2026 prices were used in this run. Pine runtime parity, actual fills, profitability and novice comprehension remain unverified. Earlier C2a figures should be read alongside this audit. No repository Pine or strategy was changed.

## Latest Zone Linked Band chart review

The exact local Linked Band source (SHA-256 `fa3f87d16a4a5495ce73cde7dd0f57f192013f621e4d96726b934b3942792c32`) compiled and displayed without a visible error on one closed-market FX:SPX500 (FXCM) regular five-minute chart. Compact showed six rows and resistance 7198.13–7220.77. A small dashed yellow rectangle appeared at the matching band. Detail showed nine rows and a separate pivot time. Turning off the outline removed the rectangle and changed the panel message.

The temporary tab was closed without saving and autosave was visually confirmed on again. No save, publish, alert, replay, strategy run, order or performance test was initiated. Live waits, retests, cancellations, other screens, runtime parity, novice comprehension and profitability remain unverified. The handoff includes a portable documentation patch for the preceding 30-file starter package. No repository Pine source was changed.

## Latest Zone Linked Band proposal

A local draft connects the panel’s band to a dashed outline and shows the band role and source confirmation time. Frozen waits retain their original band. The decision block remains unchanged after removing display-only assignments. Seven fictional preview cases and local static checks passed. The exact source was subsequently compiled and inspected as recorded above. No strategy, replay, alert, order or performance test was run. See HANDOFF.md for the portable patch and review plan.

## Latest Zone Compact chart review

The exact Zone Compact draft compiled and displayed on a temporary FX:SPX500 (FXCM) regular five-minute chart, with the default four-hour source. Compact and Detail were viewed at bottom-right/Normal and top-right/Large. The larger top-right panel overlapped chart content. The closed-market last bar showed no candidate; historical L/S marks were visible. The temporary tab was closed without saving and autosave was restored. A fresh QSS tab initially showed the older Zone Ref while the original tab showed its existing studies; the persisted layout state and cause were not established. No manual save, publish, alert, replay, strategy run, order or performance test was initiated. Live behavior, parity, accessibility, beginner comprehension and profitability remain unverified. See HANDOFF.md for the documentation patch.

## Latest compact display draft

A separate local Zone Compact draft adds a shorter default panel, optional Detail, position and text size controls, and L/S text on marks. The original decision block is unchanged as text. A fictional eight-case preview and local structural and interaction checks passed. The exact draft was subsequently compiled and inspected on one temporary chart, as recorded above. The 27-file starter archive was verified. No strategy, replay, alert or order was run or created. See HANDOFF.md for the portable patch and next review steps.

## Latest chart review

The approved Zone Original Signal Reference compiled and displayed on a temporary FX:SPX500 five-minute regular-candle chart with the default four-hour source. The closed-market panel showed no candidate on the last closed bar, a resistance band and its pivot and confirmation times. Autosave was restored and the temporary tab was closed. No save, publish, alert, strategy run, replay or order was initiated. One display check does not establish live behavior, strategy parity, beginner comprehension or profitability. The starter archive was rebuilt and verified. See HANDOFF.md for the portable documentation patch.

## Current files

- [START_HERE.md](START_HERE.md) — short first-session path for a beginner.
- [QSS_REFERENCE.md](QSS_REFERENCE.md) — full chart, dashboard, risk-size, alerts, and Strategy Tester guide.
- [BACKTEST_RUN_TEMPLATE.md](BACKTEST_RUN_TEMPLATE.md) — exact source/configuration, costs, fill assumptions, search size, holdout exposure, evidence, and results record.\n- [EXECUTION_CONTRACT_DRAFT.md](EXECUTION_CONTRACT_DRAFT.md) — proposed shared C2a event timing/fill/exit rules and replay matrix; not yet verified.
- [qss_fvg.pine](qss_fvg.pine) — Pine v6 C2a chart indicator.
- [qss_fvg_strategy.pine](qss_fvg_strategy.pine) — separate Pine v6 Strategy Tester draft.
- [zone_retest_module.pine](zone_retest_module.pine) and [README_zone_retest_module.md](README_zone_retest_module.md) — separate favorite 5m zone/retest research scaffold.
- [HANDOFF_ARCHIVE.md](HANDOFF_ARCHIVE.md) — former long-form AI handoff.
- [PROGRESS_ARCHIVE.md](PROGRESS_ARCHIVE.md) — former long-form progress/results chronology.

Detailed Python experiment inventories, tables, and historical result entries remain in the archive and research report; consult only the sections needed for the current task.

## Current state

- The product goal is a high-quality, understandable TradingView decision-support tool for beginners. The user's aspiration of **55% winners at 2:1 or better across several markets is not achieved or established**; do not tune rules to force it.
- The Strategy Tester title is now `QSS FVG C2a Strategy Tester [Simulation Only]` with short title `QSS Sim`; its source and guide state it does not submit broker orders. Both current scripts compiled in a temporary unsaved TradingView editor. Intended 5-minute display remains unverified.
- The C2a indicator and Strategy Tester are research drafts. Both compiled in temporary unsaved TradingView editors on a 1-hour chart. The expected timeframe guard stopped both at bar 0 because the signal timeframe was also 1 hour. Intended 5-minute chart rendering, replay, and event-by-event parity against Python remain unverified. Do not call either profitable, beginner-ready, or operationally dependable.
- Indicator alert titles/messages now say “MODEL” and “MODELED FILL (NOT BROKER)” for model events; existing alerts retain their creation-time snapshot and should be recreated to use new text. Alert delivery remains unverified.
- The Strategy Tester starts with **zero commission and zero slippage** unless the user changes Strategy Properties. Its dashboard now makes the default visible. Record actual properties using the run template before interpreting results.
- The prior Phase 5 frozen 2026 result (`+0.1263 R` net 1x / `+0.0882 R` net 2x) applies only to its preregistered candidate and assumptions. It does not verify current Pine behavior or later experiments. Previously inspected periods are not fresh holdout evidence.
- The pre-correction mechanical zone-retest draft did not survive the recorded post-cost comparisons and weakened C2a fusion; a later-bar guard has since changed the source, so no current performance conclusion is available until rerun.
- Onboarding now has a short start page, a full reference, a no-order replay walkthrough, an OHLC/state diagram, and a per-run evidence template. No novice comprehension review has been performed.
- TubeAlfred recently returned `insufficient_credits` with zero credits. Selected previous video/tutorial work and alternate-source limitations are documented in the research report; don't claim a video was directly consumed when only its companion page or transcript mirror was available.

## Next steps

1. Review/resolve the proposals in `EXECUTION_CONTRACT_DRAFT.md`, then replay its named boundary cases and reconcile event/price parity with Python. Both Pine scripts have compiled in temporary unsaved editors. Static source audit found differences in pending entry/invalidation order, better-price bracket anchoring, and same-bar stop/target handling.
2. After authorization, replay the exact boundary cases on a standard 5-minute chart, with source revision, exchange-prefixed symbol, timeframe, and settings recorded.
3. Compare Pine and Python event times, fills, stop/target prices, and per-trade R on matching symbol/feed data. Explain mismatches before using Strategy Tester performance.
4. Review dashboard fit, feed-specific volume, and broker-specific size inputs. Then run an uncoached novice comprehension walkthrough and record observed confusion without changing signal rules to improve the result.
5. After those gates, freeze one script/settings revision for paper-forward alert/model reconciliation and define pause conditions before any automation discussion.

Do not rely on Bar Magnifier; the user previously recorded a TradingView Free plan. Keep the test model reproducible with standard OHLC. Do not retune against a previously inspected holdout.

## Research and historical detail

- [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md) — selected educational videos/tutorials, public strategy/model screens, execution/backtest evidence, source caveats, and proposed beginner-release gates.
- [HANDOFF.md](HANDOFF.md) — concise project and research handoff for another AI chat.
- [PROGRESS_ARCHIVE.md](PROGRESS_ARCHIVE.md) — complete historical progress/experiment log.
- [HANDOFF_ARCHIVE.md](HANDOFF_ARCHIVE.md) — former detailed handoff, including prior implementation and audit notes.


## Update 2026-12-17 (modeled alert wording)

- Static review found indicator alert messages called model events “FILLED,” “TP2 HIT,” and “SL HIT” without saying they were not broker executions.
- Updated alert titles/messages in qss_fvg.pine to identify armed/model events and mark fills “MODELED FILL (NOT BROKER ORDER).” Added a matching note in QSS_REFERENCE.md; existing TradingView alerts must be recreated to pick up new wording because their script snapshot is fixed at creation.
- No signal or order behavior changed. Pine compile, alert delivery, and message display remain unverified.


## Update 2026-12-17 (simulation-only script identity)

- Renamed the Strategy Tester title/short title to `QSS FVG C2a Strategy Tester [Simulation Only]` / `QSS Sim`; added a source comment that it does not submit broker orders.
- Updated START_HERE.md and QSS_REFERENCE.md to use the visible name and explain its role.
- No rule/order logic changed. Pine compile and TradingView display remain unverified.


## Update 2026-12-17 (broader research and next milestone)

- Compared the existing QSS workflow against current TradingView strategy/repaint/broker-emulator guidance and a large historical study of 888 algorithmic strategies. The useful lesson is to treat Strategy Tester output as per-symbol simulation, record exact fills/cost settings and search history, and avoid promoting a best-looking backtest cell.
- No new signal/filter was added. The immediate next milestone is a frozen, shared C2a execution contract across the Pine indicator, Strategy Tester, and Python lab, followed by compile, boundary-case replay, and event/price parity on the same standard-OHLC data.
- The broader review is curated, not exhaustive. TubeAlfred transcript access was unavailable in this pass; no new video is claimed as directly consumed. No compile, replay, backtest, or novice comprehension study was run.
\n\n## Update 2026-12-17 (execution-contract source audit)\n\n- Added `EXECUTION_CONTRACT_DRAFT.md` with proposed standard-OHLC timing, passive entry, bracket, exit, expiry, evidence, and replay rules. It remains a draft pending TradingView verification.\n- Static source comparison found three parity gaps: pending entry versus invalidation ordering, better-price fill bracket anchoring, and same-bar stop/target ordering. These are code-path observations, not measured trade mismatches.\n- No Pine logic changed. No compile, replay, backtest, or parity run was performed.\n

## Update 2026-12-17 (idle signal-gate diagnostics)

- Changed `qss_fvg.pine` so low/missing RVOL no longer hides the latest confirmed up/down gap sizes and middle-candle direction checks in the idle dashboard.
- Status can still highlight volume as the current blocker; the next-condition row shows the full latest signal-gate snapshot when confirmed data exists.
- No trading rules changed. Compile, rendered fit, and beginner comprehension remain unverified.


## Update 2026-12-17 (plain pass/fail wording for idle checks)

- Refined the idle dashboard diagnostic labels to say whether each up/down gap passes, is below minimum, or is absent, and whether the required middle-candle direction is present. RVOL likewise shows pass/below minimum/off/unavailable.
- This is a display-only source change. Pine compilation, rendered fit, and beginner comprehension are unverified; no results were generated.


## Update 2026-12-17 (explain signal-check labels)

- Added a plain-language explanation to `START_HERE.md` for pass/below-min/no-gap, middle-candle direction, RVOL states, and the fact that the dashboard reports the latest completed signal-timeframe candle.
- This helps a beginner interpret the latest diagnostic without treating it as a forecast or changing settings just to force a signal. No code or trade logic changed.


## Update 2026-12-17 (Strategy Tester sample context)

- Added a dashboard label that marks fewer than 100 closed trades as a small sample, and labels 100+ as simulated evidence only. This follows TradingView publishing guidance that 100 is ideal for report context; it is not a statistical pass/fail test.
- No strategy conditions changed. Pine compilation and table fit remain unverified; no backtest was run.


## Update 2026-12-17 (recent AI-indicator comparison lead)

- Added the recent FXStreet “I Tested 7 FREE TradingView AI Indicators” video as a discovery lead. Indexed material claims one indicator survived costs and reinforces that win rate alone is insufficient, but the video, transcript, Pine, trade list, exact assumptions, and independent reproduction were unavailable.
- Recorded the source-access/evidence boundary in `TRADINGVIEW_AI_RESEARCH.md`; no model's reported performance is treated as verified or adopted for QSS. TubeAlfred remains out of credits.


## Update 2026-12-17 (indexed AI-indicator names)

- Expanded the FXStreet research note with the seven model names visible in the indexed video description. Their algorithm labels are not a source-code audit; no mechanics or performance are treated as verified.
- The video and transcript remain inaccessible through TubeAlfred (0 credits) and the web reader. No model was added to QSS.


## Update 2026-12-17 (parity-first model engineering reference)

- Reviewed the public AI Edge Lorentzian Classification overview and validation policy as an engineering case study. Its useful practices are a pinned Pine reference, named TradingView export fixtures, exact discrete-signal comparisons, documented numeric tolerances, recorded settings/platform differences, mismatch artifacts, and planned non-default-setting coverage.
- This is reproducibility inspiration only, not evidence that the third-party model is profitable. The review was documentation-only; no third-party suite or QSS compile/replay/backtest was run.
- Applied the lesson to the QSS next milestone: resolve the shared execution contract, create a same-data reference export, compare C2a event identity and prices across Pine and Python, log every mismatch, then verify the declared input matrix before interpreting performance. Preserve the 2026 holdout boundary.
- Full detail and sources: `TRADINGVIEW_AI_RESEARCH.md`; immediate task order remains in `HANDOFF.md` and `EXECUTION_CONTRACT_DRAFT.md`.


## Update 2026-12-17 (static C2a execution audit)

- Compared current Pine indicator, Strategy Tester, and Python helper source. Confirmed differences in same-bar pending cancellation/fills, planned-price versus actual-fill bracket risk, and same-bar stop/target handling.
- Corrected `EXECUTION_CONTRACT_DRAFT.md`: first-event OHLC semantics and the planned-level bracket choice are no longer described as if current code already supports or approves them. Three design paths are recorded for the pending invalidation ambiguity.
- This was a static review only. No compile, TradingView replay, parity export, or backtest was run. The contract is not freezeable until semantics are selected, implemented across systems, and verified. Any rule change requires fresh research while preserving the previously inspected holdout boundary.


## Update 2026-12-18 (TradingView workspace state)

- Read-only inspection found TradingView open on the `QSS` layout with `CRYPTO:BTCUSD`, 1-hour Heikin Ashi, and `QSS Refined` visible; the Pine Editor showed a C2a Strategy script title that differs from the current repository title `QSS FVG C2a Strategy Tester [Simulation Only]`.
- This confirms the visible workspace is not yet the intended 5-minute standard-OHLC validation configuration and the editor may have an older copy. No repo script was pasted, saved, published, or compiled in TradingView.
- Next validation setup must identify the exact current source revision in a separate test copy, use standard OHLC on 5m, and record feed/settings before compile/replay. The current code-level parity questions remain in `EXECUTION_CONTRACT_DRAFT.md`.

## Update 2026-12-18 (recommended emulator-parity trial)

- Proposed preserving the C2a signal hypothesis and passive limit while aligning the chart indicator and Python trace to the TradingView Strategy Tester broker emulator on standard 5m OHLC.
- The proposal flags bars with both entry and pending invalidation as emulator-assumed chronology, separates planned sizing risk from actual fill-to-stop distance, tests 1-tick limit verification as a separate sensitivity, and excludes reclaim mode from this parity pass.
- This is a documented proposal, not a frozen contract or implemented behavior. No source code, compile, replay, parity, or backtest was changed/run. Details and TradingView references are in EXECUTION_CONTRACT_DRAFT.md.


## Update 2026-12-18 (broader AI model audit)

- Compared the seven model families named in the indexed AI-indicator video against accessible public descriptions/source copies: Lorentzian, SuperTrend clustering, kNN, price-cluster channels, momentum oscillator, Gaussian-process moving average, and logistic regression.
- Findings: “AI” spans rolling parameter selection, clustering, nearest-neighbor classification, and regression/classification—not an assurance of predictive power. Public source comments for the capissimo kNN and logistic models warn that signals repaint. No reviewed material independently establishes profitability.
- QSS implication: do not add a model as confluence before validating the current C2a event/fill/risk contract. Reuse transparency patterns only: define a score, state the training/recalculation horizon, and expose whether an output can change.
- TubeAlfred still has zero credits; this was a source/description audit, not direct consumption of every named video. Detailed sources and caveats are in TRADINGVIEW_AI_RESEARCH.md.


## Update 2026-12-18 (beginner-product gap audit and TradingView access)

- Added a ranked gap audit and six gated roadmap stages to TRADINGVIEW_AI_RESEARCH.md. The first blocker is compile/runtime and Pine/Python event parity; later gates cover risk clarity, novice comprehension, research evidence, and paper-forward operations.
- Recommendation: keep C2a deterministic and do not add an AI classifier/filter yet. Resolve the execution contract, compile/replay, and reconcile first. This is a recommended sequence, not an implemented rule change.
- TradingView check: Pine Editor toggle did not open in the visible chart. No Pine source was pasted, saved, published, or compiled. Compile remains unverified. The chart was not intentionally saved after the temporary interval check.
- Next concrete work is to reopen the editor in a working view, load the exact current revision into an unsaved test copy, use standard candles/5m, and record compile and replay evidence before editing signal logic. The detailed contract and release gates are in HANDOFF.md and TRADINGVIEW_AI_RESEARCH.md.


## Update 2026-12-18 (source-backed product audit)

- Re-read current Pine scripts and onboarding/run docs on main. The drafts already include a beginner state/next-condition dashboard, check explanations, chart basics, no-order replay, cost/simulation warnings, and search-history capture. Confirmed-HTF source follows the documented offset-plus-lookahead pattern. These are static observations, not compile, chart, or user validation.
- Newly stated unresolved gaps: indicator/Strategy Tester risk and same-bar event differences; no verified render/novice review of the 12-row dashboard and research settings; custom tester summary is less complete than full report metrics; no feed-specific broker-size reconciliation.
- Added a multiple-testing research control using Deflated Sharpe Ratio literature as process inspiration; keep candidate counts and all tried variants, and do not treat the statistic as an edge certificate.
- Retried TubeAlfred searches: 0 credits, requests did not run. Added independent primary TradingView and statistical-literature references instead; no claim that new videos were watched.
- Next: freeze event semantics, compile/replay, reconcile Pine/Python, then update performance evidence and test novice comprehension. No script behavior changed.


## Update 2026-12-18 (broader product and bot examples)

- Added a performance dashboard UX example (LuxAlgo Universal Signal Backtester); it offers fuller metrics and time breakdowns, but cost simulation is off by default and its optimizer can differ from TradingView's strategy engine. Treat as UX inspiration only; don't copy its optimization or assume its metrics are aligned.
- Added a trade-by-trade Pine-to-MT5 report as a parity-audit format: exact source/settings, timestamps/session bars, warm-up, feeds, spread/ticks, and mismatch reasons. It is not evidence of profitability.
- Added a provider-authored Gold AI report strictly as a disclosure-format example: returns with drawdown, losing streaks, costs/omissions, and regime limits; the rules are proprietary and it is not independent verification.
- Future bot work needs portfolio-level caps, loss pauses, alert idempotency, missed/duplicate alert handling, and broker-state reconciliation. This remains out of scope until indicator parity and paper-forward review.
- No Pine changes. TubeAlfred still reports 0 credits; the added examples were reviewed through public documentation/reports, not directly consumed as videos.


## Update 2026-12-18 (benchmark reports and TradingView recheck)

- Added three public-source benchmarks: LuxAlgo's Universal Signal Backtester for metric UX (with its cost-off default and internal-engine mismatch caveats); a Pine-to-MT5 report for trade-by-trade parity process; and a provider-authored Gold AI report only as an example of fuller risk disclosure, not independent proof of profitability.
- Updated the next parity evidence requirement: record script hash, feed, session/bar timestamps, warm-up, each event and price, planned/actual risk, and evidence-backed mismatch cause. Keep novice-facing state dashboard separate from full performance analysis; don't expose parameter optimization as guidance.
- Rechecked TradingView: Pine Editor stayed off. URL parameter shows FOREXCOM:US30 while chart label/image shows CRYPTO:BTCUSD on 1h Heikin Ashi. No source was pasted or compiled and no layout save was clicked. Treat workspace consistency and compile as unresolved.
- TubeAlfred searches remain at 0 credits; outside reports/docs were inspected as written sources, not direct video consumption.


## Update 2026-12-18 (simulated-result disclosure criteria)

- Reviewed CFTC, Investor.gov, FINRA, and NFA educational guidance on hypothetical performance, cherry-picking, costs/slippage, loss tolerance, AI-washing, and prominent disclosures. This is a product-design reference, not legal advice or a compliance determination for QSS.
- Added requirements: put simulation window/feed/cost assumptions beside performance figures; show drawdown/loss streak with win rate and P&L; preserve negative periods and benchmark context; describe any AI method accurately; and document account-wide blind spots before automation.
- Positive current-source evidence: QSS already says simulation-only, names zero-cost defaults and 1:1 margin, shows sample context, labels model fills, and flags unverified parity. Actual chart fit/prominence and novice understanding remain unknown until TradingView render and user review.


## Update 2026-12-18 (systematic trend model review)

- Added peer-reviewed time-series momentum and long-horizon trend-following studies as a broader model family, clearly separated from retail AI-indicator descriptions and sales claims.
- Useful design lessons: stated market universe/horizon, diversified portfolios, volatility sizing, risk target, realistic transaction-cost assumptions, and risk/expectancy evaluation rather than win-rate-only optimization.
- Limits: these are hypothetical historical research studies, mostly monthly diversified futures frameworks, not live audited records or evidence for the 5m C2a strategy. No QSS rule or experiment changed.


## Update 2026-12-18 (quality gap roadmap)

- Added [QUALITY_GAP_MATRIX.md](QUALITY_GAP_MATRIX.md), mapping beginner-facing needs and model research to current repo evidence, unresolved gaps, and specific proof required to clear each gate.
- Conclusion: the highest-value next step is to settle the C2a execution contract, then compile/replay and reconcile Pine indicator, Strategy Tester, and Python events trade by trade. Current static mismatches make additional signal filters premature.
- Existing beginner onboarding and disclosure are useful foundations but have not been rendered/novice-tested. The zone-retest module remains a separate unvalidated scaffold; prior pre-correction mechanical results weakened after costs and when fused with C2a. A later-bar guard subsequently changed the entry events, and those results have not been rerun.
- No signal/model changed. No compile, replay, novice session, or new backtest was performed in this update. Model-family inspiration is documented as evaluation workflow; no model is independently validated for QSS.


## Update 2026-12-18 (execution contract source recheck)

- Re-read the current `EXECUTION_CONTRACT_DRAFT.md`: it already contains a proposed first parity contract. Immediate next step is review/replay of that proposal, not drafting the choices from scratch.
- Rechecked TradingView's current Pine strategy and broker-emulator docs. They document the nearer-extreme OHLC path, favorable limit fills, interbar-gap fills at the next open, and a one-tick limit-fill verification option. The exact equal-distance path tie is not specified in the cited public docs.
- Added that distinction to the execution draft, quality matrix, and handoff. Emulator documentation is not QSS compile/replay evidence. No code compile, replay, backtest, or parity comparison was performed.


## Update 2026-12-18 (novice validation protocol)

- Added [NOVICE_VALIDATION_PLAN.md](NOVICE_VALIDATION_PLAN.md): a repeatable 30–45 minute formative study with neutral tasks for chart setup, idle/waiting/modeled-fill states, risk, Strategy Tester assumptions, and alerts.
- The plan distinguishes qualitative discovery from population-level metrics, records task-level confusion and severity, and blocks “clear onboarding” claims after critical misunderstandings. It requires a stable, reproducible chart before sessions begin.
- Updated [QUALITY_GAP_MATRIX.md](QUALITY_GAP_MATRIX.md) and [HANDOFF.md](HANDOFF.md) to point to the protocol. No participants were recruited and no sessions were run.


## Update 2026-12-18 (reclaim-mode static parity audit)

- Compared the current reclaim branches in `qss_fvg.pine` and `qss_fvg_strategy.pine` line by line.
- Found three distinct mismatches: band checked against next-bar open in the indicator vs touch-bar close in Strategy Tester; expiry is suspended after indicator reclaim arming vs Strategy Tester can expire an aged watcher; bracket calculations use next-open modeled fill vs reclaim close before the Strategy Tester market fill.
- Recorded this in `EXECUTION_CONTRACT_DRAFT.md`, `QUALITY_GAP_MATRIX.md`, `TRADINGVIEW_AI_RESEARCH.md`, and this handoff trail. Keep reclaim mode outside parity and beginner-facing performance claims until unified and replayed.
- Static review only: no Pine compile, replay, backtest, or event-level outcome comparison was run.

## Update 2026-12-18 (AI trading course and Pine workflow transcript review)

- Reviewed the English auto-caption transcript exports for AI Pathways' full three-hour course and Michael Automates' full TradingView/Pine strategy tutorial. TubeAlfred had zero credits, so the public YouTube transcripts were accessed directly; links and limitations are recorded in TRADINGVIEW_AI_RESEARCH.md.
- Carried forward workflow lessons: define all rule components before coding; test the test harness with known-answer cases; model costs/fills; log every tried variant; keep a change process; compare modeled outcomes against later paper/forward observations; and make “alert → approve → automate” an appropriate maturity ladder.
- Recorded evidence cautions: creator-reported returns are not independent verification; test data loses its holdout status after repeated inspection; altering rules after studying losing trades can fit noise; a few correlated symbols do not establish generality; and the Michael tutorial defers its stated repaint check to the viewer.
- Reaffirmed current QSS next step: resolve the existing execution contract, then compile/replay known cases and reconcile indicator/Strategy Tester/Python event semantics before more filters, fusion, or novice sessions.
- Updated the research report, quality matrix, and handoff. No Pine logic changed. No compilation, replay, backtest, broker test, or novice study was run.

## Update 2026-12-18 (Zerodha backtesting tutorial benchmark)

- Reviewed the In The Money by Zerodha public tutorial description and its companion step-by-step article.
- Added a concrete reconciliation practice to research: verify exported trade records against chart markers before analysis; independently validate LLM-calculated metrics; use year/month summaries as diagnostics, not post-hoc evidence.
- Recorded platform and methodology cautions: Strategy Tester reports one symbol at a time; parameter/timeframe exploration must be logged; manual holdout splits stop being holdouts when reused; bar-close fills need explicit execution-contract justification.
- Reaffirmed the same next step: settle QSS execution semantics, then compile/replay cases and reconcile indicator/Strategy Tester/Python event records.
- Updated research, quality matrix, handoff, and this progress log. No Pine code, backtest, compilation, replay, or novice study was run.

## Update 2026-12-18 (focused zone-retest model audit)

- Compared a transparent 10-market S/R breakout study with its post-break retest variant. The source reports fewer robust outcomes for retest than breakout-only; it has no 5m data and is not QSS's model.
- Audited a public 15m, 60-day S/R retest GitHub example at source level. Its advertised 56.1% win rate / +72R omits costs, uses ETF proxies for some indices, appears to trade symmetric pivots before right-side confirmation is complete, and skips same-bar stop/target handling on the entry-trigger bar. No code was run; headline treated as unverified.
- Added an empirical research note: prior touches and zone age may affect bounce probabilities, but that is not proof of net strategy expectancy. Documented a matched breakout-vs-retest test design for later QSS work.
- Updated research, quality matrix, handoff, and progress. Current immediate milestone remains C2a execution-contract parity; no Pine logic/backtest changed.


## Update 2026-12-18 (zone module source/documentation audit)

- Compared zone_retest_module.pine, README_zone_retest_module.md, and zone_retest_lab.py against the documented Pine HTF request semantics.
- Corrected two stale descriptions that said lookahead_off; the Pine source offsets HTF outputs by one source bar and uses lookahead_on, the documented confirmed-value pattern. This is static reading only; TradingView compile/replay remains outstanding.
- Found a beginner-facing chart gap: the breakout freezes a retest band, but current plots show only moving active zones. Zone width follows latest completed HTF ATR, so it can shift while the pivot center stays unchanged. The pending band, waiting age/expiry, and invalidation are not drawn/labeled.
- Recorded the needed visual-state requirement and rough-draft distinctions (single latest pivot per side, OHLC-only, close-based execution, zero commission) in the module README, research report, quality matrix, and handoff.
- Updated the Python lab docstring to describe the intended HTF timing mapping; changed no research logic. No compile, replay, or backtest was run.


## Update 2026-12-18 (zone retest same-bar correction)

- Static audit found Pine and Python both allowed a breakout bar to also satisfy the retest condition, contradicting the README's later-bar definition.
- Added a strict later-bar guard in both the Pine strategy and Python signal port. Added separate frozen pending-band plots and a latest-bar waiting badge to the Pine draft.
- Updated README, research, quality matrix, and handoff to explain the corrected rule and display. Prior zone_retest_lab outcomes are pre-fix and no longer describe the corrected code.
- No Pine compile, replay, visual review, or backtest was run. The correction is not performance evidence.


## Update 2026-12-18 (beginner practice-path research)

- TubeAlfred still reports 0 available credits, so no additional videos could be fetched through that connector during this pass. No video was described as newly consumed.
- Reviewed current official TradingView guidance on first use, Strategy Reports, and Paper Trading. The docs distinguish historical broker-emulator reports from simulation in live market conditions; neither validates QSS behavior or establishes profitability.
- Added a staged novice-use gap to the research and quality matrix: identify the chart/model state and stated risk, interpret an event-level historical report, then explain Paper Trading separately from alerts and broker orders. Run the novice walkthrough only after Pine parity and rendered layout are checked, so the training path does not teach unverified behavior.
- Updated `TRADINGVIEW_AI_RESEARCH.md`, `QUALITY_GAP_MATRIX.md`, and `HANDOFF.md`. No Pine or strategy logic changed. No compile, replay, backtest, or usability study was run.
- Immediate implementation gate remains resolving and verifying the C2a execution contract and Pine/Python/Strategy Tester event parity.



## Update 2026-12-18 (TradingView replay-mode distinction)

- Reviewed current TradingView support documentation and found a novice-critical mode distinction: ordinary Bar Replay advances historical candles, but Paper Trading/connected-broker orders still use real-time data; Replay Trading is a separate mode for manually simulating historical orders and its session results are not saved as Paper Trading history.
- Updated `START_HERE.md` and `QSS_REFERENCE.md` to keep the current QSS exercise order-free and explain the modes separately. Added the discovery and direct TradingView sources to `TRADINGVIEW_AI_RESEARCH.md`, and included the distinction in `QUALITY_GAP_MATRIX.md` and this handoff.
- This is a documentation/UX improvement. No Pine logic, alert behavior, or backtest changed. No compile, replay, backtest, or novice test was run. The corrected instructions have not been tried in a rendered chart UI.
- Next verification: confirm the new beginner copy renders clearly; continue to hold novice testing until the C2a execution contract and source parity gates are addressed.



## Update 2026-12-18 (Bar Replay versus Replay Trading)

- Official TradingView support pages distinguish ordinary Bar Replay from Replay Trading. During ordinary replay, Paper Trading or connected broker orders continue against real-time data; Replay Trading is the separate manual historical-order simulator, and its results remain in that session rather than Paper Trading history.
- Added a beginner-facing mode table and explicit no-order caution to `START_HERE.md`; clarified the existing no-order exercise in `QSS_REFERENCE.md`. Updated `TRADINGVIEW_AI_RESEARCH.md`, `QUALITY_GAP_MATRIX.md`, and the staged novice walkthrough in `HANDOFF.md` with the finding and source links.
- No Pine or strategy behavior changed. The copy is not yet checked in a rendered chart UI; no compile, replay, backtest, or novice study was run.



## Update 2026-12-18 (novice replay-mode comprehension task)

- Extended `NOVICE_VALIDATION_PLAN.md` with a neutral task distinguishing chart-only Bar Replay, historical Replay Trading, live-data Paper Trading, and broker orders. The participant is asked what data an order would use during ordinary Bar Replay; the study does not open an order ticket or place an order.
- Added a critical-error criterion for believing that a Paper Trading or connected-broker order during ordinary Bar Replay follows the historical candles. Added this distinction to the study record template and linked the plan from `HANDOFF.md`.
- This strengthens the existing formative study plan; no participant sessions were run. The chart/docs remain unrendered and the Pine compile/parity gate remains open.



## Update 2026-12-18 (replay sequence wording consistency)

- Static pass found one older line in `QSS_REFERENCE.md` still said “use replay or paper observation first,” which blurred the now-documented distinction between historical chart replay and live-data Paper Trading.
- Reworded first-use step 7 to lead with the no-order Bar Replay exercise, identify Paper Trading as a separate live-data stage, reiterate that QSS does not submit those orders, and retain the symbol/feed/contract checks before interpreting a size estimate.
- Documentation only; no script behavior changed and no UI render or user study was performed.



## Update 2026-12-18 (open-source bot validation benchmark)

- Reviewed current Freqtrade official strategy-development docs, its lookahead/recursive analysis docs, and its sample-strategy repository. They distinguish historical backtest from real-time dry run, document that fills/outcomes can differ, and identify coverage limits in automated lookahead checks. The public strategy repo labels its scripts as educational starting points whose results depend on pair, timeframe, and date range; this is not proof of profitable models.
- Compared these checks with current QSS source: C2a Pine calculates ATR with `ta.rma`, RVOL average with `ta.sma`, and uses offset confirmed-HTF values with `lookahead_on`. Static syntax review does not prove stability across history-start/warm-up depth.
- Added a warm-up sensitivity requirement to the quality matrix and handoff: same event window/settings, more pre-window history, compare ATR/RVOL/gap gates and events, and ensure key bullish/bearish/volume/no-gap paths actually trigger.
- No code or external Freqtrade runs were performed. QSS was not compiled, replayed, or backtested.



## Update 2026-12-18 (five-minute evidence and NQ model benchmark)

- Added two evidence-based sections to `TRADINGVIEW_AI_RESEARCH.md`: (1) peer-reviewed 5-minute/intraday rule studies illustrating the effect of transaction costs and multiple testing, with explicit sample/age limits; (2) a recent creator-rebuilt NQ 5m trend-breakout case with its stated rules, claimed stress tests, market-specific results, concentrated-return profile, and unresolved discrepancy between the video description and transcript on S&P performance.
- The NQ case is not treated as independently verified profitability: original strategy PDF/raw trade data/code were not available, the creator's implementation is a reported rebuild, and TubeAlfred still had no credits. A third-party transcript mirror and the creator's public video description were reviewed and identified as such.
- Updated `QUALITY_GAP_MATRIX.md` to require tail contribution (best 1%/5%, including excluded sensitivity), longest losing streak, and longest time below an equity high alongside standard metrics. Added a concise caveat to `HANDOFF.md`; kept the NQ trend system separate from C2a.
- No QSS code or backtest changed. No QSS/third-party code was executed; no compile, replay, or novice study was performed.



## Update 2026-12-18 (tail-risk reporting translated to user materials)

- Added top-1%/top-5% trade contribution, result-after-exclusion sensitivities, median R, and longest time below an equity high to `BACKTEST_RUN_TEMPLATE.md`. These fields require full trade/equity records; leave them missing rather than infer them from an overview metric.
- Expanded the Strategy Tester explanation in `QSS_REFERENCE.md` to teach users to look for tail-dependent results and long underwater periods, not just win rate/PF.
- Updated `QUALITY_GAP_MATRIX.md` to reflect that the run template asks for these metrics but the current report/dashboard does not populate or visually emphasize them.
- Documentation only. No new metrics were calculated and no strategy/report code changed.



## Update 2026-12-18 (broad indicator-family and placebo benchmark review)

- Reviewed Algovibes' public listing for a 362-signal/32-family study across 17,768 U.S. daily-stock histories. The listing describes delisted-stock coverage, next-open entry, multiple holding windows, random-twin and look-ahead checks. TubeAlfred had zero credits; its requests were rejected before running, and the full study transcript/results were not available, so no winning signal family is claimed.
- Reviewed the public transcript for the companion 152-exit study. The creator reports that an initial shuffled-holding-time benchmark failed a random-sell placebo (up to +0.8% per trade); a within-stock timing control repaired the mismatch. Under that corrected control, no individual rule survived the stated multiple-testing correction. A post-hoc “sell into strength” grouping remains a hypothesis requiring fresh data.
- Added a quality gate requiring matched exposure/signal structure, a null placebo, repair of failed controls, and full search-family accounting. For zone retest, compare against breakout-only/rejection baselines with identical markets, dates, costs, risk, and exits.
- Scope limitation: daily single-stock findings do not transfer to QSS's 5m CFDs/spot/futures. No Pine logic, backtest, compile, replay, or parity work changed or ran.


## Update 2026-12-18 (zone retest breakout-boundary parity correction)

- Static comparison found Pine checks the prior close against the current bar's resistance/support boundary, while the Python port used the prior bar's boundary. A changed confirmed HTF pivot or ATR width could make their break events differ.
- Updated the Python port to match the current Pine expression literally. Documented that this does not settle the intended rule: the boundary can move when the latest pivot or HTF ATR updates.
- That audit's design choice was resolved in the subsequent frozen-pivot revision: zone width is captured from pivot-bar ATR, and a pivot replacement bar cannot arm a break. Remaining gate is compile/replay and event-by-event comparison before any new metrics.
- Previous zone lab results remain pre-correction. No tests, backtests, compile, or replay were run; no Pine signal behavior changed.


## Update 2026-12-18 (zone module beginner-readiness defaults)

- Audited `zone_retest_module.pine` against current TradingView Pine documentation. With no explicit order size or qty, the strategy uses fixed size of one share/lot/contract/unit per trade; commission is set to zero and unspecified slippage defaults to zero. The omitted margin property defaults to 100% (1:1).
- Recorded that the zone draft has no risk-based sizing, no plain-language state/cancel dashboard, and no explicit 5m guard even though research runs are 5m. Its plots help inspect the zones but do not make the workflow beginner-ready.
- Updated `README_zone_retest_module.md`, `QUALITY_GAP_MATRIX.md`, `TRADINGVIEW_AI_RESEARCH.md`, and `HANDOFF.md` with source links and the proof needed before novice use.
- Documentation/static review only: no Pine code, backtest, compile, replay, or novice study changed or ran.


## Update 2026-12-18 (zone lifecycle recommendation and priority clarification)

- Reconciled the handoff with the user's stated preference: C2a stays the existing core product track; the five-minute zone-retest idea is a favored standalone foundation hypothesis that needs its own validation before any fusion.
- The current zone band moves because the latest completed HTF ATR changes while the pivot center can stay fixed; the active pivot can also be replaced. Recommended the next draft freeze zone center/edges from ATR at the pivot bar once confirmed, and prevent a zone update from registering as a breakout by itself.
- Added the proposed lifecycle and sequenced proof requirements to the README, quality matrix, and handoff. This is an explainability/reproducibility recommendation; Pine logic and the strategy hypothesis did not change.
- Zone path after rule definition: Pine/Python parity, compile/render/replay, event-level reconciliation, then matched breakout/rejection baselines plus null placebo and realistic costs. No test/backtest was run and 2026 holdout remains sealed.


## Update 2026-12-18 (zone lab versus executable sizing)

- Static audit found the Python zone lab calculates R-normalized outcomes and cost-to-stop ratios but does not model TradingView's default one-unit order size, account capital, contract/point value, quantity increments, or capital/margin rejection.
- Added a separate order-eligibility and quantity reconciliation requirement: signal/outcome parity is not the same as Strategy Tester order acceptance or account-currency risk.
- This is documentation/static source review only. No code, tests, or backtest changed.


## Update 2026-12-18 (zone outcome parity, minimum tick, and same-bar exits)

- Static source audit found Pine skips setups when stop distance is <= symbol minimum tick, while the zone lab only requires positive distance. The lab also uses shared `_resolve_trade` logic that prioritizes stop before target on a same-bar collision; TradingView's emulator follows its inferred OHLC path.
- Updated the zone lab's header and resolver comments to label current R results as conservative stop-first outcomes rather than Strategy Tester parity.
- Added symbol-specific tick-size and replay reconciliation to README, handoff, research, and quality matrix. Current zone results remain pre-correction and no backtest/replay was run.


## Update 2026-12-18 (Pine ATR warm-up alignment in zone lab)

- Found the shared Python RMA helper starts EWM from the first value, while Pine ta.rma uses an SMA seed before Wilder recursion. This affects ATR-at-pivot band widths and the 5m/15m stop/reference ATRs during warm-up.
- Added a local Pine-style SMA-seeded RMA in zone_retest_lab.py and used it for source, 5m, and 15m ATR series.
- Results before frozen-band and ATR-seed changes are stale for the current draft. Formula-level static alignment only: no backtest, TradingView compile, replay, or series comparison was run.

## Update 2026-12-18 (frozen pivot zone lifecycle)

- Resolved the moving-band design for this rough-draft revision: Pine stores ATR from each pivot bar, freezes the resulting zone center/width until a newer confirmed pivot replaces it, and ignores a replacement bar for breakout detection.
- Mirrored frozen pivot ATR/timestamp series and replacement-bar suppression in the Python signal port and multi-zone event widths. Added a zone-local SMA-seeded Wilder RMA for Pine-style ATR warm-up.
- Updated the README, handoff, quality matrix, and research notes to separate the previous moving-band audit from the current frozen-pivot source.
- Static edits only. No Pine compile, chart replay, bar-by-bar parity comparison, or new backtest was run. All previous zone result cells predate this version and are stale for the current draft.


## Update 2026-12-18 (zone-specific novice study gate)

- Extended NOVICE_VALIDATION_PLAN.md with zone-module tasks: read mechanical support/resistance bands, understand rejection markers, distinguish breakout arming from a later retest, explain pending invalidation/expiry, and separate modeled risk/fills from broker execution.
- The study is explicitly deferred until the Pine revision compiles/renders and its zone, signal, and pending-state events are reconciled against Python. Missing pending age/countdown and exact invalidation display are identified as a product gap, not something to coach around.
- No participant sessions or script verification were run. TubeAlfred search was retried for new tutorials and returned insufficient_credits (0 available); the request was not executed. The existing research report records alternate-source evidence and its limitations.


## Update 2026-12-18 (independent support/resistance evaluation)

- Static comparison found the Python zone state-machine port skipped every bar unless both support and resistance pivot/ATR series existed. Pine evaluates each side separately and continues pending expiry/invalidation logic regardless of whether the opposite active zone exists.
- Updated run_pine_draft_signals to evaluate support and resistance independently and continue pending-state checks on all bars. Removed the exact bar-by-bar claim from its docstring; runtime parity remains unproven.
- The correction changes candidate events, so all previous zone metrics remain stale. No tests, compile, replay, or backtest were run. Next gate is the unsaved TradingView compile/replay request (awaiting permission to send the source to TradingView), then same-data event reconciliation.


## Update 2026-12-18 (zone draft pasted; TradingView login required)

- With the user's approval, pasted the current `zone_retest_module.pine` revision into a fresh, unsaved TradingView Pine Editor on standard 5-minute BATS:AAPL candles.
- Clicking **Add to chart** opened a login prompt before a compile result was shown. This is an access blocker; compile outcome remains unknown, and it is not a compiler error.
- No script save, publish, or chart-layout save was performed. The temporary editor is available to resume after sign-in.
- Next: complete sign-in in that temporary session, compile without saving/publishing, record the exact result, then inspect render and reconcile boundary events against Python. A successful compile alone will not establish parity or performance.


## Update 2026-12-18 (zone pending-state parity audit)

- Static Pine/Python comparison found that Pine clears an armed retest only inside an accepted entry branch: the strategy must be flat and the planned stop distance must exceed the symbol minimum tick.
- run_pine_draft_signals clears the pending retest immediately after emitting a one-sided signal; it does not model strategy position state or minimum-tick order eligibility. This can change later events if the signal occurs during a trade or its stop is too tight.
- This is a source-path mismatch, not an observed TradingView discrepancy. No rule, test, compile, replay, or backtest changed or ran.
- The temporary TradingView editor remains at a login prompt after the approved unsaved paste; compile status is still unknown. Once signed in, compile without saving/publishing, replay the pending-state edge cases, reconcile events, then decide how the Python port should model entry acceptance before rerunning results.

## Update 2026-12-18 (zone draft TradingView compile and render)

- After user sign-in and explicit authorization, added the current zone_retest_module.pine main-branch revision (blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0) to a fresh standard-candle 5-minute BATS:AAPL chart; the default zone source is 240 minutes.
- TradingView displayed the active strategy title and plotted zone levels with no compile or runtime error shown. This verifies compile and a basic render on that chart only.
- The source remains an Untitled, unsaved editor draft. No script save, publish, or chart-layout save was performed. Strategy Tester performance was not inspected, and no replay or event parity test was run.
- Next: reconcile the Python pending-state clearing mismatch already recorded above; then replay named accepted/blocked-entry and zone lifecycle cases, compare signal/pending events, and only afterward rerun matched performance/null-control research. Keep zone retest separate from the C2a core.

## Zone retest manual Bar Replay check (2026-12-18)

The user approved order-free, unsaved Bar Replay inspection on a temporary 5-minute OANDA:XAUUSD standard-candle chart. The current zone script (main blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0; 240-minute zones; default inputs) was already compiled/rendered in the separate unsaved BATS:AAPL check recorded above. In replay, visible ZR+ zone-rejection markers appeared in the sampled Dec 18 morning window and again around Dec 16's 09:00–11:20 UTC window. This confirms those rejection markers render during the sampled replay; it does not confirm signal/Python parity or execution outcomes.

The Dec 16 snapshot showed the active support band from 3,644.193 to 3,660.677. The sampled decline reached a displayed low of 3,648.060, which stayed above the band's far edge, so the source's close-below-support breakout condition was not demonstrated. No RT+ / RT- marker or a qualifying pending break-and-retest sequence was observed in the inspected windows. The stop-distance guard (risk > syminfo.mintick) was not deliberately exercised at or below one tick; min-tick order blocking remains unverified. The Strategy Tester report was not opened, no orders were placed, and neither script nor chart layout was saved or published.

Treat this as a narrow visual Bar Replay observation only. Next, select a historical window where price first closes beyond a frozen zone edge, then inspect each following bar for pending-band state, expiry/invalidation, and a later retest; separately arrange a controlled stop-distance case around the symbol's tick size. Reconcile those observed state changes with Python before drawing performance conclusions. Keep the draft separate from C2a.


### Temporary input sensitivity follow-up

A separate, unsaved sensitivity pass on the same Dec 16 replay used zone half-width 0.01, stop lookback 1, and zero ATR stop padding to make the zone/stop conditions easier to reach. The inspected later-bar snapshot still showed no pending-band series (the pending plots were empty). This does not establish that the branch can never trigger; the sample did not yield a confirmed and followed-through breakout. The script inputs were restored to their original defaults afterward, and no layout or source was saved.


## Update 2026-12-18 (quality audit evidence reconciliation)

- Reconciled the quality matrix's compile row with the current evidence: the zone module has compiled/rendered on standard 5m BATS:AAPL and shown ZR+ markers during a limited standard 5m OANDA:XAUUSD replay; the primary C2a indicator and Strategy Tester remain uncompiled in TradingView.
- Recorded that the sampled XAUUSD windows did not show a confirmed close-through followed by a pending break/retest state. A temporary narrow-zone/short-stop sensitivity pass also yielded no clearly observable pending state; defaults were restored. The min-tick guard remains unexercised, and Pine/Python event parity is still open.
- Refreshed NOVICE_VALIDATION_PLAN.md to keep user testing deferred until zone state events and parity are verified and pending age/invalidation explanations are visible.
- Retried a focused broader TubeAlfred search for TradingView/Pine strategy validation tutorials; the request was not run because the connected account still has 0 credits. No new videos were consumed; continue using accessible primary sources and state source limits.
- Next priorities: locate and replay a real frozen-zone break/retest lifecycle and a controlled minimum-tick blocked-entry case; separately, compile/review the C2a pair when the appropriate TradingView source-send approval is in place. No Pine rule or strategy performance result changed.


## Public strategy/bot benchmark update (2026-12-18)

`TRADINGVIEW_AI_RESEARCH.md` now compares three public evidence examples: Quantzee's seven-open-strategy cost grid, TradeIQ's 52-indicator ranked sweep, and QuantVue's vendor-posted backtest/forward record. The comparison separates reproducible-but-Python-reimplemented tests, large search-and-rank results, and self-published live-forward logs. It does not treat any as independent proof of future profitability. Key product requirements carried into QSS: show exact source/revision and settings, costs, trade count, open-position contribution, benchmark, full search/selection history, and separate backtest/forward results; never promote a win-rate or vendor claim as evidence by itself.

TubeAlfred's latest search remained unavailable at 0 credits. The TradeIQ/FXStreet materials were inspected only through indexed or mirrored descriptions; they were not directly watched and their workbook/trade ledgers were not independently inspected. New external research and its evidence limits are recorded in [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md). The zone module still lacks observed pending-retest and minimum-tick cases; C2a still lacks its own compile/render and event-parity verification. The immediate build priority remains evidence and state clarity, not adding another model.


## Update 2026-12-18 (Firecrawl / TradingView validation source)

- Used Firecrawl instead of the exhausted video connector to find and live-scrape TradingView's official Pine Script v6 Strategies documentation.
- Added primary-source guidance: historical broker-emulator fills are based on OHLC assumptions by default; Bar Magnifier can add lower-timeframe historical detail but is still simulated; default zero commission can overstate results; selection bias and overfitting require diverse datasets and an untouched holdout; forward evidence is useful but sample-limited.
- Applied this to QSS as a reporting and research protocol: record feed/chart/timeframe/range, fill model, Bar Magnifier, costs, sizing, and open P&L; freeze candidate rules before holdout; keep all variants and failed markets; separate code/render, event parity, costed backtest, holdout, and forward gates.
- No Pine code, strategy rules, or performance claims changed. The zone retest's pending lifecycle, min-tick case, and Pine/Python parity remain unresolved; C2a compile/render remains a separate gate.


## Update 2026-12-18 (next quality gate)

The immediate next step is TradingView compile/render of `qss_fvg.pine` and `qss_fvg_strategy.pine` as unsaved scripts on a standard 5-minute OHLC chart, followed by the named execution-contract replay cases and event/price comparison with Python. The contract draft and source audits are present; compilation, replay, and parity are not. Preserve exact revisions/settings and keep performance interpretation behind parity. No save, publish, alert creation, or order placement belongs in this gate. Existing approval to send source to TradingView covered the zone-retest script only, so separate approval is required before sending the C2a pair. Continue broad tutorial/model research through Firecrawl; do not retry TubeAlfred per user instruction.


## Update 2026-12-18 (open-source strategy-tool research)

- Firecrawl inspected Pine v6 source and methodology disclosures from SignalCheckerHQ's open-source TradingView tools plus a beginner EMA strategy template.
- Recorded transferable novice design ideas: show open P&L beside closed-only bot profit, use matched buy-and-hold baselines, explain payoff break-even win rate, stop-vs-noise, liquidation-vs-stop, costs, and ambiguous OHLC handling; keep in-sample/out-of-sample selection visible.
- Added a caution to the QSS null-control gate: the reviewed random-entry implementation samples bars with replacement, potentially overlapping trades and losing signal clustering/regime/exposure structure; a percentile rank is not a p-value or correction for multiple testing.
- These are self-published tool examples, not independently validated profitable strategies. No Pine code, strategy rule, or performance result changed. Continue with C2a TradingView verification once separate approval is provided; continue research through Firecrawl without using TubeAlfred.


## Update 2026-12-18 (Firecrawl transcript review)

- Firecrawl live-scraped the YouTube pages for AI Pathways' three-hour AI trading bot course and Michael Automates' AI/Pine strategy tutorial; transcript text was available for both. No TubeAlfred call was made.
- AI Pathways' worked example is a daily QQQ/gold rotation plus portfolio sleeves, not QSS's intraday Pine strategy. The transcript describes a planted-edge test for the backtest engine, explicit next-open execution, costs, look-ahead/survivorship checks, candidate logging, nearby settings, double-cost stress, walk-forward, shuffled-trade drawdown, and paper comparison. Its 44-to-7 funnel and 28.7% annualized result are creator-reported and not independently reproduced.
- Michael Automates' transcript demonstrates using chart-marked examples to create a candidate rule, then editing after inspecting losses. It treats multi-crypto transfer as a basic overfit check; it reports very large drawdowns, does not disclose cost assumptions in the transcript/description, and asserts no repainting without demonstrating a replay/reload test in this video.
- Proposed QSS improvement: add deterministic, hand-calculable planted-edge cases to the Python research harness (fees, next-bar timing, exit precedence, gaps, empty/no-trade inputs) before trusting research metrics. This has not been implemented or run.
- No Pine logic or performance result changed. C2a still needs its separately approved TradingView compile/render, replay, and parity gate.

## C2a dashboard guided draft

Expanded the local display draft with a default **Guided** view and optional **Full detail**. The guided view shows the current state, next condition, entry, stop, targets, estimated risk, the last qualifying signal decision and the model-only boundary. The signal note records whether the existing rule armed, replaced, or skipped a setup and labels the chart bar time in the exchange time zone. The full view retains the individual checks and explanations. Both views clarify the RVOL basis and missing-volume behavior.

The updated source patch is in [HANDOFF.md](HANDOFF.md). The review copy remains in the Codex workspace. The repository's Pine source and trade calculations are unchanged. TradingView compilation, chart fit, and novice comprehension remain unverified.

## Beginner chart walkthrough

Created a local, self-contained interactive HTML walkthrough alongside the guided dashboard draft. It illustrates a confirmed 1-hour bullish gap and the 5-minute model's pending, modeled fill, stop, target and pre-fill cancellation states. The example uses synthetic prices and default settings. The detailed numbers and local file location are in [HANDOFF.md](HANDOFF.md). No Pine logic changed. The HTML has not been validated with novice users, and the C2a TradingView compile and replay remain pending approval.


## Zone retest guided study draft

Created a separate local visual study and detailed guide for the zone-retest foundation. The study exposes confirmed bands, pending retest state, candidate markers and preview levels. It pauses candidates on synthetic-price charts and makes no orders. It can diverge from the original strategy because it has no position state. The original strategy is unchanged. The complete draft source and guide are recorded in [HANDOFF.md](HANDOFF.md). TradingView compilation, replay, parity and novice comprehension remain unverified.

The guided study now also shows elapsed retest bars and the last transition, including cancellation or expiry. The source and guide in HANDOFF.md contain this revision. No compile or replay has been run.


## Zone evidence review

Read the New York Fed's published-level study and the related Journal of Finance order-clustering paper through Firecrawl. The former reports a sample-specific bounce-frequency difference for published FX levels, and explicitly leaves profitability and decisive-break behavior for further research. The latter suggests a possible mechanism using one bank's order data. Neither validates QSS's mechanical pivot or retest rules. Sources, limits and a matched-baseline research proposal are in [HANDOFF.md](HANDOFF.md).


## Paired zone strategy and original replay

Created a local strategy draft paired with the guided study. Candidate rules are shared in source, while the strategy adds emulator requests and an open-bracket display. Its illustrative cost and fixed-size defaults need review. The original strategy is unchanged. Full source and guide are in [HANDOFF.md](HANDOFF.md).

An approved temporary 5-minute OANDA:XAUUSD replay of the original strategy showed a pending long band and a later `RT+` confirmation under 15-minute zones and 1/1 pivots. The sampled visible candles did not exercise the minimum-tick guard. Temporary inputs were restored and nothing was saved or published. The new drafts remain uncompiled and unverified in TradingView.


## Zone retest beginner walkthrough

Created a local interactive chart lesson using the observed original-strategy replay. It explains the break, waiting, touch and later confirmation, with a comprehension question and cancellation explanation. The guided study README links to it. The full HTML is recorded in [HANDOFF.md](HANDOFF.md). The lesson has not been rendered or evaluated with novices. TradingView approval for the two new Pine drafts remains pending.


## Zone draft close-to-band context

The guided study and paired strategy now explain whether the last confirmed close is above, inside or below each latest pivot band. The comparison uses the bands from the same closed bar. Candidate and order rules are unchanged. The strategy was regenerated from the study, and both guides and source are recorded in [HANDOFF.md](HANDOFF.md). TradingView compilation and chart review remain pending.


## Public zone indicator comparison · 2026-12-18

Reviewed LuxAlgo's public source panel, the TradingView publication, a walkthrough transcript and TradingView's pivot documentation. The inspected source shifts pivot lines into the past and uses different conditions for a visible break marker and support-break alert. The comparison identifies clearer timing, consistent labels and an optional visual-only multi-level display as design priorities. The full comparison can be reconstructed from [HANDOFF.md](HANDOFF.md). No Pine logic changed, no new performance test ran, and the two draft compilations remain pending.


## Zone context study draft · 2026-12-18

Created a separate local guided study with optional gray reference bands for older confirmed pivots. The latest colored bands and frozen retest band still drive candidate logic. Older bands cannot trigger candidates or alerts. The draft includes source confirmation tooltips and conservative overlap suppression. Its limitations, full source and builder are in [HANDOFF.md](HANDOFF.md). The draft remains uncompiled and unreviewed in TradingView. No new performance test or order was run. The existing two drafts remain unchanged.


## Closed-bar explanations · 2026-12-18

Added a **Why this bar** row to the separate context study. It explains the last closed bar's candidate, waiting, cancellation, conflict or preview outcome. The guided and strategy drafts remain unchanged. The current context source, guide and builder are recorded in [HANDOFF.md](HANDOFF.md). Platform compilation and novice review remain unverified.


## Interactive context lesson · 2026-12-18

Created a local walkthrough with hypothetical candles, two possible retest endings, a glossary and a comprehension question. It distinguishes the latest band from older reference bands. The lesson has not been rendered or evaluated with beginners. Its full HTML and the updated guide are in [HANDOFF.md](HANDOFF.md).


## FVG size display precision · 2026-12-18

The local FVG dashboard draft now displays small configured sizes with up to ten decimal places. It explains missing sizing inputs, identifies the configured step and minimum, and labels alert size as an estimate requiring broker-unit verification. The calculation and signal rules remain unchanged. The supplemental patch and guide are in [HANDOFF.md](HANDOFF.md). The draft remains uncompiled and no performance test or broker action was run.


## FVG source-check explanations · 2026-12-18

The local dashboard draft now displays the latest completed source candle's gap-size checks, middle-candle direction and volume gate. It distinguishes current and prior volume readings and missing data. The displayed source candle can differ from the one that armed an active setup. Signal conditions remain unchanged. The supplemental patch and updated guide are in [HANDOFF.md](HANDOFF.md). TradingView compilation and novice review remain unverified.


## FVG timing explanations · 2026-12-18

The local draft records a dated note for selected mixed-level candles and clarifies dynamic alerts when a prior setup ends as a new one arms. The model's signal and event decisions remain unchanged. The updated guide and a consolidated reconstruction patch are in [HANDOFF.md](HANDOFF.md). The draft remains uncompiled and unreviewed in TradingView. No performance test or broker action was run.


## Opening-range evidence review · 2026-12-18

Reviewed a U.S. equity opening-range research paper and a separate QuantConnect example. The paper's volume-ranked portfolio uses a cross-sectional universe, which a single-symbol QSS volume threshold cannot reproduce. Reported historical results do not establish an edge on QSS feeds. Source links, limitations and a proposed separate evaluation are in [HANDOFF.md](HANDOFF.md). C2a and zone drafts are unchanged. No tests, compilation, integration or trading were performed.


## FVG last-ended setup receipt · 2026-12-18

The local display draft now retains a single latest ended or replaced setup receipt with direction, chart-bar time, outcome, planned entry and modeled levels when applicable. It explains cancellation, expiry and replacement and carries selected timing notes. Model decisions and alerts remain unchanged. The incremental patch and updated guide are in [HANDOFF.md](HANDOFF.md). The draft remains uncompiled and unreviewed in TradingView. No tests or broker actions were run.


## C2a reconciliation export drafts · 2026-12-18

Created separate local indicator and strategy diagnostic drafts with Data Window plots for standard OHLC, source time, signals, arms, cancellations, fills and exits. TradingView documents CSV export of plot values. The strategy copy adds exit-comment metadata. Existing model/emulator differences remain and no parity is established. The reconstruction builder and comparison guide are in [HANDOFF.md](HANDOFF.md). Neither draft was compiled, replayed or exported. No performance test or broker action was run.


## Chart label accessibility and offline comparison · 2026-12-18

Reviewed W3C color and contrast guidance and TradingView text/shape tools. The local display draft adds text and shape labels for modeled events with a display toggle. No rendered contrast or usability review has been performed. The separate local CSV comparator reports input and event differences and incomplete coverage. It has not been run on chart exports. Reconstruction instructions, source links, comparator and guides are in [HANDOFF.md](HANDOFF.md). No original scripts, trading rules or broker activity changed.


## Zone lifecycle and pivot provenance · 2026-12-18

Created a separate local zone study with pivot confirmation timestamps, explicit frozen-band waiting conditions and a latest-ended-wait receipt. It records when a rejection candidate clears a same-direction wait under the existing rules. Candidate and alert conditions are unchanged by design. The patch and guide are in [HANDOFF.md](HANDOFF.md). The draft has not been compiled or reviewed in TradingView. No tests or broker actions were run.


## First chart practice lesson · 2026-12-18

Completed a local interactive lesson for the zone-retest foundation. It covers candle prices, confirmed pivots, breaks, touches, candidate and cancellation paths, mirrored long/short examples, and hypothetical gap and cost arithmetic. It includes a local observation worksheet and warns that TradingView broker and Paper Trading orders use real-time data during Bar Replay. The full HTML and source links are in [HANDOFF.md](HANDOFF.md). The lesson has not been rendered or evaluated with beginners. No tests, compilation or broker actions were performed.


## Guided no-setup reasons · 2026-12-18

Reviewed selective-classification research and the existing dashboard. Created a separate local decision-guide draft that explains unusable source history, a nonmatching gap or direction, a blocking volume check and a skipped qualifying signal. The draft is intended to preserve model rules. The research guide separates coverage and accuracy from net trading outcomes and outlines an untouched-period evaluation. The patch and guide are in [HANDOFF.md](HANDOFF.md). No compilation, performance test, beginner evaluation, upload or broker action was performed. The repository indicator remains unchanged.


## Zone beginner panel · 2026-12-18

Created a separate local zone study with an eight-row Guided view and the prior 15-row Full detail view. Guided keeps the closed-bar reason, next condition, pending band, candidate-only preview and latest zone confirmations visible. Older context bands default to zero. The draft is intended to preserve candidate and alert conditions. A study of AI explanations cautions that hiding detail alone may not reduce cognitive load. The guide and reconstruction patch are in [HANDOFF.md](HANDOFF.md). The draft has not been compiled, rendered, compared or reviewed with beginners. No performance test, upload or broker action was performed.


## First-use chart setup readouts · 2026-12-18

Created separate zone and C2a first-use drafts that show selected chart and input differences in the panel header. The readouts are informational and do not validate performance, feed quality or actual execution. The zone draft pauses candidates on nonstandard charts; C2a can continue with standard-price requests. The guide and reconstruction patches are in [HANDOFF.md](HANDOFF.md). No compilation, rendering, event comparison, performance test, upload or broker action was performed.


## C2a execution reference · 2026-12-18

Created separate indicator, Strategy Tester and Python price-event reference drafts for passive limits and full TP2 on standard 5-minute charts with a 1-hour source. The indicator keeps planned brackets and uses an assumed OHLC path. The Python resolver is standalone and has not been integrated into the research lab. Sizing, margin, marketable submissions and equal-distance paths remain unresolved comparison cases. The Strategy Tester has zero-cost diagnostic defaults. No compilation, replay, comparison or performance test was performed. Reclaim and partial exits need separate contracts. The guide, Python source and Pine patches are in [HANDOFF.md](HANDOFF.md).

## C2a lab adapter draft · 2026-12-18

Created a separate Python adapter for the existing lab data packs. It reconstructs the chart draft's hourly signal conditions, maps completed source bars to 5-minute chart bars and uses the previously documented execution reference. Receipts include skipped, pending, expired, invalidated, replaced and modeled trade outcomes. The adapter preserves the original lab and Pine scripts. The original lab's warmup, range initialization and fill-based stops can differ from the reference. The adapter omits costs, sizing and margin. It has not been run or compared with TradingView, and no performance or parity conclusion follows. The adapter and its guide are in [HANDOFF.md](HANDOFF.md).

## C2a first-chart lesson and learning research · 2026-12-18

Reviewed two TradingView tutorials using English auto-generated captions through Firecrawl, plus the FCA trading-app experiment and a financial-education RCT. Created a separate order-free C2a lesson with fictional source checks, waiting, modeled fill, cancellation, gap loss and long/short target paths. The lesson illustrates the proposed reference, and the current Pine can differ. The local guide records source limits and priority gaps. Source and guide are preserved in [HANDOFF.md](HANDOFF.md). No browser review, participant study, TradingView upload, backtest or broker action was performed. The compile, event-parity and novice-comprehension gates remain open.

A separate request in the current chat asks permission to paste the two existing C2a Pine scripts into fresh unsaved TradingView editors for compilation only. No permission for that action has been received at the time of this note. Do not upload, save, publish or place orders without the relevant authorization.

## C2a unsaved TradingView compile result · 2026-12-18

Both current Pine v6 files compiled and appeared on a temporary chart after Add to chart. No compiler error was displayed. The chart was 1 hour with a 1-hour signal setting, so both stopped at the expected bar-0 runtime guard requiring a lower chart timeframe. The intended 5-minute display, replay, alerts and Python parity remain unverified. The user-authorized temporary chart was closed without saving. No script or layout was saved or published, no broker orders were placed, and repository trading scripts were unchanged. Source blobs were `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80` and `277c32cd74970d82c7b9fb83c813727cefe1919c`. The earlier compile-authorization request was fulfilled.

## C2a volume clarity research · 2026-12-18

The current indicator displays a hardcoded 20-bar average and does not identify that the default reading is the higher of the latest and previous ratios. A local display-only patch uses the configured length and labels the basis. It has not been applied or compiled. A fictional interactive example and research note are included in HANDOFF.md. TradingView's support example uses preceding bars, while C2a includes each source bar in its own average. A Bitcoin rule study and an MNQ preprint offer limited, market-specific evidence for evaluating costs and out-of-sample results. No new tests, uploads, orders or trading-script changes were made.

## Jooviers Gems five-video review · 2026-12-18

Reviewed the newest five uploads on the channel's Videos tab using English automatic captions. The support/resistance tutorial explains higher-timeframe zone selection, wick-to-body boundaries and separate confirmation. The current zone source uses symmetric pivot-ATR bands and closed-bar rules. A separate breakout example uses a one-minute YM opening window and has distinct execution assumptions. Creator-reported results and firm terms were not independently verified. The detailed review, source links, limitations, QSS design mapping and portable fictional-price visual lesson are in HANDOFF.md. No trading script was changed, no new tests were run and no orders were placed.

## QSS multi-timeframe zone guide draft · 2026-12-18

Created a separate Pine v6 study and guide based on the Jooviers review. Confirmed daily, 4-hour and 1-hour pivot zones use selectable wick-to-body or pivot-ATR boundaries. Closed-bar rejection and break-retest candidates are explained with frozen waits, expiry, cancellation and preview-only levels. The study has no order commands.

With user approval, the initial draft compiled in an unsaved TradingView editor and paused on a Heikin Ashi chart. Its large panel and synthetic-symbol header prompted a display revision. The revised draft compiled and displayed on a temporary FX:SPX500 5-minute regular-candle chart in Guided view with wick-to-body boundaries. Colored bands, source labels, rejection markers and the last-closed-bar panel were visible. Existing chart drawings crossed the panel. Detail view and a break-retest event were not observed. Session settings were not independently verified.

The revised Pine blob is `270d7330807f80e11fe8756c4f258172ab4ff469` with SHA-256 `462a5fb9aafd431d39528a4903feca0a961180022e7ff1dc09de54c2bda7ceb2`. The temporary tabs were closed without saving. No TradingView scripts or layouts were saved or published, no alerts were created, and no strategy runs, replays or orders were performed. The original repository trading scripts remain unchanged. Python event parity, measured performance and beginner comprehension remain open. The full revised source and guide are in [HANDOFF.md](HANDOFF.md).

## VWAP, intraday momentum and zone-guide learning labels · 2026-12-18

Reviewed three additional public English auto-caption transcripts through Firecrawl. SAHI’s VWAP retest, Sharp Research’s daily VWAP example and Algovibes’ futures reconstruction use different time bases and assumptions. The published SPY momentum paper describes time-of-day bands and distinct exit variants. Creator-reported results were not independently reproduced. The research report maps these distinctions to QSS and records source limits.

Created a separate local zone learning draft with spelled-out Reject/Retest labels, expanded source tags and a chart key. Candidate rules and alert conditions were preserved by design. Pine blob `602710321fcba519fce276d433596d736ebbd7b4`, SHA-256 `fb218ec082e8482f77203170b35226da61aa2e8c634cb729cd6d354cbd9cadf4`. The previous research draft remains the compiled baseline. The new learning draft is uncompiled and unrendered. A fictional seven-moment lesson explains pivot confirmation, touch, rejection, break, retest, cancellation and expiry. No participant study, strategy run, replay or broker action was performed. Repository trading scripts remain unchanged. Full portable source, lesson and report are in [HANDOFF.md](HANDOFF.md).

## C2a source receipt and FVG tutorial review · 2026-12-18

A separate local Pine display draft now labels the latest source close, the active setup's source close and the last model event time. It explains both relative-volume readings, the selected value and the configured average length. A four-moment fictional practice lesson and a review of JonyTrading and TradeSmart tutorials accompany the draft. Full source and notes are in [HANDOFF.md](HANDOFF.md).

The original trading files remain unchanged. The exact C2a draft is uncompiled and unrendered. No parity or performance tests were run. The user approved an unsaved zone-learning draft chart inspection, but TradingView opened the saved QSS layout with automatic saving on. No draft was pasted and no chart was changed. Permission to temporarily disable automatic saving and restore it after inspection is pending.

## Zone-learning chart inspection status correction · 2026-12-18

The approved zone-learning source was pasted into a new untitled TradingView editor. No Save, Publish or Add to chart action was taken. The saved QSS layout was left unchanged. TradingView documents that Add to chart creates a temporary draft and the layout had autosave enabled. Permission for the temporary draft and a temporary autosave change is pending. Compilation and chart display remain unverified.

## Guided source decisions and zone focus · 2026-12-18

A local zone-focused draft keeps the selected event, band, source receipt and preview together when another wait remains active. Its chart key labels source intervals and the highest-priority yellow wait. A separate C2a draft explains the latest source result and distinguishes it from the last model event. Two fictional practice lessons and the detailed research notes accompany the drafts.

The exact revisions remain uncompiled and unrendered. No tests, replays, alerts, publications or orders were run. Original trading files remain unchanged. Source hashes, reconstruction patches and notes are in [HANDOFF.md](HANDOFF.md). The earlier TradingView permission did not cover these new revisions or temporary draft creation and autosave changes.

## TradingView visual check · 2026-12-18

With approval, both exact local drafts were added to unsaved TradingView editors and temporarily applied to the 5-minute FX:SPX500 chart. Both appeared on the chart with no visible compile error. The saved layout uses Heikin Ashi. Zone Focus paused and requested regular candles, leaving its active bands and candidate display unverified. C2a Guided showed a nonstandard-chart warning and a source result that no gap met the required size. Its panel overlapped the existing panels until their visibility was temporarily changed. Visibility was restored afterward. Both temporary indicators were removed and autosave was restored. No script was saved to the library or published. No strategy was added or manually run, and no alerts, replays or broker orders were created.

The local READMEs and [HANDOFF.md](HANDOFF.md) contain the observations and limits. The C2a Detail view, Zone Focus active display, event parity, performance and novice comprehension remain unverified. Original repository trading scripts remain unchanged. This supersedes the earlier pending-compilation status.

## Regular-candle display inspection · 2026-12-18

With approval, the exact Zone Focus and C2a Guided Decision drafts appeared on temporary 5-minute FX:SPX500 regular candles with no visible compile errors. Zone Focus showed its band and source receipt, while repeated rejection words overlapped and distant bands occupied much of the vertical range. Existing drawings were present. C2a Guided showed a waiting 11:00 setup, a 14:00 latest source with no qualifying gap, and 1.27× latest versus 1.76× previous volume against 1.50×. The plan was illustrative. Temporary tabs were closed without saving and autosave was restored to on. No script was saved to the library or published. No alerts, orders, replay or new strategy runs were initiated.

A separate local Zone Readable proposal adds a display-only nearby-band filter and symbol-first markers. Its proposed 6 ATR threshold is unvalidated. It has not been compiled or visually inspected. The intended decision logic remains unchanged, with event equivalence and performance unverified. HANDOFF contains the patch, exact hashes and notes. Only the handoff and progress documents are updated in the repository.

## Public model comparison · 2026-12-18

Reviewed three public indicator descriptions and sources on execution assumptions and backtest overfitting. The comparison identifies opposing zones, visit history and retirement as possible separate studies. No third-party code was incorporated or run, and no new backtest was run. HANDOFF includes the full review.

## C2a First Session proposal · 2026-12-18

Created a local C2a First Session draft and standalone beginner guide. The panel separates the latest source check from the active setup, explains the next condition and labels chart marks. The guide includes fictional practice and the earlier observed waiting state. Static checks found valid JavaScript syntax and working local file references. Browser visual inspection was blocked by the URL policy. The new Pine revision remains uncompiled and unrendered. No tests, replays, alerts, strategy runs or orders were initiated. Existing trading files remain unchanged. Full portable source, guide and notes are in [HANDOFF.md](HANDOFF.md).

## Zone First Session and tutorial comparison · 2026-12-18

Reviewed three additional public transcripts covering support/resistance reactions, backtester assumptions and higher-timeframe displays. Added a local Zone First Session display proposal, a fictional step-by-step guide and an anonymous facilitator review form. The decision and plot/alert blocks match the prior source as text. HTML syntax and local references were checked statically. Pine compilation, chart appearance, guide interactions and novice comprehension remain unverified. No trading tests, replays, alerts, strategy runs or orders were initiated. Existing repository trading files remain unchanged. Full portable files and research notes are in [HANDOFF.md](HANDOFF.md).

## QSS Study Starter package · 2026-12-18

Assembled a local 15-file starter ZIP with a chart primer, Zone Retest and separate C2a guides and source drafts, research, and a review-status checklist. Archive integrity, file hashes and local HTML links were checked. The checklist preserves the limits of historical reported results. The exact new Pine revisions remain uncompiled and uninspected. TradingView approval was requested previously and remains pending. No trading tests, replays, alerts, strategy runs or orders were initiated. Repository trading files remain unchanged. Reconstruction notes and the package entry files are in [HANDOFF.md](HANDOFF.md).

## Zone selected-band plot receipt · 2026-12-18

Corrected the local Zone First Session panel to explain when its selected band has no current plot, including nearby frozen bands. It also distinguishes an unavailable display range. The decision, plot and alert blocks are unchanged as text. The updated ZIP, local links, JavaScript syntax and portable patch were checked. The revised source is uncompiled and uninspected. A TradingView request is pending, and the source changed after the request. Confirm the scope of a response before transmitting the revised source. No trading tests, replays, alerts, strategy runs or orders were initiated. The patch and manifest are in [HANDOFF.md](HANDOFF.md).

## Zone source structural audit · 2026-12-18

Checked the exact Zone First Session source against documented Pine plot and tuple limits and confirmed the source uses one-bar higher-timeframe offsets with lookahead on. The conservative plot-count estimate is 50 of 64 and the requests return 24 of 127 tuple elements. These are static checks. Compilation and chart inspection remain outstanding, and no trading test, replay, alert or order was run. The updated starter archive and portable documentation patch are verified. Details are in [HANDOFF.md](HANDOFF.md).

## Independent zone practice · 2026-12-18

Added a local twelve-example exercise for unfamiliar support and resistance cases, waits, cancellation, expiry, newly available bands, competing matches, pivot timing and candidate versus broker fill. The examples use fictional supplied state. A local check verified classifications and exercised navigation, feedback and summaries in a simplified document model. Browser layout, accessibility and uncoached comprehension remain unverified. The 16-file starter archive and portable patch passed integrity and link checks. No Pine source changed, and no trading test, replay, alert or order was initiated. The incremental patch is in [HANDOFF.md](HANDOFF.md).

## Handoff capacity · 2026-12-18

Losslessly archived 40 older large source and patch blocks in HANDOFF.md to keep it below GitHub's content-size threshold. The published Python decoder restored every byte of the prior handoff in a local check. Recent material and surrounding notes remain directly readable. The guide records the prior blob and SHA-256. The repository trading scripts were unchanged.

## Public MTF source comparison · 2026-12-18

Reviewed LuxAlgo’s publicly supplied Support and Resistance Signals MTF source. The source scales a chart-window pivot length, draws boxes back to pivot indices and uses different interaction conditions from QSS. Documented the source fingerprint, license and limitations in the portable comparison report. No reference code was run or incorporated. No QSS Pine source changed. The 17-file starter and incremental patch were verified. Details are in [HANDOFF.md](HANDOFF.md).

## Selected-band display proposal · 2026-12-18

Created a separate local Zone draft that outlines the panel’s selected band near the last bar when in range. The prior First Session source remains unchanged. Static comparison found matching decision, plot, marker, alert and request sections. The fictional preview’s state and interaction checks passed in a simplified document model. The new Pine source remains uncompiled and uninspected in TradingView. No trading test, replay, alert or order was initiated. The 20-file starter archive and incremental patch were verified. Details are in [HANDOFF.md](HANDOFF.md).

## Original zone signal reference · 2026-12-18

Compared the repository’s original single-interval ATR-band strategy with the multi-timeframe teaching draft. Added a separate signal-only reference and a rule comparison. The reference assumes flat when consuming a wait, which can diverge while the original strategy has a position. Static source and lexical checks passed. The reference remains uncompiled and uninspected in TradingView. No trading test, replay, alert or order was run. The 22-file starter and portable patch were verified. Details are in [HANDOFF.md](HANDOFF.md).

## Original-band lesson and wait receipt · 2026-12-18

Added eight fictional original-band paths with eighteen frames and a band calculator. The separate signal reference now shows last-closed-bar wait changes even when a rejection takes the main panel. The original repository strategy remains unchanged. Local source, lesson interaction, links, archive and portable patch checks passed. The new source remains uncompiled and uninspected in TradingView. Runtime parity and reader comprehension remain unverified. No trading test, replay, alert or order was run. The starter contains 23 files. Details are in [HANDOFF.md](HANDOFF.md).

## Original-zone pivot confirmation timing · 2026-12-18

The local signal reference now shows the pivot time and confirming source close, including for frozen waits. The fictional lesson adds editable pivot and ATR values and a source timeline. Local source, interaction, archive and patch checks passed. Browser policy blocked opening the local file, so visual review remains unverified. The Pine revision is uncompiled and uninspected in TradingView. No trading test, replay, alert or order was run. The reference still assumes flat for wait consumption. Details are in [HANDOFF.md](HANDOFF.md).

## Pivot methods and systematic-model evidence · 2026-12-18

Reviewed two official TradingView pivot tutorials and documented the distinction between swing and formula-based pivots. The original-zone reference now labels the swing pivot. Added a worked lesson and a report covering the New York Fed’s historical FX study and the AQR Managed Futures Strategy Fund’s SEC-filed results. The fund is a different model and does not validate QSS profitability. Static checks and the 24-file archive and portable patch passed. The Pine revision remains uncompiled and uninspected. No trading test, replay, alert or order was run. Details are in [HANDOFF.md](HANDOFF.md).
