# QSS Algo — Current Handoff

Last updated: 2026-12-18. Read this briefing, then use [PROGRESS.md](PROGRESS.md) for current work/next steps and [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md) for source-based research. The previous long handoff is preserved in [HANDOFF_ARCHIVE.md](HANDOFF_ARCHIVE.md); do not load it unless a historical detail is needed. The connected `main` branch is the shared source of truth.

## Goal and working instructions

Build a high-quality, understandable TradingView chart study and decision-support tool for beginners. C2a is the existing core indicator/Strategy Tester track. The user has also identified the five-minute zone-retest idea as a favored foundation; keep it as a distinct hypothesis and improve/validate it independently before considering integration.

The user has standing approval to read/edit files and commit/push handoff and progress updates to `jshields55/qss-indicators` on `main`. Keep those files current so work can continue across AI chats. Give honest assessments; do not promise performance. Preserve the Golden Zone drawing logic unless the user specifically asks to change it.

## Current status

- `qss_fvg.pine` and `qss_fvg_strategy.pine` are Pine v6 research drafts. Both compiled and were inserted in temporary unsaved TradingView editors on 2026-12-18. The chart was 1 hour with a 1-hour signal setting, so both hit their intended timeframe guard at bar 0. Intended 5-minute display, replay and Pine/Python event and price parity remain unverified. Do not call either script profitable, beginner-ready, or operationally dependable.
- The user's aspiration of at least 55% winners at 2:1 or better across several markets remains a target, not an achieved result; current research does not meet or establish it. Do not tune rules to force the target.
- The Strategy Tester is named `QSS FVG C2a Strategy Tester [Simulation Only]` (`QSS Sim`) in source, and its comment/docs say it does not submit broker orders. Its dashboard now flags fewer than 100 closed trades as a small sample; this 100-trade reference is a heuristic, not an edge or release guarantee. The source compiled, but the added table row and intended 5-minute display remain unreviewed.
- The indicator dashboard and onboarding now distinguish no setup, waiting, modeled fill, cancellation/expiry, stop/target, alerts, and broker orders. `START_HERE.md` explains the latest signal-check labels (`pass`, `below min`, `no gap`, direction, and RVOL states) in plain language. In the idle state, the latest confirmed up/down gap checks are labeled pass/below minimum/no gap, required middle-candle directions are shown yes/no, and RVOL is labeled pass/below minimum/off/unavailable. The source compiled, but the intended chart layout and novice comprehension remain unreviewed. `START_HERE.md` is a short first-session route; `QSS_REFERENCE.md` preserves the full explanations. Neither has been tested with a novice.
- Indicator alert titles/messages now explicitly label setup/exit events as model events and fills as “MODELED FILL (NOT BROKER).” Existing TradingView alerts retain their snapshot, so recreate them to adopt the new wording. Alert delivery is untested.
- Strategy Tester commissions/slippage default to zero unless entered in Properties. The dashboard says so; use `BACKTEST_RUN_TEMPLATE.md` to record costs, fill assumptions, exact revision, search size, and holdout exposure.
- The Python labs include multi-market TRAIN research and a Phase 5 frozen 2026 holdout result (`+0.1263 R` net 1x / `+0.0882 R` net 2x for its preregistered candidate). That evidence does not verify the current Pine code, later candidates, or future profitability. Do not reuse previously inspected results as a new untouched holdout.
- The pre-correction mechanical zone-retest draft underperformed after costs and weakened C2a when fused in the recorded study. A same-bar retest guard has since changed the source, so those metrics do not describe the corrected draft. No updated results exist. Keep it separate. See `README_zone_retest_module.md` and the Phase 7 sections of the research report.
- The expanded five-minute evidence review finds no universal indicator shortcut: one 5m SPDR study's 7,846 rule variants did not survive data-snooping correction, while a recent creator-rebuilt NQ trend-breakout is a promising but unverified, market-specific case with pronounced tail dependence and an unresolved S&P metrics discrepancy. Treat it as an independent hypothesis, not a C2a result. Report tail contribution and time-under-water for future runs. See the latest sections in `TRADINGVIEW_AI_RESEARCH.md` and `QUALITY_GAP_MATRIX.md`.

## Core C2a unresolved work

1. Start from `EXECUTION_CONTRACT_DRAFT.md`, resolve its proposed planned-limit bracket basis and standard-OHLC event ordering, then freeze the contract only after TradingView replay confirms the edge cases. Static review found current source differences in pending entry/invalidation ordering, better-price brackets, and same-bar stop/target handling; see the research report.
2. Compilation passed in temporary unsaved editors on a 1-hour chart, which triggered the expected timeframe guard. Once authorized, replay confirmed higher-timeframe boundaries and each pending/fill/cancel/expiry/exit edge case on a standard 5-minute chart, recording exact symbol/feed and settings. Add a warm-up sensitivity run with the same event window but increased pre-window history; compare ATR/RVOL, setup gates, and event timestamps, and ensure bullish, bearish, low/unavailable-volume, and no-gap cases are actually exercised.
3. Compare Pine and Python event timestamps, fill/stop/target prices, and per-trade R on the same data. Explain every mismatch before interpreting Strategy Tester results.
4. Check dashboard fit and broker-specific risk sizing on intended feeds. After parity/render review, run a staged, uncoached novice walkthrough: identify chart/model state and planned risk, read one Strategy Report trade, then explain the difference among chart-only Bar Replay, historical Replay Trading, live-data Paper Trading, alerts, and broker orders. During ordinary Bar Replay, do not use the order panel: TradingView says Paper Trading/connected broker orders still execute on real-time data. The product docs and `NOVICE_VALIDATION_PLAN.md` now include a neutral comprehension task and critical-error criterion; comprehension remains untested. Sources and details are in `TRADINGVIEW_AI_RESEARCH.md` and `QUALITY_GAP_MATRIX.md`.
5. Only after these gates, freeze a script/settings revision for paper-forward reconciliation of alerts and model events. Define pause conditions before any automation discussion.

Bar Magnifier is not a required validation dependency; the user previously recorded a TradingView Free plan. Use a standard-OHLC contract that can be reproduced without it. Do not change holdout rules or tune against previously viewed evaluation data.

## Key files

- `START_HERE.md`: short first-session onboarding.
- `QSS_REFERENCE.md`: full user guide.
- `BACKTEST_RUN_TEMPLATE.md`: per-run assumptions, evidence, results, and selection-history record.
- `EXECUTION_CONTRACT_DRAFT.md`: proposed shared C2a timing/fill/exit rules and required parity replay cases; unverified.
- `TRADINGVIEW_AI_RESEARCH.md`: selected video/tutorial/model research, source limitations, and release gates.
- `PROGRESS.md`: concise current state and next steps.
- `PROGRESS_ARCHIVE.md`: preserved chronological experiment/progress history.
- `HANDOFF_ARCHIVE.md`: preserved former long-form handoff; historical use only.
- `qss_fvg.pine`, `qss_fvg_strategy.pine`: primary indicator and separate Strategy Tester draft.
- `zone_retest_module.pine`, `README_zone_retest_module.md`: separate five-minute zone-retest scaffold and documentation.

TubeAlfred searches recently returned `insufficient_credits` (0 available). A recent FXStreet AI-indicator comparison was discovered through indexed search, but its video/transcript and trade-level assumptions were inaccessible; treat its published performance claims as unverified. The research report contains selected prior video coverage and clearly distinguishes direct review from indexed descriptions/transcript mirrors. Do not describe inaccessible videos as directly consumed.



## Immediate next milestone — zone-retest foundation

The user's favored break-and-retest concept is the first separate foundation track. The current Pine and Python drafts freeze each confirmed pivot zone's center and width from ATR on the pivot bar, expose it only after higher-timeframe confirmation, and suppress breakout detection on a bar that installs a replacement pivot. The break-and-retest state saves and watches that same frozen band. A further static comparison found and corrected a Python port defect: it had required both support and resistance zones to exist before evaluating either side or advancing pending-state expiry. Pine evaluates the sides independently. This is source alignment, not verified parity: neither script has been compiled/replayed against the other, and all earlier zone result cells predate these lifecycle, ATR-seed, and independent-side corrections. Next, compile and replay boundary cases, compare exact signal/zone events, and only then rerun with matched breakout-only/rejection baselines, realistic costs, and a null placebo. Keep the 2026 holdout sealed.

C2a remains a separate existing core product track. Its next milestone is still to freeze the proposed execution contract for the indicator, Strategy Tester, and Python lab; resolve opening gaps/better-price fills, bracket anchoring, entry-plus-invalidation bars, and same-bar stop/target ambiguity; then compile, replay boundary cases on standard OHLC, and reconcile event timestamps/prices before regenerating results. Do not add filters or reopen the inspected holdout during that gate. The tutorial/model review is curated rather than exhaustive; source access limits and evidence boundaries are in `TRADINGVIEW_AI_RESEARCH.md`.

## Evidence standard

Keep historical simulations, TradingView broker-emulator results, Bar Replay observations, paper-forward events, broker-verified account records, and independent audits labeled separately. A successful compile, a published strategy, a positive cell, or a seller's track record does not establish that QSS will be profitable or that another user's fills will match.


## New engineering reference (2026-12-17)

The public AI Edge Lorentzian Classification repository is useful as a reproducibility example: it pins the Pine reference, records exact market/timeframe/settings/output fields, compares raw exported TradingView series under explicit per-column tolerances, and keeps mismatch artifacts. This is process inspiration only; parity does not establish profitability. The review was documentation-only and did not run the project's suite or validate QSS. Apply the same discipline to C2a by resolving `EXECUTION_CONTRACT_DRAFT.md`, exporting same-data Pine events, comparing event identity and prices with Python, recording mismatches, and covering supported non-default inputs before opening the preserved holdout. Full notes and source links are in `TRADINGVIEW_AI_RESEARCH.md`.


## Latest source audit — execution contract not yet freezeable

A static comparison of the current C2a indicator, Strategy Tester, and Python helper found material event mismatches: pending invalidation versus a resting-limit fill on the same bar, planned-limit versus actual-fill bracket/risk basis, and same-bar exit resolution. The contract draft now corrects its earlier overstatement that the first OHLC path event already governs all implementations. It lays out three choices for pending invalidation, and removes the proposed planned-bracket convention as if it were settled. No compile, replay, or backtest has verified any choice.

Next work must freeze the event semantics and then change the affected Pine/Python implementations before parity review. Current contract/replay cases: `EXECUTION_CONTRACT_DRAFT.md`; source details and research context: `TRADINGVIEW_AI_RESEARCH.md`. Preserve the 2026 holdout boundary; any implementation change means current performance summaries cannot automatically be transferred to the new semantics.


## TradingView workspace observation (2026-12-18)

Read-only inspection of the existing Safari session found TradingView open to the saved `QSS` layout. The chart itself was showing `CRYPTO:BTCUSD` on 1-hour Heikin Ashi, with `QSS Refined` on the chart; the Pine Editor was open to a script titled `QSS FVG Momentum [C2a] Strategy`. The repository's current `qss_fvg_strategy.pine` declares `QSS FVG C2a Strategy Tester [Simulation Only]`. This is evidence that the visible chart/editor state is not yet the documented standard 5-minute validation setup and may contain an older app copy. No source was pasted, saved, published, or compiled during the inspection. Before parity work, verify the exact current repo revision loaded into a separate test copy, switch to standard OHLC and 5m, and record the symbol/feed and settings. TradingView compile/replay remain unverified.
## Recommended first parity implementation (proposed)

Preserve C2a's signal hypothesis and passive-limit entry for the first alignment pass, and treat the TradingView Strategy Tester broker-emulator trace as the software reference. Mirror the documented standard-OHLC path in the indicator and Python, flag bars that also cross pending invalidation as emulator-assumed chronology, and show planned sizing risk separately from actual fill-to-stop distance. Check one-tick limit verification as a separate sensitivity; keep reclaim mode out of parity until its timing contract is defined. This gives a reproducible simulation contract without claiming that OHLC fills reproduce live intrabar ordering. The proposal and limitations are detailed in EXECUTION_CONTRACT_DRAFT.md; no code behavior has changed or been verified.


## Broader model review — no ML model is ready to add

A source/description audit of the seven model names in the indexed comparison covered Lorentzian classification, SuperTrend performance clustering, kNN classification, price-cluster channels, a momentum oscillator, a Gaussian-process moving average, and per-bar logistic regression. The useful ideas are making features, score meaning, response horizon, settings, and repaint status explicit. Two accessible capissimo scripts explicitly warn that signals repaint; the adaptive SuperTrend is a recent-performance parameter selector, not proof of future performance. None of the reviewed descriptions/sources provided independently verified profitability for QSS to borrow.

This supports keeping the C2a core deterministic until execution parity and novice comprehension are proven. Detailed mechanics, source-quality caveats, and links are in TRADINGVIEW_AI_RESEARCH.md. TubeAlfred still has zero credits, so this audit used accessible public descriptions/source copies rather than claiming to have watched all seven videos.


## Beginner-product gap audit and current state (2026-12-18)

The curated tutorial/model review now has a ranked novice-product gap audit and six release gates in TRADINGVIEW_AI_RESEARCH.md. Main conclusion: keep C2a deterministic; the immediate gap is runtime truth and event parity, followed by risk explainability, novice comprehension, evidence quality, and paper-forward reconciliation. Do not add an AI classifier/filter or change the signal hypothesis as the next step.

**TradingView check:** a temporary chart tab was opened from the current repository context. The visible Pine Editor toggle stayed off and did not open. No source was pasted, saved, published, or compiled; no script compile result is available. The chart remained at its initial selected one-hour interval after an attempted temporary interval change; the layout was not intentionally saved. The repo Pine files remain drafts. Resume compile only from a working editor view and a separate unsaved source copy; use standard candles and record the exact source revision and symbol/feed.

**Recommended next sequence:** (A) resolve the written C2a timing/fill choices in EXECUTION_CONTRACT_DRAFT.md, without changing the signal hypothesis; (B) compile both Pine scripts and replay the boundary matrix; (C) reconcile event-by-event Pine/Python/Strategy Tester behavior; (D) only then regenerate candidate metrics and apply the preserved evaluation protocol; (E) conduct an uncoached novice walkthrough and record misunderstandings; (F) paper-forward frozen alerts/model events before discussing automation. The emulator-parity route is documented as a proposal, not a user-approved or verified implementation. Research details and beginner release gates: TRADINGVIEW_AI_RESEARCH.md.


## Current source-backed product audit (2026-12-18)

Static main-branch review of qss_fvg.pine (blob 0e97c398a4d33ce88e453f4d4fbd02f962cd8d80), qss_fvg_strategy.pine (blob 277c32cd74970d82c7b9fb83c813727cefe1919c), START_HERE.md, QSS_REFERENCE.md, and BACKTEST_RUN_TEMPLATE.md confirms there is already substantial novice-facing groundwork: a state/next-condition dashboard, signal-check explanations, candle/timeframe/risk definitions, no-order replay path, simulation and cost warnings, and logged search-selection history. The confirmed-HTF code uses prior completed values plus lookahead_on, matching TradingView's documented stable pattern at source level. None of this is compile/replay/render/usability verification.

The unresolved product blockers are still behavioral parity and evidence: indicator and Strategy Tester differ in planned-versus-fill-based risk/brackets and same-bar fill/invalidation/exit chronology; the custom tester table emphasizes trade count/win rate/net P&L while the broader report carries expectancy, PF and drawdown; the 12-row two-column indicator dashboard and research alternatives have not been visually checked or tested with a novice; broker/feed sizing assumptions have no per-symbol reconciliation. Full code-backed analysis and official/statistical source links are in TRADINGVIEW_AI_RESEARCH.md.

A broader TubeAlfred YouTube search was retried 2026-12-18; both requests were rejected before running because 0 credits are available. No new videos were directly consumed in that retry. Do not imply otherwise; the independent continuation used TradingView's primary documentation and Deflated Sharpe Ratio literature.

**Next concrete task remains:** settle the execution contract, then compile and replay both scripts and reconcile event/price/risk parity against Python. After technical parity, inspect dashboard fit and conduct the uncoached novice walkthrough. Do not add an AI model or claim beginner readiness until these evidence gates pass.


## Additional model/product benchmarks (2026-12-18)

The research report now includes three further examples: LuxAlgo's Universal Signal Backtester as a performance-metric UX reference (not proof; its own optimizer can differ from TradingView and costs default off), a Pine-to-MT5 trade-by-trade case study as an audit-ledger format (not profitability evidence), and Gold AI's self-authored TradingView backtest report as an example of fuller risk disclosure (not an independent audit; proprietary rules, omissions, and regime dependence noted). The resulting roadmap keeps the indicator dashboard focused on current state/risk, separates full strategy performance review, requires exact trade-by-trade mismatch causes and bar/session identity, and defers account-wide bot risk controls and alert/broker reconciliation until later. TradingView's alert snapshot behavior is documented and must be part of paper-forward setup.

No signal or script behavior changed. Updated research: TRADINGVIEW_AI_RESEARCH.md. TubeAlfred was still unavailable at zero credits; outside sources were reviewed as written descriptions/reports, not claimed as watched videos.


## New source benchmark findings and workspace state (2026-12-18)

Research now compares performance-dashboard UX (LuxAlgo's Universal Signal Backtester), trade-by-trade Pine-to-MT5 parity reporting, and a provider-authored Gold AI performance disclosure. None is proof that its signal is profitable or a ready-to-copy QSS implementation. Key implications: use a mismatch ledger with exact source/feed/session/bar timestamps/warm-up and explicit mismatch cause; teach win rate together with net costs, PF, DD, expectancy, sample and losing streak; do not expose optimization/heatmaps as recommendations; reserve account-wide risk locks and alert-to-broker reconciliation for a later bot stage. Source caveats and direct links are in TRADINGVIEW_AI_RESEARCH.md.

TradingView recheck in Safari on 2026-12-18: the Pine Editor control remained off after an open attempt. The active QSS layout showed URL symbol parameter FOREXCOM:US30 while the rendered chart title/image identified CRYPTO:BTCUSD; chart was 1h Heikin Ashi with QSS Refined. This is an observed UI/chart-state mismatch. No script was pasted, saved, published, or compiled, and no layout save was clicked. Do not claim compile or layout consistency; resolve the chart view before validation.


## Additional beginner-safety criterion (2026-12-18)

Regulator/investor-education sources reinforce that simulated returns should be labeled as hypothetical, with costs, fills, drawdown, losing streaks and selection context visible next to the numbers. This is product-design guidance; it is not a legal applicability review. The existing drafts already label the Strategy Tester simulation-only, disclose 0% default costs/1:1 margin/sample context, and identify model fills. Still unverified: whether these caveats fit and are equally visible in the actual TradingView layout, and whether an uncoached novice understands the metric/risk distinction. Avoid claims that QSS is AI-powered or beginner-safe; the C2a core is deterministic and the research describes it as a learning draft. Sources and precise product criteria are in TRADINGVIEW_AI_RESEARCH.md.


## Documented model-family addition (2026-12-18)

The research report now contrasts retail AI-indicator mechanics with academic time-series momentum/trend-following studies across futures. These show how a simple signal can be evaluated as a system with stated market universe, multi-month horizon, portfolio diversification, volatility sizing, transaction costs, and risk targeting. They are hypothetical historical studies—not live audited results and not evidence for QSS's intraday C2a rules. Key QSS lesson: measure expectancy and portfolio risk alongside win rate; a single-symbol chart tool does not measure correlated account exposure. No new signal/filter is recommended from this literature review. See TRADINGVIEW_AI_RESEARCH.md.


## Beginner-quality roadmap (2026-12-18)

See [QUALITY_GAP_MATRIX.md](QUALITY_GAP_MATRIX.md) for the prioritized mapping from existing evidence to missing quality gates. The central gap is verified behavioral consistency: the C2a indicator, Strategy Tester, and Python evidence still do not share a replay-confirmed event/fill/risk definition. The next step is to resolve `EXECUTION_CONTRACT_DRAFT.md`, then compile/replay the scripts and reconcile trades before expanding signal scope. Beginner onboarding exists in `START_HERE.md` and `QSS_REFERENCE.md`, but has not been observed with a novice. The broad AI/model review produced no independently verified model to add; keep the zone-retest scaffold separate, and do not call the deterministic C2a system AI-powered or profitable.


## Execution-contract next step clarified (2026-12-18)

The existing `EXECUTION_CONTRACT_DRAFT.md` already has a recommended first parity contract; review that recommendation rather than restarting the design discussion. It proposes matching the documented standard-OHLC TradingView emulator for the initial comparison, using planned bracket levels while disclosing planned versus realized risk, separating a one-tick limit-fill sensitivity, and excluding reclaim mode. Current TradingView docs support the core emulator assumptions, but the exact-distance OHLC path tie is not specified in the cited docs. These are documented simulation conventions, not proof of QSS behavior or live execution. Next: compile and replay the listed cases, then compare event records across Pine and Python. No such validation was done in this documentation update. See [QUALITY_GAP_MATRIX.md](QUALITY_GAP_MATRIX.md).


## Beginner validation protocol (2026-12-18)

[NOVICE_VALIDATION_PLAN.md](NOVICE_VALIDATION_PLAN.md) now specifies the formative user-study tasks, neutral facilitation, session context to record, severity levels, and iteration criteria. This makes the novice gate actionable. No sessions have been run, and the plan should only be used once the chart/script state is stable enough to reproduce. Small qualitative sessions can identify problems; they cannot certify population-wide usability or profitability. The broader roadmap remains in [QUALITY_GAP_MATRIX.md](QUALITY_GAP_MATRIX.md).


## Reclaim-mode parity correction (2026-12-18)

A new static audit found that optional reclaim mode diverges beyond its known bracket/fill timing: the indicator checks the reclaim band on the next bar's open and suspends expiry after reclaim arms, while the Strategy Tester checks the touch-bar close and may expire an aged unfilled watcher. Their brackets are also based on different prices. This is documented in [EXECUTION_CONTRACT_DRAFT.md](EXECUTION_CONTRACT_DRAFT.md) and [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md). Keep reclaim excluded from shared performance claims and novice recommendations until its state machine is unified and replayed. These are source-level observations only; they have not been replay-verified.

## Tutorial transcript review and next quality step (2026-12-18)

Reviewed the full English auto-caption transcripts for AI Pathways' “How To Actually Build an AI Trading Bot With Claude” and Michael Automates' TradingView/Pine strategy workflow. TubeAlfred returned an insufficient-credits response, so this review used the public YouTube transcripts directly. Both videos offer useful workflow ideas—exact rule definitions, known-answer backtester checks, realistic costs/fills, transparent logs, and a controlled change process—but neither creator's profitability claims were independently audited. The Michael Automates example also shows the overfitting risk of repeatedly changing a strategy after examining specific losing trades; cross-testing a few related coins alone does not resolve that risk. Details and primary video links are in TRADINGVIEW_AI_RESEARCH.md.

**Next step remains the existing execution contract**, not adding more signal filters: settle event/fill/bracket/expiry semantics in EXECUTION_CONTRACT_DRAFT.md, then compile/replay its named cases and reconcile Pine indicator, Strategy Tester, and Python events before novice study or any zone-retest/C2a fusion. Existing static reclaim mismatch remains unresolved. The novice-state explanations should then cover waiting, rejected, expired, triggered, modeled fill, and planned versus realized risk. No code or test results were changed in the video review.

## Third tutorial benchmark — trade ledger and data limits (2026-12-18)

Reviewed In The Money by Zerodha's public backtesting tutorial description and its detailed companion article. A useful practice is to export the TradingView trade list and verify recent rows against chart markers before calculating or summarizing results. Apply this as a reproducibility requirement: every report should link back to event-level records, and AI-computed metrics should be independently checked. Its time-sliced summaries may help diagnose behavior, but searching many periods or selecting the best timeframe/parameter creates selection bias. TradingView's per-symbol report also cannot establish combined portfolio drawdown; retain the Python portfolio harness for that.

The article describes manual in-sample/holdout splits as a workaround for missing native walk-forward analysis. Those splits only count if dates are frozen before evaluation and not reused to select rules. It also demonstrates bar-close execution settings, which need explicit parity justification against QSS's intended fill model. Full note and sources: TRADINGVIEW_AI_RESEARCH.md.

No code or results changed. The next milestone remains settling the execution contract, then compiling/replaying the named cases and reconciling event records.

## Zone-retest evidence review (2026-12-18)

The broader research now includes two specific break/retest benchmarks. A published 10-market study compared a confirmed-break entry with a post-break retest; its retest variation underperformed its baseline on the report's train/later split and passed none of its stated quality gates. It has no 5m results and is a different algorithm, so it challenges the assumption that retests always help without ruling out QSS's version.

A public GitHub project reports 588 15m trades, 56.1% wins, +72R, but its 60-day sample has no stated costs and uses ETF proxies for some markets. Static review of the code found swing-pivot confirmation timing that appears to use levels before the right-side confirmation bars are available, and it skips same-bar stop/target outcomes on the entry bar. Do not treat its headline as validated performance. An academic S/R study supports investigating prior touches and level decay as hypotheses, not assuming these produce net returns.

These findings strengthen the experimental design for the separate zone module: compare breakout/rejection baseline against explicitly defined close-confirmed retests under identical data, costs, level formation, risk basis, and samples. Track missed breakouts, invalidations, expiries, ambiguous fills, trade frequency and net R. The current milestone remains C2a execution-contract parity; zone variants remain separate until that gate is closed. Details and sources are in TRADINGVIEW_AI_RESEARCH.md. No code or backtests changed.


## Zone-module visual-state finding and documentation correction (2026-12-18)

At the time of this audit, the break-and-retest state saved a frozen band, but only current pivot zones were plotted; the pending state was not visible. The current width uses the latest completed HTF ATR and can move while the pivot center remains unchanged; a newer confirmed pivot can replace the plotted level. The later same-bar correction entry below records the follow-up: the frozen pending band and WAIT RT+ / WAIT RT- state badge are now plotted. Pending-state age and the exact invalidation level are still not shown.

Corrected the module README and Python lab docstring: the Pine source offsets each HTF expression by one source bar and uses lookahead_on, consistent with TradingView's documented confirmed-HTF request pattern. This correction reflects a static source comparison; it is not compile/replay proof. Commission remains zero and process_orders_on_close is enabled in the rough draft; these are still execution limitations. No signal logic changed and no test was run. See TRADINGVIEW_AI_RESEARCH.md and README_zone_retest_module.md.


## Zone retest same-bar correction and result status (2026-12-18)

The zone state machine and Python signal port previously allowed the breakout bar to qualify as its own retest. Both now require the retest bar to occur strictly after the saved break bar. The Pine chart also draws the frozen pending band separately and shows a WAIT RT+ / WAIT RT- badge at the latest bar while waiting. Current ATR-driven zones are still distinct from the frozen retest band; age and invalidation details are not yet shown.

This alters entries. Previously recorded zone_retest_lab metrics are historical pre-fix results and do not validate the corrected draft. Re-run the exact-draft, ZR/RT ablations, refinements, and C2a comparisons after this rule is frozen. The code was not compiled/replayed and no backtest was run in this change. See README_zone_retest_module.md and TRADINGVIEW_AI_RESEARCH.md.


## Broad model-family benchmark research update (2026-12-18)

TubeAlfred still has zero credits; its attempted searches and transcript/detail requests were rejected before they ran. Reviewed the public listing for Algovibes' 362-signal/32-family U.S. daily-stock study and the public third-party transcript for its companion 152-exit study. The first study's listing reports a broad survivorship-aware daily sample and advertises random-twin and look-ahead controls, but its full results were not available here, so no winning indicator family is inferred. The exit transcript's most useful lesson is that the creator's initial shuffled-holding-time benchmark made random placebo sells look profitable; a within-stock timing control corrected the comparison, after which no single exit survived the stated 152-rule multiple-testing correction. Its post-hoc “sell into strength” grouping remains a hypothesis.

Research and quality matrix now require a benchmark that preserves relevant signal/exposure structure, a null placebo expected to produce no edge, repair of any failed placebo before interpreting a candidate, and family-wide search disclosure/correction. For the separate zone module, use matched breakout-only/rejection baselines with the same markets, dates, exits, risk basis, and costs.

This is process guidance from creator-reported daily-stock work, not independent evidence for intraday QSS, futures, CFDs, or crypto. No Pine logic or backtest changed. No code was run, no QSS compile/replay/parity work was performed, and the core next engineering gate remains C2a execution-contract resolution and event-by-event parity; zone retest remains separate until its corrected version is re-run and verified.


## Zone retest lab port alignment (2026-12-18)

Static source review found the Python draft port compared the prior close with the prior bar's zone boundary, while Pine compares it with the current boundary. Since the active center/width can change at confirmed HTF updates, that mismatch could alter breakout arming. Updated the Python comparison to mirror Pine literally. This is source alignment only, not runtime parity evidence.

The moving-boundary decision was resolved in the current draft: each confirmed pivot freezes its zone width from pivot-bar ATR, and a zone replacement bar cannot itself count as a breakout. Next, compile/replay these lifecycle cases in TradingView and compare Pine/Python zone and signal events bar by bar before regenerating metrics. All prior zone results predate this revision. Compile/replay, parity, and fresh performance evidence are still missing.


## Zone module beginner-readiness gap (2026-12-18)

Static review of the current zone strategy shows it has no risk-based quantity calculation or novice state dashboard. With no explicit order-size arguments, TradingView uses one fixed unit/share/lot/contract per entry; commission is 0%, and unspecified slippage defaults to zero. The omitted margin setting defaults to 100% (1:1). The script only requires the zone timeframe to exceed the chart timeframe; it does not enforce the 5m timeframe used in the research lab or display a plain-language timeframe warning. See the new audit in `README_zone_retest_module.md`.

Before a novice walkthrough, define symbol-specific quantity/risk and minimum-size handling, surface the assumptions and setup/cancel state on chart, name the intended chart timeframe, and configure realistic costs. Compile, render and replay before presenting the module as usable. No Pine logic changed; these defaults are not evidence of profitable or appropriately sized trades.


## User-prioritized zone-retest foundation track (2026-12-18)

The user's favorite zone-retest/break-and-retest idea is a conceptual foundation for continued research, while the current C2a scripts remain the existing core product. Do not let the existing C2a parity work silently replace the zone module as a priority; keep both tracks explicit and do not fuse them without a separately registered result.

Historical zone finding: the Python lab's breakout comparison was corrected to match Pine's current-edge expression. A subsequent source revision froze each confirmed pivot band's center and width using ATR at the pivot bar, then suppressed a breakout on the bar that installs a replacement pivot. This is a design choice for stable, explainable levels, not an established edge. The revision is now present in Pine and Python, but compile/replay and event parity remain unverified; earlier zone metrics predate it.

Zone path: settle the full zone lifecycle; mirror it in Pine and Python; compile/render and replay confirm/break/retest/expiry/invalidation cases; compare exact event bars/prices; then rerun the corrected variant with matched breakout-only and rejection baselines, realistic costs, and a null placebo. Keep the 2026 holdout sealed. Before novice use, define instrument-specific sizing, intended chart timeframe, visible setup/cancellation state, and costs/slippage. The zone-specific tasks and readiness criteria are now in `NOVICE_VALIDATION_PLAN.md`; do not run them until compile/render and event parity pass. Current module remains a rough strategy scaffold, not a beginner-ready tool.


## Workstream ordering clarification (2026-12-18)

The user specifically named zone retest as a favored foundation. Continue with compile/replay and event parity for the frozen pivot-bar ATR lifecycle, then evaluate it as a separate track from C2a; do not assume integration. C2a remains the existing main indicator and has its own execution-contract/parity milestone. The two tracks require separate code revision IDs, event comparisons, cost assumptions, and performance records.


## Zone lab sizing and capital caveat (2026-12-18)

The Python zone lab is R-normalized and subtracts cost points relative to stop distance; it does not model the Pine strategy's default one-unit order size, $10,000 account, contract value/point value, quantity minimum/step, or capital/margin rejection. Thus a zone lab candidate may exist as an R outcome without establishing that TradingView would accept the corresponding strategy order under the same symbol/feed. Future Pine/Python parity must include entry acceptance, quantity, currency P&L/risk, and account constraints in addition to signal times/prices. Keep normalized R and executable-size results clearly separate. No code/backtest changed.


## Zone lab outcome-parity audit (2026-12-18)

Static review of the current zone lab found two additional differences after the signal-port comparison: Pine skips a setup when stop distance is not greater than the symbol's minimum tick; Python only checks that distance is positive. The lab also uses the shared stop-first resolver for any bar where stop and target are both touched; TradingView's broker emulator uses an inferred OHLC path, so same-bar outcome ordering can differ. The lab's normalized R results therefore remain a conservative approximation, not exact Strategy Tester outcomes. Future parity requires exact symbol/feed tick metadata and reconciliation of same-bar fill ordering, in addition to account-size/quantity checks. No backtest or replay was run.

## Zone ATR warm-up alignment (2026-12-18)

The Python lab's shared RMA helper starts EWM from the first value, while Pine ta.rma uses an SMA seed for its initial window. Since zone widths now freeze using ATR at the pivot bar and swing-stop padding uses 5m ATR, the difference could change both levels and risk. The zone lab now uses a local SMA-seeded Wilder RMA for source, 5m, and 15m ATR series. This improves formula-level alignment, but does not prove exact runtime parity. Zone metrics generated before the frozen-band and seed changes remain stale; no backtest or Pine replay was run.

## Zone Retest TradingView compile attempt (2026-12-18)

After the user's explicit approval, pasted the current `zone_retest_module.pine` source into a fresh, unsaved TradingView Pine Editor on a standard-candle 5-minute BATS:AAPL chart. Clicking **Add to chart** opened a TradingView login prompt before any compile result appeared. The script was not saved or published, and the chart layout was not saved. Compile status remains unknown; this is an authentication/access blocker, not a compiler error. Resume from the open temporary editor after the user signs in, then compile without saving or publishing. If compilation succeeds, record it only as syntax/runtime acceptance on that chart; visual review, replay, Pine/Python event parity, and strategy performance remain separate gates.


## Zone Retest parity audit follow-up (2026-12-18)

Static review of zone_retest_module.pine against zone_retest_lab.py found a pending-state mismatch: Pine clears an armed retest only after the strategy is flat and the stop distance passes the minimum-tick gate. run_pine_draft_signals clears its pending flag immediately when it emits a one-sided signal and does not model position state or order eligibility. This may change later signals when an event occurs during an open trade or its stop is too tight. No runtime mismatch has yet been observed; this is a code-path difference.

Before rerunning the zone lab, define whether and how the Python state machine mirrors Pine's position/entry gate. Then compile the current Pine in the temporary TradingView editor (currently waiting at the login prompt), replay cases for an armed retest while already in a position and for a stop distance at/below minimum tick, and compare subsequent pending-state and signal events. Do not treat current zone metrics as current-draft evidence; they remain stale for earlier lifecycle and state-port revisions.

## Zone Retest TradingView compile (2026-12-18)

The user signed in to the temporary TradingView session after authorizing an unsaved compile. The current zone_retest_module.pine main-branch blob (2a0728db2ae9bbbb152b9c9f6879cdb392d717f0) was added to a standard-candle 5-minute BATS:AAPL chart with the default 240-minute zone source. TradingView displayed the active strategy title and zone plots; no compile or runtime error was shown. The script remains Untitled/unsaved; neither Save nor Publish nor chart-layout Save was used. This verifies compile and a basic render only. No Strategy Tester metrics were interpreted, no replay was run, and no Pine/Python event parity is established.

Next zone gate: resolve the documented Python pending-state clearing mismatch, then run named event-level replay cases for accepted entry, blocked entry while a position is open, minimum-tick stop rejection, pending expiry/invalidation, and support/resistance side availability. Compare subsequent pending flags/signals and only then regenerate matched baseline/null-control results. Keep the module separate from C2a.

## Zone retest manual Bar Replay check (2026-12-18)

The user approved order-free, unsaved Bar Replay inspection on a temporary 5-minute OANDA:XAUUSD standard-candle chart. The current zone script (main blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0; 240-minute zones; default inputs) was already compiled/rendered in the separate unsaved BATS:AAPL check recorded above. In replay, visible ZR+ zone-rejection markers appeared in the sampled Dec 18 morning window and again around Dec 16's 09:00–11:20 UTC window. This confirms those rejection markers render during the sampled replay; it does not confirm signal/Python parity or execution outcomes.

The Dec 16 snapshot showed the active support band from 3,644.193 to 3,660.677. The sampled decline reached a displayed low of 3,648.060, which stayed above the band's far edge, so the source's close-below-support breakout condition was not demonstrated. No RT+ / RT- marker or a qualifying pending break-and-retest sequence was observed in the inspected windows. The stop-distance guard (risk > syminfo.mintick) was not deliberately exercised at or below one tick; min-tick order blocking remains unverified. The Strategy Tester report was not opened, no orders were placed, and neither script nor chart layout was saved or published.

Treat this as a narrow visual Bar Replay observation only. Next, select a historical window where price first closes beyond a frozen zone edge, then inspect each following bar for pending-band state, expiry/invalidation, and a later retest; separately arrange a controlled stop-distance case around the symbol's tick size. Reconcile those observed state changes with Python before drawing performance conclusions. Keep the draft separate from C2a.


### Temporary input sensitivity follow-up

A separate, unsaved sensitivity pass on the same Dec 16 replay used zone half-width 0.01, stop lookback 1, and zero ATR stop padding to make the zone/stop conditions easier to reach. The inspected later-bar snapshot still showed no pending-band series (the pending plots were empty). This does not establish that the branch can never trigger; the sample did not yield a confirmed and followed-through breakout. The script inputs were restored to their original defaults afterward, and no layout or source was saved.


## Public strategy/bot benchmark update (2026-12-18)

`TRADINGVIEW_AI_RESEARCH.md` now compares three public evidence examples: Quantzee's seven-open-strategy cost grid, TradeIQ's 52-indicator ranked sweep, and QuantVue's vendor-posted backtest/forward record. The comparison separates reproducible-but-Python-reimplemented tests, large search-and-rank results, and self-published live-forward logs. It does not treat any as independent proof of future profitability. Key product requirements carried into QSS: show exact source/revision and settings, costs, trade count, open-position contribution, benchmark, full search/selection history, and separate backtest/forward results; never promote a win-rate or vendor claim as evidence by itself.

TubeAlfred's latest search remained unavailable at 0 credits. The TradeIQ/FXStreet materials were inspected only through indexed or mirrored descriptions; they were not directly watched and their workbook/trade ledgers were not independently inspected. New external research and its evidence limits are recorded in [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md). The zone module still lacks observed pending-retest and minimum-tick cases; C2a still lacks its own compile/render and event-parity verification. The immediate build priority remains evidence and state clarity, not adding another model.


## TradingView primary-source validation guidance (2026-12-18)

Firecrawl was used to search and live-scrape TradingView's official Pine Script v6 Strategies documentation. It confirms that historical fills are broker-emulator estimates based on chart OHLC by default, including assumed intrabar paths and special interbar-gap handling; market orders normally fill on the next available tick. Bar Magnifier can use lower-timeframe OHLC for more detailed historical simulation when available, but is not exchange tick/order-book evidence. TradingView also warns that zero/unmodeled commission can overstate results, identifies selection bias from cherry-picked symbols/timeframes/ranges, and recommends diverse datasets plus an untouched out-of-sample segment. Forward testing adds current-condition evidence but is sample-limited.

Carry these requirements into QSS reporting: record chart type, symbol/feed, timeframe/range, fill assumptions, Bar Magnifier setting, commission/slippage, sizing/leverage, and open-P&L treatment; freeze rules before opening holdout results; preserve every tested variant and weak market; separate compile, event replay/parity, backtest, holdout, and forward evidence. This update adds no strategy result and changes no Pine rules. Primary source: [TradingView Pine Script v6 Strategies documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/).


## Immediate next gate — C2a TradingView verification (2026-12-18)

The next quality step is to compile/render both `qss_fvg.pine` and `qss_fvg_strategy.pine` in temporary, unsaved TradingView editors on a standard 5-minute OHLC chart, then replay the execution-contract boundary cases and compare event timestamps/prices against Python. This is now the highest-value gate because source-level review and the proposed execution contract already exist, but the core scripts have no TradingView compile/render evidence. Use exact source revisions and settings; do not interpret Strategy Tester performance until event parity is explained. Do not save, publish, create alerts, place Paper Trading/broker orders, or change signal logic as part of this gate. The prior TradingView source-send approval covered only `zone_retest_module.pine`; obtain separate approval before sending either C2a source to TradingView. For further tutorial/model research, use Firecrawl and other available sources; the user explicitly said not to retry TubeAlfred.


## Open-source novice-design benchmark (2026-12-18)

Firecrawl reviewed the code and methodology disclosures for [SignalCheckerHQ's open-source Pine v6 tools](https://github.com/signalcheckerhq/tradingview-scripts) and a public beginner EMA strategy template. Useful product ideas: show open P&L with closed-profit metrics; compare to matched buy-and-hold; explain payoff break-even win rate, stop-vs-noise, liquidation-vs-stop, costs, and conservative stop-first assumptions; expose the full IS/OOS split and selection process. These are author-published design examples, not independent proof of profitable systems. Their random-entry tool samples bars with replacement, so it can overlap entries and cannot preserve signal clustering/regime or replace a preregistered null/multiple-testing control. Keep QSS's stricter matched-baseline/null gate. Details, direct source links, and the exact limitations are in `TRADINGVIEW_AI_RESEARCH.md`. No QSS signal code changed.


## Firecrawl transcript audit of two requested tutorials (2026-12-18)

Firecrawl's public-page scrape returned transcript text for [AI Pathways' course](https://www.youtube.com/watch?v=gJLKVsIqiTE) and [Michael Automates' Pine tutorial](https://www.youtube.com/watch?v=PIc8yzBm4yo). This improves on description-only review; it still does not independently verify either creator's raw trades, spreadsheets, or returns. AI Pathways' transcript describes a daily QQQ/gold rotation and sleeve-selection system, plus a valuable planted-edge check for the backtest harness (known +1% movement after synthetic signals), costs, next-open timing, survivorship/look-ahead checks, nearby settings, double-cost stress, walk-forward, shuffled-trade risk, and paper comparison. Its reported 28.7% annualized result and seven selected sleeves from 44 candidates are creator claims, not QSS evidence. Michael Automates demonstrates visually marking historical trades, converting a Williams Alligator idea with AI, then editing after inspecting losses; its multi-crypto check is not a clean holdout, the transcript does not disclose costs, and it asserts non-repainting without demonstrating a replay/reload test. The source-by-source audit and QSS implications are in `TRADINGVIEW_AI_RESEARCH.md`.

Proposed engineering follow-up: add hand-calculable known-answer cases to the Python harness before interpreting its strategy runs. This has not yet been implemented or tested. No QSS Pine behavior changed. Continue using Firecrawl for further research; do not call TubeAlfred.

## C2a dashboard guided draft

The local review copy now defaults to **Guided** and offers **Full detail** in the dashboard settings. Guided shows the current state, next condition, entry, stop, targets, estimated risk, the last qualifying signal decision, and the model-only boundary. Full detail keeps the individual gap and volume checks, terms, alerts, and evidence status. The draft also explains the selected RVOL basis and averaging length, missing or disabled volume, and the last model outcome.

The source arms a qualifying signal when its existing eligibility rule permits it. The draft records a display note when the signal arms or replaces a setup, or when the existing rule skips it because a setup or modeled fill is active or a model exit occurred on that bar. The note includes the chart bar's opening time in the exchange time zone. The underlying signal and trade calculations remain unchanged.

The review copy and explanation are in the Codex workspace at `outputs/qss_fvg_dashboard_draft.pine` and `outputs/README_qss_fvg_dashboard_draft.md`. The patch below reproduces the draft from source blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`. Apply it only to that revision or review conflicts. The repository indicator is unchanged. TradingView compilation, text fit, and novice comprehension remain unverified.

```diff
--- a/qss_fvg.pine
+++ b/qss_fvg.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS FVG Momentum [C2a MTF]", shorttitle="QSS FVG", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
+indicator("QSS FVG C2a [Display Draft]", shorttitle="QSS Draft", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
 
 // ==========================================
 // --- A. INPUTS
@@ -45,6 +45,7 @@
 line_extend_bars   = input.int(12, "TP/SL Line Extend Bars", minval=0, maxval=60, group=grp_ux, tooltip="How far the stop/target drawings extend to the right. Display only; it does not extend an order or change its validity.")
 show_tp1_line      = input.bool(true, "Show TP1 Reference Line (Dotted)", group=grp_ux, tooltip="Shows or hides the TP1 reference drawing. In this indicator TP1 is visual only; the model's main exit is TP2.")
 show_dashboard     = input.bool(true, "Show Top-Right Dashboard?", group=grp_ux, tooltip="Show or hide the explanation and risk-estimate panel. This does not change signals or calculations.")
+dashboard_detail   = input.string("Guided", "Dashboard Detail", options=["Guided", "Full detail"], group=grp_ux, tooltip="Guided shows the current state and next condition. Full detail adds the individual signal checks and terms. Display only.")
 
 // ==========================================
 // --- B. STANDARD OHLC & HTF C2a ENGINE
@@ -115,6 +116,9 @@
 var float trade_risk_pts = na
 var float trade_risk_atr = na
 var string last_event = "NONE"
+// Display only. Records the most recent qualifying signal and how the model handled it.
+var int last_candidate_time = na
+var string last_candidate_note = "No qualifying signal in loaded history"
 var int hist_armed = 0
 var int hist_filled = 0
 var int hist_wins = 0
@@ -411,6 +415,9 @@
 
     // 3. Arm new 1h C2a setup on standard OHLC
     bool can_arm = (not trade_closed_this_bar) and ((state == 0) or (state == 1 and overlap_mode == "Replace Pending"))
+    if raw_sig_bull or raw_sig_bear
+        last_candidate_time := time
+        last_candidate_note := can_arm ? (state == 1 ? "Replaced the waiting setup" : "Armed a setup") : (trade_closed_this_bar ? "Skipped on the model exit bar" : (state == 1 ? "Skipped while a setup was waiting" : "Skipped while a model fill was active"))
     if can_arm and (raw_sig_bull or raw_sig_bear)
         if state == 1
             f_close_drawings(keep_history, bar_index)
@@ -509,22 +516,23 @@
 // ==========================================
 
 if barstate.islast and show_dashboard
-    var table tab = table.new(position.top_right, 2, 12, border_width=1)
+    var table tab = table.new(position.top_right, 2, dashboard_detail == "Guided" ? 9 : 13, border_width=1)
+    string rvol_basis_txt = rvol_lookback2 ? "Higher of last 2 RVOL readings" : "Last RVOL reading"
 
     string status_txt = ""
     string next_txt = ""
     string idle_result_txt = "No active setup"
 
     if last_event == "TP2 LONG" or last_event == "TP2 SHORT"
-        idle_result_txt := "Main target reached"
+        idle_result_txt := "No active setup · last model reached main target"
     else if last_event == "SL LONG" or last_event == "SL SHORT"
-        idle_result_txt := "Stop reached"
+        idle_result_txt := "No active setup · last model reached stop"
     else if last_event == "FILL+SL LONG" or last_event == "FILL+SL SHORT"
-        idle_result_txt := "Filled and stopped on same bar"
+        idle_result_txt := "No active setup · last model filled and stopped on one bar"
     else if last_event == "EXPIRED"
-        idle_result_txt := "Setup expired before entry"
+        idle_result_txt := "No active setup · last setup expired before entry"
     else if last_event == "INVALIDATED"
-        idle_result_txt := "Setup invalidated before entry"
+        idle_result_txt := "No active setup · last setup invalidated before entry"
 
     bool volume_missing_blocks = use_rvol and fail_closed_vol and not htf_vol_ok
     bool volume_below_threshold_blocks = use_rvol and htf_vol_ok and htf_rvol < rvol_thresh
@@ -539,7 +547,7 @@
         if na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
             next_txt := "Waiting for enough confirmed " + f_timeframe_label(signal_tf) + " bars to evaluate the gap and volume."
         else
-            string volume_check_txt = not use_rvol ? "RVOL off" : (not htf_vol_ok ? (fail_closed_vol ? "RVOL unavailable; blocks" : "RVOL unavailable") : ("RVOL " + str.tostring(htf_rvol, "#.##") + "×/" + str.tostring(rvol_thresh, "#.##") + "× " + (htf_rvol >= rvol_thresh ? "pass" : "below min")))
+            string volume_check_txt = not use_rvol ? "Volume filter off" : (not htf_vol_ok ? (fail_closed_vol ? "Volume unavailable. Filter blocks setups" : "Volume unavailable. Volume gate allows setups") : (rvol_basis_txt + " " + str.tostring(htf_rvol, "#.##") + "×/" + str.tostring(rvol_thresh, "#.##") + "× " + (htf_rvol >= rvol_thresh ? "pass" : "below min")))
             string up_gap_result = htf_bull_gap_atr >= fvg_min_atr ? "pass" : (htf_bull_gap_atr <= 0 ? "no gap" : "below min")
             string down_gap_result = htf_bear_gap_atr >= fvg_min_atr ? "pass" : (htf_bear_gap_atr <= 0 ? "no gap" : "below min")
             next_txt := "Last " + f_timeframe_label(signal_tf) + " checks — Up gap " + str.tostring(htf_bull_gap_atr, "#.##") + "/" + str.tostring(fvg_min_atr, "#.##") + " ATR (" + up_gap_result + "); green middle candle " + (htf_bull_middle_dir ? "yes" : "no") + ". Down gap " + str.tostring(htf_bear_gap_atr, "#.##") + "/" + str.tostring(fvg_min_atr, "#.##") + " ATR (" + down_gap_result + "); red middle candle " + (htf_bear_middle_dir ? "yes" : "no") + ". " + volume_check_txt + "."
@@ -585,46 +593,94 @@
         size_risk_txt := size_risk_txt + (na(quote_to_usd_rate) ? "\nUSD conversion unavailable for " + syminfo.currency + "; size estimate disabled." : "\nSize estimate is unavailable until a setup is active.")
     size_risk_txt := size_risk_txt + (syminfo.currency != "USD" and not na(quote_to_usd_rate) ? "\n" + syminfo.currency + " converted to USD at TradingView's daily rate." : "") + " Verify broker point value, multiplier, and lot rules."
 
-    color vol_bg = not htf_vol_ok ? color.new(color.red, 35) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black)
-    string vol_txt = not htf_vol_ok ? "Unavailable — check the data feed" : (str.tostring(htf_rvol, "#.##") + "× vs 20-bar average" + (use_rvol ? ("; needs " + str.tostring(rvol_thresh, "#.#") + "×") : "; filter off"))
+    color vol_bg = not use_rvol ? color.black : (not htf_vol_ok ? (fail_closed_vol ? color.new(color.red, 35) : color.new(color.orange, 35)) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black))
+    string vol_txt = not htf_vol_ok ? (use_rvol ? (fail_closed_vol ? "Volume unavailable. Setups blocked" : "Volume unavailable. Volume gate allows setups") : "Volume unavailable. Filter off") : (rvol_basis_txt + " " + str.tostring(htf_rvol, "#.##") + "×" + (rvol_lookback2 ? " (each vs " : " (vs ") + str.tostring(vol_len) + "-bar average)" + (use_rvol ? (". Needs " + str.tostring(rvol_thresh, "#.#") + "×") : ". Filter off"))
     string terms_txt = "FVG = 3-candle gap; RVOL = volume vs average; ATR = recent movement; 1R = entry-to-stop; TP1 = reference, TP2 = main.\nCalculations use standard OHLC, even on Heikin Ashi charts."
 
-    table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
-    table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
+    string last_signal_txt = na(last_candidate_time) ? last_candidate_note : last_candidate_note + " · Chart bar opened " + str.format_time(last_candidate_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
+    string guided_next_txt = ""
+    if state == 0
+        if na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
+            guided_next_txt := "Wait for enough confirmed signal candles."
+        else if use_rvol and not htf_vol_ok and fail_closed_vol
+            guided_next_txt := "Volume is unavailable. The volume filter blocks new setups."
+        else if use_rvol and htf_vol_ok and htf_rvol < rvol_thresh
+            guided_next_txt := "Volume is below the required level. Wait for the next confirmed signal candle."
+        else if not na(last_candidate_time) and last_candidate_time == time and last_candidate_note == "Skipped on the model exit bar"
+            guided_next_txt := "A signal was skipped on the model exit bar. Wait for a new confirmed signal."
+        else if not ((htf_bull_gap_atr >= fvg_min_atr and htf_bull_middle_dir) or (htf_bear_gap_atr >= fvg_min_atr and htf_bear_middle_dir))
+            guided_next_txt := "Wait for a three-candle gap that meets the size and direction rules."
+        else
+            guided_next_txt := "The last signal candle met the gap checks. Wait for a new confirmed signal candle."
+    else if state == 1
+        string cancel_levels = " Before fill, cancel levels are " + str.tostring(inv_sl_px, format.mintick) + " and " + str.tostring(inv_tp_px, format.mintick) + "."
+        if entry_mode == "Passive Limit (Recommended)"
+            guided_next_txt := "Wait for price to reach the entry level. " + str.tostring(math.max(0, mit_bars - htf_bars_waiting)) + " signal bars remain." + cancel_levels
+        else if reclaim_armed
+            guided_next_txt := "The entry was touched. Wait for the next chart bar to open inside the allowed range." + cancel_levels
+        else
+            guided_next_txt := "Wait for a touch and a close back toward the setup direction." + cancel_levels
+    else
+        guided_next_txt := "The model is watching the stop and main target. No order was placed."
 
-    table.cell(tab, 0, 1, "What is happening?", bgcolor=state_bg, text_color=color.white)
-    table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
+    if dashboard_detail == "Guided"
+        table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 0, 1, "Current state", bgcolor=state_bg, text_color=color.white)
+        table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
+        table.cell(tab, 0, 2, "What to watch", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 2, guided_next_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 3, entry_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 3, state == 0 ? "—" : entry_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 4, stop_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 4, state == 0 ? "—" : stop_txt, bgcolor=color.black, text_color=color.red)
+        table.cell(tab, 0, 5, "Targets (reference / main)", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 5, state == 0 ? "—" : target_txt, bgcolor=color.black, text_color=color.teal)
+        table.cell(tab, 0, 6, "Risk / size estimate", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 6, state == 0 ? "No size estimate until a setup is active." : size_risk_txt, bgcolor=color.black, text_color=color.yellow)
+        table.cell(tab, 0, 7, "Last qualifying signal", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 7, last_signal_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 8, "Model only", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 8, "Chart estimates only. Alerts do not place orders.", bgcolor=color.black, text_color=color.silver)
+    else
+        table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
 
-    table.cell(tab, 0, 2, "Next condition", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 2, next_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 1, "What is happening?", bgcolor=state_bg, text_color=color.white)
+        table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
 
-    table.cell(tab, 0, 3, entry_label, bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 3, entry_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 2, "Next condition", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 2, next_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 4, stop_label, bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 4, stop_txt, bgcolor=color.black, text_color=color.red)
+        table.cell(tab, 0, 3, entry_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 3, entry_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 5, "Targets (reference / main)", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 5, target_txt, bgcolor=color.black, text_color=color.teal)
+        table.cell(tab, 0, 4, stop_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 4, stop_txt, bgcolor=color.black, text_color=color.red)
 
-    table.cell(tab, 0, 6, "Stop distance", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 6, stop_dist_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 5, "Targets (reference / main)", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 5, target_txt, bgcolor=color.black, text_color=color.teal)
 
-    table.cell(tab, 0, 7, "Risk / size estimate", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 7, size_risk_txt, bgcolor=color.black, text_color=color.yellow)
+        table.cell(tab, 0, 6, "Stop distance", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 6, stop_dist_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 8, f_timeframe_label(signal_tf) + " volume check", bgcolor=vol_bg, text_color=color.white)
-    table.cell(tab, 1, 8, vol_txt, bgcolor=vol_bg, text_color=color.white)
+        table.cell(tab, 0, 7, "Risk / size estimate", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 7, size_risk_txt, bgcolor=color.black, text_color=color.yellow)
 
-    table.cell(tab, 0, 9, "Terms & price basis", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 9, terms_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 8, f_timeframe_label(signal_tf) + " volume check", bgcolor=vol_bg, text_color=color.white)
+        table.cell(tab, 1, 8, vol_txt, bgcolor=vol_bg, text_color=color.white)
 
-    table.cell(tab, 0, 10, "Alerts", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 10, "Messages only. An alert does not place an order.", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 9, "Terms & price basis", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 9, terms_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 11, "Evidence status", bgcolor=color.black, text_color=color.silver)
-    table.cell(tab, 1, 11, "Historical simulation only; Pine/Python parity and live results unverified.", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 10, "Alerts", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 10, "Messages only. An alert does not place an order.", bgcolor=color.black, text_color=color.white)
 
+        table.cell(tab, 0, 11, "Evidence status", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 1, 11, "Historical simulation only; Pine/Python parity and live results unverified.", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 12, "Last qualifying signal", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 12, last_signal_txt, bgcolor=color.black, text_color=color.silver)
+
 // ==========================================
 // --- F. BAR-CONFIRMED ALERTS
 // ==========================================
```


## Beginner chart walkthrough — local teaching artifact

The Codex workspace now contains `outputs/qss_fvg_beginner_walkthrough.html`, a standalone interactive walkthrough of the C2a indicator's default passive-limit model. Its full path is `/Users/jayshields/Documents/Codex/2026-12-17/tubealfred-plugin-app-6a9c3aa2320c81918c620f6f8b29aeca-openai-curated/outputs/qss_fvg_beginner_walkthrough.html`. Open it locally in a browser. The HTML remains a local deliverable and is not committed here.

The example uses three completed hourly candles with OHLC values 99/100/98.5/99.5, 99.5/105/99/104, and 103/106/102/104.5. The bullish gap is 100–102. Assume an hourly ATR of 4 and usable RVOL of 1.6× from prior history. The middle candle closes above its open, the 2-point gap exceeds 0.3 ATR, and the volume condition passes. At default depth the planned entry is 102. The structural anchor is 99 minus 0.2 × 4, or 98.2. The 3.8-point distance is within the default ATR bounds. TP1 is 107.7 and TP2 is 111.5. Before a fill, the lower cancellation edge is 100 and the extension threshold is 104.5 + 2.5 × (104.5 − 98.2), or 120.25.

The walkthrough arms on a completed 5-minute bar, then offers a later entry touch, a stop, a TP1 reference followed by TP2, or a gap opening below the cancellation edge. TP1 is a visual reference. Bar prices cannot establish actual fills or intrabar ordering. The walkthrough is synthetic, uses no market data, and provides no evidence of profitability or beginner comprehension. The local Pine dashboard draft remains uncompiled and unchanged in this step. The next useful validation is an approved unsaved TradingView compile and order-free replay of C2a, followed by a first-use comprehension session with novice participants. Approval for the C2a TradingView upload remains pending.

## Zone retest guided study — local review draft

A separate indicator draft now explains the user's preferred zone-retest patterns. The source and guide below allow another chat to reconstruct the local files. The repository's strategy remains unchanged. The local copies are `outputs/qss_zone_retest_guided_draft.pine` and `outputs/README_qss_zone_retest_guided_draft.md` under the Codex workspace at `/Users/jayshields/Documents/Codex/2026-12-17/tubealfred-plugin-app-6a9c3aa2320c81918c620f6f8b29aeca-openai-curated`.

The study shows confirmed pivot bands, pending frozen retest bands, closed-bar rejection and retest candidates, and a guided panel with the last candidate, preview levels, transition history and elapsed retest bars. It pauses candidates on synthetic-price charts. It has no position state or order simulation. Its candidate and pending-state history can diverge from the strategy when the latter is occupied. Compilation, replay, chart fit, parity and novice comprehension remain unverified. The next gate is an unsaved compile and order-free replay with permission for this new draft, then a comparison that accounts for position state.

### Reconstruct qss_zone_retest_guided_draft.pine

```pine
//@version=6
indicator("QSS Zone Retest [Guided Study Draft]", shorttitle="QSS Zone", overlay=true)

// Educational candidate study. This script does not submit or simulate orders.
// Derived from zone_retest_module.pine, blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0.
// See README_qss_zone_retest_guided_draft.md for differences and limitations.

string zoneTf = input.timeframe("240", "Zone source timeframe", group="Zones")
int pivotLeft = input.int(3, "Pivot bars left", minval=1, group="Zones")
int pivotRight = input.int(3, "Pivot confirmation bars right", minval=1, group="Zones", tooltip="A pivot becomes known only after these source bars close.")
int atrLength = input.int(14, "ATR length", minval=1, group="Zones")
float zoneAtrWidth = input.float(0.20, "Zone half-width (source ATR)", minval=0.01, step=0.01, group="Zones")
int retestBars = input.int(20, "Maximum chart bars to wait", minval=1, group="Patterns")
int stopLookback = input.int(5, "Stop swing lookback", minval=1, group="Preview levels")
float stopAtrPad = input.float(0.10, "Stop padding (chart ATR)", minval=0.0, step=0.01, group="Preview levels")
float targetR = input.float(2.0, "Target multiple of stop distance", minval=0.25, step=0.25, group="Preview levels")
bool useRejections = input.bool(true, "Enable zone rejection candidates", group="Patterns")
bool useBreakRetest = input.bool(true, "Enable break and retest candidates", group="Patterns")
bool showZones = input.bool(true, "Show zone bands", group="Display")
bool showMarkers = input.bool(true, "Show candidate markers", group="Display")
bool showPanel = input.bool(true, "Show guided panel", group="Display")

// Each pivot's band uses the ATR from its own pivot bar. The one-bar offset
// exposes completed source-timeframe values when used with lookahead_on.
f_latestLevels() =>
    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
    float srcAtr = ta.atr(atrLength)
    float hi = ta.valuewhen(not na(ph), ph, 0)
    float lo = ta.valuewhen(not na(pl), pl, 0)
    float hiAtr = ta.valuewhen(not na(ph), srcAtr[pivotRight], 0)
    float loAtr = ta.valuewhen(not na(pl), srcAtr[pivotRight], 0)
    int hiTime = ta.valuewhen(not na(ph), time[pivotRight], 0)
    int loTime = ta.valuewhen(not na(pl), time[pivotRight], 0)
    [hi[1], hiAtr[1], hiTime[1], lo[1], loAtr[1], loTime[1]]

[swingHigh, swingHighAtr, swingHighTime, swingLow, swingLowAtr, swingLowTime] = request.security(
     syminfo.tickerid, zoneTf, f_latestLevels(),
     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

if timeframe.in_seconds() >= timeframe.in_seconds(zoneTf)
    runtime.error("Choose a zone source timeframe higher than the chart timeframe.")

// The guided study pauses candidates on synthetic-price charts.
bool usableChart = chart.is_standard
float resistanceTop = swingHigh + swingHighAtr * zoneAtrWidth
float resistanceBottom = swingHigh - swingHighAtr * zoneAtrWidth
float supportTop = swingLow + swingLowAtr * zoneAtrWidth
float supportBottom = swingLow - swingLowAtr * zoneAtrWidth
bool newResistance = not na(swingHighTime) and (na(swingHighTime[1]) or swingHighTime != swingHighTime[1])
bool newSupport = not na(swingLowTime) and (na(swingLowTime[1]) or swingLowTime != swingLowTime[1])
float chartAtr = ta.atr(atrLength)

bool inSupport = not na(supportBottom) and low <= supportTop and high >= supportBottom
bool inResistance = not na(resistanceBottom) and high >= resistanceBottom and low <= resistanceTop
bool bullRejection = usableChart and barstate.isconfirmed and useRejections and inSupport and close > supportTop and close > open
bool bearRejection = usableChart and barstate.isconfirmed and useRejections and inResistance and close < resistanceBottom and close < open

var bool waitLong = false
var bool waitShort = false
var int longBreakBar = na
var int shortBreakBar = na
var float flippedSupportBottom = na
var float flippedSupportTop = na
var float flippedResistanceBottom = na
var float flippedResistanceTop = na
var string lastTransition = "None recorded"
var string transitionTime = ""
var int lastClosedIndex = na
string transition = ""
bool retestEnded = false

bool breakUp = usableChart and barstate.isconfirmed and useBreakRetest and not newResistance and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop
bool breakDown = usableChart and barstate.isconfirmed and useBreakRetest and not newSupport and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom

if usableChart and barstate.isconfirmed
    if breakUp
        waitLong := true
        longBreakBar := bar_index
        flippedSupportBottom := resistanceBottom
        flippedSupportTop := resistanceTop
        waitShort := false
        transition := "Long break armed a retest"
    if breakDown
        waitShort := true
        shortBreakBar := bar_index
        flippedResistanceBottom := supportBottom
        flippedResistanceTop := supportTop
        waitLong := false
        transition := "Short break armed a retest"
    if waitLong and (bar_index - longBreakBar > retestBars or close < flippedSupportBottom)
        transition := bar_index - longBreakBar > retestBars ? "Long retest expired" : "Long retest cancelled below band"
        retestEnded := true
        waitLong := false
    if waitShort and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
        transition := bar_index - shortBreakBar > retestBars ? "Short retest expired" : "Short retest cancelled above band"
        retestEnded := true
        waitShort := false

bool longTouch = waitLong and bar_index > longBreakBar and low <= flippedSupportTop and high >= flippedSupportBottom
bool shortTouch = waitShort and bar_index > shortBreakBar and high >= flippedResistanceBottom and low <= flippedResistanceTop
bool bullRetest = usableChart and barstate.isconfirmed and useBreakRetest and longTouch and close > flippedSupportTop and close > open
bool bearRetest = usableChart and barstate.isconfirmed and useBreakRetest and shortTouch and close < flippedResistanceBottom and close < open
bool longPattern = bullRejection or bullRetest
bool shortPattern = bearRejection or bearRetest

// These are previews based on the signal close. Position size and actual
// execution are outside this study. No position-availability check is made.
float longStop = ta.lowest(low, stopLookback) - chartAtr * stopAtrPad
float shortStop = ta.highest(high, stopLookback) + chartAtr * stopAtrPad
float longRisk = close - longStop
float shortRisk = shortStop - close
bool longCandidate = longPattern and not shortPattern and not na(longRisk) and longRisk > syminfo.mintick
bool shortCandidate = shortPattern and not longPattern and not na(shortRisk) and shortRisk > syminfo.mintick
bool conflict = longPattern and shortPattern

var string lastKind = "None recorded"
var string lastTime = ""
var float lastEntry = na
var float lastStop = na
var float lastTarget = na
var string currentState = "Waiting for a confirmed chart bar"
var string nextCondition = ""

if usableChart and barstate.isconfirmed
    if longCandidate
        lastKind := bullRetest ? "Long break retest" : "Long zone rejection"
        lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
        lastEntry := close
        lastStop := longStop
        lastTarget := close + longRisk * targetR
        waitLong := false
        transition := "Long candidate recorded"
    if shortCandidate
        lastKind := bearRetest ? "Short break retest" : "Short zone rejection"
        lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
        lastEntry := close
        lastStop := shortStop
        lastTarget := close - shortRisk * targetR
        waitShort := false
        transition := "Short candidate recorded"
    if longCandidate or shortCandidate
        currentState := "Candidate on last closed bar"
        nextCondition := "Review the preview levels and pattern. No order was placed."
    else if conflict
        currentState := "Both directions detected"
        nextCondition := "No candidate recorded on this bar."
    else if longPattern or shortPattern
        currentState := "Pattern without usable stop distance"
        nextCondition := "No candidate recorded on this bar."
    else if retestEnded
        currentState := "Retest ended without a candidate"
        nextCondition := transition + ". A new break can start another retest."
    else if waitLong
        currentState := "Waiting for long retest"
        nextCondition := "A later bar must touch the frozen band and close above it."
    else if waitShort
        currentState := "Waiting for short retest"
        nextCondition := "A later bar must touch the frozen band and close below it."
    else if na(supportBottom) and na(resistanceTop)
        currentState := "Waiting for confirmed zones"
        nextCondition := "Pivots need source bars on both sides to confirm."
    else
        currentState := "No pending retest"
        nextCondition := "Watch for a zone rejection or a close through a zone."
    lastClosedIndex := bar_index
    if transition != ""
        lastTransition := transition
        transitionTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)

color resistanceColor = color.rgb(225, 95, 95)
color supportColor = color.rgb(55, 170, 120)
color pendingColor = color.rgb(55, 155, 205)
bool drawBands = showZones and usableChart
resTopPlot = plot(drawBands ? resistanceTop : na, "Resistance top", color=color.new(resistanceColor, 20), style=plot.style_linebr)
resBottomPlot = plot(drawBands ? resistanceBottom : na, "Resistance bottom", color=color.new(resistanceColor, 20), style=plot.style_linebr)
supTopPlot = plot(drawBands ? supportTop : na, "Support top", color=color.new(supportColor, 20), style=plot.style_linebr)
supBottomPlot = plot(drawBands ? supportBottom : na, "Support bottom", color=color.new(supportColor, 20), style=plot.style_linebr)
fill(resTopPlot, resBottomPlot, color=color.new(resistanceColor, 88), title="Resistance band")
fill(supTopPlot, supBottomPlot, color=color.new(supportColor, 88), title="Support band")
plot(drawBands and waitLong ? flippedSupportTop : na, "Pending long band top", color=pendingColor, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitLong ? flippedSupportBottom : na, "Pending long band bottom", color=pendingColor, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitShort ? flippedResistanceTop : na, "Pending short band top", color=color.orange, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitShort ? flippedResistanceBottom : na, "Pending short band bottom", color=color.orange, linewidth=2, style=plot.style_linebr)

plotshape(showMarkers and longCandidate and bullRetest, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=pendingColor, size=size.tiny, text="RT+")
plotshape(showMarkers and shortCandidate and bearRetest, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="RT-")
plotshape(showMarkers and longCandidate and not bullRetest, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=supportColor, size=size.tiny, text="ZR+")
plotshape(showMarkers and shortCandidate and not bearRetest, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=resistanceColor, size=size.tiny, text="ZR-")

f_price(float value) =>
    na(value) ? "—" : str.tostring(value, format.mintick)

// Compare the last closed chart price with bands from that same bar.
f_bandPosition(float price, float bottom, float top, string name) =>
    na(price) or na(bottom) or na(top) ? name + " unavailable" : (price > top ? "above " : price < bottom ? "below " : "inside ") + name

float guideClose = barstate.isconfirmed ? close : close[1]
float guideSupportBottom = barstate.isconfirmed ? supportBottom : supportBottom[1]
float guideSupportTop = barstate.isconfirmed ? supportTop : supportTop[1]
float guideResistanceBottom = barstate.isconfirmed ? resistanceBottom : resistanceBottom[1]
float guideResistanceTop = barstate.isconfirmed ? resistanceTop : resistanceTop[1]

var table panel = table.new(position.top_right, 2, 10, border_width=1, border_color=color.new(color.gray, 55))
if barstate.islast
    if showPanel
        color labelBg = color.rgb(34, 43, 55)
        color valueBg = color.rgb(19, 27, 37)
        string stateText = usableChart ? currentState : "Paused on synthetic-price chart"
        string nextText = usableChart ? nextCondition : "Switch to regular candles to review candidates."
        string bandText = waitLong ? f_price(flippedSupportBottom) + "–" + f_price(flippedSupportTop) : waitShort ? f_price(flippedResistanceBottom) + "–" + f_price(flippedResistanceTop) : "No pending retest band"
        if waitLong or waitShort
            int breakIndex = waitLong ? longBreakBar : shortBreakBar
            bandText += " · " + str.tostring(lastClosedIndex - breakIndex) + "/" + str.tostring(retestBars) + " bars"
        string lastText = lastKind + (lastTime == "" ? "" : " · " + lastTime + " " + syminfo.timezone)
        string transitionText = lastTransition + (transitionTime == "" ? "" : " · " + transitionTime + " " + syminfo.timezone)
        string levelsText = na(lastEntry) ? "No preview yet" : "Entry " + f_price(lastEntry) + " / stop " + f_price(lastStop) + " / target " + f_price(lastTarget)
        string contextText = not usableChart ? "Paused on synthetic-price chart" : "Close " + f_price(guideClose) + " · " + f_bandPosition(guideClose, guideSupportBottom, guideSupportTop, "support pivot") + " · " + f_bandPosition(guideClose, guideResistanceBottom, guideResistanceTop, "resistance pivot")
        table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 0, "Study draft · " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 1, stateText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 2, "What to watch", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 2, nextText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 3, "Pending band", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 3, bandText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 4, "Last candidate", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 4, lastText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 5, "Last preview", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 5, levelsText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 6, "Last transition", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 6, transitionText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 7, "Close vs pivot bands", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 7, contextText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 8, "Markers", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 8, "ZR = rejection · RT = break retest · + long / − short", bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 9, "Study only", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 9, "No orders. Preview uses the candidate close.", bgcolor=valueBg, text_color=color.silver)
    else
        table.clear(panel, 0, 0, 1, 9)

alertcondition(longCandidate, "Long zone candidate", "QSS Zone Guide: long candidate on a closed chart bar. Study only.")
alertcondition(shortCandidate, "Short zone candidate", "QSS Zone Guide: short candidate on a closed chart bar. Study only.")
```

### Reconstruct README_qss_zone_retest_guided_draft.md

````markdown
# QSS Zone Retest Guided Study — rough draft

## What this is

`qss_zone_retest_guided_draft.pine` is a separate visual study for learning the zone-retest idea. It draws the latest confirmed higher-timeframe support and resistance bands, marks candidate patterns, and explains the last closed chart bar in a guided panel. It never places orders or simulates a position. The original `zone_retest_module.pine` strategy remains unchanged.

The study is derived from the repository's `zone_retest_module.pine` at blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0`. It is a review draft. It has not been compiled or replayed in TradingView, and no profitability or beginner-comprehension claim has been established.

For a step-by-step example from the original strategy's temporary replay, open the [beginner chart walkthrough](qss_zone_retest_beginner_walkthrough.html). It uses the replay's illustrative 15-minute zone settings.

## First look

1. Open a regular, time-based candlestick chart. The original concept was designed for a 5-minute chart with 4-hour zones. Choose the exact symbol and feed you intend to inspect.
2. Paste the draft into an unsaved Pine Editor and add it to the chart if you choose to review it. Keep the default inputs for the first walkthrough.
3. Read **Last closed bar** and **What to watch** in the upper-right panel. An empty or inactive state is normal. The study waits for confirmed pivots and chart-bar closes.
4. Find a shaded support or resistance band. The latest band of each type is shown. A band can be replaced when a newer pivot is confirmed.
5. Look for `ZR+`, `ZR-`, `RT+`, or `RT-`. The sign describes the candidate direction. The letters describe the pattern. A marker is a candidate at a completed bar, with no order or fill implied.
6. Read **Last candidate**, **Last preview**, and **Last transition** as historical information. Timestamps use the chart bar's opening time in the exchange time zone. The preview uses the candidate bar's close and can remain visible after the state changes.

This is a learning and research tool. Prices can gap, costs can matter, and a broker's execution can differ from the preview. Avoid treating a marker, target, or alert as an instruction to trade.

## How the zones work

The default source is 4 hours. A swing high needs three source bars on each side and a swing low uses the same rule. A pivot is only known after its right-side bars close. The source request uses the previous completed source-bar values with `lookahead_on`, following TradingView's documented higher-timeframe pattern. The draft still needs compilation and replay confirmation on the intended chart.

Each band's half-width is 0.2 times the source ATR on the pivot bar by default. The center and width stay fixed until a newer pivot of that type replaces them. The display shows one latest support and one latest resistance band. It can miss other meaningful levels. ATR is a measure of recent price movement and depends on the chosen source and length.

The pending retest band is a frozen copy of the broken band. A newer pivot can change the current band while the pending copy stays in place. A replacement pivot by itself does not count as a price break.

## Two different patterns

**Zone rejection** means a chart bar overlaps a band and closes outside it in the expected direction. A long candidate requires overlap with support, a close above its top and a close above the bar's open. A short candidate uses resistance, a close below its bottom and a close below the open.

**Break and retest** starts with a close across the far edge of a stable band. For a long setup, the close moves above resistance while the previous close was at or below its top. For a short setup, the close moves below support while the previous close was at or above its bottom. The break bar cannot also be the retest.

A later bar must overlap the frozen band and close back on the breakout side with a candle body in that direction. The pending setup expires when the age exceeds the maximum number of chart bars. A close through the opposite edge cancels it sooner. With the default of 20, a retest at age 20 can still qualify and one at age 21 cannot. A new opposite break clears the other pending direction.

If both long and short patterns qualify on one bar, the study records no candidate. A candidate also needs a positive preview stop distance greater than one minimum price tick. When a rejection and a retest qualify in the same direction, the retest label takes precedence.

## A numerical example

Assume a confirmed resistance pivot is 100 and its source ATR is 10. At the default 0.2 width, its band runs from 98 to 102. Suppose a chart bar closes at 101, then the next bar closes at 103. This can arm a long break-retest setup when the band is stable.

On a later bar, an open of 102.5, high of 104, low of 101 and close of 103.5 overlap the frozen band and close above it with a positive candle body. This can be an `RT+` candidate. A close below 98 would cancel the pending setup. Assume the five-bar low is 98 and chart ATR is 2. The default stop preview is 98 minus 0.1 times 2, or 97.8. The distance from the candidate close is 5.7. With the default 2R multiple, the target preview is 114.9.

These numbers are invented for explanation. They do not describe a historical trade, an executable price, or an expected return.

## What the panel means

| Panel item | Meaning |
| --- | --- |
| Last closed bar | The most recent confirmed chart-bar state. The open bar can still change. |
| What to watch | The next condition required by the study's current state. |
| Pending band | The frozen band used for a pending retest, if one exists. |
| Last transition | The most recent break, candidate, cancellation or expiry and its chart-bar time. The pending band also shows elapsed chart bars against the allowed maximum. |
| Close vs pivot bands | Compares the last confirmed chart close with each latest pivot band. Above and below use the band edges. A close on an edge counts as inside. A missing pivot is shown as unavailable. |
| Last candidate | The most recent accepted pattern candidate in the loaded history. It can be old. |
| Last preview | Entry at the candidate close, a swing-based stop and a target at the configured multiple of that distance. |

The preview stop uses the lowest low or highest high over the configured chart-bar lookback, padded by chart ATR. The target is projected from the candidate close. A preview is not a position, a broker fill or a guarantee that a stop will limit loss.

The close comparison uses the bands from the same closed chart bar. On an open bar it continues to show the previous close. The support and resistance names identify the pivot that created each band. Price can move through a band, and its name alone does not establish how it will behave next.

## Differences from the original strategy

- The original is a strategy with simulated orders, a flat-position check and close-processing settings. This study uses `indicator()` and has no position state or order simulation.
- The study can mark a candidate while the strategy has an open position. Its pending state can therefore diverge from the strategy after a candidate. The study clears a pending direction on an eligible same-direction candidate, including a rejection. The strategy clears it after an accepted entry while flat.
- The study pauses candidate detection on synthetic-price charts and uses confirmed chart bars. The original source does not contain that same chart-type restriction. Use regular candles for comparison.
- Panel, band and marker visibility are display controls. Enabling or disabling rejection and break-retest patterns changes the candidate logic. Alerts are optional messages for confirmed candidates and do not place orders.
- The study does not estimate costs, position size, realized fills, exits, performance or strategy acceptance. The preview is informational.

## Review still needed

Compile the draft in an unsaved TradingView editor and inspect the panel on the intended chart. Check a confirmed pivot, a stable-band break, a later retest, a cancellation, an expiry and an overlapping rejection. Confirm that open-bar movement does not create a candidate before the close. Compare candidate timestamps with the original strategy on identical bars while separately accounting for position availability and differing pending-state transitions.

Then ask novice participants to explain a shaded band, a pending retest and a historical preview without prompting. Record misunderstandings and revise the panel accordingly. Strategy parity, cost-aware research and forward observation remain separate work. No compilation, replay, participant study or performance test was run for this draft.

TradingView references include [higher-timeframe data requests](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/), [chart information](https://www.tradingview.com/pine-script-docs/concepts/chart-information/) and [tables](https://www.tradingview.com/pine-script-docs/concepts/tables/).
````


## Zone-retest evidence — published FX levels versus mechanical pivots

Carol Osler's [New York Fed Economic Policy Review study](https://www.newyorkfed.org/research/epr/00v06n2/0007osle.html) examined support and resistance levels published by six FX firms from January 1996 through March 1998. The study used one-minute indicative quotes for the German mark, Japanese yen and British pound against the US dollar. In [the full article](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf), average bounce frequency was 60.8% at published levels versus 56.2% at arbitrary levels. Published levels had higher average bounce frequency in all 16 firm-currency pairs, with the author's significance test below 5% for all but three pairs. These are the author's sample-specific definitions and comparisons. The paper explicitly leaves consistent trading profitability and behavior after decisive breaks for further research.

Osler's [2003 Journal of Finance paper](https://ideas.repec.org/a/bla/jfinan/v58y2003i5p1791-1819.html) examines individual currency orders from one bank. It reports clustering of take-profit orders at round numbers and stop-loss orders just beyond round numbers, offered as a possible explanation for reversals at and acceleration beyond levels. The [article text](https://repec.udesa.edu.ar/pub/Finanzas/Journals/Journal%20of%20Finance/58/5/3648174.pdf) describes the data source. These observations do not establish profitability for QSS, a mechanical pivot zone, a break-and-retest entry or today's 5-minute gold/index feeds.

Design consequence. Keep rejection and break-retest as distinct hypotheses. Compare each with a matched arbitrary-level or shifted-level baseline using the same market, time windows, entry/exit rules, cost assumptions and exposure. Fix the zone-generation and expiry rules before the holdout, retain every tried variant, and report trade counts and uncertainty. Check a simple breakout-without-retest baseline separately. A bounce-rate difference alone cannot justify a trade or demonstrate net expectancy. The guided draft explains states and does not alter strategy logic or establish a trading edge.


## Paired zone strategy draft and original-script replay

The local `outputs/qss_zone_retest_strategy_draft.pine` pairs with `outputs/qss_zone_retest_guided_draft.pine`. Its source is generated from the guided study and adds TradingView emulator order requests, an open-position bracket display, and request/position explanations. The full source, guide and generator follow for reconstruction. Neither new draft has been compiled or replayed in TradingView. The original repository strategy is unchanged.

The paired scripts use the same candidate rules in source. Both clear a pending direction on an eligible candidate, including one skipped by the strategy while already in a position. The original strategy clears it only after an accepted entry while flat. This can change later opportunities. The strategy requests a close-processed market entry with a bracket based on the candidate close. Its illustrative defaults are one fixed unit, 0.05% commission per side and one tick of slippage. They require instrument-specific review. The open bracket is stored separately from the last candidate preview.

### Order-free replay of the original strategy

With the user's prior approval, the temporary OANDA:XAUUSD 5-minute Bar Replay was inspected using the existing `zone_retest_module.pine` (repository blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0`). For this illustrative check only, the zone source was changed to 15 minutes, pivot left/right to 1/1, stop lookback to 1 and stop padding to 0. The other inputs were unchanged. No Paper Trading or broker orders were placed, and the temporary inputs were restored to 4 hours, 3/3, lookback 5 and padding 0.1. Nothing was saved or published.

On the chart's displayed Friday December 11, 2026 window, the frozen pending long band was 3,704.816–3,709.614. At the displayed 4:45 PM bar, the data window showed O 3,711.730, H 3,711.840, L 3,707.555, C 3,708.890 and the waiting band. At 4:50 PM it showed O 3,708.920, H 3,711.705, L 3,707.190, C 3,711.365, `Bullish break retest = 1`, and no pending long band. The marker and emulator's break-retest entry were visible. Times are the chart's displayed bar times. This is one observed sequence with altered settings, with no inference about returns or live fills.

A separate review of the visible sample used the rendered data window with stop lookback 1 and zero padding. Among 139 distinct displayed bar/time and OHLC combinations, 19 had a rejection or retest flag. The smallest observed close-to-swing distance was 1.665 price units. No flagged sample had a distance at or below 0.001, the displayed price increment. The exact `syminfo.mintick` value was not independently verified, and the minimum-tick rejection branch was not exercised. This sample is partial and does not establish behavior on other data or settings.

### Reconstruct qss_zone_retest_strategy_draft.pine

```pine
//@version=6
strategy("QSS Zone Retest [Strategy Draft]", shorttitle="Zone BT", overlay=true,
     initial_capital=10000, default_qty_type=strategy.fixed, default_qty_value=1,
     commission_type=strategy.commission.percent, commission_value=0.05, slippage=1,
     margin_long=100, margin_short=100, pyramiding=0, calc_on_every_tick=false,
     calc_on_order_fills=false, process_orders_on_close=true, fill_orders_on_standard_ohlc=true)

// Simulation draft paired with qss_zone_retest_guided_draft.pine.
// Orders are handled by TradingView's strategy emulator.
// See README_qss_zone_retest_strategy_draft.md for assumptions and limits.

string zoneTf = input.timeframe("240", "Zone source timeframe", group="Zones")
int pivotLeft = input.int(3, "Pivot bars left", minval=1, group="Zones")
int pivotRight = input.int(3, "Pivot confirmation bars right", minval=1, group="Zones", tooltip="A pivot becomes known only after these source bars close.")
int atrLength = input.int(14, "ATR length", minval=1, group="Zones")
float zoneAtrWidth = input.float(0.20, "Zone half-width (source ATR)", minval=0.01, step=0.01, group="Zones")
int retestBars = input.int(20, "Maximum chart bars to wait", minval=1, group="Patterns")
int stopLookback = input.int(5, "Stop swing lookback", minval=1, group="Preview levels")
float stopAtrPad = input.float(0.10, "Stop padding (chart ATR)", minval=0.0, step=0.01, group="Preview levels")
float targetR = input.float(2.0, "Target multiple of stop distance", minval=0.25, step=0.25, group="Preview levels")
bool useRejections = input.bool(true, "Enable zone rejection candidates", group="Patterns")
bool useBreakRetest = input.bool(true, "Enable break and retest candidates", group="Patterns")
bool showZones = input.bool(true, "Show zone bands", group="Display")
bool showMarkers = input.bool(true, "Show candidate markers", group="Display")
bool showPanel = input.bool(true, "Show guided panel", group="Display")
bool showBracket = input.bool(true, "Show open simulated bracket", group="Display")

// Each pivot's band uses the ATR from its own pivot bar. The one-bar offset
// exposes completed source-timeframe values when used with lookahead_on.
f_latestLevels() =>
    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
    float srcAtr = ta.atr(atrLength)
    float hi = ta.valuewhen(not na(ph), ph, 0)
    float lo = ta.valuewhen(not na(pl), pl, 0)
    float hiAtr = ta.valuewhen(not na(ph), srcAtr[pivotRight], 0)
    float loAtr = ta.valuewhen(not na(pl), srcAtr[pivotRight], 0)
    int hiTime = ta.valuewhen(not na(ph), time[pivotRight], 0)
    int loTime = ta.valuewhen(not na(pl), time[pivotRight], 0)
    [hi[1], hiAtr[1], hiTime[1], lo[1], loAtr[1], loTime[1]]

[swingHigh, swingHighAtr, swingHighTime, swingLow, swingLowAtr, swingLowTime] = request.security(
     syminfo.tickerid, zoneTf, f_latestLevels(),
     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

if timeframe.in_seconds() >= timeframe.in_seconds(zoneTf)
    runtime.error("Choose a zone source timeframe higher than the chart timeframe.")

// The guided study pauses candidates on synthetic-price charts.
bool usableChart = chart.is_standard
float resistanceTop = swingHigh + swingHighAtr * zoneAtrWidth
float resistanceBottom = swingHigh - swingHighAtr * zoneAtrWidth
float supportTop = swingLow + swingLowAtr * zoneAtrWidth
float supportBottom = swingLow - swingLowAtr * zoneAtrWidth
bool newResistance = not na(swingHighTime) and (na(swingHighTime[1]) or swingHighTime != swingHighTime[1])
bool newSupport = not na(swingLowTime) and (na(swingLowTime[1]) or swingLowTime != swingLowTime[1])
float chartAtr = ta.atr(atrLength)

bool inSupport = not na(supportBottom) and low <= supportTop and high >= supportBottom
bool inResistance = not na(resistanceBottom) and high >= resistanceBottom and low <= resistanceTop
bool bullRejection = usableChart and barstate.isconfirmed and useRejections and inSupport and close > supportTop and close > open
bool bearRejection = usableChart and barstate.isconfirmed and useRejections and inResistance and close < resistanceBottom and close < open

var bool waitLong = false
var bool waitShort = false
var int longBreakBar = na
var int shortBreakBar = na
var float flippedSupportBottom = na
var float flippedSupportTop = na
var float flippedResistanceBottom = na
var float flippedResistanceTop = na
var string lastTransition = "None recorded"
var string transitionTime = ""
var int lastClosedIndex = na
string transition = ""
bool retestEnded = false

bool breakUp = usableChart and barstate.isconfirmed and useBreakRetest and not newResistance and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop
bool breakDown = usableChart and barstate.isconfirmed and useBreakRetest and not newSupport and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom

if usableChart and barstate.isconfirmed
    if breakUp
        waitLong := true
        longBreakBar := bar_index
        flippedSupportBottom := resistanceBottom
        flippedSupportTop := resistanceTop
        waitShort := false
        transition := "Long break armed a retest"
    if breakDown
        waitShort := true
        shortBreakBar := bar_index
        flippedResistanceBottom := supportBottom
        flippedResistanceTop := supportTop
        waitLong := false
        transition := "Short break armed a retest"
    if waitLong and (bar_index - longBreakBar > retestBars or close < flippedSupportBottom)
        transition := bar_index - longBreakBar > retestBars ? "Long retest expired" : "Long retest cancelled below band"
        retestEnded := true
        waitLong := false
    if waitShort and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
        transition := bar_index - shortBreakBar > retestBars ? "Short retest expired" : "Short retest cancelled above band"
        retestEnded := true
        waitShort := false

bool longTouch = waitLong and bar_index > longBreakBar and low <= flippedSupportTop and high >= flippedSupportBottom
bool shortTouch = waitShort and bar_index > shortBreakBar and high >= flippedResistanceBottom and low <= flippedResistanceTop
bool bullRetest = usableChart and barstate.isconfirmed and useBreakRetest and longTouch and close > flippedSupportTop and close > open
bool bearRetest = usableChart and barstate.isconfirmed and useBreakRetest and shortTouch and close < flippedResistanceBottom and close < open
bool longPattern = bullRejection or bullRetest
bool shortPattern = bearRejection or bearRetest

// Candidate previews use the signal close. Position availability affects
// the order request below, not the candidate calculation.
float longStop = ta.lowest(low, stopLookback) - chartAtr * stopAtrPad
float shortStop = ta.highest(high, stopLookback) + chartAtr * stopAtrPad
float longRisk = close - longStop
float shortRisk = shortStop - close
bool longCandidate = longPattern and not shortPattern and not na(longRisk) and longRisk > syminfo.mintick
bool shortCandidate = shortPattern and not longPattern and not na(shortRisk) and shortRisk > syminfo.mintick
bool conflict = longPattern and shortPattern

// Candidate state follows the guided study. Position availability affects
// only the order request, so both scripts retain the same candidate rules.
var string lastOrderNote = "No request recorded"
var string lastOrderTime = ""
var float requestedStop = na
var float requestedTarget = na
if longCandidate or shortCandidate
    lastOrderTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
    if strategy.position_size == 0
        if longCandidate
            requestedStop := longStop
            requestedTarget := close + longRisk * targetR
            strategy.entry("Long", strategy.long)
            strategy.exit("Long bracket", from_entry="Long", stop=requestedStop, limit=requestedTarget)
            lastOrderNote := "Long request submitted to emulator"
        else
            requestedStop := shortStop
            requestedTarget := close - shortRisk * targetR
            strategy.entry("Short", strategy.short)
            strategy.exit("Short bracket", from_entry="Short", stop=requestedStop, limit=requestedTarget)
            lastOrderNote := "Short request submitted to emulator"
    else
        lastOrderNote := "Candidate skipped while position open"

var string lastKind = "None recorded"
var string lastTime = ""
var float lastEntry = na
var float lastStop = na
var float lastTarget = na
var string currentState = "Waiting for a confirmed chart bar"
var string nextCondition = ""

if usableChart and barstate.isconfirmed
    if longCandidate
        lastKind := bullRetest ? "Long break retest" : "Long zone rejection"
        lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
        lastEntry := close
        lastStop := longStop
        lastTarget := close + longRisk * targetR
        waitLong := false
        transition := "Long candidate recorded"
    if shortCandidate
        lastKind := bearRetest ? "Short break retest" : "Short zone rejection"
        lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
        lastEntry := close
        lastStop := shortStop
        lastTarget := close - shortRisk * targetR
        waitShort := false
        transition := "Short candidate recorded"
    if longCandidate or shortCandidate
        currentState := "Candidate on last closed bar"
        nextCondition := "Review the candidate and the emulator request below."
    else if conflict
        currentState := "Both directions detected"
        nextCondition := "No candidate recorded on this bar."
    else if longPattern or shortPattern
        currentState := "Pattern without usable stop distance"
        nextCondition := "No candidate recorded on this bar."
    else if retestEnded
        currentState := "Retest ended without a candidate"
        nextCondition := transition + ". A new break can start another retest."
    else if waitLong
        currentState := "Waiting for long retest"
        nextCondition := "A later bar must touch the frozen band and close above it."
    else if waitShort
        currentState := "Waiting for short retest"
        nextCondition := "A later bar must touch the frozen band and close below it."
    else if na(supportBottom) and na(resistanceTop)
        currentState := "Waiting for confirmed zones"
        nextCondition := "Pivots need source bars on both sides to confirm."
    else
        currentState := "No pending retest"
        nextCondition := "Watch for a zone rejection or a close through a zone."
    lastClosedIndex := bar_index
    if transition != ""
        lastTransition := transition
        transitionTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)

color resistanceColor = color.rgb(225, 95, 95)
color supportColor = color.rgb(55, 170, 120)
color pendingColor = color.rgb(55, 155, 205)
bool drawBands = showZones and usableChart
resTopPlot = plot(drawBands ? resistanceTop : na, "Resistance top", color=color.new(resistanceColor, 20), style=plot.style_linebr)
resBottomPlot = plot(drawBands ? resistanceBottom : na, "Resistance bottom", color=color.new(resistanceColor, 20), style=plot.style_linebr)
supTopPlot = plot(drawBands ? supportTop : na, "Support top", color=color.new(supportColor, 20), style=plot.style_linebr)
supBottomPlot = plot(drawBands ? supportBottom : na, "Support bottom", color=color.new(supportColor, 20), style=plot.style_linebr)
fill(resTopPlot, resBottomPlot, color=color.new(resistanceColor, 88), title="Resistance band")
fill(supTopPlot, supBottomPlot, color=color.new(supportColor, 88), title="Support band")
plot(drawBands and waitLong ? flippedSupportTop : na, "Pending long band top", color=pendingColor, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitLong ? flippedSupportBottom : na, "Pending long band bottom", color=pendingColor, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitShort ? flippedResistanceTop : na, "Pending short band top", color=color.orange, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitShort ? flippedResistanceBottom : na, "Pending short band bottom", color=color.orange, linewidth=2, style=plot.style_linebr)

plotshape(showMarkers and longCandidate and bullRetest, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=pendingColor, size=size.tiny, text="RT+")
plotshape(showMarkers and shortCandidate and bearRetest, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="RT-")
plotshape(showMarkers and longCandidate and not bullRetest, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=supportColor, size=size.tiny, text="ZR+")
plotshape(showMarkers and shortCandidate and not bearRetest, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=resistanceColor, size=size.tiny, text="ZR-")

f_price(float value) =>
    na(value) ? "—" : str.tostring(value, format.mintick)

// Compare the last closed chart price with bands from that same bar.
f_bandPosition(float price, float bottom, float top, string name) =>
    na(price) or na(bottom) or na(top) ? name + " unavailable" : (price > top ? "above " : price < bottom ? "below " : "inside ") + name

float guideClose = barstate.isconfirmed ? close : close[1]
float guideSupportBottom = barstate.isconfirmed ? supportBottom : supportBottom[1]
float guideSupportTop = barstate.isconfirmed ? supportTop : supportTop[1]
float guideResistanceBottom = barstate.isconfirmed ? resistanceBottom : resistanceBottom[1]
float guideResistanceTop = barstate.isconfirmed ? resistanceTop : resistanceTop[1]

var table panel = table.new(position.top_right, 2, 13, border_width=1, border_color=color.new(color.gray, 55))
if barstate.islast
    if showPanel
        color labelBg = color.rgb(34, 43, 55)
        color valueBg = color.rgb(19, 27, 37)
        string stateText = usableChart ? currentState : "Paused on synthetic-price chart"
        string nextText = usableChart ? nextCondition : "Switch to regular candles to review candidates."
        string bandText = waitLong ? f_price(flippedSupportBottom) + "–" + f_price(flippedSupportTop) : waitShort ? f_price(flippedResistanceBottom) + "–" + f_price(flippedResistanceTop) : "No pending retest band"
        if waitLong or waitShort
            int breakIndex = waitLong ? longBreakBar : shortBreakBar
            bandText += " · " + str.tostring(lastClosedIndex - breakIndex) + "/" + str.tostring(retestBars) + " bars"
        string lastText = lastKind + (lastTime == "" ? "" : " · " + lastTime + " " + syminfo.timezone)
        string transitionText = lastTransition + (transitionTime == "" ? "" : " · " + transitionTime + " " + syminfo.timezone)
        string levelsText = na(lastEntry) ? "No preview yet" : "Entry " + f_price(lastEntry) + " / stop " + f_price(lastStop) + " / target " + f_price(lastTarget)
        string contextText = not usableChart ? "Paused on synthetic-price chart" : "Close " + f_price(guideClose) + " · " + f_bandPosition(guideClose, guideSupportBottom, guideSupportTop, "support pivot") + " · " + f_bandPosition(guideClose, guideResistanceBottom, guideResistanceTop, "resistance pivot")
        table.cell(panel, 0, 0, "QSS Zone Test", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 0, "Strategy draft · " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 1, stateText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 2, "What to watch", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 2, nextText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 3, "Pending band", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 3, bandText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 4, "Last candidate", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 4, lastText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 5, "Last preview", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 5, levelsText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 6, "Last transition", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 6, transitionText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 7, "Close vs pivot bands", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 7, contextText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 8, "Markers", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 8, "ZR = rejection · RT = break retest · + long / − short", bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 9, "Simulation only", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 9, "Check Properties for costs and size. Levels use the candidate close.", bgcolor=valueBg, text_color=color.silver)
        string requestText = lastOrderNote + (lastOrderTime == "" ? "" : " · " + lastOrderTime + " " + syminfo.timezone)
        string positionText = strategy.position_size > 0 ? "Long · " + str.tostring(strategy.position_size) : strategy.position_size < 0 ? "Short · " + str.tostring(math.abs(strategy.position_size)) : "Flat"
        table.cell(panel, 0, 10, "Last request decision", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 10, requestText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 11, "Emulator position", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 11, positionText, bgcolor=valueBg, text_color=color.white)
        string bracketText = strategy.position_size == 0 ? "No open position" : "Stop " + f_price(requestedStop) + " / target " + f_price(requestedTarget)
        table.cell(panel, 0, 12, "Open bracket", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 12, bracketText, bgcolor=valueBg, text_color=color.white)
    else
        table.clear(panel, 0, 0, 1, 12)

// These levels belong to the requested bracket for the open emulator position.
plot(showBracket and strategy.position_size != 0 ? strategy.position_avg_price : na, "Open simulated entry", color=color.aqua, linewidth=2, style=plot.style_linebr)
plot(showBracket and strategy.position_size != 0 ? requestedStop : na, "Open simulated stop", color=color.red, linewidth=2, style=plot.style_linebr)
plot(showBracket and strategy.position_size != 0 ? requestedTarget : na, "Open simulated target", color=color.green, linewidth=2, style=plot.style_linebr)
```

### Reconstruct README_qss_zone_retest_strategy_draft.md

````markdown
# QSS Zone Retest Strategy Draft

## Purpose

`qss_zone_retest_strategy_draft.pine` is a separate TradingView strategy for reviewing the guided zone study's candidates with the broker emulator. The companion is `qss_zone_retest_guided_draft.pine`. The original `zone_retest_module.pine` remains unchanged.

The strategy was generated from the guided study using `work/build_zone_strategy_draft.py`. The candidate calculation and pending-retest lifecycle are shared in the source. The strategy adds simulated order handling, position and bracket displays. This is a rough draft. Neither file has been compiled or replayed together in TradingView, and no performance result is established.

## First review

1. Use regular, time-based candles with the exact same symbol, feed, chart timeframe and inputs in both drafts. The starting configuration is a 5-minute chart with 4-hour zone pivots.
2. Keep both pattern types enabled for the first review. `ZR` marks a zone rejection candidate and `RT` marks a later break-and-retest candidate. The sign indicates direction.
3. Compare the closed-bar candidate markers and pending-band transitions. The strategy's candidate markers describe the pattern even when its emulator already has a position.
4. In the strategy panel, read **Last request decision**, **Emulator position** and **Open bracket** separately from **Last preview**. The preview can belong to a skipped candidate. A request is not proof of a fill.
5. Read **Close vs pivot bands** for the last confirmed close's position above, inside or below each latest pivot band. The names describe the originating pivots and can remain visible after price moves through them.
6. Inspect the Strategy Tester trade list and Properties before interpreting any result. Record the symbol, feed, timeframe, inputs, date range and all execution settings.

## Candidate and order lifecycle

| Event | Guided study | Strategy draft |
| --- | --- | --- |
| Confirmed zone and pattern | Calculates the candidate on a closed chart bar | Uses the same candidate rules |
| Candidate while flat | Shows a marker and close-based preview | Requests a market entry and a stop/target bracket from the emulator |
| Candidate while a position is open | Still shows a candidate | Shows the candidate and records that the order request was skipped |
| Pending retest | Freezes the broken band and clears the pending direction on an eligible same-direction candidate | Uses the same pending-state rule even when an order is skipped |
| Open position | Has no position state | Displays the emulator's position and the bracket requested for that position |

The original strategy clears a pending direction after an accepted entry while flat. These paired drafts clear it on the candidate itself. That difference can change later retest opportunities relative to the original strategy. A matching candidate rule is a source-level design choice. Chart and emulator parity still need observation.

## Stops, targets and execution assumptions

The stop preview uses the lowest low for a long or highest high for a short over the configured chart-bar lookback, padded by chart ATR. The target uses the candidate close and the configured stop-distance multiple. With the defaults, the multiple is 2R. A candidate requires a stop distance greater than one minimum tick and is suppressed when both directions qualify on the same bar.

The strategy requests a market entry on the confirmed candidate bar and attaches absolute stop and target prices calculated from that bar's close. `process_orders_on_close=true` allows the emulator to process the entry on the closing tick. This is an optimistic timing assumption for some markets and sessions. The emulator can apply slippage, reject an order, or fill an exit differently across a gap. The realized entry-to-stop distance can differ from the preview. The script does not recalculate the bracket from the eventual fill.

The open-entry plot uses the emulator's average position price. The stop and target plots use the requested bracket prices. These plots appear when the script observes an open position. A close-processed fill may become visible to the script on a later calculation. The panel's last request time is the opening time of the chart bar in the exchange time zone.

## Properties to review

The draft declares 10,000 starting capital, a fixed quantity of one unit, 100% margin, 0.05% commission per side and one tick of slippage. These are illustrative settings for review. They do not represent a verified broker schedule or a risk-per-trade sizing model. A unit's meaning depends on the instrument. Change the Properties to match the intended instrument and account, and record the actual values used.

Slippage in TradingView applies to applicable order types, including market and stop orders. Limit fills, spread, gaps, financing and other costs need separate attention. The default broker emulator uses chart data and assumptions about intrabar price movement. Bar Magnifier and other Properties can change results. The script requests standard OHLC fills for Heikin Ashi where supported and separately pauses candidate detection on synthetic-price charts. Regular candles are the intended comparison context.

This script sends simulated strategy orders to TradingView's emulator. It does not connect to a broker or place live orders. Strategy order-fill alerts can be configured separately in TradingView. Review any alert integration before enabling it.

## Review still needed

Compile both drafts in an unsaved TradingView editor if authorized. Inspect an armed break, a later retest, rejection, cancellation, expiry, conflicting directions and a candidate while a position is open. Compare candidate timestamps and pending transitions on identical bars. Inspect order requests, actual emulator fills, bracket prices and exits separately. Include a gap and a bar that touches both stop and target when reviewing emulator assumptions.

No compile, replay, parity check, novice study or performance test was run for this strategy draft. The [TradingView strategy documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/) describes order timing, costs and broker-emulator behavior.
````

### Reconstruct work/build_zone_strategy_draft.py

```python
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
source = (ROOT / "outputs/qss_zone_retest_guided_draft.pine").read_text()


def replace_once(before: str, after: str) -> None:
    global source
    if source.count(before) != 1:
        raise ValueError(f"Expected one source section, found {source.count(before)}")
    source = source.replace(before, after, 1)


replace_once(
    'indicator("QSS Zone Retest [Guided Study Draft]", shorttitle="QSS Zone", overlay=true)',
    '''strategy("QSS Zone Retest [Strategy Draft]", shorttitle="Zone BT", overlay=true,
     initial_capital=10000, default_qty_type=strategy.fixed, default_qty_value=1,
     commission_type=strategy.commission.percent, commission_value=0.05, slippage=1,
     margin_long=100, margin_short=100, pyramiding=0, calc_on_every_tick=false,
     calc_on_order_fills=false, process_orders_on_close=true, fill_orders_on_standard_ohlc=true)''',
)
replace_once(
    "// Educational candidate study. This script does not submit or simulate orders.\n"
    "// Derived from zone_retest_module.pine, blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0.\n"
    "// See README_qss_zone_retest_guided_draft.md for differences and limitations.",
    "// Simulation draft paired with qss_zone_retest_guided_draft.pine.\n"
    "// Orders are handled by TradingView's strategy emulator.\n"
    "// See README_qss_zone_retest_strategy_draft.md for assumptions and limits.",
)
replace_once(
    'bool showPanel = input.bool(true, "Show guided panel", group="Display")',
    'bool showPanel = input.bool(true, "Show guided panel", group="Display")\n'
    'bool showBracket = input.bool(true, "Show open simulated bracket", group="Display")',
)
replace_once(
    "// These are previews based on the signal close. Position size and actual\n"
    "// execution are outside this study. No position-availability check is made.",
    "// Candidate previews use the signal close. Position availability affects\n"
    "// the order request below, not the candidate calculation.",
)
replace_once(
    'var string lastKind = "None recorded"',
    '''// Candidate state follows the guided study. Position availability affects
// only the order request, so both scripts retain the same candidate rules.
var string lastOrderNote = "No request recorded"
var string lastOrderTime = ""
var float requestedStop = na
var float requestedTarget = na
if longCandidate or shortCandidate
    lastOrderTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
    if strategy.position_size == 0
        if longCandidate
            requestedStop := longStop
            requestedTarget := close + longRisk * targetR
            strategy.entry("Long", strategy.long)
            strategy.exit("Long bracket", from_entry="Long", stop=requestedStop, limit=requestedTarget)
            lastOrderNote := "Long request submitted to emulator"
        else
            requestedStop := shortStop
            requestedTarget := close - shortRisk * targetR
            strategy.entry("Short", strategy.short)
            strategy.exit("Short bracket", from_entry="Short", stop=requestedStop, limit=requestedTarget)
            lastOrderNote := "Short request submitted to emulator"
    else
        lastOrderNote := "Candidate skipped while position open"

var string lastKind = "None recorded"''',
)
replace_once(
    'nextCondition := "Review the preview levels and pattern. No order was placed."',
    'nextCondition := "Review the candidate and the emulator request below."',
)
replace_once(
    'var table panel = table.new(position.top_right, 2, 10,',
    'var table panel = table.new(position.top_right, 2, 13,',
)
replace_once('"QSS Zone Guide", bgcolor=labelBg', '"QSS Zone Test", bgcolor=labelBg')
replace_once('"Study draft · " + timeframe.period', '"Strategy draft · " + timeframe.period')
replace_once(
    'table.cell(panel, 0, 9, "Study only", bgcolor=labelBg, text_color=color.white)\n'
    '        table.cell(panel, 1, 9, "No orders. Preview uses the candidate close.", bgcolor=valueBg, text_color=color.silver)',
    '''table.cell(panel, 0, 9, "Simulation only", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 9, "Check Properties for costs and size. Levels use the candidate close.", bgcolor=valueBg, text_color=color.silver)
        string requestText = lastOrderNote + (lastOrderTime == "" ? "" : " · " + lastOrderTime + " " + syminfo.timezone)
        string positionText = strategy.position_size > 0 ? "Long · " + str.tostring(strategy.position_size) : strategy.position_size < 0 ? "Short · " + str.tostring(math.abs(strategy.position_size)) : "Flat"
        table.cell(panel, 0, 10, "Last request decision", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 10, requestText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 11, "Emulator position", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 11, positionText, bgcolor=valueBg, text_color=color.white)
        string bracketText = strategy.position_size == 0 ? "No open position" : "Stop " + f_price(requestedStop) + " / target " + f_price(requestedTarget)
        table.cell(panel, 0, 12, "Open bracket", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 12, bracketText, bgcolor=valueBg, text_color=color.white)''',
)
replace_once('table.clear(panel, 0, 0, 1, 9)', 'table.clear(panel, 0, 0, 1, 12)')
replace_once(
    'alertcondition(longCandidate, "Long zone candidate", "QSS Zone Guide: long candidate on a closed chart bar. Study only.")\n'
    'alertcondition(shortCandidate, "Short zone candidate", "QSS Zone Guide: short candidate on a closed chart bar. Study only.")\n',
    '''// These levels belong to the requested bracket for the open emulator position.
plot(showBracket and strategy.position_size != 0 ? strategy.position_avg_price : na, "Open simulated entry", color=color.aqua, linewidth=2, style=plot.style_linebr)
plot(showBracket and strategy.position_size != 0 ? requestedStop : na, "Open simulated stop", color=color.red, linewidth=2, style=plot.style_linebr)
plot(showBracket and strategy.position_size != 0 ? requestedTarget : na, "Open simulated target", color=color.green, linewidth=2, style=plot.style_linebr)
''',
)

(ROOT / "outputs/qss_zone_retest_strategy_draft.pine").write_text(source)
```


## Zone retest beginner walkthrough

The local `outputs/qss_zone_retest_beginner_walkthrough.html` turns the approved original-strategy replay into a step-by-step chart lesson with a comprehension question. Open it locally in a browser. The guided study README links to it. The source below allows another chat to reconstruct it.

The lesson uses the displayed OANDA:XAUUSD five-minute bars from December 11, 2026, with temporary 15-minute zones and 1/1 pivots. It illustrates the 4:20 PM break, waiting, the 4:45 touch without confirmation, and the 4:50 RT+ confirmation. The times are chart display times. No broker or Paper Trading orders were placed. The historical example has no predictive or performance claim. The HTML has not been rendered in a browser or evaluated with novice participants.

### Reconstruct qss_zone_retest_beginner_walkthrough.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS Zone Retest | Guided chart walkthrough</title>
<style>
:root{color-scheme:dark;--bg:#101722;--card:#192434;--line:#384b60;--ink:#f1f5fa;--muted:#b6c6d7;--blue:#8fc7ff;--gold:#f3c66d;--up:#62dfad;--down:#ff8c94}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,sans-serif}main{max-width:1120px;margin:auto;padding:30px 18px 48px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(30px,5vw,46px);line-height:1.1;letter-spacing:-.035em}h2{font-size:24px}h3{font-size:18px}.eyebrow{color:var(--blue);font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:750}.muted,small,footer{color:var(--muted)}.card{margin-top:20px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}.notice{margin:16px 0 0;border-left:3px solid var(--gold);padding:7px 14px;color:var(--muted)}.layout{display:grid;grid-template-columns:minmax(0,1.8fr) minmax(235px,.8fr);gap:18px;align-items:start}.chart{display:block;width:100%;height:auto;background:#111a26;border-radius:10px}.legend,.controls,.steps,.choices{display:flex;gap:9px;flex-wrap:wrap;align-items:center}.legend{font-size:13px;color:var(--muted);margin:10px 0}.key{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:5px}.up{background:var(--up)}.down{background:var(--down)}.gold{background:var(--gold)}button{font:inherit;color:var(--ink);background:#26364a;border:1px solid #52677d;border-radius:9px;padding:8px 13px;cursor:pointer}button:disabled{opacity:.45;cursor:default}button:focus-visible{outline:3px solid var(--blue);outline-offset:3px}.primary{background:#185b96;border-color:#75b8fa}.steps{margin:14px 0}.steps button{font-size:13px;padding:6px 10px}.steps button[aria-current=step]{background:#195e9e;border-color:var(--blue)}.controls{justify-content:space-between;margin-top:12px}.status{display:inline-block;color:var(--blue);font-size:13px;font-weight:700;background:#263a50;border-radius:20px;padding:4px 10px;margin-bottom:10px}.facts{margin:0}.facts div{padding:8px 0;border-bottom:1px solid var(--line)}.facts dt{font-size:13px;color:var(--muted)}.facts dd{margin:0;font-weight:650}.choices{align-items:stretch}.choices button{text-align:left}.feedback{margin:12px 0 0;color:var(--blue);min-height:1.5em}.terms{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.term{border:1px solid var(--line);border-radius:10px;padding:12px}.term p{color:var(--muted);font-size:14px;margin:0}footer{font-size:13px;margin-top:20px}svg text{font-family:system-ui,-apple-system,sans-serif}@media(max-width:760px){.layout,.terms{grid-template-columns:1fr}.card{padding:14px}main{padding:20px 12px 35px}}
</style>
</head>
<body>
<main>
<header><p class="eyebrow">QSS learning guide</p><h1>Follow a zone break and retest</h1><p class="muted">Step through a real OANDA gold chart example. See why a close through a zone, a touch, and a confirmed retest are different events. <a href="#words" style="color:var(--blue)">Read the chart words</a>.</p></header>
<p class="notice">This historical teaching excerpt comes from Bar Replay of the original zone strategy. It used a 5-minute chart, 15-minute zones and 1/1 pivots. No broker or Paper Trading orders were placed. The example does not establish profitability or an executable fill.</p>
<section class="card" aria-labelledby="chart-title">
<p class="eyebrow">Chart walkthrough</p><h2 id="chart-title">December 11, 2026 · OANDA:XAUUSD</h2>
<div id="steps" class="steps" aria-label="Walkthrough steps"></div>
<div class="layout"><div>
<svg id="chart" class="chart" viewBox="0 0 740 350" role="img" aria-label="Historical five-minute candles and frozen zone band"></svg>
<div class="legend"><span><i class="key up"></i>Close above open</span><span><i class="key down"></i>Close below open</span><span><i class="key gold"></i>Frozen zone</span></div>
<div class="controls"><button id="prev" type="button">Previous</button><span id="progress" class="muted"></span><button id="next" type="button" class="primary">Next step</button></div>
</div><div aria-live="polite"><span id="status" class="status"></span><h3 id="heading"></h3><p id="description"></p><dl id="facts" class="facts"></dl></div></div>
</section>
<section class="card"><p class="eyebrow">If the setup changes</p><h2>What can end the wait?</h2><p>A long retest can be cancelled when a later candle closes below the band’s lower edge. Here that edge was 3,704.816. A close inside the band can leave the setup pending.</p><p class="muted">The original script also expires a pending retest when its age exceeds the configured maximum of 20 chart bars. An opposite break can replace the pending direction. An accepted entry clears the corresponding pending state.</p></section>
<section class="card"><p class="eyebrow">Check your understanding</p><h2>Why did the 4:45 bar remain pending?</h2><p class="muted">Choose the explanation that matches the chart rules.</p>
<div id="choices" class="choices"><button type="button" data-answer="a">It touched the band but closed inside it.</button><button type="button" data-answer="b">It closed above the band with an upward body.</button><button type="button" data-answer="c">The price never approached the band.</button></div><p id="feedback" class="feedback" aria-live="polite"></p></section>
<section class="card" id="words"><p class="eyebrow">Chart words</p><h2>Three things to recognize</h2><div class="terms">
<div class="term"><h3>Candle</h3><p>Each candle summarizes five minutes. Its body spans the open and close. Its thin lines show the high and low.</p></div>
<div class="term"><h3>Zone</h3><p>A price band around a confirmed swing level. In this example, resistance was 3,704.816–3,709.614 before the break.</p></div>
<div class="term"><h3>RT+</h3><p>A long break-retest pattern on a later candle. The original strategy can request a simulated entry when its other conditions allow it.</p></div>
</div></section>
<footer>Chart times are the displayed bar times from the replay. The original script and its settings were inspected in TradingView. The guided drafts still need their own compilation and replay. This guide uses a short historical excerpt and does not predict what happens next.</footer>
</main>
<script>
const bars=[
 ['4:15 PM',3705.615,3710.910,3704.645,3709.125],
 ['4:20 PM',3709.065,3719.915,3708.065,3718.065],
 ['4:25 PM',3718.010,3720.860,3711.530,3711.850],
 ['4:30 PM',3712.070,3716.705,3710.360,3711.655],
 ['4:35 PM',3711.605,3714.500,3710.255,3714.360],
 ['4:40 PM',3714.415,3715.035,3710.190,3711.665],
 ['4:45 PM',3711.730,3711.840,3707.555,3708.890],
 ['4:50 PM',3708.920,3711.705,3707.190,3711.365]
];
const band=[3704.816,3709.614];
const stages=[
 {label:'Before the break',end:0,status:'Resistance',title:'A wick crosses the edge',text:'The 4:15 candle reached above 3,709.614, but closed at 3,709.125. The close stayed below the top of the band, so this was not a confirmed upward break.'},
 {label:'Break',end:1,status:'Pending long retest',title:'The close moves above the band',text:'The 4:20 close was 3,718.065. The previous close was at or below the top edge. The model froze the broken band and waited for a later bar.'},
 {label:'Wait',end:5,status:'Still pending',title:'Price stays above the band',text:'The next four candles stayed above the frozen band at their lows. The model continued waiting for a later overlap.'},
 {label:'Touch',end:6,status:'Pending after a touch',title:'A touch alone is insufficient',text:'At 4:45 the low reached 3,707.555 and the close was 3,708.890, inside the band. The candle closed below its open. The pending setup remained valid because the close stayed above the lower edge.'},
 {label:'Confirm',end:7,status:'RT+ confirmed',title:'A later candle closes back above',text:'At 4:50 the low was 3,707.190 and the close was 3,711.365. The candle overlapped the band and closed above both the top and its open. The original script marked RT+ and cleared the pending band.'}
];
const el=id=>document.getElementById(id),price=v=>v.toLocaleString('en-US',{minimumFractionDigits:3,maximumFractionDigits:3});
let stage=0;
function draw(end){
 const left=56,right=622,top=20,bottom=297,min=3703,max=3723,dx=(right-left)/bars.length;
 const y=v=>top+(max-v)/(max-min)*(bottom-top),x=i=>left+dx*(i+.5);
 let s='';
 for(const v of [3704,3708,3712,3716,3720]){let p=y(v);s+='<line x1="'+left+'" x2="'+right+'" y1="'+p+'" y2="'+p+'" stroke="#344355"/><text x="49" y="'+(p+4)+'" font-size="12" text-anchor="end" fill="#b6c6d7">'+v.toLocaleString('en-US')+'</text>';}
 const edge=x(end)+dx/2;
 s+='<rect x="'+left+'" y="'+y(band[1])+'" width="'+(edge-left)+'" height="'+(y(band[0])-y(band[1]))+'" fill="#f3c66d" opacity=".20"/>';
 for(const [v,label] of [[band[1],'Top'],[band[0],'Bottom']]){let p=y(v);s+='<line x1="'+left+'" x2="'+right+'" y1="'+p+'" y2="'+p+'" stroke="#f3c66d" stroke-dasharray="5 4"/><text x="629" y="'+(p-2)+'" font-size="12" fill="#f3c66d">'+label+'</text><text x="629" y="'+(p+12)+'" font-size="12" fill="#f3c66d">'+price(v)+'</text>';}
 s+='<rect x="'+(x(end)-dx/2+3)+'" y="'+top+'" width="'+(dx-6)+'" height="'+(bottom-top)+'" rx="4" fill="#8fc7ff" opacity=".09"/>';
 for(let i=0;i<=end;i++){let [time,o,h,l,c]=bars[i],px=x(i),color=c>=o?'#62dfad':'#ff8c94';s+='<line x1="'+px+'" x2="'+px+'" y1="'+y(h)+'" y2="'+y(l)+'" stroke="'+color+'" stroke-width="2"/><rect x="'+(px-14)+'" y="'+Math.min(y(o),y(c))+'" width="28" height="'+Math.max(2,Math.abs(y(o)-y(c)))+'" rx="2" fill="'+color+'"/><text x="'+px+'" y="322" font-size="12" text-anchor="middle" fill="#b6c6d7">'+time.replace(' PM','')+'</text>';}
 s+='<text x="'+left+'" y="342" font-size="11" fill="#b6c6d7">Chart time · PM</text>';
 el('chart').innerHTML=s;
}
function render(){
 const st=stages[stage],b=bars[st.end];draw(st.end);
 el('steps').innerHTML=stages.map((v,i)=>'<button type="button" data-step="'+i+'" '+(i===stage?'aria-current="step"':'')+'>'+(i+1)+'. '+v.label+'</button>').join('');
 el('status').textContent=st.status;el('heading').textContent=st.title;el('description').textContent=st.text;
 el('progress').textContent='Step '+(stage+1)+' of '+stages.length;el('prev').disabled=stage===0;el('next').disabled=stage===stages.length-1;
 el('facts').innerHTML=[['Selected candle',b[0]],['Open / high',price(b[1])+' / '+price(b[2])],['Low / close',price(b[3])+' / '+price(b[4])]].map(v=>'<div><dt>'+v[0]+'</dt><dd>'+v[1]+'</dd></div>').join('');
}
el('steps').addEventListener('click',e=>{let b=e.target.closest('button[data-step]');if(b){stage=Number(b.dataset.step);render();el('steps').querySelector('[data-step="'+stage+'"]').focus();}});
el('prev').addEventListener('click',()=>{stage=Math.max(0,stage-1);render()});
el('next').addEventListener('click',()=>{stage=Math.min(stages.length-1,stage+1);render()});
el('choices').addEventListener('click',e=>{let b=e.target.closest('button[data-answer]');if(b)el('feedback').textContent=b.dataset.answer==='a'?'Correct. The close stayed inside the band, so the required close above the top had not happened.':'Look at the 4:45 close and compare it with the band’s top. The low entered the band, but the close stayed inside it.';});
render();
</script>
</body>
</html>
```


## Zone draft close-to-band context

The local guided study and paired strategy now show the last confirmed chart close relative to each latest pivot band. The panel reports above, inside, below or unavailable. It compares the close and bands from the same closed bar. The pivot names describe their origin and may remain after price crosses them.

The strategy was regenerated from the guided source. The change is display-only and leaves candidate and order rules unchanged. The reconstructable source, guides and generator above have been updated. Both new Pine drafts remain uncompiled and unreviewed in TradingView. The earlier request for permission to upload both drafts is still pending.


## Public zone indicator source comparison · 2026-12-18

Reviewed LuxAlgo's displayed source and the walkthrough transcript. The public break marker and visible support alert use different conditions. The source also plots pivot lines back toward their pivot bars. QSS should keep confirmation timing and alert meaning explicit. A bounded multi-level display is a possible visual-only experiment. No signal changes or performance claims were made.

### Reconstruct README_zone_reference_comparison.md

```markdown
# QSS zone study and public indicator comparison

## What this review covers

This review examines the public LuxAlgo **Support and Resistance Levels with Breaks** reference, its displayed source, an independent walkthrough transcript, and TradingView's documentation. It compares those materials with the local QSS guided zone draft. It does not establish that either indicator is profitable. The QSS draft still needs TradingView compilation and chart review.

## Sources and evidence

- [LuxAlgo library page and source panel](https://www.luxalgo.com/library/indicator/Support-and-Resistance-Levels-with-Breaks-LuxAlgo/) — the public source panel was inspected. The page describes pivot levels, break tags, a volume oscillator and wick labels. Its displayed source carries a CC BY-NC-SA 4.0 notice. Review the applicable terms before reusing code. This review uses the ideas as reference and does not copy the implementation.
- [TradingView publication](https://www.tradingview.com/script/JDFoWQbL-Support-and-Resistance-Levels-with-Breaks-LuxAlgo/) — the author's description identifies pivot support and resistance, break tags and a volume filter. The LuxAlgo library panel is the source version inspected here. Versions on different platforms can differ.
- [Independent walkthrough by Traderatcharts](https://www.youtube.com/watch?v=m3zK7uxFitk) — the transcript explains how the reviewer reads the lines and uses other chart context. It is a teaching example, with retrospective examples and discretionary judgments. It supplies no reproducible net performance record.
- [TradingView Pine data structures](https://www.tradingview.com/pine-script-docs/faq/data-structures/) — its queue example retains four high and four low pivot lines. This demonstrates a way to retain levels, with no claim that four is the best number.
- [TradingView on plotting in the past](https://www.tradingview.com/pine-script-docs/concepts/repainting/) — a pivot can be drawn at an earlier bar after later bars confirm it. A historical picture can therefore look more timely than the information was in real time.

## What the public source shows

The inspected library code carries the latest confirmed high and low pivot levels forward. Its default inputs show 15 bars on each side of a pivot. It plots the levels with an offset back toward the pivot's location. The line's historical position therefore needs to be interpreted alongside the time when the pivot became knowable.

The displayed volume calculation compares 5- and 10-period exponential averages of volume and expresses their difference relative to the longer average. The default threshold shown is 20. The break markers use a close crossing a level, the volume threshold and candle-shape conditions. Separate wick markers use candle-shape conditions on a crossing. The visible support-break alert condition checks the crossing and volume threshold without the same candle-shape condition used by the break marker. A marker and an alert can consequently mean different things. This is a source observation, not a measured live alert result.

The public example does not show a pending break-and-retest state in the inspected code. It is a useful reference for displaying a break and its context. It does not define the QSS retest sequence. The published explanation also does not demonstrate that the volume threshold improves net results on the user's markets.

## How QSS currently differs

| Area | Public reference | QSS guided zone draft |
| --- | --- | --- |
| Level source | Pivot highs and lows on the reference chart | Pivots from a selected higher timeframe, using a completed source bar |
| Level display | Latest high and low as lines | Latest high and low as bands sized with pivot-bar ATR |
| Event | A close crossing a level with additional marker conditions | A rejection on a touching bar, or a break that arms a later retest |
| Retest | No pending retest lifecycle in the inspected code | The broken band is frozen. A later bar must touch and close back in the intended direction. A pending setup can expire or cancel. |
| Display timing | The pivot line is shifted toward the earlier pivot bar | The draft displays bands once the higher-timeframe values are available. Its confirmation and source timing still need chart verification. |
| Alerts and markers | The inspected support alert and break marker have different conditions | QSS should make the relationship between candidate markers and alerts explicit before any automation is considered. |
| Evidence | Public source and a walkthrough | Local uncompiled drafts and an earlier limited replay of the original script. No demonstrated edge for the new draft. |

## Where the beginner experience needs work

### Show what was knowable when

A pivot needs bars on its right before it can be confirmed. A novice may see a level extending back to a turning point and assume the level was visible at that moment. Keep the default display at the point of confirmation and explain the delay in the panel. If a future version offers historical placement, label it clearly and keep it off by default. Record both the pivot time and the time it became available in any review output.

### Explain the present state

The guided draft already shows whether the last closed price is above, inside or below the latest bands, plus the pending band and the next condition. Give the user a concrete example of a touch that closes inside the band, a later close that confirms, and a close that cancels the setup. Use the [interactive walkthrough](qss_zone_retest_beginner_walkthrough.html) as a starting point. Its lesson has not been evaluated with beginners.

### Handle competing levels carefully

The draft tracks only the latest high and latest low. A newer pivot can hide an older nearby level that a person would consider relevant. TradingView's queue example offers a bounded way to retain several pivots. A future visual-only experiment could show a small number of confirmed levels with their age and source timeframe. Define how to merge overlapping bands and retire broken or stale levels first. Showing more levels can increase clutter and does not prove better entries. Keep the current candidate rules unchanged while evaluating the display.

### Keep alerts and labels consistent

Write down the exact condition for each marker and each alert. A learner should be able to explain why a break occurred, why a retest is still waiting, and why a candidate appeared. Decide whether an alert is confirmed only at bar close and ensure its text identifies the event and timeframe. A candidate marker does not mean a strategy order was filled. The paired strategy draft has separate position and bracket behavior that still needs platform review.

### Treat volume as a separate question

The reference uses a volume oscillator, while the QSS zone draft uses price and range. Volume can differ across feeds and instruments. Do not assume that a threshold transfers to a broker's index or gold feed. If the user later authorizes a comparison, keep the baseline fixed, specify how missing volume is handled, and compare the same dates, instruments, costs and trade rules with and without the filter. Report trade count, net expectancy and drawdown alongside the result. Use held-out data and disclose how many variants were tried.

## Suggested order of work

1. Compile the two existing drafts in TradingView if permission is granted. Review standard-price chart behavior, confirmed-bar timing, the pending-state transitions, and the strategy's order and bracket display. Keep the original unchanged.
2. Review the lesson and panel with a novice. Ask them to identify the band, the next required event, a cancellation, and the difference between a candidate and a fill. Record where they get stuck.
3. Consider a separate, visual-only multi-level display with clear limits and confirmation timestamps. Keep the existing signal logic as the comparison baseline.
4. Only after defining the rules, consider an authorized comparison of level selection and volume filters. Evaluate costs and out-of-sample results before making performance claims. A good-looking chart and a successful compile do not establish a profitable strategy.

## Boundaries

No Pine source was submitted to TradingView for this comparison. No new backtest, order, or broker action was performed. The public reference's code was reviewed from the displayed source panel and the walkthrough from its transcript. The proposed multi-level display and volume comparison are design ideas, and their usefulness remains unverified.
```


## Zone context study draft · 2026-12-18

A separate local guided-study variant adds optional gray reference bands for up to two older confirmed high and low pivots per side. The latest colored bands and frozen retest band remain the only inputs to the existing candidate rules. Older references never trigger candidates or alerts. Labels expose the source confirmation time. Overlapping bands are suppressed by recency, with documented limitations. The original, guided study and paired strategy are unchanged. This variant is uncompiled and unreviewed in TradingView. No performance tests or orders were run. The prior request for the two existing drafts does not cover uploading this new variant.

The following files reconstruct the variant from the guided study. Place the Pine and README in outputs/ and the builder in work/.

### Reconstruct qss_zone_context_study_draft.pine

```pine
//@version=6
indicator("QSS Zone Retest [Context Study Draft]", shorttitle="Zone Context", overlay=true, max_labels_count=20)

// Educational candidate study. This script does not submit or simulate orders.
// Derived from zone_retest_module.pine, blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0.
// Derived from the guided study without changing its candidate rules.
// See README_qss_zone_context_study.md for differences and limitations.

string zoneTf = input.timeframe("240", "Zone source timeframe", group="Zones")
int pivotLeft = input.int(3, "Pivot bars left", minval=1, group="Zones")
int pivotRight = input.int(3, "Pivot confirmation bars right", minval=1, group="Zones", tooltip="A pivot becomes known only after these source bars close.")
int atrLength = input.int(14, "ATR length", minval=1, group="Zones")
float zoneAtrWidth = input.float(0.20, "Zone half-width (source ATR)", minval=0.01, step=0.01, group="Zones")
int retestBars = input.int(20, "Maximum chart bars to wait", minval=1, group="Patterns")
int stopLookback = input.int(5, "Stop swing lookback", minval=1, group="Preview levels")
float stopAtrPad = input.float(0.10, "Stop padding (chart ATR)", minval=0.0, step=0.01, group="Preview levels")
float targetR = input.float(2.0, "Target multiple of stop distance", minval=0.25, step=0.25, group="Preview levels")
bool useRejections = input.bool(true, "Enable zone rejection candidates", group="Patterns")
bool useBreakRetest = input.bool(true, "Enable break and retest candidates", group="Patterns")
bool showZones = input.bool(true, "Show zone bands", group="Display")
bool showMarkers = input.bool(true, "Show candidate markers", group="Display")
bool showPanel = input.bool(true, "Show guided panel", group="Display")
int olderPerSide = input.int(1, "Older pivots per side", minval=0, maxval=2, group="Context only", tooltip="Older bands are reference only. They never trigger a candidate.")
bool showContextLabels = input.bool(true, "Label older bands", group="Context only")

// Each pivot's band uses the ATR from its own pivot bar. The one-bar offset
// exposes completed source-timeframe values when used with lookahead_on.
f_latestLevels() =>
    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
    float srcAtr = ta.atr(atrLength)
    float hi = ta.valuewhen(not na(ph), ph, 0)
    float lo = ta.valuewhen(not na(pl), pl, 0)
    float hiAtr = ta.valuewhen(not na(ph), srcAtr[pivotRight], 0)
    float loAtr = ta.valuewhen(not na(pl), srcAtr[pivotRight], 0)
    int hiTime = ta.valuewhen(not na(ph), time[pivotRight], 0)
    int loTime = ta.valuewhen(not na(pl), time[pivotRight], 0)
    [hi[1], hiAtr[1], hiTime[1], lo[1], loAtr[1], loTime[1]]

[swingHigh, swingHighAtr, swingHighTime, swingLow, swingLowAtr, swingLowTime] = request.security(
     syminfo.tickerid, zoneTf, f_latestLevels(),
     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

if timeframe.in_seconds() >= timeframe.in_seconds(zoneTf)
    runtime.error("Choose a zone source timeframe higher than the chart timeframe.")

// Older confirmed pivots provide chart context only. They do not feed the
// rejection, break, retest, preview or alert conditions below.
f_olderLevels() =>
    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
    float a = ta.atr(atrLength)
    float h1 = ta.valuewhen(not na(ph), ph, 1)
    float h2 = ta.valuewhen(not na(ph), ph, 2)
    float l1 = ta.valuewhen(not na(pl), pl, 1)
    float l2 = ta.valuewhen(not na(pl), pl, 2)
    float ha1 = ta.valuewhen(not na(ph), a[pivotRight], 1)
    float ha2 = ta.valuewhen(not na(ph), a[pivotRight], 2)
    float la1 = ta.valuewhen(not na(pl), a[pivotRight], 1)
    float la2 = ta.valuewhen(not na(pl), a[pivotRight], 2)
    int ht1 = ta.valuewhen(not na(ph), time[pivotRight], 1)
    int ht2 = ta.valuewhen(not na(ph), time[pivotRight], 2)
    int lt1 = ta.valuewhen(not na(pl), time[pivotRight], 1)
    int lt2 = ta.valuewhen(not na(pl), time[pivotRight], 2)
    int hc1 = ta.valuewhen(not na(ph), time_close, 1)
    int hc2 = ta.valuewhen(not na(ph), time_close, 2)
    int lc1 = ta.valuewhen(not na(pl), time_close, 1)
    int lc2 = ta.valuewhen(not na(pl), time_close, 2)
    [h1[1], ha1[1], ht1[1], hc1[1], h2[1], ha2[1], ht2[1], hc2[1], l1[1], la1[1], lt1[1], lc1[1], l2[1], la2[1], lt2[1], lc2[1]]

[oldH1, oldHA1, oldHT1, oldHC1, oldH2, oldHA2, oldHT2, oldHC2, oldL1, oldLA1, oldLT1, oldLC1, oldL2, oldLA2, oldLT2, oldLC2] = request.security(
     syminfo.tickerid, zoneTf, f_olderLevels(),
     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

// The guided study pauses candidates on synthetic-price charts.
bool usableChart = chart.is_standard
float resistanceTop = swingHigh + swingHighAtr * zoneAtrWidth
float resistanceBottom = swingHigh - swingHighAtr * zoneAtrWidth
float supportTop = swingLow + swingLowAtr * zoneAtrWidth
float supportBottom = swingLow - swingLowAtr * zoneAtrWidth
bool newResistance = not na(swingHighTime) and (na(swingHighTime[1]) or swingHighTime != swingHighTime[1])
bool newSupport = not na(swingLowTime) and (na(swingLowTime[1]) or swingLowTime != swingLowTime[1])
float chartAtr = ta.atr(atrLength)

bool inSupport = not na(supportBottom) and low <= supportTop and high >= supportBottom
bool inResistance = not na(resistanceBottom) and high >= resistanceBottom and low <= resistanceTop
bool bullRejection = usableChart and barstate.isconfirmed and useRejections and inSupport and close > supportTop and close > open
bool bearRejection = usableChart and barstate.isconfirmed and useRejections and inResistance and close < resistanceBottom and close < open

var bool waitLong = false
var bool waitShort = false
var int longBreakBar = na
var int shortBreakBar = na
var float flippedSupportBottom = na
var float flippedSupportTop = na
var float flippedResistanceBottom = na
var float flippedResistanceTop = na
var string lastTransition = "None recorded"
var string transitionTime = ""
var int lastClosedIndex = na
string transition = ""
bool retestEnded = false

bool breakUp = usableChart and barstate.isconfirmed and useBreakRetest and not newResistance and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop
bool breakDown = usableChart and barstate.isconfirmed and useBreakRetest and not newSupport and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom

if usableChart and barstate.isconfirmed
    if breakUp
        waitLong := true
        longBreakBar := bar_index
        flippedSupportBottom := resistanceBottom
        flippedSupportTop := resistanceTop
        waitShort := false
        transition := "Long break armed a retest"
    if breakDown
        waitShort := true
        shortBreakBar := bar_index
        flippedResistanceBottom := supportBottom
        flippedResistanceTop := supportTop
        waitLong := false
        transition := "Short break armed a retest"
    if waitLong and (bar_index - longBreakBar > retestBars or close < flippedSupportBottom)
        transition := bar_index - longBreakBar > retestBars ? "Long retest expired" : "Long retest cancelled below band"
        retestEnded := true
        waitLong := false
    if waitShort and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
        transition := bar_index - shortBreakBar > retestBars ? "Short retest expired" : "Short retest cancelled above band"
        retestEnded := true
        waitShort := false

bool longTouch = waitLong and bar_index > longBreakBar and low <= flippedSupportTop and high >= flippedSupportBottom
bool shortTouch = waitShort and bar_index > shortBreakBar and high >= flippedResistanceBottom and low <= flippedResistanceTop
bool bullRetest = usableChart and barstate.isconfirmed and useBreakRetest and longTouch and close > flippedSupportTop and close > open
bool bearRetest = usableChart and barstate.isconfirmed and useBreakRetest and shortTouch and close < flippedResistanceBottom and close < open
bool longPattern = bullRejection or bullRetest
bool shortPattern = bearRejection or bearRetest

// These are previews based on the signal close. Position size and actual
// execution are outside this study. No position-availability check is made.
float longStop = ta.lowest(low, stopLookback) - chartAtr * stopAtrPad
float shortStop = ta.highest(high, stopLookback) + chartAtr * stopAtrPad
float longRisk = close - longStop
float shortRisk = shortStop - close
bool longCandidate = longPattern and not shortPattern and not na(longRisk) and longRisk > syminfo.mintick
bool shortCandidate = shortPattern and not longPattern and not na(shortRisk) and shortRisk > syminfo.mintick
bool conflict = longPattern and shortPattern

var string lastKind = "None recorded"
var string lastTime = ""
var float lastEntry = na
var float lastStop = na
var float lastTarget = na
var string currentState = "Waiting for a confirmed chart bar"
var string nextCondition = ""

if usableChart and barstate.isconfirmed
    if longCandidate
        lastKind := bullRetest ? "Long break retest" : "Long zone rejection"
        lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
        lastEntry := close
        lastStop := longStop
        lastTarget := close + longRisk * targetR
        waitLong := false
        transition := "Long candidate recorded"
    if shortCandidate
        lastKind := bearRetest ? "Short break retest" : "Short zone rejection"
        lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
        lastEntry := close
        lastStop := shortStop
        lastTarget := close - shortRisk * targetR
        waitShort := false
        transition := "Short candidate recorded"
    if longCandidate or shortCandidate
        currentState := "Candidate on last closed bar"
        nextCondition := "Review the preview levels and pattern. No order was placed."
    else if conflict
        currentState := "Both directions detected"
        nextCondition := "No candidate recorded on this bar."
    else if longPattern or shortPattern
        currentState := "Pattern without usable stop distance"
        nextCondition := "No candidate recorded on this bar."
    else if retestEnded
        currentState := "Retest ended without a candidate"
        nextCondition := transition + ". A new break can start another retest."
    else if waitLong
        currentState := "Waiting for long retest"
        nextCondition := "A later bar must touch the frozen band and close above it."
    else if waitShort
        currentState := "Waiting for short retest"
        nextCondition := "A later bar must touch the frozen band and close below it."
    else if na(supportBottom) and na(resistanceTop)
        currentState := "Waiting for confirmed zones"
        nextCondition := "Pivots need source bars on both sides to confirm."
    else
        currentState := "No pending retest"
        nextCondition := "Watch for a zone rejection or a close through a zone."
    lastClosedIndex := bar_index
    if transition != ""
        lastTransition := transition
        transitionTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)

// Suppress an older band if it overlaps an active band. Among older
// bands, a newer pivot has priority. Equal timestamps favor a high.
f_overlap(float aLo, float aHi, float bLo, float bHi) =>
    not na(aLo) and not na(aHi) and not na(bLo) and not na(bHi) and aLo <= bHi and bLo <= aHi

f_blocked(float lo, float hi, int pivotTime, int rank, bool eligible, float otherLo, float otherHi, int otherTime, int otherRank) =>
    eligible and (otherTime > pivotTime or (otherTime == pivotTime and otherRank < rank)) and f_overlap(lo, hi, otherLo, otherHi)

float h1Lo = oldH1 - oldHA1 * zoneAtrWidth
float h1Hi = oldH1 + oldHA1 * zoneAtrWidth
float h2Lo = oldH2 - oldHA2 * zoneAtrWidth
float h2Hi = oldH2 + oldHA2 * zoneAtrWidth
float l1Lo = oldL1 - oldLA1 * zoneAtrWidth
float l1Hi = oldL1 + oldLA1 * zoneAtrWidth
float l2Lo = oldL2 - oldLA2 * zoneAtrWidth
float l2Hi = oldL2 + oldLA2 * zoneAtrWidth
bool h1Eligible = olderPerSide >= 1 and not na(oldHT1) and not na(h1Lo) and not f_overlap(h1Lo, h1Hi, supportBottom, supportTop) and not f_overlap(h1Lo, h1Hi, resistanceBottom, resistanceTop)
bool h2Eligible = olderPerSide >= 2 and not na(oldHT2) and not na(h2Lo) and not f_overlap(h2Lo, h2Hi, supportBottom, supportTop) and not f_overlap(h2Lo, h2Hi, resistanceBottom, resistanceTop)
bool l1Eligible = olderPerSide >= 1 and not na(oldLT1) and not na(l1Lo) and not f_overlap(l1Lo, l1Hi, supportBottom, supportTop) and not f_overlap(l1Lo, l1Hi, resistanceBottom, resistanceTop)
bool l2Eligible = olderPerSide >= 2 and not na(oldLT2) and not na(l2Lo) and not f_overlap(l2Lo, l2Hi, supportBottom, supportTop) and not f_overlap(l2Lo, l2Hi, resistanceBottom, resistanceTop)
bool h1Visible = h1Eligible and not f_blocked(h1Lo, h1Hi, oldHT1, 0, h2Eligible, h2Lo, h2Hi, oldHT2, 1) and not f_blocked(h1Lo, h1Hi, oldHT1, 0, l1Eligible, l1Lo, l1Hi, oldLT1, 2) and not f_blocked(h1Lo, h1Hi, oldHT1, 0, l2Eligible, l2Lo, l2Hi, oldLT2, 3)
bool h2Visible = h2Eligible and not f_blocked(h2Lo, h2Hi, oldHT2, 1, h1Eligible, h1Lo, h1Hi, oldHT1, 0) and not f_blocked(h2Lo, h2Hi, oldHT2, 1, l1Eligible, l1Lo, l1Hi, oldLT1, 2) and not f_blocked(h2Lo, h2Hi, oldHT2, 1, l2Eligible, l2Lo, l2Hi, oldLT2, 3)
bool l1Visible = l1Eligible and not f_blocked(l1Lo, l1Hi, oldLT1, 2, h1Eligible, h1Lo, h1Hi, oldHT1, 0) and not f_blocked(l1Lo, l1Hi, oldLT1, 2, h2Eligible, h2Lo, h2Hi, oldHT2, 1) and not f_blocked(l1Lo, l1Hi, oldLT1, 2, l2Eligible, l2Lo, l2Hi, oldLT2, 3)
bool l2Visible = l2Eligible and not f_blocked(l2Lo, l2Hi, oldLT2, 3, h1Eligible, h1Lo, h1Hi, oldHT1, 0) and not f_blocked(l2Lo, l2Hi, oldLT2, 3, h2Eligible, h2Lo, h2Hi, oldHT2, 1) and not f_blocked(l2Lo, l2Hi, oldLT2, 3, l1Eligible, l1Lo, l1Hi, oldLT1, 2)

color resistanceColor = color.rgb(225, 95, 95)
color supportColor = color.rgb(55, 170, 120)
color pendingColor = color.rgb(55, 155, 205)
bool drawBands = showZones and usableChart
resTopPlot = plot(drawBands ? resistanceTop : na, "Resistance top", color=color.new(resistanceColor, 20), style=plot.style_linebr)
resBottomPlot = plot(drawBands ? resistanceBottom : na, "Resistance bottom", color=color.new(resistanceColor, 20), style=plot.style_linebr)
supTopPlot = plot(drawBands ? supportTop : na, "Support top", color=color.new(supportColor, 20), style=plot.style_linebr)
supBottomPlot = plot(drawBands ? supportBottom : na, "Support bottom", color=color.new(supportColor, 20), style=plot.style_linebr)
fill(resTopPlot, resBottomPlot, color=color.new(resistanceColor, 88), title="Resistance band")
fill(supTopPlot, supBottomPlot, color=color.new(supportColor, 88), title="Support band")
plot(drawBands and waitLong ? flippedSupportTop : na, "Pending long band top", color=pendingColor, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitLong ? flippedSupportBottom : na, "Pending long band bottom", color=pendingColor, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitShort ? flippedResistanceTop : na, "Pending short band top", color=color.orange, linewidth=2, style=plot.style_linebr)
plot(drawBands and waitShort ? flippedResistanceBottom : na, "Pending short band bottom", color=color.orange, linewidth=2, style=plot.style_linebr)

// Neutral bands are older reference pivots. Plots start when the
// confirmed source value is available and are never shifted backwards.
color contextColor = color.rgb(140, 151, 168)
bool drawH1 = drawBands and h1Visible
bool drawH2 = drawBands and h2Visible
bool drawL1 = drawBands and l1Visible
bool drawL2 = drawBands and l2Visible
// Leave a gap when a slot changes identity, so unrelated pivots do not join.
bool plotH1 = drawH1 and not na(oldHT1[1]) and oldHT1 == oldHT1[1]
bool plotH2 = drawH2 and not na(oldHT2[1]) and oldHT2 == oldHT2[1]
bool plotL1 = drawL1 and not na(oldLT1[1]) and oldLT1 == oldLT1[1]
bool plotL2 = drawL2 and not na(oldLT2[1]) and oldLT2 == oldLT2[1]
ctxH1Top = plot(plotH1 ? h1Hi : na, "Prior high 1 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxH1Bot = plot(plotH1 ? h1Lo : na, "Prior high 1 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxH2Top = plot(plotH2 ? h2Hi : na, "Prior high 2 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxH2Bot = plot(plotH2 ? h2Lo : na, "Prior high 2 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL1Top = plot(plotL1 ? l1Hi : na, "Prior low 1 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL1Bot = plot(plotL1 ? l1Lo : na, "Prior low 1 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL2Top = plot(plotL2 ? l2Hi : na, "Prior low 2 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL2Bot = plot(plotL2 ? l2Lo : na, "Prior low 2 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
fill(ctxH1Top, ctxH1Bot, color=color.new(contextColor, 95), title="Prior high 1 band", fillgaps=false)
fill(ctxH2Top, ctxH2Bot, color=color.new(contextColor, 95), title="Prior high 2 band", fillgaps=false)
fill(ctxL1Top, ctxL1Bot, color=color.new(contextColor, 95), title="Prior low 1 band", fillgaps=false)
fill(ctxL2Top, ctxL2Bot, color=color.new(contextColor, 95), title="Prior low 2 band", fillgaps=false)

plotshape(showMarkers and longCandidate and bullRetest, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=pendingColor, size=size.tiny, text="RT+")
plotshape(showMarkers and shortCandidate and bearRetest, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="RT-")
plotshape(showMarkers and longCandidate and not bullRetest, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=supportColor, size=size.tiny, text="ZR+")
plotshape(showMarkers and shortCandidate and not bearRetest, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=resistanceColor, size=size.tiny, text="ZR-")

// Explain the last closed bar without changing any candidate conditions.
var string lastExplanation = "Waiting for a closed chart bar."
if usableChart and barstate.isconfirmed
    if longCandidate or shortCandidate
        lastExplanation := bullRetest or bearRetest ? "A later bar touched the frozen band and closed back beyond it." : "A bar touched the latest band and closed away from it."
    else if conflict
        lastExplanation := "Both directions matched. No candidate was recorded."
    else if longPattern or shortPattern
        lastExplanation := "The pattern matched, but the stop preview distance was unavailable or at most one tick."
    else if retestEnded
        lastExplanation := transition + ". A new break is needed for another retest."
    else if waitLong
        if bar_index == longBreakBar
            lastExplanation := "The break armed a long retest. A later bar must touch the frozen band."
        else if not longTouch
            lastExplanation := "The waiting bar did not touch the frozen long band."
        else if close <= flippedSupportTop
            lastExplanation := "The bar touched the band but did not close above its upper edge."
        else
            lastExplanation := "The close was above the band, but the candle did not close above its open."
    else if waitShort
        if bar_index == shortBreakBar
            lastExplanation := "The break armed a short retest. A later bar must touch the frozen band."
        else if not shortTouch
            lastExplanation := "The waiting bar did not touch the frozen short band."
        else if close >= flippedResistanceBottom
            lastExplanation := "The bar touched the band but did not close below its lower edge."
        else
            lastExplanation := "The close was below the band, but the candle did not close below its open."
    else if not useRejections and not useBreakRetest
        lastExplanation := "Both pattern options are turned off."
    else if useBreakRetest and ((newResistance and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop) or (newSupport and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom))
        lastExplanation := "A new pivot band appeared on this bar. A break requires a crossing of an existing band."
    else if useRejections and inSupport and inResistance
        lastExplanation := "The bar touched both latest bands without a qualifying rejection."
    else if useRejections and inSupport
        lastExplanation := "Support was touched. A rejection needs a close above the band and above the open."
    else if useRejections and inResistance
        lastExplanation := "Resistance was touched. A rejection needs a close below the band and below the open."
    else if na(supportBottom) and na(resistanceTop)
        lastExplanation := "No confirmed pivot bands are available yet."
    else
        lastExplanation := "No enabled pattern matched on this closed bar."

f_price(float value) =>
    na(value) ? "—" : str.tostring(value, format.mintick)

// Compare the last closed chart price with bands from that same bar.
f_bandPosition(float price, float bottom, float top, string name) =>
    na(price) or na(bottom) or na(top) ? name + " unavailable" : (price > top ? "above " : price < bottom ? "below " : "inside ") + name

// Last-bar labels identify context bands and the source confirmation time.
f_contextLabel(label previous, bool visible, float price, string name, int confirmedAt) =>
    label result = previous
    if visible and showContextLabels and not na(price) and not na(confirmedAt)
        string tip = "Reference only · source " + zoneTf + " · confirmed " + str.format_time(confirmedAt, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
        if na(result)
            result := label.new(bar_index + 2, price, name, xloc=xloc.bar_index, style=label.style_label_left, color=color.rgb(70, 79, 94), textcolor=color.white, size=size.tiny, tooltip=tip)
        else
            label.set_xy(result, bar_index + 2, price)
            label.set_text(result, name)
            label.set_tooltip(result, tip)
    else
        if not na(result)
            label.delete(result)
            result := na
    result

var label h1Label = na
var label h2Label = na
var label l1Label = na
var label l2Label = na
if barstate.islast
    h1Label := f_contextLabel(h1Label, drawH1, oldH1, "Prior high 1", oldHC1)
    h2Label := f_contextLabel(h2Label, drawH2, oldH2, "Prior high 2", oldHC2)
    l1Label := f_contextLabel(l1Label, drawL1, oldL1, "Prior low 1", oldLC1)
    l2Label := f_contextLabel(l2Label, drawL2, oldL2, "Prior low 2", oldLC2)

float guideClose = barstate.isconfirmed ? close : close[1]
float guideSupportBottom = barstate.isconfirmed ? supportBottom : supportBottom[1]
float guideSupportTop = barstate.isconfirmed ? supportTop : supportTop[1]
float guideResistanceBottom = barstate.isconfirmed ? resistanceBottom : resistanceBottom[1]
float guideResistanceTop = barstate.isconfirmed ? resistanceTop : resistanceTop[1]

var table panel = table.new(position.top_right, 2, 12, border_width=1, border_color=color.new(color.gray, 55))
if barstate.islast
    if showPanel
        color labelBg = color.rgb(34, 43, 55)
        color valueBg = color.rgb(19, 27, 37)
        string stateText = usableChart ? currentState : "Paused on synthetic-price chart"
        string nextText = usableChart ? nextCondition : "Switch to regular candles to review candidates."
        string bandText = waitLong ? f_price(flippedSupportBottom) + "–" + f_price(flippedSupportTop) : waitShort ? f_price(flippedResistanceBottom) + "–" + f_price(flippedResistanceTop) : "No pending retest band"
        if waitLong or waitShort
            int breakIndex = waitLong ? longBreakBar : shortBreakBar
            bandText += " · " + str.tostring(lastClosedIndex - breakIndex) + "/" + str.tostring(retestBars) + " bars"
        string lastText = lastKind + (lastTime == "" ? "" : " · " + lastTime + " " + syminfo.timezone)
        string transitionText = lastTransition + (transitionTime == "" ? "" : " · " + transitionTime + " " + syminfo.timezone)
        string levelsText = na(lastEntry) ? "No preview yet" : "Entry " + f_price(lastEntry) + " / stop " + f_price(lastStop) + " / target " + f_price(lastTarget)
        string contextText = not usableChart ? "Paused on synthetic-price chart" : "Close " + f_price(guideClose) + " · " + f_bandPosition(guideClose, guideSupportBottom, guideSupportTop, "support pivot") + " · " + f_bandPosition(guideClose, guideResistanceBottom, guideResistanceTop, "resistance pivot")
        table.cell(panel, 0, 0, "QSS Zone Context", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 0, "Study draft · " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 1, stateText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 2, "What to watch", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 2, nextText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 3, "Pending band", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 3, bandText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 4, "Last candidate", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 4, lastText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 5, "Last preview", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 5, levelsText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 6, "Last transition", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 6, transitionText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 7, "Close vs pivot bands", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 7, contextText, bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 8, "Markers", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 8, "ZR = rejection · RT = break retest · + long / − short", bgcolor=valueBg, text_color=color.white)
        table.cell(panel, 0, 9, "Study only", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 9, "No orders. Preview uses the candidate close.", bgcolor=valueBg, text_color=color.silver)
        int contextCount = (drawH1 ? 1 : 0) + (drawH2 ? 1 : 0) + (drawL1 ? 1 : 0) + (drawL2 ? 1 : 0)
        string contextNote = not drawBands ? "Bands hidden or paused" : str.tostring(contextCount) + " gray bands · reference only"
        table.cell(panel, 0, 10, "Older pivots", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 10, contextNote, bgcolor=valueBg, text_color=color.silver)
        table.cell(panel, 0, 11, "Why this bar", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 11, usableChart ? lastExplanation : "Switch to regular candles.", bgcolor=valueBg, text_color=color.white)
    else
        table.clear(panel, 0, 0, 1, 11)

alertcondition(longCandidate, "Long zone candidate", "QSS Zone Context: long candidate on a closed chart bar. Study only.")
alertcondition(shortCandidate, "Short zone candidate", "QSS Zone Context: short candidate on a closed chart bar. Study only.")
```

### Reconstruct README_qss_zone_context_study.md

```markdown
# QSS Zone Retest Context Study Draft

## What this draft is

[qss_zone_context_study_draft.pine](qss_zone_context_study_draft.pine) is a separate educational indicator derived from the guided zone study. It adds a small set of older confirmed pivot bands for chart context. The existing guided study, strategy draft and original module remain unchanged.

The [interactive beginner walkthrough](qss_zone_context_walkthrough.html) uses made-up prices to show the difference between the latest band, an older reference, a pending retest and a cancelled retest. It includes a chart glossary and a question about which band can affect a candidate.

The older bands never generate candidates, move a stop or target, arm a retest, or trigger an alert. The candidate rules still use the latest higher-timeframe high and low and the frozen band of an armed break. This draft does not place or simulate orders. It has not been compiled or reviewed in TradingView.

## Why add context

The guided study displays only the latest high and low pivot bands. A newer pivot can replace an older level that a person still considers relevant. Public examples show ways to retain pivot history, and TradingView's [data structures guide](https://www.tradingview.com/pine-script-docs/faq/data-structures/) illustrates a bounded queue of pivot lines. The draft uses a small, fixed set of prior pivots for context. It makes no claim that these are the most important levels or that they improve trade results.

## How to read the chart

- The colored bands are the latest support and resistance pivot bands used by the existing candidate rules.
- A pending break and retest uses its own frozen band. The panel identifies the waiting state and the next condition.
- Gray bands are older pivot references. Their labels say **Prior high** or **Prior low**. A prior high may now be below price, and a prior low may be above it. The label describes the historical pivot's type.
- Hover over an older label to see its source timeframe and the source bar's confirmation time in the symbol's time zone.
- The panel reports how many gray references are eligible for display. A reference can disappear when it overlaps a newer band or when the input changes.
- **Why this bar** explains the outcome of the last closed chart bar. It can distinguish an armed break, an untouched band, a touch that closed inside the band, a candle pointing the wrong way, a cancelled or expired setup, and an unusable stop preview. It describes the rule outcome and does not recommend a trade.
- Candidate markers retain the guided study's meaning. ZR denotes a same-bar zone rejection, and RT denotes a later break retest. A marker is an educational candidate on a closed chart bar. It does not indicate a fill.

The chart must use regular prices for candidates and context to appear. The source timeframe must be higher than the chart timeframe. Turning off **Show zone bands** also hides the gray references and their labels. Turning off **Label older bands** leaves the gray bands visible. Set **Older pivots per side** to zero to return to the latest-band view. The default is one older high and one older low, subject to the overlap rules. The maximum is two older highs and two older lows.

## Where the bands come from

1. On the selected higher timeframe, the script identifies pivot highs and lows using the same left and right bar settings as the guided study.
2. A pivot becomes known after the required right-side source bars have completed. The script records the pivot price, its source-bar time, the ATR at the pivot, and the close time of the confirming source bar.
3. The latest high and low continue to drive the guided study. Occurrences one and two before each latest pivot supply the optional older references.
4. Each band extends above and below its pivot price by the configured fraction of that pivot bar's ATR. Its width remains tied to that pivot.
5. The higher-timeframe requests use completed source values. A reference becomes available to the chart when the confirmed value is delivered from the next source interval. Session gaps can delay its appearance.
6. Gray plots have no backward offset. A slot leaves a gap when its pivot identity changes, so unrelated levels do not connect diagonally. A short-lived reference can consequently have a label before a continuous plotted segment is visible.

TradingView explains the visual risk of placing confirmed pivots on earlier bars in its [repainting documentation](https://www.tradingview.com/pine-script-docs/concepts/repainting/). The time of the pivot and the time it became knowable are different.

## How overlapping bands are handled

An older band that touches or overlaps either latest colored band is hidden. Among eligible older bands, a newer pivot has priority over an overlapping older pivot. Equal pivot times favor a high before a low. The comparison is conservative. A band can be suppressed by a newer eligible band even when that newer band is itself suppressed by another older reference.

The script hides overlaps. It does not merge them, count touches, rank by strength, remove broken levels, or select the nearest level to price. A gray band can be far away or already crossed. Those limitations matter when deciding whether the display helps a beginner. The gray references have no effect on the guided study's candidate state.

## Walk through a hypothetical example

Suppose a latest resistance band spans 100 to 102 and an older high band spans 95 to 97. The colored 100 to 102 band is the current pivot used by the candidate rules. The gray 95 to 97 band supplies historical context. A close above 102 can arm a long retest under the existing rules. A later bar must overlap the frozen 100 to 102 band and close above it with the required candle direction to confirm a long retest candidate. The older gray band cannot arm or confirm that candidate.

If a new older band spans 101 to 103, it overlaps the current colored band and is hidden. If the waiting retest closes below the frozen band's lower edge, the existing rules cancel that waiting setup. A close inside the band does not complete the retest. These prices are illustrative and do not describe an observed trade.

For example, a waiting long retest with a frozen band from 100 to 102 could have a later candle with a low of 101 and a close of 101.50. The panel would explain that the bar touched the band without closing above its upper edge. A subsequent candle that touches the band, closes above 102 and closes above its own open can satisfy the retest conditions, subject to the existing candidate and stop checks.

The candle's **open** is its starting price and its **close** is its ending price. Its **high** and **low** are the highest and lowest prices during that candle. A touch means the candle's high-to-low range overlaps the band. A close above a band means the ending price is above the band's upper edge.

## What still needs review

The script has not been compiled or run in TradingView. In a future authorized review, inspect the source-timeframe change, pivot availability, label tooltips, gap behavior, overlapping references and the regular-candle restriction. Confirm that the guided and context drafts produce the same candidates under identical settings. No such comparison has been run.

Ask a beginner to identify the colored band that can trigger a candidate, distinguish it from a gray reference, and explain why a break can be waiting for a later bar. Ask them to explain the **Why this bar** message in their own words. Observe whether gray references improve understanding or add clutter. The lesson and panel have not been evaluated with novice users.

The interactive walkthrough has not been rendered or evaluated with learners. It is a teaching draft.

Any future change to level selection, retest logic or volume filtering should be a separate, explicitly defined research question. A visual improvement does not establish a profitable trading rule. Performance claims require appropriate costs, an untouched evaluation period and a record of the variants considered.

## Files and boundaries

- [Guided study](qss_zone_retest_guided_draft.pine) remains the baseline for candidate logic.
- [Paired strategy](qss_zone_retest_strategy_draft.pine) remains the separate simulation draft.
- The context study is a separate local draft. No source was sent to TradingView, no alert was created, and no order or performance test was run for this draft.
```

### Reconstruct build_zone_context_study.py

```python
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
source = (ROOT / "outputs/qss_zone_retest_guided_draft.pine").read_text()


def replace_once(before: str, after: str) -> None:
    global source
    if source.count(before) != 1:
        raise ValueError(f"Expected one source section, found {source.count(before)}")
    source = source.replace(before, after, 1)


replace_once(
    'indicator("QSS Zone Retest [Guided Study Draft]", shorttitle="QSS Zone", overlay=true)',
    'indicator("QSS Zone Retest [Context Study Draft]", shorttitle="Zone Context", overlay=true, max_labels_count=20)',
)
replace_once(
    "// See README_qss_zone_retest_guided_draft.md for differences and limitations.",
    "// Derived from the guided study without changing its candidate rules.\n"
    "// See README_qss_zone_context_study.md for differences and limitations.",
)
replace_once(
    '"QSS Zone Guide", bgcolor=labelBg',
    '"QSS Zone Context", bgcolor=labelBg',
)
replace_once(
    'alertcondition(longCandidate, "Long zone candidate", "QSS Zone Guide: long candidate on a closed chart bar. Study only.")',
    'alertcondition(longCandidate, "Long zone candidate", "QSS Zone Context: long candidate on a closed chart bar. Study only.")',
)
replace_once(
    'alertcondition(shortCandidate, "Short zone candidate", "QSS Zone Guide: short candidate on a closed chart bar. Study only.")',
    'alertcondition(shortCandidate, "Short zone candidate", "QSS Zone Context: short candidate on a closed chart bar. Study only.")',
)
replace_once(
    'bool showPanel = input.bool(true, "Show guided panel", group="Display")',
    '''bool showPanel = input.bool(true, "Show guided panel", group="Display")
int olderPerSide = input.int(1, "Older pivots per side", minval=0, maxval=2, group="Context only", tooltip="Older bands are reference only. They never trigger a candidate.")
bool showContextLabels = input.bool(true, "Label older bands", group="Context only")''',
)
replace_once(
    "// The guided study pauses candidates on synthetic-price charts.",
    '''// Older confirmed pivots provide chart context only. They do not feed the
// rejection, break, retest, preview or alert conditions below.
f_olderLevels() =>
    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
    float a = ta.atr(atrLength)
    float h1 = ta.valuewhen(not na(ph), ph, 1)
    float h2 = ta.valuewhen(not na(ph), ph, 2)
    float l1 = ta.valuewhen(not na(pl), pl, 1)
    float l2 = ta.valuewhen(not na(pl), pl, 2)
    float ha1 = ta.valuewhen(not na(ph), a[pivotRight], 1)
    float ha2 = ta.valuewhen(not na(ph), a[pivotRight], 2)
    float la1 = ta.valuewhen(not na(pl), a[pivotRight], 1)
    float la2 = ta.valuewhen(not na(pl), a[pivotRight], 2)
    int ht1 = ta.valuewhen(not na(ph), time[pivotRight], 1)
    int ht2 = ta.valuewhen(not na(ph), time[pivotRight], 2)
    int lt1 = ta.valuewhen(not na(pl), time[pivotRight], 1)
    int lt2 = ta.valuewhen(not na(pl), time[pivotRight], 2)
    int hc1 = ta.valuewhen(not na(ph), time_close, 1)
    int hc2 = ta.valuewhen(not na(ph), time_close, 2)
    int lc1 = ta.valuewhen(not na(pl), time_close, 1)
    int lc2 = ta.valuewhen(not na(pl), time_close, 2)
    [h1[1], ha1[1], ht1[1], hc1[1], h2[1], ha2[1], ht2[1], hc2[1], l1[1], la1[1], lt1[1], lc1[1], l2[1], la2[1], lt2[1], lc2[1]]

[oldH1, oldHA1, oldHT1, oldHC1, oldH2, oldHA2, oldHT2, oldHC2, oldL1, oldLA1, oldLT1, oldLC1, oldL2, oldLA2, oldLT2, oldLC2] = request.security(
     syminfo.tickerid, zoneTf, f_olderLevels(),
     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

// The guided study pauses candidates on synthetic-price charts.''',
)
replace_once(
    "color resistanceColor = color.rgb(225, 95, 95)",
    '''// Suppress an older band if it overlaps an active band. Among older
// bands, a newer pivot has priority. Equal timestamps favor a high.
f_overlap(float aLo, float aHi, float bLo, float bHi) =>
    not na(aLo) and not na(aHi) and not na(bLo) and not na(bHi) and aLo <= bHi and bLo <= aHi

f_blocked(float lo, float hi, int pivotTime, int rank, bool eligible, float otherLo, float otherHi, int otherTime, int otherRank) =>
    eligible and (otherTime > pivotTime or (otherTime == pivotTime and otherRank < rank)) and f_overlap(lo, hi, otherLo, otherHi)

float h1Lo = oldH1 - oldHA1 * zoneAtrWidth
float h1Hi = oldH1 + oldHA1 * zoneAtrWidth
float h2Lo = oldH2 - oldHA2 * zoneAtrWidth
float h2Hi = oldH2 + oldHA2 * zoneAtrWidth
float l1Lo = oldL1 - oldLA1 * zoneAtrWidth
float l1Hi = oldL1 + oldLA1 * zoneAtrWidth
float l2Lo = oldL2 - oldLA2 * zoneAtrWidth
float l2Hi = oldL2 + oldLA2 * zoneAtrWidth
bool h1Eligible = olderPerSide >= 1 and not na(oldHT1) and not na(h1Lo) and not f_overlap(h1Lo, h1Hi, supportBottom, supportTop) and not f_overlap(h1Lo, h1Hi, resistanceBottom, resistanceTop)
bool h2Eligible = olderPerSide >= 2 and not na(oldHT2) and not na(h2Lo) and not f_overlap(h2Lo, h2Hi, supportBottom, supportTop) and not f_overlap(h2Lo, h2Hi, resistanceBottom, resistanceTop)
bool l1Eligible = olderPerSide >= 1 and not na(oldLT1) and not na(l1Lo) and not f_overlap(l1Lo, l1Hi, supportBottom, supportTop) and not f_overlap(l1Lo, l1Hi, resistanceBottom, resistanceTop)
bool l2Eligible = olderPerSide >= 2 and not na(oldLT2) and not na(l2Lo) and not f_overlap(l2Lo, l2Hi, supportBottom, supportTop) and not f_overlap(l2Lo, l2Hi, resistanceBottom, resistanceTop)
bool h1Visible = h1Eligible and not f_blocked(h1Lo, h1Hi, oldHT1, 0, h2Eligible, h2Lo, h2Hi, oldHT2, 1) and not f_blocked(h1Lo, h1Hi, oldHT1, 0, l1Eligible, l1Lo, l1Hi, oldLT1, 2) and not f_blocked(h1Lo, h1Hi, oldHT1, 0, l2Eligible, l2Lo, l2Hi, oldLT2, 3)
bool h2Visible = h2Eligible and not f_blocked(h2Lo, h2Hi, oldHT2, 1, h1Eligible, h1Lo, h1Hi, oldHT1, 0) and not f_blocked(h2Lo, h2Hi, oldHT2, 1, l1Eligible, l1Lo, l1Hi, oldLT1, 2) and not f_blocked(h2Lo, h2Hi, oldHT2, 1, l2Eligible, l2Lo, l2Hi, oldLT2, 3)
bool l1Visible = l1Eligible and not f_blocked(l1Lo, l1Hi, oldLT1, 2, h1Eligible, h1Lo, h1Hi, oldHT1, 0) and not f_blocked(l1Lo, l1Hi, oldLT1, 2, h2Eligible, h2Lo, h2Hi, oldHT2, 1) and not f_blocked(l1Lo, l1Hi, oldLT1, 2, l2Eligible, l2Lo, l2Hi, oldLT2, 3)
bool l2Visible = l2Eligible and not f_blocked(l2Lo, l2Hi, oldLT2, 3, h1Eligible, h1Lo, h1Hi, oldHT1, 0) and not f_blocked(l2Lo, l2Hi, oldLT2, 3, h2Eligible, h2Lo, h2Hi, oldHT2, 1) and not f_blocked(l2Lo, l2Hi, oldLT2, 3, l1Eligible, l1Lo, l1Hi, oldLT1, 2)

color resistanceColor = color.rgb(225, 95, 95)''',
)
replace_once(
    'plotshape(showMarkers and longCandidate and bullRetest,',
    '''// Neutral bands are older reference pivots. Plots start when the
// confirmed source value is available and are never shifted backwards.
color contextColor = color.rgb(140, 151, 168)
bool drawH1 = drawBands and h1Visible
bool drawH2 = drawBands and h2Visible
bool drawL1 = drawBands and l1Visible
bool drawL2 = drawBands and l2Visible
// Leave a gap when a slot changes identity, so unrelated pivots do not join.
bool plotH1 = drawH1 and not na(oldHT1[1]) and oldHT1 == oldHT1[1]
bool plotH2 = drawH2 and not na(oldHT2[1]) and oldHT2 == oldHT2[1]
bool plotL1 = drawL1 and not na(oldLT1[1]) and oldLT1 == oldLT1[1]
bool plotL2 = drawL2 and not na(oldLT2[1]) and oldLT2 == oldLT2[1]
ctxH1Top = plot(plotH1 ? h1Hi : na, "Prior high 1 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxH1Bot = plot(plotH1 ? h1Lo : na, "Prior high 1 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxH2Top = plot(plotH2 ? h2Hi : na, "Prior high 2 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxH2Bot = plot(plotH2 ? h2Lo : na, "Prior high 2 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL1Top = plot(plotL1 ? l1Hi : na, "Prior low 1 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL1Bot = plot(plotL1 ? l1Lo : na, "Prior low 1 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL2Top = plot(plotL2 ? l2Hi : na, "Prior low 2 top", color=color.new(contextColor, 45), style=plot.style_linebr)
ctxL2Bot = plot(plotL2 ? l2Lo : na, "Prior low 2 bottom", color=color.new(contextColor, 45), style=plot.style_linebr)
fill(ctxH1Top, ctxH1Bot, color=color.new(contextColor, 95), title="Prior high 1 band", fillgaps=false)
fill(ctxH2Top, ctxH2Bot, color=color.new(contextColor, 95), title="Prior high 2 band", fillgaps=false)
fill(ctxL1Top, ctxL1Bot, color=color.new(contextColor, 95), title="Prior low 1 band", fillgaps=false)
fill(ctxL2Top, ctxL2Bot, color=color.new(contextColor, 95), title="Prior low 2 band", fillgaps=false)

plotshape(showMarkers and longCandidate and bullRetest,''',
)
replace_once(
    "float guideClose = barstate.isconfirmed ? close : close[1]",
    '''// Last-bar labels identify context bands and the source confirmation time.
f_contextLabel(label previous, bool visible, float price, string name, int confirmedAt) =>
    label result = previous
    if visible and showContextLabels and not na(price) and not na(confirmedAt)
        string tip = "Reference only · source " + zoneTf + " · confirmed " + str.format_time(confirmedAt, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
        if na(result)
            result := label.new(bar_index + 2, price, name, xloc=xloc.bar_index, style=label.style_label_left, color=color.rgb(70, 79, 94), textcolor=color.white, size=size.tiny, tooltip=tip)
        else
            label.set_xy(result, bar_index + 2, price)
            label.set_text(result, name)
            label.set_tooltip(result, tip)
    else
        if not na(result)
            label.delete(result)
            result := na
    result

var label h1Label = na
var label h2Label = na
var label l1Label = na
var label l2Label = na
if barstate.islast
    h1Label := f_contextLabel(h1Label, drawH1, oldH1, "Prior high 1", oldHC1)
    h2Label := f_contextLabel(h2Label, drawH2, oldH2, "Prior high 2", oldHC2)
    l1Label := f_contextLabel(l1Label, drawL1, oldL1, "Prior low 1", oldLC1)
    l2Label := f_contextLabel(l2Label, drawL2, oldL2, "Prior low 2", oldLC2)

float guideClose = barstate.isconfirmed ? close : close[1]''',
)
replace_once(
    "f_price(float value) =>",
    '''// Explain the last closed bar without changing any candidate conditions.
var string lastExplanation = "Waiting for a closed chart bar."
if usableChart and barstate.isconfirmed
    if longCandidate or shortCandidate
        lastExplanation := bullRetest or bearRetest ? "A later bar touched the frozen band and closed back beyond it." : "A bar touched the latest band and closed away from it."
    else if conflict
        lastExplanation := "Both directions matched. No candidate was recorded."
    else if longPattern or shortPattern
        lastExplanation := "The pattern matched, but the stop preview distance was unavailable or at most one tick."
    else if retestEnded
        lastExplanation := transition + ". A new break is needed for another retest."
    else if waitLong
        if bar_index == longBreakBar
            lastExplanation := "The break armed a long retest. A later bar must touch the frozen band."
        else if not longTouch
            lastExplanation := "The waiting bar did not touch the frozen long band."
        else if close <= flippedSupportTop
            lastExplanation := "The bar touched the band but did not close above its upper edge."
        else
            lastExplanation := "The close was above the band, but the candle did not close above its open."
    else if waitShort
        if bar_index == shortBreakBar
            lastExplanation := "The break armed a short retest. A later bar must touch the frozen band."
        else if not shortTouch
            lastExplanation := "The waiting bar did not touch the frozen short band."
        else if close >= flippedResistanceBottom
            lastExplanation := "The bar touched the band but did not close below its lower edge."
        else
            lastExplanation := "The close was below the band, but the candle did not close below its open."
    else if not useRejections and not useBreakRetest
        lastExplanation := "Both pattern options are turned off."
    else if useBreakRetest and ((newResistance and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop) or (newSupport and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom))
        lastExplanation := "A new pivot band appeared on this bar. A break requires a crossing of an existing band."
    else if useRejections and inSupport and inResistance
        lastExplanation := "The bar touched both latest bands without a qualifying rejection."
    else if useRejections and inSupport
        lastExplanation := "Support was touched. A rejection needs a close above the band and above the open."
    else if useRejections and inResistance
        lastExplanation := "Resistance was touched. A rejection needs a close below the band and below the open."
    else if na(supportBottom) and na(resistanceTop)
        lastExplanation := "No confirmed pivot bands are available yet."
    else
        lastExplanation := "No enabled pattern matched on this closed bar."

f_price(float value) =>''',
)
replace_once(
    "table.new(position.top_right, 2, 10,",
    "table.new(position.top_right, 2, 12,",
)
replace_once(
    '''        table.cell(panel, 1, 9, "No orders. Preview uses the candidate close.", bgcolor=valueBg, text_color=color.silver)''',
    '''        table.cell(panel, 1, 9, "No orders. Preview uses the candidate close.", bgcolor=valueBg, text_color=color.silver)
        int contextCount = (drawH1 ? 1 : 0) + (drawH2 ? 1 : 0) + (drawL1 ? 1 : 0) + (drawL2 ? 1 : 0)
        string contextNote = not drawBands ? "Bands hidden or paused" : str.tostring(contextCount) + " gray bands · reference only"
        table.cell(panel, 0, 10, "Older pivots", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 10, contextNote, bgcolor=valueBg, text_color=color.silver)
        table.cell(panel, 0, 11, "Why this bar", bgcolor=labelBg, text_color=color.white)
        table.cell(panel, 1, 11, usableChart ? lastExplanation : "Switch to regular candles.", bgcolor=valueBg, text_color=color.white)''',
)
replace_once("table.clear(panel, 0, 0, 1, 9)", "table.clear(panel, 0, 0, 1, 11)")

(ROOT / "outputs/qss_zone_context_study_draft.pine").write_text(source)
```


## Context study explanation panel · 2026-12-18

The reconstructed context study now includes a **Why this bar** row for the last closed bar. It explains the observed rule outcome, including waiting, incomplete touches, cancellation, conflicts and unusable stop previews. The candidate rules remain unchanged. This is an uncompiled draft and has not been reviewed with beginners.


## Context study beginner walkthrough · 2026-12-18

A local interactive lesson uses hypothetical candles to explain the active band, older reference, pending retest and cancellation. It includes a glossary and a comprehension question. It has not been rendered or evaluated with learners. The full file follows for reconstruction in outputs/.

### Reconstruct qss_zone_context_walkthrough.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS Zone Context | Beginner walkthrough</title>
<style>
:root{color-scheme:dark;--bg:#101722;--card:#192434;--line:#394c62;--ink:#f1f5fa;--muted:#b8c8d8;--blue:#91caff;--green:#68dfb0;--red:#ff959c;--gray:#a0aabd;--pending:#77d6f2}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,sans-serif}main{max-width:1080px;margin:auto;padding:28px 16px 48px}h1,h2,h3,p{margin:0 0 10px}h1{font-size:clamp(30px,5vw,46px);line-height:1.12;letter-spacing:-.035em}h2{font-size:24px}h3{font-size:18px}.eyebrow{color:var(--blue);font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:750}.muted,small{color:var(--muted)}.card{margin-top:18px;background:var(--card);border:1px solid var(--line);border-radius:15px;padding:18px}.notice{border-left:3px solid var(--blue);padding:7px 12px;color:var(--muted);margin-top:16px}.layout{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(220px,.75fr);gap:16px;align-items:start}.chart{display:block;width:100%;height:auto;background:#111a26;border-radius:10px}.legend,.controls,.steps,.choices{display:flex;gap:9px;flex-wrap:wrap;align-items:center}.legend{margin:9px 0;color:var(--muted);font-size:13px}.key{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:5px}button{font:inherit;color:var(--ink);background:#26364a;border:1px solid #52677d;border-radius:8px;padding:7px 11px;cursor:pointer}button:disabled{opacity:.45;cursor:default}button:focus-visible{outline:3px solid var(--blue);outline-offset:2px}button[aria-pressed=true],button[aria-current=step]{background:#195e9e;border-color:var(--blue)}.steps{margin:12px 0}.steps button{font-size:13px}.controls{justify-content:space-between;margin-top:12px}.facts{margin:0}.facts div{padding:7px 0;border-bottom:1px solid var(--line)}.facts dt{font-size:13px;color:var(--muted)}.facts dd{margin:0;font-weight:650}.status{font-size:13px;color:var(--blue);font-weight:700}.feedback{color:var(--blue);min-height:1.5em;margin-top:10px}.terms{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.term{border:1px solid var(--line);border-radius:9px;padding:11px}.term p{font-size:14px;color:var(--muted);margin:0}a{color:var(--blue)}svg text{font-family:system-ui,-apple-system,sans-serif}@media(max-width:760px){.layout,.terms{grid-template-columns:1fr}.card{padding:13px}}
</style>
</head>
<body>
<main>
<header>
<p class="eyebrow">QSS learning guide</p>
<h1>Read the active band and older references</h1>
<p class="muted">Move through a break and retest one candle at a time. Switch the ending to see what happens when price closes back through the band.</p>
</header>
<p class="notice">This is a made-up price example for learning the draft's rules. It contains no live prices, trade instructions, or performance results.</p>
<section class="card" aria-labelledby="walk-title">
<p class="eyebrow">Interactive example</p>
<h2 id="walk-title">A resistance band from 100 to 102</h2>
<p class="muted">The gray band from 95 to 97 is an older pivot high. It is visible for context only and cannot trigger a candidate.</p>
<div class="steps" aria-label="Choose the ending">
<button type="button" id="confirm-path" aria-pressed="true">Confirmation ending</button>
<button type="button" id="cancel-path" aria-pressed="false">Cancellation ending</button>
<button type="button" id="older-toggle" aria-pressed="true">Show older reference</button>
</div>
<div class="steps" id="steps" aria-label="Choose a candle"></div>
<div class="layout">
<div>
<svg id="chart" class="chart" viewBox="0 0 760 370" role="img" aria-label="Illustrated price candles and pivot bands"></svg>
<div class="legend">
<span><i class="key" style="background:var(--red)"></i>Latest resistance</span>
<span><i class="key" style="background:var(--pending)"></i>Pending band</span>
<span><i class="key" style="background:var(--gray)"></i>Older reference</span>
<span><i class="key" style="background:var(--green)"></i>Rising candle</span>
</div>
</div>
<aside aria-live="polite">
<p class="status" id="status"></p>
<h3 id="heading"></h3>
<p id="description"></p>
<dl class="facts" id="facts"></dl>
</aside>
</div>
<div class="controls">
<button type="button" id="prev">Previous</button>
<span class="muted" id="progress"></span>
<button type="button" id="next">Next candle</button>
</div>
</section>
<section class="card">
<p class="eyebrow">Check your understanding</p>
<h2>Which band can start a candidate?</h2>
<p class="muted">The colored band is the latest pivot in this example. The gray band is an older reference.</p>
<div class="choices">
<button type="button" data-answer="active">The latest colored band</button>
<button type="button" data-answer="old">The older gray band</button>
<button type="button" data-answer="both">Both bands</button>
</div>
<p class="feedback" id="feedback" aria-live="polite"></p>
</section>
<section class="card">
<h2>Chart words</h2>
<div class="terms">
<div class="term"><h3>Open and close</h3><p>The open is the starting price of a candle. The close is the ending price.</p></div>
<div class="term"><h3>High and low</h3><p>The highest and lowest prices reached during that candle.</p></div>
<div class="term"><h3>Band</h3><p>A range of prices. A touch occurs when the candle's range overlaps it.</p></div>
<div class="term"><h3>Break</h3><p>In this example, a close moves from at or below the band top to above it.</p></div>
<div class="term"><h3>Retest</h3><p>A later candle touches the frozen band and closes beyond it in the break's direction.</p></div>
<div class="term"><h3>Candidate</h3><p>A closed-bar pattern meeting the draft's rules and stop-preview checks. It does not mean an order was filled.</p></div>
</div>
</section>
<p class="notice">The context study is an uncompiled draft. The illustrated path simplifies the existing rules and does not establish whether a candidate would be profitable. The draft also supports other patterns and short-side conditions.</p>
</main>
<script>
const candles = [
 {o:100.5,h:102,l:99.8,c:101.4,label:'Before break',status:'No pending retest',title:'Price is near the latest band',text:'The candle closes inside 100–102. It has not closed above the top, so no long break is armed.'},
 {o:101.4,h:104.3,l:101.2,c:103.6,label:'Break',status:'Long retest armed',title:'The close moves above 102',text:'The previous close was at or below 102. This close is above 102, so the draft can begin waiting for a later touch.'},
 {o:103.6,h:103.9,l:101,c:101.5,label:'Touch',status:'Still waiting',title:'The candle touches the band',text:'The low reaches 101, but the close is 101.5. A touch alone does not confirm a long retest. The close remains inside the band.'}
];
const endings = {
 confirm:{o:101.5,h:104.5,l:101.1,c:104.1,label:'Confirm',status:'Retest conditions met',title:'A later close finishes above the band',text:'The candle overlaps 100–102, closes above 102 and closes above its open. These are the retest conditions. A usable stop preview and no opposite pattern are also required for a candidate.'},
 cancel:{o:101.5,h:101.8,l:98.7,c:99.2,label:'Cancel',status:'Retest cancelled',title:'The close falls below 100',text:'The close is below the frozen band’s lower edge. The waiting long retest is cancelled. A new qualifying break would be needed to arm another one.'}
};
const el=id=>document.getElementById(id);
let step=0,path='confirm',showOlder=true;
function draw(bars){
 const left=55,right=565,top=18,bottom=323,min=94,max=106;
 const y=v=>top+(max-v)/(max-min)*(bottom-top),x=i=>left+65+i*112;
 let s='';
 for(const v of [94,96,98,100,102,104,106]){
   const yy=y(v);s+='<line x1="'+left+'" x2="'+right+'" y1="'+yy+'" y2="'+yy+'" stroke="#344355"/><text x="45" y="'+(yy+4)+'" text-anchor="end" font-size="13" fill="#b8c8d8">'+v+'</text>';
 }
 const band=(lo,hi,color,name)=>'<rect x="'+left+'" y="'+y(hi)+'" width="'+(right-left)+'" height="'+(y(lo)-y(hi))+'" fill="'+color+'" opacity=".19"/><line x1="'+left+'" x2="'+right+'" y1="'+y(hi)+'" y2="'+y(hi)+'" stroke="'+color+'" stroke-dasharray="5 4"/><line x1="'+left+'" x2="'+right+'" y1="'+y(lo)+'" y2="'+y(lo)+'" stroke="'+color+'" stroke-dasharray="5 4"/><text x="576" y="'+(y(hi)+6)+'" fill="'+color+'" font-size="14">'+name+'</text>';
 const pending=step===1||step===2;
 s+=band(100,102,pending?'#77d6f2':'#ff959c',pending?'Frozen retest band':'Latest resistance');
 if(showOlder)s+=band(95,97,'#a0aabd','Older pivot only');
 for(let i=0;i<=step;i++){
   const b=bars[i],xx=x(i),c=b.c>=b.o?'#68dfb0':'#ff959c';
   if(i===step)s+='<rect x="'+(xx-33)+'" y="'+top+'" width="66" height="'+(bottom-top)+'" fill="#91caff" opacity=".08" rx="4"/>';
   s+='<line x1="'+xx+'" x2="'+xx+'" y1="'+y(b.h)+'" y2="'+y(b.l)+'" stroke="'+c+'" stroke-width="3"/><rect x="'+(xx-17)+'" y="'+Math.min(y(b.o),y(b.c))+'" width="34" height="'+Math.max(2,Math.abs(y(b.o)-y(b.c)))+'" fill="'+c+'" rx="2"/><text x="'+xx+'" y="346" text-anchor="middle" fill="#b8c8d8" font-size="13">'+b.label+'</text>';
 }
 el('chart').innerHTML=s;
}
function render(){
 const bars=[...candles,endings[path]],b=bars[step];
 draw(bars);
 el('steps').innerHTML=bars.map((v,i)=>'<button type="button" data-step="'+i+'" '+(i===step?'aria-current="step"':'')+'>'+(i+1)+'. '+v.label+'</button>').join('');
 el('status').textContent=b.status;el('heading').textContent=b.title;el('description').textContent=b.text;
 el('facts').innerHTML=[['Open',b.o],['High',b.h],['Low',b.l],['Close',b.c]].map(v=>'<div><dt>'+v[0]+'</dt><dd>'+v[1].toFixed(1)+'</dd></div>').join('');
 el('progress').textContent='Candle '+(step+1)+' of 4';el('prev').disabled=step===0;el('next').disabled=step===3;
 el('confirm-path').setAttribute('aria-pressed',String(path==='confirm'));el('cancel-path').setAttribute('aria-pressed',String(path==='cancel'));
 el('older-toggle').setAttribute('aria-pressed',String(showOlder));
}
el('steps').addEventListener('click',e=>{const b=e.target.closest('[data-step]');if(b){step=Number(b.dataset.step);render();el('steps').querySelector('[data-step="'+step+'"]').focus();}});
el('prev').addEventListener('click',()=>{step=Math.max(0,step-1);render();});
el('next').addEventListener('click',()=>{step=Math.min(3,step+1);render();});
el('confirm-path').addEventListener('click',()=>{path='confirm';render();});
el('cancel-path').addEventListener('click',()=>{path='cancel';render();});
el('older-toggle').addEventListener('click',()=>{showOlder=!showOlder;render();});
document.querySelector('.choices').addEventListener('click',e=>{
 const b=e.target.closest('[data-answer]');if(b)el('feedback').textContent=b.dataset.answer==='active'?'Correct. The latest colored band participates in the candidate rules.':'The gray band supplies context only. The latest colored band is used by the candidate rules.';
});
render();
</script>
</body>
</html>
```


## FVG size display precision · 2026-12-18

Static review found that the local dashboard draft formatted configured size to two decimals. Small sizes could appear as zero. The revised draft displays up to ten decimal places, labels configured units as estimates, explains missing sizing inputs, and adds unit and cost caveats to alert text. Signal and size calculations remain unchanged. No Pine compile, performance test, or broker action was performed.

After reconstructing the earlier FVG dashboard draft from the source revision and patch above, place it at outputs/qss_fvg_dashboard_draft.pine. Apply the following supplemental patch from the workspace root with `patch -p1`. The original repository indicator remains unchanged.

### Reconstruct FVG dashboard precision patch

```diff
--- a/outputs/qss_fvg_dashboard_draft.pine
+++ b/outputs/qss_fvg_dashboard_draft.pine
@@ -496,8 +496,8 @@
 raw_units = (not na(loss_per_unit) and loss_per_unit > 0) ? (risk_budget_usd / loss_per_unit) : na
 rounded_units = not na(raw_units) ? (math.floor(raw_units / lot_step) * lot_step) : na
 estimated_cash_risk = not na(rounded_units) and not na(loss_per_unit) ? rounded_units * loss_per_unit : na
-size_str = na(rounded_units) ? "Unavailable" : (rounded_units < min_lot ? "Below broker minimum" : str.tostring(rounded_units, "#.##") + " units (estimate)")
-cash_risk_str = na(estimated_cash_risk) ? "—" : (rounded_units < min_lot ? "Below minimum; check broker rules" : "$" + str.tostring(estimated_cash_risk, "#.##") + " before costs")
+size_str = na(rounded_units) ? "Size unavailable" : (rounded_units < min_lot ? "Below configured minimum" : str.tostring(rounded_units, "#.##########") + " configured units (estimate)")
+cash_risk_str = na(estimated_cash_risk) ? "—" : (rounded_units < min_lot ? "Below configured minimum" : "$" + str.tostring(estimated_cash_risk, "#.##") + " before costs")
 
 f_timeframe_label(string _tf) =>
     int tf_sec = timeframe.in_seconds(_tf)
@@ -586,12 +586,20 @@
     string size_risk_txt = "$" + str.tostring(risk_budget_usd, "#.##") + " intended budget per setup"
     if not na(rounded_units)
         if rounded_units < min_lot
-            size_risk_txt := size_risk_txt + "\nSize is below the configured broker minimum."
-        else
-            size_risk_txt := size_risk_txt + "\n" + size_str + "; estimated stop loss " + cash_risk_str + "."
+            size_risk_txt := size_risk_txt + "\nSize is below the configured minimum."
+        else
+            size_risk_txt := size_risk_txt + "\n" + size_str + "\nEstimated stop loss " + cash_risk_str + "."
     else
-        size_risk_txt := size_risk_txt + (na(quote_to_usd_rate) ? "\nUSD conversion unavailable for " + syminfo.currency + "; size estimate disabled." : "\nSize estimate is unavailable until a setup is active.")
-    size_risk_txt := size_risk_txt + (syminfo.currency != "USD" and not na(quote_to_usd_rate) ? "\n" + syminfo.currency + " converted to USD at TradingView's daily rate." : "") + " Verify broker point value, multiplier, and lot rules."
+        if na(quote_to_usd_rate)
+            size_risk_txt := size_risk_txt + "\nUSD conversion is unavailable for " + syminfo.currency + ". Size estimate disabled."
+        else if na(syminfo.pointvalue) or syminfo.pointvalue <= 0
+            size_risk_txt := size_risk_txt + "\nA usable symbol point value is unavailable. Size estimate disabled."
+        else if na(trade_risk_pts) or trade_risk_pts <= 0
+            size_risk_txt := size_risk_txt + "\nSize estimate is unavailable without a positive modeled stop distance."
+        else
+            size_risk_txt := size_risk_txt + "\nSize could not be calculated from the current settings."
+    size_risk_txt := size_risk_txt + (syminfo.currency != "USD" and not na(quote_to_usd_rate) ? "\n" + syminfo.currency + " converted to USD at TradingView's daily rate." : "")
+    size_risk_txt := size_risk_txt + "\nConfigured step " + str.tostring(lot_step, "#.##########") + " and minimum " + str.tostring(min_lot, "#.##########") + ". Rounded down from zero in step increments. Verify the broker's unit, point value and size rules. Costs and gaps can change losses."
 
     color vol_bg = not use_rvol ? color.black : (not htf_vol_ok ? (fail_closed_vol ? color.new(color.red, 35) : color.new(color.orange, 35)) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black))
     string vol_txt = not htf_vol_ok ? (use_rvol ? (fail_closed_vol ? "Volume unavailable. Setups blocked" : "Volume unavailable. Volume gate allows setups") : "Volume unavailable. Filter off") : (rvol_basis_txt + " " + str.tostring(htf_rvol, "#.##") + "×" + (rvol_lookback2 ? " (each vs " : " (vs ") + str.tostring(vol_len) + "-bar average)" + (use_rvol ? (". Needs " + str.tostring(rvol_thresh, "#.#") + "×") : ". Filter off"))
@@ -692,10 +700,10 @@
 alertcondition(ev_loss_sl, title="C2a Model Stop Detected", message="QSS FVG C2a MODEL STOP DETECTED on {{exchange}}:{{ticker}} ({{interval}})")
 
 if ev_arm_long
-    alert("QSS FVG MODEL SETUP ARMED LONG | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)
+    alert("QSS FVG MODEL SETUP ARMED LONG | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Estimated size " + size_str + " | Verify broker units. Costs excluded.", alert.freq_once_per_bar_close)
 
 if ev_arm_short
-    alert("QSS FVG MODEL SETUP ARMED SHORT | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)
+    alert("QSS FVG MODEL SETUP ARMED SHORT | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Estimated size " + size_str + " | Verify broker units. Costs excluded.", alert.freq_once_per_bar_close)
 
 if ev_fill_long
     alert("QSS FVG MODELED FILL LONG (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick), alert.freq_once_per_bar_close)
```

### Reconstruct README_qss_fvg_dashboard_draft.md

```markdown
# QSS C2a dashboard display draft

This separate review copy starts from [qss_fvg.pine](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg.pine), source blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`. The repository indicator is unchanged.

## Guided view

The default **Guided** view gives the current state, the next condition to watch, the entry, stop, targets, and estimated size. While a setup is waiting, the next-condition row also shows its cancellation levels. With no active setup, the row explains the current blocking check or the need for a new confirmed signal.

The **Last qualifying signal** row records how the model handled the most recent signal and the opening time of its chart bar in the exchange time zone. A signal can arm a setup, replace a waiting setup, or be skipped while a setup or modeled fill is active. Signals on a model exit bar are skipped. The row describes the last signal even if the current state has since changed.

The **Last closed source** row shows the opening time of the latest completed signal-timeframe candle, the upward and downward gap sizes, and the middle candle's direction. The size check and direction check are separate. A size pass alone does not create a setup. The **Volume gate** row shows the selected reading, threshold, and whether the filter passed, blocked, or was turned off. These rows describe the latest completed source candle. An active setup may have been armed earlier.

For example, suppose the upward gap is 0.32 ATR and the minimum is 0.30 ATR. The size check passes. If the middle candle closed below its open, the upward pattern still fails. If the volume setting uses the higher of two readings, a current 1.1× and previous 1.7× select 1.7×. A passing volume check alone cannot create a setup. These figures are illustrative.

The signal engine checks a newly available completed source candle on a confirmed chart bar. The dashboard shows rounded values for readability. Pass and fail labels use the underlying values, so a value displayed near the threshold can look equal after rounding. Missing or unusable current volume follows the configured blocking setting. If the previous reading is unusable, the current reading is used when the current one is usable.

## Reading the last timing note

One candle contains an open, high, low and close. Those four prices usually cannot tell us the complete order in which prices moved between the open and close. A chart-price model therefore needs rules for cases where several levels fall within one candle.

TradingView's [Bar Magnifier explanation](https://www.tradingview.com/support/solutions/43000669285-what-is-bar-magnifier-backtesting-mode/) describes how its strategy emulator can use lower-timeframe data for more granular historical fills. This indicator's own model uses the chart's standard OHLC values and does not use Bar Magnifier.

The **Last timing note** records the most recent selected mixed-level case in the loaded history, with the chart bar's opening time in the symbol's time zone. It can refer to an earlier setup. It does not flag every possible ambiguity or provide tick-by-tick evidence.

| Situation | What this draft's existing model does |
| --- | --- |
| Entry and stop on the entry candle | Counts a stop on that candle. If the main target is also in range, the stop still takes precedence. |
| Entry and main target on the entry candle, without a stop | Keeps the modeled fill open. The target is not counted on the entry candle. |
| Passive intrabar entry and pending cancellation condition on one candle | After checking the open, the model gives the entry priority. The intrabar sequence can be unknown. |
| Reclaim touch and cancellation condition on one candle | Reclaim mode cancels before checking whether the close reclaimed the entry. |
| An already-open model reaches both stop and main target in one candle | Counts the stop first. The candle alone does not establish which level came first. |

For example, a hypothetical long modeled at 100 with a stop at 98 and target at 105 might be followed by a candle with a low of 97 and a high of 106. The model counts the stop when both conditions are hit. The high and low alone do not establish whether 98 or 105 came first. These are illustrative prices.

The draft's dynamic model alerts include the timing note when one is recorded on that bar. If a waiting setup ends and a new one arms on the same bar, the new setup's dynamic alert also identifies the previous setup's end. Separate TradingView alert conditions have fixed messages and may not include that detail. Alerts are not broker fills or orders.

## Full detail

Choose **Full detail** in the dashboard settings to show the individual gap and volume checks, stop distance, terms, alert explanation, and evidence status. The volume row identifies whether the displayed RVOL is the higher of two readings or the latest reading alone. The averaging length comes from the current input. The row also distinguishes a disabled volume filter from missing volume that blocks or permits setups.

The idle status labels an earlier outcome as the last model result. The script has the distinct TradingView title **QSS FVG C2a [Display Draft]** and short name **QSS Draft**.

## Reading the size estimate

The display uses the configured account budget, modeled stop distance, symbol point value, contract multiplier and, where needed, TradingView's daily currency conversion. It rounds the calculated size down in steps measured from zero. The panel shows the configured step and minimum. A value below that minimum is labelled as such. The displayed size uses up to ten decimal places so small configured units do not appear as zero solely because of two-decimal formatting.

For illustration, a $50 budget and a $40,000 modeled loss per configured unit give a raw size of 0.00125. With a configured step of 0.0001 and minimum of 0.0001, the displayed size would be 0.0012 and the modeled loss would be $48 before costs. These are invented values. The example does not establish a valid broker lot size.

Confirm how the broker defines a unit or lot, its point value and its permitted size increments. The estimate does not include spread, fees, slippage, gaps or a guarantee of the stop price. When a usable currency rate or point value is missing, the panel explains why the estimate is unavailable. Draft alert messages label size as an estimate and ask the reader to verify broker units.

TradingView describes [symbol point values and minimum contracts](https://www.tradingview.com/pine-script-docs/concepts/chart-information/). The exchange's symbol metadata alone does not establish a particular broker's lot rules.

## Review limits

The setup, entry, stop, target, sizing, alert, and state transition calculations are copied from the source revision. The added signal note records a display value when the existing signal and eligibility conditions are evaluated. No performance was calculated.

The size formatting, unavailable-data explanation, alert wording, source-check rows and timing notes are display and messaging changes. The underlying size calculation, signal conditions and model event decisions remain unchanged. The precision display is limited to ten decimal places. The source-check rows use additional completed-source values returned alongside the existing signal data.

This draft has not been compiled or viewed in TradingView. Text fit, chart readability, and runtime behavior remain unverified. The guided wording is a design proposal and has not been observed with a novice.

For review, inspect the guided and full views at normal chart size. Pay particular attention to waiting, skipped signals, missing volume, and the distinction between a modeled fill and a broker order. The repository handoff contains the patch for recreating this draft from the source blob.
```


## FVG source-check explanations · 2026-12-18

The local dashboard draft now shows the last completed source candle's gap-size checks, middle-candle direction, and volume gate. The volume display distinguishes current and prior readings, unavailable data, and the selected threshold. An active setup may come from an earlier source candle. The signal conditions remain unchanged. The additional source values use completed source bars. Compilation, chart readability and novice comprehension remain unverified.

After applying the FVG dashboard precision patch above, apply this supplemental patch from the workspace root with `patch -p1`.

### Reconstruct FVG source checks patch

```diff
--- a/outputs/qss_fvg_dashboard_draft.pine
+++ b/outputs/qss_fvg_dashboard_draft.pine
@@ -67,6 +67,10 @@
     bool _v_gate = not _use_rv ? true : (_v_ok ? (_rv_eff >= _rv_thr) : (not _fc_vol))
     float _bgap = bar_index >= 2 ? (low - high[2]) : 0.0
     float _sgap = bar_index >= 2 ? (low[2] - high) : 0.0
+    // These independent checks explain the same source conditions used below.
+    bool _bull_gap_ok = bar_index >= 2 and _bgap >= _min_atr * _atr
+    bool _bear_gap_ok = bar_index >= 2 and _sgap >= _min_atr * _atr
+    bool _gap_history_ok = bar_index >= 2
     bool _bull = bar_index >= 2 and (_bgap >= _min_atr * _atr) and (close[1] > open[1]) and _v_gate
     bool _bear = bar_index >= 2 and (_sgap >= _min_atr * _atr) and (close[1] < open[1]) and _v_gate
     float _zt = _bull ? low : (_bear ? low[2] : na)
@@ -77,9 +81,9 @@
     float _bear_gap_atr = math.max(_sgap, 0.0) / _atr
     bool _bull_middle_dir = close[1] > open[1]
     bool _bear_middle_dir = close[1] < open[1]
-    [time[1], _bull[1], _bear[1], _zt[1], _zb[1], _anc[1], _atr[1], _rv_eff[1], _v_ok[1], close[1], _bull_gap_atr[1], _bear_gap_atr[1], _bull_middle_dir[1], _bear_middle_dir[1]]
+    [time[1], _bull[1], _bear[1], _zt[1], _zb[1], _anc[1], _atr[1], _rv_eff[1], _v_ok[1], close[1], _bull_gap_atr[1], _bear_gap_atr[1], _bull_middle_dir[1], _bear_middle_dir[1], _bull_gap_ok[1], _bear_gap_ok[1], _rv_now[1], _rv_prev[1], _v_ok[2], _gap_history_ok[1]]
 
-[htf_t, htf_bull, htf_bear, htf_zt, htf_zb, htf_anc, htf_atr, htf_rvol, htf_vol_ok, htf_close, htf_bull_gap_atr, htf_bear_gap_atr, htf_bull_middle_dir, htf_bear_middle_dir] = request.security(std_sym, signal_tf, f_htf_fvg(fvg_min_atr, atr_len, vol_len, rvol_thresh, rvol_lookback2, use_rvol, fail_closed_vol, sl_buffer_atr), lookahead=barmerge.lookahead_on)
+[htf_t, htf_bull, htf_bear, htf_zt, htf_zb, htf_anc, htf_atr, htf_rvol, htf_vol_ok, htf_close, htf_bull_gap_atr, htf_bear_gap_atr, htf_bull_middle_dir, htf_bear_middle_dir, htf_bull_gap_ok, htf_bear_gap_ok, htf_rv_now, htf_rv_prev, htf_prev_vol_ok, htf_gap_history_ok] = request.security(std_sym, signal_tf, f_htf_fvg(fvg_min_atr, atr_len, vol_len, rvol_thresh, rvol_lookback2, use_rvol, fail_closed_vol, sl_buffer_atr), lookahead=barmerge.lookahead_on)
 
 if timeframe.in_seconds(timeframe.period) >= timeframe.in_seconds(signal_tf)
     runtime.error("Chart timeframe must be lower than the signal timeframe. Default: 5m chart with 1h signal.")
@@ -516,8 +520,8 @@
 // ==========================================
 
 if barstate.islast and show_dashboard
-    var table tab = table.new(position.top_right, 2, dashboard_detail == "Guided" ? 9 : 13, border_width=1)
-    string rvol_basis_txt = rvol_lookback2 ? "Higher of last 2 RVOL readings" : "Last RVOL reading"
+    var table tab = table.new(position.top_right, 2, dashboard_detail == "Guided" ? 11 : 14, border_width=1)
+    string rvol_basis_txt = rvol_lookback2 ? (htf_prev_vol_ok ? "Higher of last 2 RVOL readings" : "Current RVOL, prior unavailable") : "Last RVOL reading"
 
     string status_txt = ""
     string next_txt = ""
@@ -602,7 +606,27 @@
     size_risk_txt := size_risk_txt + "\nConfigured step " + str.tostring(lot_step, "#.##########") + " and minimum " + str.tostring(min_lot, "#.##########") + ". Rounded down from zero in step increments. Verify the broker's unit, point value and size rules. Costs and gaps can change losses."
 
     color vol_bg = not use_rvol ? color.black : (not htf_vol_ok ? (fail_closed_vol ? color.new(color.red, 35) : color.new(color.orange, 35)) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black))
-    string vol_txt = not htf_vol_ok ? (use_rvol ? (fail_closed_vol ? "Volume unavailable. Setups blocked" : "Volume unavailable. Volume gate allows setups") : "Volume unavailable. Filter off") : (rvol_basis_txt + " " + str.tostring(htf_rvol, "#.##") + "×" + (rvol_lookback2 ? " (each vs " : " (vs ") + str.tostring(vol_len) + "-bar average)" + (use_rvol ? (". Needs " + str.tostring(rvol_thresh, "#.#") + "×") : ". Filter off"))
+    string vol_txt = ""
+    if not use_rvol
+        vol_txt := "Volume filter off."
+    else if not htf_vol_ok
+        vol_txt := fail_closed_vol ? "Current volume or average unusable. Filter blocks setups." : "Current volume or average unusable. Filter permits setups."
+    else
+        string current_rv = str.tostring(htf_rv_now, "#.####") + "×"
+        string prior_rv = htf_prev_vol_ok ? str.tostring(htf_rv_prev, "#.####") + "×" : "unavailable"
+        vol_txt := "Current " + current_rv + " vs " + str.tostring(vol_len) + "-bar average"
+        if rvol_lookback2
+            vol_txt += "\nPrevious " + prior_rv + (htf_prev_vol_ok ? " · higher reading used" : " · current used")
+        vol_txt += "\nSelected " + str.tostring(htf_rvol, "#.####") + "× · needs " + str.tostring(rvol_thresh, "#.####") + "× · " + (htf_rvol >= rvol_thresh ? "pass" : "below minimum")
+    string source_checks_txt = "Waiting for enough confirmed source bars."
+    if not htf_gap_history_ok
+        source_checks_txt := "Waiting for three confirmed source candles."
+    else if not na(htf_t) and not na(htf_bull_gap_atr) and not na(htf_bear_gap_atr)
+        string middle_dir = htf_bull_middle_dir ? "up" : htf_bear_middle_dir ? "down" : "flat"
+        source_checks_txt := "Source bar opened " + str.format_time(htf_t, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
+        source_checks_txt += "\nUp gap " + str.tostring(htf_bull_gap_atr, "#.####") + " / " + str.tostring(fvg_min_atr, "#.####") + " ATR · " + (htf_bull_gap_ok ? "size pass" : "below minimum")
+        source_checks_txt += "\nDown gap " + str.tostring(htf_bear_gap_atr, "#.####") + " / " + str.tostring(fvg_min_atr, "#.####") + " ATR · " + (htf_bear_gap_ok ? "size pass" : "below minimum")
+        source_checks_txt += "\nMiddle candle " + middle_dir
     string terms_txt = "FVG = 3-candle gap; RVOL = volume vs average; ATR = recent movement; 1R = entry-to-stop; TP1 = reference, TP2 = main.\nCalculations use standard OHLC, even on Heikin Ashi charts."
 
     string last_signal_txt = na(last_candidate_time) ? last_candidate_note : last_candidate_note + " · Chart bar opened " + str.format_time(last_candidate_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
@@ -650,6 +674,10 @@
         table.cell(tab, 1, 7, last_signal_txt, bgcolor=color.black, text_color=color.silver)
         table.cell(tab, 0, 8, "Model only", bgcolor=color.black, text_color=color.white)
         table.cell(tab, 1, 8, "Chart estimates only. Alerts do not place orders.", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 9, "Last closed source", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 9, source_checks_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 10, "Volume gate", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 10, vol_txt, bgcolor=vol_bg, text_color=color.white)
     else
         table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
         table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
@@ -688,6 +716,8 @@
         table.cell(tab, 1, 11, "Historical simulation only; Pine/Python parity and live results unverified.", bgcolor=color.black, text_color=color.silver)
         table.cell(tab, 0, 12, "Last qualifying signal", bgcolor=color.black, text_color=color.white)
         table.cell(tab, 1, 12, last_signal_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 13, "Last closed source", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 13, source_checks_txt, bgcolor=color.black, text_color=color.silver)
 
 // ==========================================
 // --- F. BAR-CONFIRMED ALERTS
```


## FVG timing explanations and alert context · 2026-12-18

The local dashboard draft records a dated note for selected mixed-level candles. It explains when the model counts the stop, defers a target on the entry candle, prioritizes an intrabar entry, or cancels a reclaim. Dynamic alerts include the note for the affected bar and identify a prior pending setup that ended when a new one arms on the same bar. Model event decisions and signal rules remain unchanged. These notes do not establish the actual price sequence. The draft remains uncompiled and unreviewed in TradingView.

### Reconstruct consolidated FVG dashboard patch

This consolidated patch supersedes the earlier FVG dashboard reconstruction patches. In a fresh workspace with the exact repository source blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`, create `outputs/qss_fvg_dashboard_draft.pine` as a copy of `qss_fvg.pine`. From the workspace root, apply the following patch with `patch -p1`. Keep the repository's original source unchanged. The updated README is recorded above.

```diff
--- a/outputs/qss_fvg_dashboard_draft.pine
+++ b/outputs/qss_fvg_dashboard_draft.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS FVG Momentum [C2a MTF]", shorttitle="QSS FVG", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
+indicator("QSS FVG C2a [Display Draft]", shorttitle="QSS Draft", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
 
 // ==========================================
 // --- A. INPUTS
@@ -45,6 +45,7 @@
 line_extend_bars   = input.int(12, "TP/SL Line Extend Bars", minval=0, maxval=60, group=grp_ux, tooltip="How far the stop/target drawings extend to the right. Display only; it does not extend an order or change its validity.")
 show_tp1_line      = input.bool(true, "Show TP1 Reference Line (Dotted)", group=grp_ux, tooltip="Shows or hides the TP1 reference drawing. In this indicator TP1 is visual only; the model's main exit is TP2.")
 show_dashboard     = input.bool(true, "Show Top-Right Dashboard?", group=grp_ux, tooltip="Show or hide the explanation and risk-estimate panel. This does not change signals or calculations.")
+dashboard_detail   = input.string("Guided", "Dashboard Detail", options=["Guided", "Full detail"], group=grp_ux, tooltip="Guided shows the current state and next condition. Full detail adds the individual signal checks and terms. Display only.")
 
 // ==========================================
 // --- B. STANDARD OHLC & HTF C2a ENGINE
@@ -66,6 +67,10 @@
     bool _v_gate = not _use_rv ? true : (_v_ok ? (_rv_eff >= _rv_thr) : (not _fc_vol))
     float _bgap = bar_index >= 2 ? (low - high[2]) : 0.0
     float _sgap = bar_index >= 2 ? (low[2] - high) : 0.0
+    // These independent checks explain the same source conditions used below.
+    bool _bull_gap_ok = bar_index >= 2 and _bgap >= _min_atr * _atr
+    bool _bear_gap_ok = bar_index >= 2 and _sgap >= _min_atr * _atr
+    bool _gap_history_ok = bar_index >= 2
     bool _bull = bar_index >= 2 and (_bgap >= _min_atr * _atr) and (close[1] > open[1]) and _v_gate
     bool _bear = bar_index >= 2 and (_sgap >= _min_atr * _atr) and (close[1] < open[1]) and _v_gate
     float _zt = _bull ? low : (_bear ? low[2] : na)
@@ -76,9 +81,9 @@
     float _bear_gap_atr = math.max(_sgap, 0.0) / _atr
     bool _bull_middle_dir = close[1] > open[1]
     bool _bear_middle_dir = close[1] < open[1]
-    [time[1], _bull[1], _bear[1], _zt[1], _zb[1], _anc[1], _atr[1], _rv_eff[1], _v_ok[1], close[1], _bull_gap_atr[1], _bear_gap_atr[1], _bull_middle_dir[1], _bear_middle_dir[1]]
+    [time[1], _bull[1], _bear[1], _zt[1], _zb[1], _anc[1], _atr[1], _rv_eff[1], _v_ok[1], close[1], _bull_gap_atr[1], _bear_gap_atr[1], _bull_middle_dir[1], _bear_middle_dir[1], _bull_gap_ok[1], _bear_gap_ok[1], _rv_now[1], _rv_prev[1], _v_ok[2], _gap_history_ok[1]]
 
-[htf_t, htf_bull, htf_bear, htf_zt, htf_zb, htf_anc, htf_atr, htf_rvol, htf_vol_ok, htf_close, htf_bull_gap_atr, htf_bear_gap_atr, htf_bull_middle_dir, htf_bear_middle_dir] = request.security(std_sym, signal_tf, f_htf_fvg(fvg_min_atr, atr_len, vol_len, rvol_thresh, rvol_lookback2, use_rvol, fail_closed_vol, sl_buffer_atr), lookahead=barmerge.lookahead_on)
+[htf_t, htf_bull, htf_bear, htf_zt, htf_zb, htf_anc, htf_atr, htf_rvol, htf_vol_ok, htf_close, htf_bull_gap_atr, htf_bear_gap_atr, htf_bull_middle_dir, htf_bear_middle_dir, htf_bull_gap_ok, htf_bear_gap_ok, htf_rv_now, htf_rv_prev, htf_prev_vol_ok, htf_gap_history_ok] = request.security(std_sym, signal_tf, f_htf_fvg(fvg_min_atr, atr_len, vol_len, rvol_thresh, rvol_lookback2, use_rvol, fail_closed_vol, sl_buffer_atr), lookahead=barmerge.lookahead_on)
 
 if timeframe.in_seconds(timeframe.period) >= timeframe.in_seconds(signal_tf)
     runtime.error("Chart timeframe must be lower than the signal timeframe. Default: 5m chart with 1h signal.")
@@ -115,6 +120,14 @@
 var float trade_risk_pts = na
 var float trade_risk_atr = na
 var string last_event = "NONE"
+// Explanations only. These fields never determine a model event.
+var int last_path_time = na
+var string last_path_note = "No flagged candle in loaded history"
+string path_note_this_bar = ""
+string pending_end_this_bar = ""
+// Display only. Records the most recent qualifying signal and how the model handled it.
+var int last_candidate_time = na
+var string last_candidate_note = "No qualifying signal in loaded history"
 var int hist_armed = 0
 var int hist_filled = 0
 var int hist_wins = 0
@@ -246,6 +259,8 @@
                 bool pre_inv = active_side == 1 ? (std_l <= struct_sl_anchor or std_h >= inv_tp_px) : (std_h >= struct_sl_anchor or std_l <= inv_tp_px)
                 bool touched = active_side == 1 ? (std_l <= limit_px) : (std_h >= limit_px)
                 if pre_inv
+                    if touched
+                        path_note_this_bar := "Entry-touch and cancellation conditions occurred on one candle. Reclaim mode cancels before evaluating the reclaim."
                     invalidated_now := true
                 else if touched
                     bool reclaimed = active_side == 1 ? (std_c > limit_px) : (std_c < limit_px)
@@ -257,6 +272,7 @@
         if invalidated_now
             f_close_drawings(keep_history, bar_index)
             ev_expired := true
+            pending_end_this_bar := "previous setup invalidated"
             last_event := "INVALIDATED"
             state := 0
             active_side := 0
@@ -280,6 +296,17 @@
             float live_tp2 = px_fill + active_side * clamped_d * tp2_rr
 
             bool same_bar_sl = active_side == 1 ? (std_l <= live_sl) : (std_h >= live_sl)
+            bool same_bar_target = active_side == 1 ? (std_h >= live_tp2) : (std_l <= live_tp2)
+            bool entry_inside_bar = active_side == 1 ? std_o > limit_px : std_o < limit_px
+            bool cancel_in_range = active_side == 1 ? (std_l <= inv_sl_px or std_h >= inv_tp_px) : (std_h >= inv_sl_px or std_l <= inv_tp_px)
+            if same_bar_sl and same_bar_target
+                path_note_this_bar := "Entry, stop and main target were in the candle range. The model counts the stop. The price sequence is unknown."
+            else if same_bar_sl
+                path_note_this_bar := "Entry and stop were in the candle range. The model counts the stop on the entry candle."
+            else if same_bar_target
+                path_note_this_bar := "Entry and main target were in the candle range. The model keeps the fill open and does not count the target on the entry candle."
+            else if entry_mode == "Passive Limit (Recommended)" and entry_inside_bar and cancel_in_range
+                path_note_this_bar := "Entry and a pending cancellation level were in the candle range. After opening checks, the model gives the intrabar entry priority."
             hist_filled += 1
             if same_bar_sl
                 f_close_drawings(keep_history, bar_index)
@@ -335,6 +362,7 @@
         else if htf_bars_waiting >= mit_bars and not reclaim_armed
             f_close_drawings(keep_history, bar_index)
             ev_expired := true
+            pending_end_this_bar := "previous setup expired"
             last_event := "EXPIRED"
             state := 0
             active_side := 0
@@ -370,6 +398,8 @@
         bool sl_hit = active_side == 1 ? (std_l <= sl_px) : (std_h >= sl_px)
         bool tp2_hit = active_side == 1 ? (std_h >= tp2_px) : (std_l <= tp2_px)
 
+        if sl_hit and tp2_hit
+            path_note_this_bar := "Stop and main target were in the same candle range. The model counts the stop. The price sequence is unknown."
         if sl_hit
             f_close_drawings(keep_history, bar_index)
             hist_losses += 1
@@ -411,6 +441,9 @@
 
     // 3. Arm new 1h C2a setup on standard OHLC
     bool can_arm = (not trade_closed_this_bar) and ((state == 0) or (state == 1 and overlap_mode == "Replace Pending"))
+    if raw_sig_bull or raw_sig_bear
+        last_candidate_time := time
+        last_candidate_note := can_arm ? (state == 1 ? "Replaced the waiting setup" : "Armed a setup") : (trade_closed_this_bar ? "Skipped on the model exit bar" : (state == 1 ? "Skipped while a setup was waiting" : "Skipped while a model fill was active"))
     if can_arm and (raw_sig_bull or raw_sig_bear)
         if state == 1
             f_close_drawings(keep_history, bar_index)
@@ -474,6 +507,10 @@
             ev_arm_short := true
             last_event := "ARM SHORT"
 
+if path_note_this_bar != ""
+    last_path_time := time
+    last_path_note := path_note_this_bar
+
 // ==========================================
 // --- D. PLOTS & POSITION SIZING CALC
 // ==========================================
@@ -489,8 +526,8 @@
 raw_units = (not na(loss_per_unit) and loss_per_unit > 0) ? (risk_budget_usd / loss_per_unit) : na
 rounded_units = not na(raw_units) ? (math.floor(raw_units / lot_step) * lot_step) : na
 estimated_cash_risk = not na(rounded_units) and not na(loss_per_unit) ? rounded_units * loss_per_unit : na
-size_str = na(rounded_units) ? "Unavailable" : (rounded_units < min_lot ? "Below broker minimum" : str.tostring(rounded_units, "#.##") + " units (estimate)")
-cash_risk_str = na(estimated_cash_risk) ? "—" : (rounded_units < min_lot ? "Below minimum; check broker rules" : "$" + str.tostring(estimated_cash_risk, "#.##") + " before costs")
+size_str = na(rounded_units) ? "Size unavailable" : (rounded_units < min_lot ? "Below configured minimum" : str.tostring(rounded_units, "#.##########") + " configured units (estimate)")
+cash_risk_str = na(estimated_cash_risk) ? "—" : (rounded_units < min_lot ? "Below configured minimum" : "$" + str.tostring(estimated_cash_risk, "#.##") + " before costs")
 
 f_timeframe_label(string _tf) =>
     int tf_sec = timeframe.in_seconds(_tf)
@@ -509,22 +546,23 @@
 // ==========================================
 
 if barstate.islast and show_dashboard
-    var table tab = table.new(position.top_right, 2, 12, border_width=1)
+    var table tab = table.new(position.top_right, 2, dashboard_detail == "Guided" ? 12 : 15, border_width=1)
+    string rvol_basis_txt = rvol_lookback2 ? (htf_prev_vol_ok ? "Higher of last 2 RVOL readings" : "Current RVOL, prior unavailable") : "Last RVOL reading"
 
     string status_txt = ""
     string next_txt = ""
     string idle_result_txt = "No active setup"
 
     if last_event == "TP2 LONG" or last_event == "TP2 SHORT"
-        idle_result_txt := "Main target reached"
+        idle_result_txt := "No active setup · last model reached main target"
     else if last_event == "SL LONG" or last_event == "SL SHORT"
-        idle_result_txt := "Stop reached"
+        idle_result_txt := "No active setup · last model reached stop"
     else if last_event == "FILL+SL LONG" or last_event == "FILL+SL SHORT"
-        idle_result_txt := "Filled and stopped on same bar"
+        idle_result_txt := "No active setup · last model filled and stopped on one bar"
     else if last_event == "EXPIRED"
-        idle_result_txt := "Setup expired before entry"
+        idle_result_txt := "No active setup · last setup expired before entry"
     else if last_event == "INVALIDATED"
-        idle_result_txt := "Setup invalidated before entry"
+        idle_result_txt := "No active setup · last setup invalidated before entry"
 
     bool volume_missing_blocks = use_rvol and fail_closed_vol and not htf_vol_ok
     bool volume_below_threshold_blocks = use_rvol and htf_vol_ok and htf_rvol < rvol_thresh
@@ -539,7 +577,7 @@
         if na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
             next_txt := "Waiting for enough confirmed " + f_timeframe_label(signal_tf) + " bars to evaluate the gap and volume."
         else
-            string volume_check_txt = not use_rvol ? "RVOL off" : (not htf_vol_ok ? (fail_closed_vol ? "RVOL unavailable; blocks" : "RVOL unavailable") : ("RVOL " + str.tostring(htf_rvol, "#.##") + "×/" + str.tostring(rvol_thresh, "#.##") + "× " + (htf_rvol >= rvol_thresh ? "pass" : "below min")))
+            string volume_check_txt = not use_rvol ? "Volume filter off" : (not htf_vol_ok ? (fail_closed_vol ? "Volume unavailable. Filter blocks setups" : "Volume unavailable. Volume gate allows setups") : (rvol_basis_txt + " " + str.tostring(htf_rvol, "#.##") + "×/" + str.tostring(rvol_thresh, "#.##") + "× " + (htf_rvol >= rvol_thresh ? "pass" : "below min")))
             string up_gap_result = htf_bull_gap_atr >= fvg_min_atr ? "pass" : (htf_bull_gap_atr <= 0 ? "no gap" : "below min")
             string down_gap_result = htf_bear_gap_atr >= fvg_min_atr ? "pass" : (htf_bear_gap_atr <= 0 ? "no gap" : "below min")
             next_txt := "Last " + f_timeframe_label(signal_tf) + " checks — Up gap " + str.tostring(htf_bull_gap_atr, "#.##") + "/" + str.tostring(fvg_min_atr, "#.##") + " ATR (" + up_gap_result + "); green middle candle " + (htf_bull_middle_dir ? "yes" : "no") + ". Down gap " + str.tostring(htf_bear_gap_atr, "#.##") + "/" + str.tostring(fvg_min_atr, "#.##") + " ATR (" + down_gap_result + "); red middle candle " + (htf_bear_middle_dir ? "yes" : "no") + ". " + volume_check_txt + "."
@@ -578,53 +616,140 @@
     string size_risk_txt = "$" + str.tostring(risk_budget_usd, "#.##") + " intended budget per setup"
     if not na(rounded_units)
         if rounded_units < min_lot
-            size_risk_txt := size_risk_txt + "\nSize is below the configured broker minimum."
+            size_risk_txt := size_risk_txt + "\nSize is below the configured minimum."
         else
-            size_risk_txt := size_risk_txt + "\n" + size_str + "; estimated stop loss " + cash_risk_str + "."
+            size_risk_txt := size_risk_txt + "\n" + size_str + "\nEstimated stop loss " + cash_risk_str + "."
     else
-        size_risk_txt := size_risk_txt + (na(quote_to_usd_rate) ? "\nUSD conversion unavailable for " + syminfo.currency + "; size estimate disabled." : "\nSize estimate is unavailable until a setup is active.")
-    size_risk_txt := size_risk_txt + (syminfo.currency != "USD" and not na(quote_to_usd_rate) ? "\n" + syminfo.currency + " converted to USD at TradingView's daily rate." : "") + " Verify broker point value, multiplier, and lot rules."
+        if na(quote_to_usd_rate)
+            size_risk_txt := size_risk_txt + "\nUSD conversion is unavailable for " + syminfo.currency + ". Size estimate disabled."
+        else if na(syminfo.pointvalue) or syminfo.pointvalue <= 0
+            size_risk_txt := size_risk_txt + "\nA usable symbol point value is unavailable. Size estimate disabled."
+        else if na(trade_risk_pts) or trade_risk_pts <= 0
+            size_risk_txt := size_risk_txt + "\nSize estimate is unavailable without a positive modeled stop distance."
+        else
+            size_risk_txt := size_risk_txt + "\nSize could not be calculated from the current settings."
+    size_risk_txt := size_risk_txt + (syminfo.currency != "USD" and not na(quote_to_usd_rate) ? "\n" + syminfo.currency + " converted to USD at TradingView's daily rate." : "")
+    size_risk_txt := size_risk_txt + "\nConfigured step " + str.tostring(lot_step, "#.##########") + " and minimum " + str.tostring(min_lot, "#.##########") + ". Rounded down from zero in step increments. Verify the broker's unit, point value and size rules. Costs and gaps can change losses."
 
-    color vol_bg = not htf_vol_ok ? color.new(color.red, 35) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black)
-    string vol_txt = not htf_vol_ok ? "Unavailable — check the data feed" : (str.tostring(htf_rvol, "#.##") + "× vs 20-bar average" + (use_rvol ? ("; needs " + str.tostring(rvol_thresh, "#.#") + "×") : "; filter off"))
+    color vol_bg = not use_rvol ? color.black : (not htf_vol_ok ? (fail_closed_vol ? color.new(color.red, 35) : color.new(color.orange, 35)) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black))
+    string vol_txt = ""
+    if not use_rvol
+        vol_txt := "Volume filter off."
+    else if not htf_vol_ok
+        vol_txt := fail_closed_vol ? "Current volume or average unusable. Filter blocks setups." : "Current volume or average unusable. Filter permits setups."
+    else
+        string current_rv = str.tostring(htf_rv_now, "#.####") + "×"
+        string prior_rv = htf_prev_vol_ok ? str.tostring(htf_rv_prev, "#.####") + "×" : "unavailable"
+        vol_txt := "Current " + current_rv + " vs " + str.tostring(vol_len) + "-bar average"
+        if rvol_lookback2
+            vol_txt += "\nPrevious " + prior_rv + (htf_prev_vol_ok ? " · higher reading used" : " · current used")
+        vol_txt += "\nSelected " + str.tostring(htf_rvol, "#.####") + "× · needs " + str.tostring(rvol_thresh, "#.####") + "× · " + (htf_rvol >= rvol_thresh ? "pass" : "below minimum")
+    string source_checks_txt = "Waiting for enough confirmed source bars."
+    if not htf_gap_history_ok
+        source_checks_txt := "Waiting for three confirmed source candles."
+    else if not na(htf_t) and not na(htf_bull_gap_atr) and not na(htf_bear_gap_atr)
+        string middle_dir = htf_bull_middle_dir ? "up" : htf_bear_middle_dir ? "down" : "flat"
+        source_checks_txt := "Source bar opened " + str.format_time(htf_t, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
+        source_checks_txt += "\nUp gap " + str.tostring(htf_bull_gap_atr, "#.####") + " / " + str.tostring(fvg_min_atr, "#.####") + " ATR · " + (htf_bull_gap_ok ? "size pass" : "below minimum")
+        source_checks_txt += "\nDown gap " + str.tostring(htf_bear_gap_atr, "#.####") + " / " + str.tostring(fvg_min_atr, "#.####") + " ATR · " + (htf_bear_gap_ok ? "size pass" : "below minimum")
+        source_checks_txt += "\nMiddle candle " + middle_dir
     string terms_txt = "FVG = 3-candle gap; RVOL = volume vs average; ATR = recent movement; 1R = entry-to-stop; TP1 = reference, TP2 = main.\nCalculations use standard OHLC, even on Heikin Ashi charts."
 
-    table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
-    table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
+    string last_signal_txt = na(last_candidate_time) ? last_candidate_note : last_candidate_note + " · Chart bar opened " + str.format_time(last_candidate_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
+    string path_note_txt = na(last_path_time) ? last_path_note : last_path_note + "\nChart bar opened " + str.format_time(last_path_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
+    string guided_next_txt = ""
+    if state == 0
+        if na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
+            guided_next_txt := "Wait for enough confirmed signal candles."
+        else if use_rvol and not htf_vol_ok and fail_closed_vol
+            guided_next_txt := "Volume is unavailable. The volume filter blocks new setups."
+        else if use_rvol and htf_vol_ok and htf_rvol < rvol_thresh
+            guided_next_txt := "Volume is below the required level. Wait for the next confirmed signal candle."
+        else if not na(last_candidate_time) and last_candidate_time == time and last_candidate_note == "Skipped on the model exit bar"
+            guided_next_txt := "A signal was skipped on the model exit bar. Wait for a new confirmed signal."
+        else if not ((htf_bull_gap_atr >= fvg_min_atr and htf_bull_middle_dir) or (htf_bear_gap_atr >= fvg_min_atr and htf_bear_middle_dir))
+            guided_next_txt := "Wait for a three-candle gap that meets the size and direction rules."
+        else
+            guided_next_txt := "The last signal candle met the gap checks. Wait for a new confirmed signal candle."
+    else if state == 1
+        string cancel_levels = " Before fill, cancel levels are " + str.tostring(inv_sl_px, format.mintick) + " and " + str.tostring(inv_tp_px, format.mintick) + "."
+        if entry_mode == "Passive Limit (Recommended)"
+            guided_next_txt := "Wait for price to reach the entry level. " + str.tostring(math.max(0, mit_bars - htf_bars_waiting)) + " signal bars remain." + cancel_levels
+        else if reclaim_armed
+            guided_next_txt := "The entry was touched. Wait for the next chart bar to open inside the allowed range." + cancel_levels
+        else
+            guided_next_txt := "Wait for a touch and a close back toward the setup direction." + cancel_levels
+    else
+        guided_next_txt := "The model is watching the stop and main target. No order was placed."
 
-    table.cell(tab, 0, 1, "What is happening?", bgcolor=state_bg, text_color=color.white)
-    table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
+    if dashboard_detail == "Guided"
+        table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 0, 1, "Current state", bgcolor=state_bg, text_color=color.white)
+        table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
+        table.cell(tab, 0, 2, "What to watch", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 2, guided_next_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 3, entry_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 3, state == 0 ? "—" : entry_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 4, stop_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 4, state == 0 ? "—" : stop_txt, bgcolor=color.black, text_color=color.red)
+        table.cell(tab, 0, 5, "Targets (reference / main)", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 5, state == 0 ? "—" : target_txt, bgcolor=color.black, text_color=color.teal)
+        table.cell(tab, 0, 6, "Risk / size estimate", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 6, state == 0 ? "No size estimate until a setup is active." : size_risk_txt, bgcolor=color.black, text_color=color.yellow)
+        table.cell(tab, 0, 7, "Last qualifying signal", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 7, last_signal_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 8, "Model only", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 8, "Chart estimates only. Alerts do not place orders.", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 9, "Last closed source", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 9, source_checks_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 10, "Volume gate", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 10, vol_txt, bgcolor=vol_bg, text_color=color.white)
+        table.cell(tab, 0, 11, "Last timing note", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 11, path_note_txt, bgcolor=color.black, text_color=color.silver)
+    else
+        table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
 
-    table.cell(tab, 0, 2, "Next condition", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 2, next_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 1, "What is happening?", bgcolor=state_bg, text_color=color.white)
+        table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
 
-    table.cell(tab, 0, 3, entry_label, bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 3, entry_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 2, "Next condition", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 2, next_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 4, stop_label, bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 4, stop_txt, bgcolor=color.black, text_color=color.red)
+        table.cell(tab, 0, 3, entry_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 3, entry_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 5, "Targets (reference / main)", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 5, target_txt, bgcolor=color.black, text_color=color.teal)
+        table.cell(tab, 0, 4, stop_label, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 4, stop_txt, bgcolor=color.black, text_color=color.red)
 
-    table.cell(tab, 0, 6, "Stop distance", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 6, stop_dist_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 5, "Targets (reference / main)", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 5, target_txt, bgcolor=color.black, text_color=color.teal)
 
-    table.cell(tab, 0, 7, "Risk / size estimate", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 7, size_risk_txt, bgcolor=color.black, text_color=color.yellow)
+        table.cell(tab, 0, 6, "Stop distance", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 6, stop_dist_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 8, f_timeframe_label(signal_tf) + " volume check", bgcolor=vol_bg, text_color=color.white)
-    table.cell(tab, 1, 8, vol_txt, bgcolor=vol_bg, text_color=color.white)
+        table.cell(tab, 0, 7, "Risk / size estimate", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 7, size_risk_txt, bgcolor=color.black, text_color=color.yellow)
 
-    table.cell(tab, 0, 9, "Terms & price basis", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 9, terms_txt, bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 8, f_timeframe_label(signal_tf) + " volume check", bgcolor=vol_bg, text_color=color.white)
+        table.cell(tab, 1, 8, vol_txt, bgcolor=vol_bg, text_color=color.white)
 
-    table.cell(tab, 0, 10, "Alerts", bgcolor=color.black, text_color=color.white)
-    table.cell(tab, 1, 10, "Messages only. An alert does not place an order.", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 9, "Terms & price basis", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 9, terms_txt, bgcolor=color.black, text_color=color.white)
 
-    table.cell(tab, 0, 11, "Evidence status", bgcolor=color.black, text_color=color.silver)
-    table.cell(tab, 1, 11, "Historical simulation only; Pine/Python parity and live results unverified.", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 10, "Alerts", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 10, "Messages only. An alert does not place an order.", bgcolor=color.black, text_color=color.white)
 
+        table.cell(tab, 0, 11, "Evidence status", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 1, 11, "Historical simulation only; Pine/Python parity and live results unverified.", bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 12, "Last qualifying signal", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 12, last_signal_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 13, "Last closed source", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 13, source_checks_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 14, "Last timing note", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 14, path_note_txt, bgcolor=color.black, text_color=color.silver)
+
 // ==========================================
 // --- F. BAR-CONFIRMED ALERTS
 // ==========================================
@@ -633,19 +758,23 @@
 alertcondition(ev_arm_short, title="C2a Model Setup Armed Short", message="QSS FVG C2a MODEL SETUP ARMED SHORT on {{exchange}}:{{ticker}} ({{interval}})")
 alertcondition(ev_fill_long or ev_fill_short, title="C2a Modeled Fill (Not Broker)", message="QSS FVG C2a MODELED FILL (NOT BROKER) on {{exchange}}:{{ticker}} ({{interval}})")
 alertcondition(ev_win_tp2, title="C2a Model Main Target Detected", message="QSS FVG C2a MODEL MAIN TARGET DETECTED on {{exchange}}:{{ticker}} ({{interval}})")
-alertcondition(ev_loss_sl, title="C2a Model Stop Detected", message="QSS FVG C2a MODEL STOP DETECTED on {{exchange}}:{{ticker}} ({{interval}})")
+alertcondition(ev_loss_sl, title="C2a Model Stop Detected", message="QSS FVG C2a MODEL STOP on {{exchange}}:{{ticker}} ({{interval}}). Check the dashboard for timing assumptions.")
 
+string timing_alert_note = path_note_this_bar == "" ? "" : " | " + path_note_this_bar
+string prior_setup_alert_note = pending_end_this_bar == "" ? "" : " | " + pending_end_this_bar
+
 if ev_arm_long
-    alert("QSS FVG MODEL SETUP ARMED LONG | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)
+    alert("QSS FVG MODEL SETUP ARMED LONG | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Estimated size " + size_str + " | Verify broker units. Costs excluded." + prior_setup_alert_note + timing_alert_note, alert.freq_once_per_bar_close)
 
 if ev_arm_short
-    alert("QSS FVG MODEL SETUP ARMED SHORT | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)
+    alert("QSS FVG MODEL SETUP ARMED SHORT | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Estimated size " + size_str + " | Verify broker units. Costs excluded." + prior_setup_alert_note + timing_alert_note, alert.freq_once_per_bar_close)
 
 if ev_fill_long
-    alert("QSS FVG MODELED FILL LONG (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick), alert.freq_once_per_bar_close)
+    alert("QSS FVG MODELED FILL LONG (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + timing_alert_note, alert.freq_once_per_bar_close)
 
 if ev_fill_short
-    alert("QSS FVG MODELED FILL SHORT (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick), alert.freq_once_per_bar_close)
+    alert("QSS FVG MODELED FILL SHORT (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + timing_alert_note, alert.freq_once_per_bar_close)
 
-if ev_win_tp2 or ev_loss_sl or ev_expired
-    alert("QSS FVG MODEL EVENT: " + last_event + " | " + syminfo.tickerid + " | not a broker event", alert.freq_once_per_bar_close)
+if (ev_win_tp2 or ev_loss_sl or ev_expired) and not ev_arm_long and not ev_arm_short
+    string event_text = ev_win_tp2 or ev_loss_sl ? last_event : pending_end_this_bar
+    alert("QSS FVG MODEL EVENT: " + event_text + " | " + syminfo.tickerid + " | not a broker event" + timing_alert_note, alert.freq_once_per_bar_close)
```


## Opening range evidence review · 2026-12-18

Reviewed the U.S. equity opening-range breakout research and a separate QuantConnect implementation. The research combines a completed five-minute regular-session range, first-candle direction, and a cross-sectional ranking of opening relative volume. The reported historical portfolio results do not establish profitability for QSS instruments. A single-symbol RVOL threshold cannot reproduce the ranking. The QuantConnect example uses a different sample and platform. The available interview transcript was incomplete.

Keep C2a and the zone retest drafts unchanged. A future separate study would need point-in-time universe membership, session and timing rules, realistic costs and an untouched evaluation period. No tests, compilation, trading or integration were performed in this review.

### Reconstruct README_opening_range_evidence.md

```markdown
# Opening range breakout evidence for QSS

## Main finding

The opening range breakout is a useful research comparison for QSS. A published U.S. equity study reports a strong historical result after a cross-sectional volume screen. A separate QuantConnect article describes a related implementation. Neither establishes that the strategy works on QSS's gold, index CFD or crypto feeds, or that a beginner can execute it profitably.

The distinctive idea is the combination of a defined session, a completed opening range, a direction check and a ranking of many stocks by unusual opening volume. A single-chart volume threshold cannot reproduce the ranking.

## The U.S. equity study

Carlo Zarattini, Andrea Barbon and Andrew Aziz's 2024 Swiss Finance Institute research paper examines more than 7,000 U.S. stocks over 2016–2023. The [University of St. Gallen copy](https://alexandria.unisg.ch/server/api/core/bitstreams/3c2989c4-688d-4d78-8a71-f02690990d51/content) contains the rules and tables. The [RePEc record](https://ideas.repec.org/p/chf/rpseri/rp2498.html) identifies the paper.

The authors' base screen uses an opening price above $5, average daily volume of at least one million shares over the previous 14 days, and a 14-day ATR above $0.50. ATR measures recent price movement. The opening range is the high and low of the first five minutes of the U.S. regular session. An upward first candle permits a stop entry at the range high when price reaches it after the opening interval. A downward first candle permits a stop entry at the range low. A flat first candle produces no order in the described base rule.

The revised screen compares each stock's first-five-minute volume with the average volume for those same five minutes across the previous 14 trading days. It requires at least average opening volume and selects the 20 highest-ranked stocks. The study describes a stop at 10% of ATR from the executed entry and an end-of-session exit for positions not stopped. It also describes position sizing and a leverage constraint. These are study assumptions, not recommended settings for a beginner.

In Table 2, the authors report a 1,637% total simulated return and 2.81 Sharpe ratio for the volume-screened portfolio, compared with 29% and 0.48 for the base ORB. The period is 2016–2023, starting capital is $25,000, and the stated commission is $0.0035 per share. These are the authors' backtest results. They are not live account returns. The inspected version did not establish a separate spread, slippage or borrow-cost model for this review. The result needs independent reproduction and a genuinely untouched evaluation period. Selecting rules after seeing results can overstate their reliability.

## A separate implementation

[QuantConnect's December 2024 article](https://www.quantconnect.com/research/18444/opening-range-breakout-for-stocks-in-play/) describes a recreation with public C# excerpts. It starts from a liquid U.S. equity universe, ranks opening relative volume at 9:35 a.m. Eastern, and uses stop-market entries at the opening range edge. Its displayed filter uses relative volume greater than one. The article describes a 1,000-stock universe and at most 20 selected names. It reports a 2016 backtest Sharpe of about 2.4. This is a different implementation and period from the paper's eight-year result. It runs on QuantConnect, and it is not a TradingView script.

The article provides implementation detail that can help a reviewer inspect the idea. I did not run its code, inspect a complete independent trade ledger or verify live results. The published article and the paper do not establish a profitable QSS implementation.

## The teaching example

The University of St. Gallen's [short interview](https://www.youtube.com/watch?v=fuk1ZfTKM-M) explains the first five-minute high as a threshold and the idea that unusual volume can indicate new information. The available transcript excerpt also emphasizes trading costs and warns that past results can erode. The transcript ends mid-sentence in the retrieved material, so this is a review of the available excerpt. The paper is the source for the formal rules.

For a beginner, the chart should show the session start, the range as it forms, the moment it becomes fixed, and why a later price crossing qualifies or fails. A volume rank needs an explanation of the comparison universe and the time at which the rank was known. The indicator should say when required data is missing. An opening range still forming cannot supply a confirmed breakout level.

## What another study adds

Christian Lundström's [Day trading returns across volatility states](https://diva-portal.org/smash/get/diva2%3A732318/FULLTEXT02.pdf) studies crude-oil and S&P 500 futures using a different opening-price threshold approach and older daily OHLC data. Its section on trading without prior knowledge of volatility reports mixed results for S&P 500 thresholds. The table explicitly excludes trading costs. The paper's use of the term out-of-sample concerns trading without knowing that day's volatility state in advance. It should not be read as proof of a modern untouched QSS holdout. The threshold construction differs from the five-minute stock opening range above.

## Relationship to QSS

| Question | U.S. equity ORB | Current QSS C2a draft |
| --- | --- | --- |
| Reference level | First five-minute regular-session high and low | Confirmed higher-timeframe three-candle FVG |
| Volume | First five-minute volume relative to the same interval over 14 prior days, ranked across stocks | Higher of current or previous signal-bar RVOL when enabled, using a rolling signal-timeframe average |
| Entry | Breakout of the opening range in the first candle's direction | A modeled entry at the FVG level or a reclaim condition |
| Exit | Study stop and session close | Modeled stop and main target, with separate timing assumptions |
| Universe | Many U.S. stocks and a daily ranking | One chart symbol and its selected feed |

The zone retest module also uses confirmed pivots and later retests. Its rules differ from the ORB breakout. The study does not validate either QSS module.

## Proposed next research step

Keep the existing QSS baseline unchanged. If a separate ORB research track is authorized, first specify the instrument universe, session calendar, time zone and daylight-saving rules. Record the exact time each range and volume rank becomes available. Define how missing opening bars, half days, gaps, simultaneous positions and short availability are handled. A one-symbol overlay can teach the opening range, but it must not claim to reproduce the cross-sectional portfolio.

For a future evaluation, preserve point-in-time universe membership and compare a fixed baseline with the volume-ranked version on the same dates. Include realistic commissions, spreads, slippage and short-side constraints where applicable. Reserve an untouched period, document every variation tried, and report trade count, net results, drawdown and exposure. These are proposed requirements for an authorized study. No backtest, code execution, live trading or strategy integration was performed for this review.
```


## FVG last-ended setup receipt · 2026-12-18

The local display draft now preserves the latest ended or replaced setup's direction, chart-bar time, outcome, planned entry and, when modeled, entry, stop and main target. It explains cancellation, expiry and replacement rules and retains any selected timing note for that outcome. A newly active setup can coexist with the previous receipt. This is a single latest record, not a complete log. It does not change model decisions or alerts.

### Reconstruct the receipt addition

First reconstruct the preceding consolidated FVG dashboard draft using the patch in the FVG timing section above. From the workspace root apply this incremental patch with `patch -p1`. The original repository indicator remains unchanged. The draft has not been compiled or reviewed in TradingView.

```diff
--- a/outputs/qss_fvg_dashboard_draft.pine
+++ b/outputs/qss_fvg_dashboard_draft.pine
@@ -101,6 +101,19 @@
 // --- C. STATE MACHINE (IDLE -> PENDING -> OPEN)
 // ==========================================
 
+// Display-only record. A new record is made when a setup ends or is replaced.
+type ModelReceipt
+    int chart_time
+    int side
+    string outcome
+    float planned_entry
+    float modeled_entry
+    float stop_level
+    float target_level
+    string detail
+
+var ModelReceipt last_receipt = na
+
 var int state = 0                 // 0=IDLE, 1=PENDING, 2=OPEN
 var int active_side = 0
 var int armed_bar = na
@@ -219,11 +232,13 @@
         bool filled_now = false
         bool invalidated_now = false
         float px_fill = na
+        string cancel_reason_now = ""
 
         if entry_mode == "Passive Limit (Recommended)"
             if active_side == 1
                 if std_o <= inv_sl_px or std_o >= inv_tp_px
                     invalidated_now := true
+                    cancel_reason_now := "The candle opened at or beyond a cancellation level."
                 else if std_o <= limit_px
                     filled_now := true
                     px_fill := std_o
@@ -232,9 +247,11 @@
                     px_fill := limit_px
                 else if std_l <= inv_sl_px or std_h >= inv_tp_px
                     invalidated_now := true
+                    cancel_reason_now := "The candle reached a cancellation level without a modeled entry."
             else
                 if std_o >= inv_sl_px or std_o <= inv_tp_px
                     invalidated_now := true
+                    cancel_reason_now := "The candle opened at or beyond a cancellation level."
                 else if std_o >= limit_px
                     filled_now := true
                     px_fill := std_o
@@ -243,6 +260,7 @@
                     px_fill := limit_px
                 else if std_h >= inv_sl_px or std_l <= inv_tp_px
                     invalidated_now := true
+                    cancel_reason_now := "The candle reached a cancellation level without a modeled entry."
         else
             // 5m Reclaim Confirm (GPT Spec A):
             // Previous bar closed after reclaiming edge -> enter at this bar's standard open if inside band
@@ -254,6 +272,7 @@
                     px_fill := std_o
                 else
                     invalidated_now := true
+                    cancel_reason_now := "The next open was outside the allowed reclaim range or beyond the structural stop."
             else
                 // Check if parent SL or TP broken before first touch, or first touch fails reclaim
                 bool pre_inv = active_side == 1 ? (std_l <= struct_sl_anchor or std_h >= inv_tp_px) : (std_h >= struct_sl_anchor or std_l <= inv_tp_px)
@@ -262,14 +281,17 @@
                     if touched
                         path_note_this_bar := "Entry-touch and cancellation conditions occurred on one candle. Reclaim mode cancels before evaluating the reclaim."
                     invalidated_now := true
+                    cancel_reason_now := "A cancellation level was in the candle range before reclaim evaluation."
                 else if touched
                     bool reclaimed = active_side == 1 ? (std_c > limit_px) : (std_c < limit_px)
                     if reclaimed
                         reclaim_armed := true
                     else
                         invalidated_now := true
+                        cancel_reason_now := "Price touched the entry, but the candle did not close back on the trade side."
 
         if invalidated_now
+            last_receipt := ModelReceipt.new(time, active_side, "Cancelled before modeled fill", limit_px, na, na, na, cancel_reason_now + (path_note_this_bar == "" ? "" : "\n" + path_note_this_bar)
             f_close_drawings(keep_history, bar_index)
             ev_expired := true
             pending_end_this_bar := "previous setup invalidated"
@@ -309,6 +331,7 @@
                 path_note_this_bar := "Entry and a pending cancellation level were in the candle range. After opening checks, the model gives the intrabar entry priority."
             hist_filled += 1
             if same_bar_sl
+                last_receipt := ModelReceipt.new(time, active_side, "Modeled fill and stop on one candle", limit_px, px_fill, live_sl, live_tp2, path_note_this_bar)
                 f_close_drawings(keep_history, bar_index)
                 hist_losses += 1
                 ev_loss_sl := true
@@ -360,6 +383,7 @@
                 if not na(tp2_lbl)
                     label.set_xy(tp2_lbl, x_end, tp2_px)
         else if htf_bars_waiting >= mit_bars and not reclaim_armed
+            last_receipt := ModelReceipt.new(time, active_side, "Expired before modeled fill", limit_px, na, na, na, "The configured signal-bar waiting limit was reached.")
             f_close_drawings(keep_history, bar_index)
             ev_expired := true
             pending_end_this_bar := "previous setup expired"
@@ -401,6 +425,7 @@
         if sl_hit and tp2_hit
             path_note_this_bar := "Stop and main target were in the same candle range. The model counts the stop. The price sequence is unknown."
         if sl_hit
+            last_receipt := ModelReceipt.new(time, active_side, "Model counted stop", limit_px, fill_px, sl_px, tp2_px, path_note_this_bar)
             f_close_drawings(keep_history, bar_index)
             hist_losses += 1
             ev_loss_sl := true
@@ -420,6 +445,7 @@
             trade_risk_pts := na
             trade_risk_atr := na
         else if tp2_hit
+            last_receipt := ModelReceipt.new(time, active_side, "Model counted main target", limit_px, fill_px, sl_px, tp2_px, path_note_this_bar)
             f_close_drawings(keep_history, bar_index)
             hist_wins += 1
             ev_win_tp2 := true
@@ -446,6 +472,7 @@
         last_candidate_note := can_arm ? (state == 1 ? "Replaced the waiting setup" : "Armed a setup") : (trade_closed_this_bar ? "Skipped on the model exit bar" : (state == 1 ? "Skipped while a setup was waiting" : "Skipped while a model fill was active"))
     if can_arm and (raw_sig_bull or raw_sig_bear)
         if state == 1
+            last_receipt := ModelReceipt.new(time, active_side, "Replaced before modeled fill", limit_px, na, na, na, "A new qualifying signal replaced the waiting setup.")
             f_close_drawings(keep_history, bar_index)
 
         int new_side = raw_sig_bull ? 1 : -1
@@ -546,7 +573,7 @@
 // ==========================================
 
 if barstate.islast and show_dashboard
-    var table tab = table.new(position.top_right, 2, dashboard_detail == "Guided" ? 12 : 15, border_width=1)
+    var table tab = table.new(position.top_right, 2, dashboard_detail == "Guided" ? 13 : 16, border_width=1)
     string rvol_basis_txt = rvol_lookback2 ? (htf_prev_vol_ok ? "Higher of last 2 RVOL readings" : "Current RVOL, prior unavailable") : "Last RVOL reading"
 
     string status_txt = ""
@@ -657,6 +684,18 @@
 
     string last_signal_txt = na(last_candidate_time) ? last_candidate_note : last_candidate_note + " · Chart bar opened " + str.format_time(last_candidate_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
     string path_note_txt = na(last_path_time) ? last_path_note : last_path_note + "\nChart bar opened " + str.format_time(last_path_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
+    string receipt_txt = "No ended or replaced setup in loaded history."
+    if not na(last_receipt)
+        string side_txt = last_receipt.side == 1 ? "Long" : "Short"
+        receipt_txt := side_txt + " · " + last_receipt.outcome + "\nChart bar opened " + str.format_time(last_receipt.chart_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
+        receipt_txt += "\nPlanned entry " + str.tostring(last_receipt.planned_entry, format.mintick)
+        if not na(last_receipt.modeled_entry)
+            receipt_txt += " · Modeled entry " + str.tostring(last_receipt.modeled_entry, format.mintick)
+            receipt_txt += "\nStop " + str.tostring(last_receipt.stop_level, format.mintick) + " · Main target " + str.tostring(last_receipt.target_level, format.mintick)
+        else
+            receipt_txt += " · No modeled fill"
+        if last_receipt.detail != ""
+            receipt_txt += "\n" + last_receipt.detail
     string guided_next_txt = ""
     if state == 0
         if na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
@@ -707,6 +746,8 @@
         table.cell(tab, 1, 10, vol_txt, bgcolor=vol_bg, text_color=color.white)
         table.cell(tab, 0, 11, "Last timing note", bgcolor=color.black, text_color=color.white)
         table.cell(tab, 1, 11, path_note_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 12, "Last ended setup", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 12, receipt_txt, bgcolor=color.black, text_color=color.silver)
     else
         table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
         table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
@@ -749,6 +790,8 @@
         table.cell(tab, 1, 13, source_checks_txt, bgcolor=color.black, text_color=color.silver)
         table.cell(tab, 0, 14, "Last timing note", bgcolor=color.black, text_color=color.white)
         table.cell(tab, 1, 14, path_note_txt, bgcolor=color.black, text_color=color.silver)
+        table.cell(tab, 0, 15, "Last ended setup", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 1, 15, receipt_txt, bgcolor=color.black, text_color=color.silver)
 
 // ==========================================
 // --- F. BAR-CONFIRMED ALERTS
```

### Updated README_qss_fvg_dashboard_draft.md

```markdown
# QSS C2a dashboard display draft

This separate review copy starts from [qss_fvg.pine](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg.pine), source blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`. The repository indicator is unchanged.

## Guided view

The default **Guided** view gives the current state, the next condition to watch, the entry, stop, targets, and estimated size. While a setup is waiting, the next-condition row also shows its cancellation levels. With no active setup, the row explains the current blocking check or the need for a new confirmed signal.

The **Last qualifying signal** row records how the model handled the most recent signal and the opening time of its chart bar in the exchange time zone. A signal can arm a setup, replace a waiting setup, or be skipped while a setup or modeled fill is active. Signals on a model exit bar are skipped. The row describes the last signal even if the current state has since changed.

The **Last closed source** row shows the opening time of the latest completed signal-timeframe candle, the upward and downward gap sizes, and the middle candle's direction. The size check and direction check are separate. A size pass alone does not create a setup. The **Volume gate** row shows the selected reading, threshold, and whether the filter passed, blocked, or was turned off. These rows describe the latest completed source candle. An active setup may have been armed earlier.

For example, suppose the upward gap is 0.32 ATR and the minimum is 0.30 ATR. The size check passes. If the middle candle closed below its open, the upward pattern still fails. If the volume setting uses the higher of two readings, a current 1.1× and previous 1.7× select 1.7×. A passing volume check alone cannot create a setup. These figures are illustrative.

The signal engine checks a newly available completed source candle on a confirmed chart bar. The dashboard shows rounded values for readability. Pass and fail labels use the underlying values, so a value displayed near the threshold can look equal after rounding. Missing or unusable current volume follows the configured blocking setting. If the previous reading is unusable, the current reading is used when the current one is usable.

## Reading the last timing note

One candle contains an open, high, low and close. Those four prices usually cannot tell us the complete order in which prices moved between the open and close. A chart-price model therefore needs rules for cases where several levels fall within one candle.

TradingView's [Bar Magnifier explanation](https://www.tradingview.com/support/solutions/43000669285-what-is-bar-magnifier-backtesting-mode/) describes how its strategy emulator can use lower-timeframe data for more granular historical fills. This indicator's own model uses the chart's standard OHLC values and does not use Bar Magnifier.

The **Last timing note** records the most recent selected mixed-level case in the loaded history, with the chart bar's opening time in the symbol's time zone. It can refer to an earlier setup. It does not flag every possible ambiguity or provide tick-by-tick evidence.

| Situation | What this draft's existing model does |
| --- | --- |
| Entry and stop on the entry candle | Counts a stop on that candle. If the main target is also in range, the stop still takes precedence. |
| Entry and main target on the entry candle, without a stop | Keeps the modeled fill open. The target is not counted on the entry candle. |
| Passive intrabar entry and pending cancellation condition on one candle | After checking the open, the model gives the entry priority. The intrabar sequence can be unknown. |
| Reclaim touch and cancellation condition on one candle | Reclaim mode cancels before checking whether the close reclaimed the entry. |
| An already-open model reaches both stop and main target in one candle | Counts the stop first. The candle alone does not establish which level came first. |

For example, a hypothetical long modeled at 100 with a stop at 98 and target at 105 might be followed by a candle with a low of 97 and a high of 106. The model counts the stop when both conditions are hit. The high and low alone do not establish whether 98 or 105 came first. These are illustrative prices.

The draft's dynamic model alerts include the timing note when one is recorded on that bar. If a waiting setup ends and a new one arms on the same bar, the new setup's dynamic alert also identifies the previous setup's end. Separate TradingView alert conditions have fixed messages and may not include that detail. Alerts are not broker fills or orders.

## Full detail

Choose **Full detail** in the dashboard settings to show the individual gap and volume checks, stop distance, terms, alert explanation, and evidence status. The volume row identifies whether the displayed RVOL is the higher of two readings or the latest reading alone. The averaging length comes from the current input. The row also distinguishes a disabled volume filter from missing volume that blocks or permits setups.

The idle status labels an earlier outcome as the last model result. The script has the distinct TradingView title **QSS FVG C2a [Display Draft]** and short name **QSS Draft**.

## Reading the size estimate

The display uses the configured account budget, modeled stop distance, symbol point value, contract multiplier and, where needed, TradingView's daily currency conversion. It rounds the calculated size down in steps measured from zero. The panel shows the configured step and minimum. A value below that minimum is labelled as such. The displayed size uses up to ten decimal places so small configured units do not appear as zero solely because of two-decimal formatting.

For illustration, a $50 budget and a $40,000 modeled loss per configured unit give a raw size of 0.00125. With a configured step of 0.0001 and minimum of 0.0001, the displayed size would be 0.0012 and the modeled loss would be $48 before costs. These are invented values. The example does not establish a valid broker lot size.

Confirm how the broker defines a unit or lot, its point value and its permitted size increments. The estimate does not include spread, fees, slippage, gaps or a guarantee of the stop price. When a usable currency rate or point value is missing, the panel explains why the estimate is unavailable. Draft alert messages label size as an estimate and ask the reader to verify broker units.

TradingView describes [symbol point values and minimum contracts](https://www.tradingview.com/pine-script-docs/concepts/chart-information/). The exchange's symbol metadata alone does not establish a particular broker's lot rules.

## Reading the last ended setup

The **Last ended setup** row preserves the most recent setup that ended or was replaced in the loaded chart history. It shows the direction, outcome and opening time of the chart candle where the model recorded that outcome. The displayed time uses the symbol's exchange time zone. A new active setup can appear alongside an older receipt.

For a modeled fill that later reached a stop or main target, the row shows the planned entry, modeled entry, stop and main target. A gap can make the modeled entry differ from the planned entry. The stop and target are model levels, and the receipt does not establish a real execution price or realized profit. When the model records a fill and stop on one candle, the row includes both modeled entry and the resulting levels.

For a setup that was cancelled, expired or replaced before a modeled fill, the row shows the planned entry, says no modeled fill and explains the selected rule. A cancellation can follow an opening price beyond a cancellation level, a candle reaching a cancellation level without a modeled entry, or a failed reclaim. Expiry means the configured signal-bar waiting limit was reached. Replacement means a new qualifying signal took the place of the waiting setup. The row does not reconstruct an unobserved intrabar price sequence.

If the outcome coincided with one of the selected mixed-level cases described above, its timing note is included in the receipt. For example, a model that counts a stop on a candle containing both the stop and main target cannot establish which level price reached first. The separate **Last timing note** can refer to another candle.

This is a single latest receipt, not a complete trade log. Changing settings, symbol, timeframe or loaded history can change the result. The receipt does not place orders, send new alerts or change model decisions. Its readability and behavior still need review in TradingView.

## Review limits

The setup, entry, stop, target, sizing, alert, and state transition calculations are copied from the source revision. The added signal note records a display value when the existing signal and eligibility conditions are evaluated. No performance was calculated.

The size formatting, unavailable-data explanation, alert wording, source-check rows and timing notes are display and messaging changes. The underlying size calculation, signal conditions and model event decisions remain unchanged. The precision display is limited to ten decimal places. The source-check rows use additional completed-source values returned alongside the existing signal data.

This draft has not been compiled or viewed in TradingView. Text fit, chart readability, and runtime behavior remain unverified. The guided wording is a design proposal and has not been observed with a novice.

For review, inspect the guided and full views at normal chart size. Pay particular attention to waiting, skipped signals, missing volume, and the distinction between a modeled fill and a broker order. The repository handoff contains the patch for recreating this draft from the source blob.
```


## C2a reconciliation export drafts · 2026-12-18

Separate local diagnostic copies expose standard OHLC, source time, signal, arm, cancel, fill and exit data through Data Window plots for future CSV comparison. The indicator records model decisions; the strategy records broker-emulator observations. The strategy copy adds exit comments as order metadata. Existing source-level timing and bracket differences remain. No parity, performance or compilation result is claimed.

### Reconstruct the diagnostic copies

First reconstruct `outputs/qss_fvg_dashboard_draft.pine` using the preceding consolidated patch and receipt addition. Copy the exact repository `qss_fvg_strategy.pine` blob `277c32cd74970d82c7b9fb83c813727cefe1919c` to `work/qss_fvg_strategy_reference.pine`. Save the builder below as `work/build_fvg_reconciliation_drafts.py` and run it from the workspace root with Python 3. It writes the two diagnostic Pine files under `outputs/`. This is a source-generation step and does not compile, test or trade.

```python
from pathlib import Path


def replace_once(source, old, new):
    count = source.count(old)
    if count != 1:
        raise ValueError(f'Expected one source location, found {count}: {old[:90]}')
    return source.replace(old, new, 1)


output = Path('outputs')
indicator = (output / 'qss_fvg_dashboard_draft.pine').read_text()
strategy = Path('work/qss_fvg_strategy_reference.pine').read_text()

indicator = replace_once(indicator, 'bool trade_closed_this_bar = false\n', '''bool trade_closed_this_bar = false

// Diagnostic values reset on every chart bar. They do not control model events.
float audit_cancel = na
float audit_fill_side = na
float audit_fill_px = na
float audit_fill_stop = na
float audit_fill_target = na
float audit_exit_side = na
float audit_exit_kind = na
float audit_exit_px = na
float audit_exit_entry = na
''')
indicator = replace_once(indicator, '        if invalidated_now\n', '''        if invalidated_now
            audit_cancel := active_side * 1
''')
indicator = replace_once(indicator, '            float live_tp2 = px_fill + active_side * clamped_d * tp2_rr\n', '''            float live_tp2 = px_fill + active_side * clamped_d * tp2_rr
            audit_fill_side := active_side
            audit_fill_px := px_fill
            audit_fill_stop := live_sl
            audit_fill_target := live_tp2
''')
indicator = replace_once(indicator, '            if same_bar_sl\n', '''            if same_bar_sl
                audit_exit_side := active_side
                audit_exit_kind := 1
                audit_exit_px := live_sl
                audit_exit_entry := px_fill
''')
indicator = replace_once(indicator, '        else if htf_bars_waiting >= mit_bars and not reclaim_armed\n', '''        else if htf_bars_waiting >= mit_bars and not reclaim_armed
            audit_cancel := active_side * 2
''')
indicator = replace_once(indicator, '        if sl_hit\n', '''        if sl_hit
            audit_exit_side := active_side
            audit_exit_kind := 1
            audit_exit_px := sl_px
            audit_exit_entry := fill_px
''')
indicator = replace_once(indicator, '        else if tp2_hit\n', '''        else if tp2_hit
            audit_exit_side := active_side
            audit_exit_kind := 2
            audit_exit_px := tp2_px
            audit_exit_entry := fill_px
''')
indicator = replace_once(indicator, '            last_receipt := ModelReceipt.new(time, active_side, "Replaced before modeled fill"', '''            audit_cancel := active_side * 3
            last_receipt := ModelReceipt.new(time, active_side, "Replaced before modeled fill"''')

strategy = replace_once(strategy, 'bool trade_closed_this_bar = false\n', '''bool trade_closed_this_bar = false
// Diagnostic values reset on every chart bar. They do not control orders.
float audit_cancel = na
''')
strategy = replace_once(strategy, '            if inv_hit or htf_bars_waiting >= mit_bars\n', '''            if inv_hit or htf_bars_waiting >= mit_bars
                audit_cancel := active_side * (inv_hit ? 1 : 2)
''')
strategy = replace_once(strategy, '            if pre_inv or (htf_bars_waiting >= mit_bars and not touched)\n', '''            if pre_inv or (htf_bars_waiting >= mit_bars and not touched)
                audit_cancel := active_side * (pre_inv ? 1 : 2)
''')
strategy = replace_once(strategy, '                    last_event := "FAILED RECLAIM"\n', '''                    audit_cancel := active_side * 1
                    last_event := "FAILED RECLAIM"
''')
strategy = replace_once(strategy, '        if pending_active\n            strategy.cancel_all()\n', '''        if pending_active
            audit_cancel := active_side * 3
            strategy.cancel_all()
''')

# Add exit comments only to the diagnostic copy so the emulator's exit reason
# can be exported without inferring it from price. This changes order metadata.
lines = []
for line in strategy.splitlines():
    if 'strategy.exit(' in line:
        profit = 'AUDIT_TP1' if '"TP1_' in line else 'AUDIT_TP2'
        loss = 'AUDIT_BE' if 'stop=be_px' in line else 'AUDIT_STOP'
        line = line[:-1] + f', comment_profit="{profit}", comment_loss="{loss}")'
    lines.append(line)
strategy = '\n'.join(lines) + '\n'

common = '''
// Data Window / chart CSV only. Side is +1 long, -1 short. Empty means no event.
plot(std_o, "QSS Audit Standard Open", display=display.data_window)
plot(std_h, "QSS Audit Standard High", display=display.data_window)
plot(std_l, "QSS Audit Standard Low", display=display.data_window)
plot(std_c, "QSS Audit Standard Close", display=display.data_window)
plot(htf_t, "QSS Audit Source Time ms", display=display.data_window)
plot(raw_sig_bull ? 1 : raw_sig_bear ? -1 : 0, "QSS Audit Signal", display=display.data_window)
plot(ev_arm_long ? 1 : ev_arm_short ? -1 : na, "QSS Audit Arm Side", display=display.data_window)
plot(ev_arm_long or ev_arm_short ? limit_px : na, "QSS Audit Arm Entry", display=display.data_window)
plot(ev_arm_long or ev_arm_short ? sl_px : na, "QSS Audit Arm Stop", display=display.data_window)
plot(ev_arm_long or ev_arm_short ? tp2_px : na, "QSS Audit Arm Target", display=display.data_window)
// Cancel is signed side times reason: 1 invalidated, 2 expired, 3 replaced.
plot(audit_cancel, "QSS Audit Cancel", display=display.data_window)
plot(audit_fill_side, "QSS Audit Fill Side", display=display.data_window)
plot(audit_fill_px, "QSS Audit Fill Price", display=display.data_window)
plot(audit_fill_stop, "QSS Audit Fill Stop", display=display.data_window)
plot(audit_fill_target, "QSS Audit Fill Target", display=display.data_window)
plot(audit_exit_side, "QSS Audit Exit Side", display=display.data_window)
// Exit kind: 1 stop, 2 main target, 3 TP1, 4 breakeven stop.
plot(audit_exit_kind, "QSS Audit Exit Kind", display=display.data_window)
plot(audit_exit_px, "QSS Audit Exit Price", display=display.data_window)
plot(audit_exit_entry, "QSS Audit Exit Entry", display=display.data_window)
'''
indicator += common + '''plot(not na(audit_exit_side) ? 1 : 0, "QSS Audit Exit Records", display=display.data_window)
'''
strategy += '''
// Broker-emulator observations at the chart bar close. A position can open
// and close within one bar, so also inspect the most recent closed record.
int audit_closed_count = math.max(0, strategy.closedtrades - nz(strategy.closedtrades[1], 0))
int audit_closed_index = strategy.closedtrades - 1
bool audit_opened = strategy.opentrades > 0 and strategy.opentrades.entry_bar_index(0) == bar_index
bool audit_opened_closed = audit_closed_count > 0 and strategy.closedtrades.entry_bar_index(audit_closed_index) == bar_index
float audit_fill_side = audit_opened ? (strategy.opentrades.size(0) > 0 ? 1 : -1) : audit_opened_closed ? (strategy.closedtrades.size(audit_closed_index) > 0 ? 1 : -1) : na
float audit_fill_px = audit_opened ? strategy.opentrades.entry_price(0) : audit_opened_closed ? strategy.closedtrades.entry_price(audit_closed_index) : na
// The initial bracket was submitted on an earlier bar. It is not rebased to the fill.
float audit_fill_stop = not na(audit_fill_side) ? sl_px[1] : na
float audit_fill_target = not na(audit_fill_side) ? tp2_px[1] : na
float audit_exit_side = audit_closed_count > 0 ? (strategy.closedtrades.size(audit_closed_index) > 0 ? 1 : -1) : na
string audit_exit_comment = audit_closed_count > 0 ? strategy.closedtrades.exit_comment(audit_closed_index) : ""
float audit_exit_kind = audit_exit_comment == "AUDIT_STOP" ? 1 : audit_exit_comment == "AUDIT_TP2" ? 2 : audit_exit_comment == "AUDIT_TP1" ? 3 : audit_exit_comment == "AUDIT_BE" ? 4 : na
float audit_exit_px = audit_closed_count > 0 ? strategy.closedtrades.exit_price(audit_closed_index) : na
float audit_exit_entry = audit_closed_count > 0 ? strategy.closedtrades.entry_price(audit_closed_index) : na
''' + common + '''plot(audit_closed_count, "QSS Audit Exit Records", display=display.data_window)
'''

indicator = replace_once(indicator, 'indicator("QSS FVG C2a [Display Draft]", shorttitle="QSS Draft",',
                         'indicator("QSS FVG C2a [Audit Draft]", shorttitle="QSS Aud I", precision=10,')
strategy = replace_once(strategy, 'strategy("QSS FVG C2a Strategy Tester [Simulation Only]", shorttitle="QSS Sim",',
                        'strategy("QSS FVG C2a [Audit Strategy Draft]", shorttitle="QSS Aud S", precision=10,')

(output / 'qss_fvg_reconciliation_indicator_draft.pine').write_text(indicator)
(output / 'qss_fvg_reconciliation_strategy_draft.pine').write_text(strategy)
```

### README_qss_fvg_reconciliation_drafts.md

```markdown
# QSS C2a reconciliation drafts

These two separate review copies expose bar-level events for a future comparison. They are diagnostic drafts, and neither has been compiled or run in TradingView. They do not establish parity, profitability, or live execution quality.

- `qss_fvg_reconciliation_indicator_draft.pine` starts from the local C2a display draft.
- `qss_fvg_reconciliation_strategy_draft.pine` starts from repository `qss_fvg_strategy.pine`, blob `277c32cd74970d82c7b9fb83c813727cefe1919c`.

The repository indicator and strategy remain unchanged. The drafts have distinct titles. The additional plots appear in the Data Window and can be included in chart CSV exports without drawing on the price chart. The strategy copy adds exit comments to distinguish stop, target and breakeven outcomes. This changes order metadata and can affect messages that reference order comments. No new strategy entry or exit conditions are intended.

## What each column means

| Plot | Interpretation |
| --- | --- |
| Standard Open, High, Low, Close | Standard-candle prices requested by each script. Compare these first to establish matching inputs. |
| Source Time ms | Opening time of the completed higher-timeframe source candle, in Unix milliseconds. |
| Signal | `1` for a qualifying long signal, `-1` for a short signal, `0` for none. A qualifying signal can still be skipped. |
| Arm Side, Entry, Stop, Target | Direction and planned prices when a setup is armed. The target is the main target. The strategy may skip a signal because its quantity or date rules block the order. |
| Cancel | Signed direction multiplied by the reason. Absolute value `1` means invalidated, `2` expired, `3` replaced. Blank means no recorded cancellation. |
| Fill Side, Price, Stop, Target | A modeled indicator fill or a simulated strategy fill. The stop and target are the indicator's fill-based levels or the strategy's initial submitted bracket levels. A fill and exit can appear on the same bar. |
| Exit Side, Kind, Price, Entry | An indicator outcome at its counted model level or a strategy closed-trade record at the emulator's exit price. Kind is `1` stop, `2` main target, `3` TP1, `4` breakeven stop. An unrecognized strategy exit comment leaves Kind blank. |
| Exit Records | The number of closed records detected on the bar. The strategy can close more than one record on a bar, especially with partial exits. The plotted exit fields show only the last record in that case. |

Side is `1` for long and `-1` for short. Most event fields are blank on bars without that event. The chart CSV time identifies the chart bar; it does not establish the exact intrabar time of a modeled event.

## Future comparison procedure

1. Use the same exchange-prefixed symbol, standard candles, 5-minute chart, loaded date range and signal settings for both drafts. Record the exact inputs and source revisions. Start with passive limit and full TP2, with the same overlap setting. Keep date filtering off in the strategy unless the indicator sample is explicitly restricted to the same dates.
2. Record the strategy's capital, account currency, sizing, margin, fees, slippage, order processing, limit-fill verification and Bar Magnifier settings. These can affect simulated fills. The indicator has no broker-emulator position or margin checks.
3. Load one draft at a time and use TradingView's chart-data download. Export the same loaded interval with the other draft. Keep the column titles, time zone and full precision. TradingView documents that plots in the Data Window can be exported with chart data.
4. Match bars by timestamp. Compare standard OHLC and source time first, then signal, arm, cancellation, fill and exit fields. Inspect a difference on the chart and in the strategy's List of Trades. Record the first divergence and its cause before comparing later results.
5. Check the cases in `EXECUTION_CONTRACT_DRAFT.md`, including gaps, overlapping levels, same-bar exits and expiry. A matching subset is insufficient to establish full parity.

## Known limits

The indicator can count a stop on the entry bar and defer a target on that bar. The strategy uses the broker emulator's assumed price path and can produce a different result. The indicator can cancel on an opening gap where the strategy's resting order may have filled. The strategy keeps its planned bracket, while the indicator recalculates levels around its modeled fill. These are existing differences that the plots help expose.

The first comparison should use passive limit and full TP2. Reclaim timing, partial exits and breakeven changes have additional differences. If multiple strategy records close on a bar, use the List of Trades to inspect every record. Margin exits or other unrecognized comments may have no kind code. Quantity, costs and realized R are outside these plotted fields and need separate comparison. A historical bar cannot establish the real price sequence or a broker fill.

The drafts have not been compiled, exported, replayed or compared. No performance test or broker action was performed. This guide describes a future procedure requiring the relevant authorization.

## Platform references

- [TradingView indicator CSV export](https://www.tradingview.com/pine-script-docs/faq/indicators/)
- [TradingView chart-data download](https://www.tradingview.com/support/solutions/43000537255-how-to-export-chart-data/)
- [TradingView strategy simulation and trade information](https://www.tradingview.com/pine-script-docs/concepts/strategies/)
```


## Chart label accessibility and offline comparison · 2026-12-18

A Firecrawl review of W3C's color-and-pattern technique and non-text contrast guidance supports redundant text and shapes for meaningful chart states. TradingView documents the available Pine text and shape tools. The local C2a display draft now labels setup, modeled fill, stop, target and waiting-end events, with a display-only toggle. No contrast measurement or accessibility conformance is claimed. The original repository scripts remain unchanged.

The local CSV comparator reads the separate diagnostic exports, reports differences by input and event category, and flags incomplete coverage. It cannot verify source identity, all partial exits, quantity, costs, actual intrabar order or live execution. It has not been run on exports. No tests, compilation or trading were performed.

### Apply the display-label addition

After reconstructing the preceding dashboard draft, apply this patch from the workspace root with `patch -p1`. Then rerun the reconciliation builder described above to regenerate the diagnostic copies with the updated display labels.

```diff
--- a/outputs/qss_fvg_dashboard_draft.pine
+++ b/outputs/qss_fvg_dashboard_draft.pine
@@ -45,6 +45,7 @@
 line_extend_bars   = input.int(12, "TP/SL Line Extend Bars", minval=0, maxval=60, group=grp_ux, tooltip="How far the stop/target drawings extend to the right. Display only; it does not extend an order or change its validity.")
 show_tp1_line      = input.bool(true, "Show TP1 Reference Line (Dotted)", group=grp_ux, tooltip="Shows or hides the TP1 reference drawing. In this indicator TP1 is visual only; the model's main exit is TP2.")
 show_dashboard     = input.bool(true, "Show Top-Right Dashboard?", group=grp_ux, tooltip="Show or hide the explanation and risk-estimate panel. This does not change signals or calculations.")
+show_chart_marks   = input.bool(true, "Show Model Event Labels?", group=grp_ux, tooltip="Show or hide text and shapes for chart-model events. Signals, calculations and alerts stay the same.")
 dashboard_detail   = input.string("Guided", "Dashboard Detail", options=["Guided", "Full detail"], group=grp_ux, tooltip="Guided shows the current state and next condition. Full detail adds the individual signal checks and terms. Display only.")
 
 // ==========================================
@@ -222,6 +223,7 @@
 bool ev_loss_sl = false
 bool ev_expired = false
 bool trade_closed_this_bar = false
+bool mark_same_bar_fill_stop = false
 
 if barstate.isconfirmed
     // 1. Pending state on standard OHLC
@@ -331,6 +333,7 @@
                 path_note_this_bar := "Entry and a pending cancellation level were in the candle range. After opening checks, the model gives the intrabar entry priority."
             hist_filled += 1
             if same_bar_sl
+                mark_same_bar_fill_stop := true
                 last_receipt := ModelReceipt.new(time, active_side, "Modeled fill and stop on one candle", limit_px, px_fill, live_sl, live_tp2, path_note_this_bar)
                 f_close_drawings(keep_history, bar_index)
                 hist_losses += 1
@@ -542,10 +545,14 @@
 // --- D. PLOTS & POSITION SIZING CALC
 // ==========================================
 
-plotshape(ev_arm_long, title="Arm Long FVG", style=shape.triangleup, location=location.belowbar, color=color.new(color.green, 0), size=size.small, text="FVG L")
-plotshape(ev_arm_short, title="Arm Short FVG", style=shape.triangledown, location=location.abovebar, color=color.new(color.red, 0), size=size.small, text="FVG S")
-plotshape(ev_fill_long, title="Filled Long", style=shape.circle, location=location.belowbar, color=color.lime, size=size.tiny)
-plotshape(ev_fill_short, title="Filled Short", style=shape.circle, location=location.abovebar, color=color.fuchsia, size=size.tiny)
+plotshape(show_chart_marks and ev_arm_long, title="Arm Long FVG", style=shape.triangleup, location=location.belowbar, color=color.green, size=size.small, text="L setup", textcolor=chart.fg_color)
+plotshape(show_chart_marks and ev_arm_short, title="Arm Short FVG", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.small, text="S setup", textcolor=chart.fg_color)
+plotshape(show_chart_marks and ev_fill_long, title="Modeled Long Fill", style=shape.circle, location=location.belowbar, color=color.lime, size=size.tiny, text="L model", textcolor=chart.fg_color)
+plotshape(show_chart_marks and ev_fill_short, title="Modeled Short Fill", style=shape.circle, location=location.abovebar, color=color.fuchsia, size=size.tiny, text="S model", textcolor=chart.fg_color)
+plotshape(show_chart_marks and mark_same_bar_fill_stop, title="Modeled Fill and Stop", style=shape.xcross, location=location.abovebar, color=color.red, size=size.small, text="Fill + SL", textcolor=chart.fg_color)
+plotshape(show_chart_marks and ev_loss_sl and not mark_same_bar_fill_stop, title="Model Stop", style=shape.xcross, location=location.abovebar, color=color.red, size=size.small, text="Model SL", textcolor=chart.fg_color)
+plotshape(show_chart_marks and ev_win_tp2, title="Model Main Target", style=shape.diamond, location=location.abovebar, color=color.teal, size=size.small, text="Model TP2", textcolor=chart.fg_color)
+plotshape(show_chart_marks and ev_expired and not ev_arm_long and not ev_arm_short, title="Waiting Setup Ended", style=shape.square, location=location.belowbar, color=color.orange, size=size.tiny, text="Wait ended", textcolor=chart.fg_color)
 
 risk_budget_usd = acct_size * (risk_pct / 100.0)
 quote_to_usd_rate = syminfo.currency == "USD" ? 1.0 : request.currency_rate(syminfo.currency, currency.USD, true)
```

### Updated README_qss_fvg_dashboard_draft.md

~~~~markdown
# QSS C2a dashboard display draft

This separate review copy starts from [qss_fvg.pine](https://github.com/jshields55/qss-indicators/blob/main/qss_fvg.pine), source blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`. The repository indicator is unchanged.

## Guided view

The default **Guided** view gives the current state, the next condition to watch, the entry, stop, targets, and estimated size. While a setup is waiting, the next-condition row also shows its cancellation levels. With no active setup, the row explains the current blocking check or the need for a new confirmed signal.

The **Last qualifying signal** row records how the model handled the most recent signal and the opening time of its chart bar in the exchange time zone. A signal can arm a setup, replace a waiting setup, or be skipped while a setup or modeled fill is active. Signals on a model exit bar are skipped. The row describes the last signal even if the current state has since changed.

## Reading chart labels

The chart uses text and shapes alongside color. The labels refer to the indicator's model and never confirm a broker order.

| Label | Meaning |
| --- | --- |
| L setup / S setup | A long or short setup armed and is waiting for its entry condition. |
| L model / S model | The model counted a long or short fill. |
| Fill + SL | The model counted a fill and stop on the same candle. The actual price sequence may be unknown. |
| Model SL / Model TP2 | The model counted the stop or main target. |
| Wait ended | A waiting setup was invalidated or expired. The dashboard's **Last ended setup** row gives the reason. A replacement or a wait ending on a new-setup bar may have no separate chart label. |

Use **Show Model Event Labels?** to hide these marks when the chart is crowded. It does not change signals, alerts or calculations. The dashboard and chart labels still need review on light and dark themes, small screens and zoomed charts. This is a design improvement, not a verified accessibility-conformance claim.

The [W3C color-and-pattern technique](https://www.w3.org/WAI/WCAG21/Techniques/general/G111) explains why information conveyed by color should also have a non-color cue. Its [non-text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast) describes contrast for meaningful graphics. [TradingView's text and shapes guide](https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes/) explains the available Pine marks. Actual contrast and readability on the rendered chart remain unmeasured.

The **Last closed source** row shows the opening time of the latest completed signal-timeframe candle, the upward and downward gap sizes, and the middle candle's direction. The size check and direction check are separate. A size pass alone does not create a setup. The **Volume gate** row shows the selected reading, threshold, and whether the filter passed, blocked, or was turned off. These rows describe the latest completed source candle. An active setup may have been armed earlier.

For example, suppose the upward gap is 0.32 ATR and the minimum is 0.30 ATR. The size check passes. If the middle candle closed below its open, the upward pattern still fails. If the volume setting uses the higher of two readings, a current 1.1× and previous 1.7× select 1.7×. A passing volume check alone cannot create a setup. These figures are illustrative.

The signal engine checks a newly available completed source candle on a confirmed chart bar. The dashboard shows rounded values for readability. Pass and fail labels use the underlying values, so a value displayed near the threshold can look equal after rounding. Missing or unusable current volume follows the configured blocking setting. If the previous reading is unusable, the current reading is used when the current one is usable.

## Reading the last timing note

One candle contains an open, high, low and close. Those four prices usually cannot tell us the complete order in which prices moved between the open and close. A chart-price model therefore needs rules for cases where several levels fall within one candle.

TradingView's [Bar Magnifier explanation](https://www.tradingview.com/support/solutions/43000669285-what-is-bar-magnifier-backtesting-mode/) describes how its strategy emulator can use lower-timeframe data for more granular historical fills. This indicator's own model uses the chart's standard OHLC values and does not use Bar Magnifier.

The **Last timing note** records the most recent selected mixed-level case in the loaded history, with the chart bar's opening time in the symbol's time zone. It can refer to an earlier setup. It does not flag every possible ambiguity or provide tick-by-tick evidence.

| Situation | What this draft's existing model does |
| --- | --- |
| Entry and stop on the entry candle | Counts a stop on that candle. If the main target is also in range, the stop still takes precedence. |
| Entry and main target on the entry candle, without a stop | Keeps the modeled fill open. The target is not counted on the entry candle. |
| Passive intrabar entry and pending cancellation condition on one candle | After checking the open, the model gives the entry priority. The intrabar sequence can be unknown. |
| Reclaim touch and cancellation condition on one candle | Reclaim mode cancels before checking whether the close reclaimed the entry. |
| An already-open model reaches both stop and main target in one candle | Counts the stop first. The candle alone does not establish which level came first. |

For example, a hypothetical long modeled at 100 with a stop at 98 and target at 105 might be followed by a candle with a low of 97 and a high of 106. The model counts the stop when both conditions are hit. The high and low alone do not establish whether 98 or 105 came first. These are illustrative prices.

The draft's dynamic model alerts include the timing note when one is recorded on that bar. If a waiting setup ends and a new one arms on the same bar, the new setup's dynamic alert also identifies the previous setup's end. Separate TradingView alert conditions have fixed messages and may not include that detail. Alerts are not broker fills or orders.

## Full detail

Choose **Full detail** in the dashboard settings to show the individual gap and volume checks, stop distance, terms, alert explanation, and evidence status. The volume row identifies whether the displayed RVOL is the higher of two readings or the latest reading alone. The averaging length comes from the current input. The row also distinguishes a disabled volume filter from missing volume that blocks or permits setups.

The idle status labels an earlier outcome as the last model result. The script has the distinct TradingView title **QSS FVG C2a [Display Draft]** and short name **QSS Draft**.

## Reading the size estimate

The display uses the configured account budget, modeled stop distance, symbol point value, contract multiplier and, where needed, TradingView's daily currency conversion. It rounds the calculated size down in steps measured from zero. The panel shows the configured step and minimum. A value below that minimum is labelled as such. The displayed size uses up to ten decimal places so small configured units do not appear as zero solely because of two-decimal formatting.

For illustration, a $50 budget and a $40,000 modeled loss per configured unit give a raw size of 0.00125. With a configured step of 0.0001 and minimum of 0.0001, the displayed size would be 0.0012 and the modeled loss would be $48 before costs. These are invented values. The example does not establish a valid broker lot size.

Confirm how the broker defines a unit or lot, its point value and its permitted size increments. The estimate does not include spread, fees, slippage, gaps or a guarantee of the stop price. When a usable currency rate or point value is missing, the panel explains why the estimate is unavailable. Draft alert messages label size as an estimate and ask the reader to verify broker units.

TradingView describes [symbol point values and minimum contracts](https://www.tradingview.com/pine-script-docs/concepts/chart-information/). The exchange's symbol metadata alone does not establish a particular broker's lot rules.

## Reading the last ended setup

The **Last ended setup** row preserves the most recent setup that ended or was replaced in the loaded chart history. It shows the direction, outcome and opening time of the chart candle where the model recorded that outcome. The displayed time uses the symbol's exchange time zone. A new active setup can appear alongside an older receipt.

For a modeled fill that later reached a stop or main target, the row shows the planned entry, modeled entry, stop and main target. A gap can make the modeled entry differ from the planned entry. The stop and target are model levels, and the receipt does not establish a real execution price or realized profit. When the model records a fill and stop on one candle, the row includes both modeled entry and the resulting levels.

For a setup that was cancelled, expired or replaced before a modeled fill, the row shows the planned entry, says no modeled fill and explains the selected rule. A cancellation can follow an opening price beyond a cancellation level, a candle reaching a cancellation level without a modeled entry, or a failed reclaim. Expiry means the configured signal-bar waiting limit was reached. Replacement means a new qualifying signal took the place of the waiting setup. The row does not reconstruct an unobserved intrabar price sequence.

If the outcome coincided with one of the selected mixed-level cases described above, its timing note is included in the receipt. For example, a model that counts a stop on a candle containing both the stop and main target cannot establish which level price reached first. The separate **Last timing note** can refer to another candle.

This is a single latest receipt, not a complete trade log. Changing settings, symbol, timeframe or loaded history can change the result. The receipt does not place orders, send new alerts or change model decisions. Its readability and behavior still need review in TradingView.

## Review limits

The setup, entry, stop, target, sizing, alert, and state transition calculations are copied from the source revision. The added signal note records a display value when the existing signal and eligibility conditions are evaluated. No performance was calculated.

The size formatting, unavailable-data explanation, alert wording, source-check rows and timing notes are display and messaging changes. The underlying size calculation, signal conditions and model event decisions remain unchanged. The precision display is limited to ten decimal places. The source-check rows use additional completed-source values returned alongside the existing signal data.

This draft has not been compiled or viewed in TradingView. Text fit, chart readability, and runtime behavior remain unverified. The guided wording is a design proposal and has not been observed with a novice.

For review, inspect the guided and full views at normal chart size. Pay particular attention to waiting, skipped signals, missing volume, and the distinction between a modeled fill and a broker order. The repository handoff contains the patch for recreating this draft from the source blob.
~~~~

### outputs/qss_compare_chart_exports.py

```python
#!/usr/bin/env python3
"""Compare QSS diagnostic chart CSV exports without placing or simulating orders."""

import argparse
import csv
from collections import Counter
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
import sys
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


FIELDS = {
    "Standard Open": "Inputs",
    "Standard High": "Inputs",
    "Standard Low": "Inputs",
    "Standard Close": "Inputs",
    "Source Time ms": "Inputs",
    "Signal": "Signal",
    "Arm Side": "Arm",
    "Arm Entry": "Arm",
    "Arm Stop": "Arm",
    "Arm Target": "Arm",
    "Cancel": "Cancel",
    "Fill Side": "Fill",
    "Fill Price": "Fill",
    "Fill Stop": "Fill",
    "Fill Target": "Fill",
    "Exit Side": "Exit",
    "Exit Kind": "Exit",
    "Exit Price": "Exit",
    "Exit Entry": "Exit",
    "Exit Records": "Exit",
}
PRICE_FIELDS = {
    "Standard Open", "Standard High", "Standard Low", "Standard Close",
    "Arm Entry", "Arm Stop", "Arm Target", "Fill Price", "Fill Stop",
    "Fill Target", "Exit Price", "Exit Entry",
}
EMPTY = {"", "na", "nan", "null", "none", "—"}
EPOCH = datetime(1970, 1, 1, tzinfo=timezone.utc)
CODE_VALUES = {
    "Signal": {-1, 0, 1},
    "Arm Side": {-1, 1},
    "Cancel": {-3, -2, -1, 1, 2, 3},
    "Fill Side": {-1, 1},
    "Exit Side": {-1, 1},
    "Exit Kind": {1, 2, 3, 4},
}


def number(value):
    value = value.strip()
    if value.lower() in EMPTY:
        return None
    try:
        parsed = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"invalid number {value!r}") from exc
    if not parsed.is_finite():
        raise ValueError(f"non-finite number {value!r}")
    return parsed


def timestamp(value, naive_zone):
    value = value.strip()
    if not value:
        raise ValueError("empty timestamp")
    try:
        numeric = Decimal(value)
    except InvalidOperation:
        numeric = None
    if numeric is not None:
        if not numeric.is_finite():
            raise ValueError(f"invalid timestamp {value!r}")
        magnitude = abs(numeric)
        divisor = (Decimal(1_000_000) if magnitude >= 10**14 else
                   Decimal(1_000) if magnitude >= 10**11 else Decimal(1))
        return EPOCH + timedelta(microseconds=int(numeric * 1_000_000 / divisor))
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"unrecognized timestamp {value!r}") from exc
    if parsed.tzinfo is not None:
        return parsed.astimezone(timezone.utc)
    if naive_zone is None:
        raise ValueError("timestamp has no offset; supply --naive-timezone")
    # Reject ambiguous and nonexistent local times at daylight-saving changes.
    candidates = set()
    for fold in (0, 1):
        local = parsed.replace(tzinfo=naive_zone, fold=fold)
        utc = local.astimezone(timezone.utc)
        if utc.astimezone(naive_zone).replace(tzinfo=None) == parsed:
            candidates.add(utc)
    if len(candidates) != 1:
        raise ValueError("ambiguous or nonexistent local time; export with UTC offsets")
    return candidates.pop()


def locate_columns(header):
    times = [i for i, name in enumerate(header)
             if name.strip().lower() in {"time", "timestamp", "datetime", "date"}]
    if len(times) != 1:
        raise ValueError("expected exactly one time column")
    columns = {}
    for field in FIELDS:
        title = "QSS Audit " + field
        matches = [i for i, name in enumerate(header)
                   if name.strip() == title or name.strip().endswith(": " + title)]
        if len(matches) != 1:
            raise ValueError(f"expected one {title!r} column, found {len(matches)}")
        columns[field] = matches[0]
    return times[0], columns


def read_export(path, naive_zone):
    rows = {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration as exc:
            raise ValueError(f"{path}: empty CSV") from exc
        try:
            time_column, columns = locate_columns(header)
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc
        for line, row in enumerate(reader, 2):
            if not row or all(not cell.strip() for cell in row):
                continue
            if len(row) != len(header):
                raise ValueError(f"{path}:{line}: expected {len(header)} columns, got {len(row)}")
            try:
                time = timestamp(row[time_column], naive_zone)
                values = {field: number(row[index]) for field, index in columns.items()}
                for field, allowed in CODE_VALUES.items():
                    if values[field] is not None and values[field] not in allowed:
                        raise ValueError(f"unexpected {field} code {values[field]}")
                records = values["Exit Records"]
                if records is not None and (records < 0 or records != records.to_integral_value()):
                    raise ValueError(f"invalid Exit Records count {records}")
            except (ValueError, OverflowError) as exc:
                raise ValueError(f"{path}:{line}: {exc}") from exc
            if time in rows:
                raise ValueError(f"{path}:{line}: duplicate timestamp {time.isoformat()}")
            rows[time] = values
    if not rows:
        raise ValueError(f"{path}: no data rows")
    return rows


def equal(field, left, right, tolerance):
    if left is None or right is None:
        return left is right
    if field in PRICE_FIELDS:
        return abs(left - right) <= tolerance
    return left == right


def shown(value):
    return "" if value is None else str(value)


def observations(rows):
    return {
        "signals": sum(row["Signal"] not in (None, 0) for row in rows.values()),
        "arms": sum(row["Arm Side"] is not None for row in rows.values()),
        "cancellations": sum(row["Cancel"] is not None for row in rows.values()),
        "fills": sum(row["Fill Side"] is not None for row in rows.values()),
        "exit records": sum(int(row["Exit Records"] or 0) for row in rows.values()),
    }


def coverage_gaps(rows):
    gaps = Counter()
    for row in rows.values():
        if any(row[field] is None for field in
               ("Standard Open", "Standard High", "Standard Low", "Standard Close", "Source Time ms", "Signal", "Exit Records")):
            gaps["missing input or baseline fields"] += 1
        for event, side, fields in (
            ("arm", "Arm Side", ("Arm Entry", "Arm Stop", "Arm Target")),
            ("fill", "Fill Side", ("Fill Price", "Fill Stop", "Fill Target")),
            ("exit", "Exit Side", ("Exit Kind", "Exit Price", "Exit Entry")),
        ):
            if row[side] is not None and any(row[field] is None for field in fields):
                gaps[f"incomplete {event} fields"] += 1
        if (row["Exit Records"] or 0) > 0 and row["Exit Side"] is None:
            gaps["exit record without side"] += 1
    return dict(gaps)


def compare(left, right, tolerance, output, max_details):
    counts = Counter()
    first = []
    writer = None
    handle = None
    try:
        if output:
            # Never overwrite an existing file, including either input export.
            handle = output.open("x", encoding="utf-8", newline="")
            writer = csv.writer(handle)
            writer.writerow(["time_utc", "category", "field", "indicator", "strategy"])
        for time in sorted(left.keys() | right.keys()):
            stamp = time.isoformat()
            if time not in left or time not in right:
                item = (stamp, "Missing bar", "row",
                        "present" if time in left else "missing",
                        "present" if time in right else "missing")
                counts["Missing bar"] += 1
                if len(first) < max_details:
                    first.append(item)
                if writer:
                    writer.writerow(item)
                continue
            for field, category in FIELDS.items():
                a, b = left[time][field], right[time][field]
                if equal(field, a, b, tolerance):
                    continue
                item = (stamp, category, field, shown(a), shown(b))
                counts[category] += 1
                if len(first) < max_details:
                    first.append(item)
                if writer:
                    writer.writerow(item)
    finally:
        if handle:
            handle.close()
    return counts, first


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("indicator", type=Path, help="CSV exported with the indicator draft")
    parser.add_argument("strategy", type=Path, help="CSV exported with the strategy draft")
    parser.add_argument("--naive-timezone", help="IANA zone for timestamps without an offset, such as America/New_York")
    parser.add_argument("--price-tolerance", default="0", help="absolute price tolerance, default 0")
    parser.add_argument("--output", type=Path, help="new CSV file for all differences; must not already exist")
    parser.add_argument("--max-details", type=int, default=20, help="maximum differences printed, default 20")
    args = parser.parse_args()
    try:
        if args.indicator.samefile(args.strategy):
            raise ValueError("provide two different CSV exports")
        tolerance = Decimal(args.price_tolerance)
        if not tolerance.is_finite() or tolerance < 0 or args.max_details < 0:
            raise ValueError("tolerance and max-details must be nonnegative")
        zone = ZoneInfo(args.naive_timezone) if args.naive_timezone else None
        left = read_export(args.indicator, zone)
        right = read_export(args.strategy, zone)
        counts, first = compare(left, right, tolerance, args.output, args.max_details)
    except (OSError, ValueError, InvalidOperation, ZoneInfoNotFoundError, csv.Error) as exc:
        print(f"Cannot compare: {exc}", file=sys.stderr)
        return 2

    print(f"Indicator bars: {len(left)}  Strategy bars: {len(right)}")
    print(f"Matching timestamps: {len(left.keys() & right.keys())}")
    print(f"Absolute price tolerance: {tolerance}")
    left_observed, right_observed = observations(left), observations(right)
    left_gaps, right_gaps = coverage_gaps(left), coverage_gaps(right)
    print(f"Indicator observations: {left_observed}")
    print(f"Strategy observations:  {right_observed}")
    print(f"Indicator coverage gaps: {left_gaps}")
    print(f"Strategy coverage gaps:  {right_gaps}")
    print(f"Difference counts by category: {dict(counts)}")
    for time, category, field, a, b in first:
        print(f"{time} | {category} | {field} | indicator={a!r} | strategy={b!r}")
    if args.output:
        print(f"All differences saved to {args.output}")
    if counts:
        print("Differences found. Inspect the earliest one and its chart context.")
        return 1
    if (left_gaps or right_gaps or
            any(any(observed[key] == 0 for key in ("signals", "arms", "fills", "exit records"))
                for observed in (left_observed, right_observed))):
        print("No differences in supplied fields, but event or data coverage is incomplete.")
        return 3
    print("No differences in the supplied fields. This does not establish full parity or live fills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### outputs/README_qss_compare_chart_exports.md

~~~~markdown
# Comparing QSS chart exports

`qss_compare_chart_exports.py` reads two TradingView chart CSV exports from the separate QSS reconciliation drafts. It reports the first differing fields and can save every difference to a new CSV. It runs locally and does not connect to TradingView, place orders, calculate strategy performance or establish that the strategy is profitable.

## Prepare the exports

1. Use the [indicator draft](qss_fvg_reconciliation_indicator_draft.pine) and [strategy draft](qss_fvg_reconciliation_strategy_draft.pine) described in the [comparison guide](README_qss_fvg_reconciliation_drafts.md). Compilation and chart review are still outstanding.
2. Use the same exchange-prefixed symbol, standard 5-minute candles, chart interval, loaded history and indicator inputs. Begin with passive limit and full TP2. Record the strategy properties, including costs, sizing, margin, limit verification and Bar Magnifier. The scripts do not enforce identical settings.
3. Export chart data with the indicator draft loaded, then export the same interval with the strategy draft loaded. Keep the original files and record which is which. Include the QSS Audit plots. TradingView documents [exporting plotted indicator data](https://www.tradingview.com/pine-script-docs/faq/indicators/).
4. The comparator expects one set of QSS Audit columns in each file. It accepts bare column titles or titles preceded by a script name and `: `. Missing or duplicate columns stop the comparison.

## Run locally

With Python 3.9 or newer, open a terminal in the folder containing the comparator. Replace the example paths with the two exported files.

```sh
python3 qss_compare_chart_exports.py indicator.csv strategy.csv --output differences.csv
```

The output file must be new. The command prints up to 20 differences by default and saves all differences when `--output` is supplied. Use `--max-details 50` to change the printed limit. For timestamps without a UTC offset, supply the actual export time zone, for example `--naive-timezone America/New_York` only if that is the zone used. Ambiguous or nonexistent daylight-saving times are rejected. An export with explicit offsets or Unix timestamps needs no timezone option.

Prices are compared exactly by default. If export precision requires a tolerance, use an explicit absolute price amount such as `--price-tolerance 0.01` and record why. The tolerance applies only to price fields. Codes and source timestamps remain exact. A tolerance can hide real differences.

## Read the result

- **Missing bar** means one export lacks a timestamp found in the other. Check loaded history, session settings and the export interval first.
- **Inputs** compares standard OHLC and the completed source candle timestamp. Resolve differences here before interpreting later event differences.
- **Signal, Arm, Cancel, Fill and Exit** compare the corresponding plotted fields on matching timestamps. A blank event field means no value was exported. Exit prices have different meanings in the two drafts, as described in the comparison guide.
- **Coverage gaps** identify missing baseline fields or incomplete event details. An unrecognized strategy exit can lack an exit-kind code. Review the Strategy Tester’s List of Trades for multiple exits on one bar.
- Exit code `0` means the supplied plotted fields match within the chosen tolerance and the basic data and event coverage checks passed. It does not establish full parity. Code `1` means differences were found, `2` means the input or command could not be read, and `3` means no differences were found but coverage was incomplete.

For example, if standard prices and the signal match but Fill Stop differs, inspect whether the indicator rebased the stop around its modeled fill while the strategy retained the planned bracket. This is a source-level possibility. The exports are needed to determine whether it occurred on a particular bar.

## Limits

The comparator cannot verify source identity, script settings, chart feed, the actual intrabar path or real broker fills. It compares only the plotted fields. It does not reconcile quantity, costs, realized R, all partial-exit records, Python events or every required replay scenario. If two files match, confirm their roles and settings independently and inspect the named cases in `EXECUTION_CONTRACT_DRAFT.md`. Preserve the original exports and record any deliberately excluded interval.

The comparator has not been run on chart exports. No TradingView compilation, replay or performance test was performed while creating it.
~~~~


## Zone lifecycle and pivot provenance · 2026-12-18

A separate local zone study adds display-only pivot-origin timestamps, frozen-band conditions and a receipt for the latest ended wait. It records expiry, invalidation, replacement, an opposite break or a candidate clearing the wait. A rejection can clear a same-direction wait under the existing study rules. Candidate and alert conditions are unchanged by design. The draft is uncompiled and unreviewed in TradingView.

### Reconstruct qss_zone_lifecycle_study_draft.pine

First reconstruct the local context study from the earlier section. Copy `outputs/qss_zone_context_study_draft.pine` to `outputs/qss_zone_lifecycle_study_draft.pine`. From the workspace root apply the following patch with `patch -p1`. Keep the context study unchanged.

```diff
--- a/outputs/qss_zone_lifecycle_study_draft.pine
+++ b/outputs/qss_zone_lifecycle_study_draft.pine
@@ -1,10 +1,10 @@
 //@version=6
-indicator("QSS Zone Retest [Context Study Draft]", shorttitle="Zone Context", overlay=true, max_labels_count=20)
+indicator("QSS Zone Retest [Lifecycle Study Draft]", shorttitle="QSS Z LC", overlay=true, max_labels_count=20)
 
 // Educational candidate study. This script does not submit or simulate orders.
-// Derived from zone_retest_module.pine, blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0.
-// Derived from the guided study without changing its candidate rules.
-// See README_qss_zone_context_study.md for differences and limitations.
+// Derived from the local context study draft. Candidate rules are unchanged.
+// Original source: zone_retest_module.pine, blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0.
+// See README_qss_zone_lifecycle_study.md for differences and limitations.
 
 string zoneTf = input.timeframe("240", "Zone source timeframe", group="Zones")
 int pivotLeft = input.int(3, "Pivot bars left", minval=1, group="Zones")
@@ -35,9 +35,11 @@
     float loAtr = ta.valuewhen(not na(pl), srcAtr[pivotRight], 0)
     int hiTime = ta.valuewhen(not na(ph), time[pivotRight], 0)
     int loTime = ta.valuewhen(not na(pl), time[pivotRight], 0)
-    [hi[1], hiAtr[1], hiTime[1], lo[1], loAtr[1], loTime[1]]
+    int hiConfirmed = ta.valuewhen(not na(ph), time_close, 0)
+    int loConfirmed = ta.valuewhen(not na(pl), time_close, 0)
+    [hi[1], hiAtr[1], hiTime[1], lo[1], loAtr[1], loTime[1], hiConfirmed[1], loConfirmed[1]]
 
-[swingHigh, swingHighAtr, swingHighTime, swingLow, swingLowAtr, swingLowTime] = request.security(
+[swingHigh, swingHighAtr, swingHighTime, swingLow, swingLowAtr, swingLowTime, highConfirmedAt, lowConfirmedAt] = request.security(
      syminfo.tickerid, zoneTf, f_latestLevels(),
      gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
 
@@ -101,11 +103,29 @@
 string transition = ""
 bool retestEnded = false
 
+// Display-only receipt for the most recently ended or replaced wait.
+type ZoneWaitReceipt
+    int side
+    string reason
+    float bottom
+    float top
+    int age
+    int chartTime
+
+f_waitReceipt(int side, string reason, float bottom, float top, int breakBar) =>
+    ZoneWaitReceipt.new(side, reason, bottom, top, bar_index - breakBar, time)
+
+var ZoneWaitReceipt lastWaitReceipt = na
+
 bool breakUp = usableChart and barstate.isconfirmed and useBreakRetest and not newResistance and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop
 bool breakDown = usableChart and barstate.isconfirmed and useBreakRetest and not newSupport and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom
 
 if usableChart and barstate.isconfirmed
     if breakUp
+        if waitLong
+            lastWaitReceipt := f_waitReceipt(1, "Replaced by a new long break", flippedSupportBottom, flippedSupportTop, longBreakBar)
+        else if waitShort
+            lastWaitReceipt := f_waitReceipt(-1, "Cleared by an opposite break", flippedResistanceBottom, flippedResistanceTop, shortBreakBar)
         waitLong := true
         longBreakBar := bar_index
         flippedSupportBottom := resistanceBottom
@@ -113,6 +133,10 @@
         waitShort := false
         transition := "Long break armed a retest"
     if breakDown
+        if waitShort
+            lastWaitReceipt := f_waitReceipt(-1, "Replaced by a new short break", flippedResistanceBottom, flippedResistanceTop, shortBreakBar)
+        else if waitLong
+            lastWaitReceipt := f_waitReceipt(1, "Cleared by an opposite break", flippedSupportBottom, flippedSupportTop, longBreakBar)
         waitShort := true
         shortBreakBar := bar_index
         flippedResistanceBottom := supportBottom
@@ -120,10 +144,12 @@
         waitLong := false
         transition := "Short break armed a retest"
     if waitLong and (bar_index - longBreakBar > retestBars or close < flippedSupportBottom)
+        lastWaitReceipt := f_waitReceipt(1, bar_index - longBreakBar > retestBars ? "Expired" : "Close below frozen band", flippedSupportBottom, flippedSupportTop, longBreakBar)
         transition := bar_index - longBreakBar > retestBars ? "Long retest expired" : "Long retest cancelled below band"
         retestEnded := true
         waitLong := false
     if waitShort and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
+        lastWaitReceipt := f_waitReceipt(-1, bar_index - shortBreakBar > retestBars ? "Expired" : "Close above frozen band", flippedResistanceBottom, flippedResistanceTop, shortBreakBar)
         transition := bar_index - shortBreakBar > retestBars ? "Short retest expired" : "Short retest cancelled above band"
         retestEnded := true
         waitShort := false
@@ -155,6 +181,8 @@
 
 if usableChart and barstate.isconfirmed
     if longCandidate
+        if waitLong
+            lastWaitReceipt := f_waitReceipt(1, bullRetest ? "Retest candidate recorded" : "Rejection candidate cleared the wait", flippedSupportBottom, flippedSupportTop, longBreakBar)
         lastKind := bullRetest ? "Long break retest" : "Long zone rejection"
         lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
         lastEntry := close
@@ -163,6 +191,8 @@
         waitLong := false
         transition := "Long candidate recorded"
     if shortCandidate
+        if waitShort
+            lastWaitReceipt := f_waitReceipt(-1, bearRetest ? "Retest candidate recorded" : "Rejection candidate cleared the wait", flippedResistanceBottom, flippedResistanceTop, shortBreakBar)
         lastKind := bearRetest ? "Short break retest" : "Short zone rejection"
         lastTime := str.format_time(time, "yyyy-MM-dd HH:mm", syminfo.timezone)
         lastEntry := close
@@ -316,6 +346,12 @@
 f_price(float value) =>
     na(value) ? "—" : str.tostring(value, format.mintick)
 
+f_stamp(int value) =>
+    na(value) ? "unavailable" : str.format_time(value, "yyyy-MM-dd HH:mm", syminfo.timezone)
+
+f_origin(float bottom, float top, int pivotTime, int confirmedTime) =>
+    na(bottom) or na(top) or na(pivotTime) or na(confirmedTime) ? "No confirmed band available" : f_price(bottom) + "–" + f_price(top) + "\nPivot bar opened " + f_stamp(pivotTime) + "\nSource confirmed " + f_stamp(confirmedTime) + " " + syminfo.timezone
+
 // Compare the last closed chart price with bands from that same bar.
 f_bandPosition(float price, float bottom, float top, string name) =>
     na(price) or na(bottom) or na(top) ? name + " unavailable" : (price > top ? "above " : price < bottom ? "below " : "inside ") + name
@@ -352,8 +388,12 @@
 float guideSupportTop = barstate.isconfirmed ? supportTop : supportTop[1]
 float guideResistanceBottom = barstate.isconfirmed ? resistanceBottom : resistanceBottom[1]
 float guideResistanceTop = barstate.isconfirmed ? resistanceTop : resistanceTop[1]
+int guideHighTime = barstate.isconfirmed ? swingHighTime : swingHighTime[1]
+int guideLowTime = barstate.isconfirmed ? swingLowTime : swingLowTime[1]
+int guideHighConfirmed = barstate.isconfirmed ? highConfirmedAt : highConfirmedAt[1]
+int guideLowConfirmed = barstate.isconfirmed ? lowConfirmedAt : lowConfirmedAt[1]
 
-var table panel = table.new(position.top_right, 2, 12, border_width=1, border_color=color.new(color.gray, 55))
+var table panel = table.new(position.top_right, 2, 15, border_width=1, border_color=color.new(color.gray, 55))
 if barstate.islast
     if showPanel
         color labelBg = color.rgb(34, 43, 55)
@@ -364,6 +404,8 @@
         if waitLong or waitShort
             int breakIndex = waitLong ? longBreakBar : shortBreakBar
             bandText += " · " + str.tostring(lastClosedIndex - breakIndex) + "/" + str.tostring(retestBars) + " bars"
+            bandText += waitLong ? "\nNeeds touch and close above " + f_price(flippedSupportTop) + " and above the candle open. Cancels below " + f_price(flippedSupportBottom) + "." : "\nNeeds touch and close below " + f_price(flippedResistanceBottom) + " and below the candle open. Cancels above " + f_price(flippedResistanceTop) + "."
+            bandText += "\nExpires when age exceeds " + str.tostring(retestBars) + " chart bars."
         string lastText = lastKind + (lastTime == "" ? "" : " · " + lastTime + " " + syminfo.timezone)
         string transitionText = lastTransition + (transitionTime == "" ? "" : " · " + transitionTime + " " + syminfo.timezone)
         string levelsText = na(lastEntry) ? "No preview yet" : "Entry " + f_price(lastEntry) + " / stop " + f_price(lastStop) + " / target " + f_price(lastTarget)
@@ -394,8 +436,20 @@
         table.cell(panel, 1, 10, contextNote, bgcolor=valueBg, text_color=color.silver)
         table.cell(panel, 0, 11, "Why this bar", bgcolor=labelBg, text_color=color.white)
         table.cell(panel, 1, 11, usableChart ? lastExplanation : "Switch to regular candles.", bgcolor=valueBg, text_color=color.white)
+        string supportOrigin = usableChart ? f_origin(guideSupportBottom, guideSupportTop, guideLowTime, guideLowConfirmed) : "Paused on synthetic-price chart"
+        string resistanceOrigin = usableChart ? f_origin(guideResistanceBottom, guideResistanceTop, guideHighTime, guideHighConfirmed) : "Paused on synthetic-price chart"
+        string endText = "No ended wait in loaded history"
+        if not na(lastWaitReceipt)
+            string direction = lastWaitReceipt.side == 1 ? "Long" : "Short"
+            endText := direction + " · " + lastWaitReceipt.reason + "\nBand " + f_price(lastWaitReceipt.bottom) + "–" + f_price(lastWaitReceipt.top) + " · age " + str.tostring(lastWaitReceipt.age) + " chart bars\nChart bar opened " + f_stamp(lastWaitReceipt.chartTime) + " " + syminfo.timezone
+        table.cell(panel, 0, 12, "Support origin", bgcolor=labelBg, text_color=color.white)
+        table.cell(panel, 1, 12, supportOrigin, bgcolor=valueBg, text_color=color.silver)
+        table.cell(panel, 0, 13, "Resistance origin", bgcolor=labelBg, text_color=color.white)
+        table.cell(panel, 1, 13, resistanceOrigin, bgcolor=valueBg, text_color=color.silver)
+        table.cell(panel, 0, 14, "Last wait ended", bgcolor=labelBg, text_color=color.white)
+        table.cell(panel, 1, 14, endText, bgcolor=valueBg, text_color=color.silver)
     else
-        table.clear(panel, 0, 0, 1, 11)
+        table.clear(panel, 0, 0, 1, 14)
 
 alertcondition(longCandidate, "Long zone candidate", "QSS Zone Context: long candidate on a closed chart bar. Study only.")
 alertcondition(shortCandidate, "Short zone candidate", "QSS Zone Context: short candidate on a closed chart bar. Study only.")
```

### outputs/README_qss_zone_lifecycle_study.md

```markdown
# QSS Zone Retest lifecycle study

## Purpose

`qss_zone_lifecycle_study_draft.pine` is a separate educational indicator derived from the local [context study](qss_zone_context_study_draft.pine). It keeps the context study's candidate and alert rules. The additions explain where the latest bands came from, what a waiting retest requires, and how the most recent wait ended.

This draft has not been compiled or reviewed in TradingView. It does not place orders, simulate a position or demonstrate profitability. The original repository strategy and prior local studies remain separate.

## Reading a zone's origin

The panel adds **Support origin** and **Resistance origin** for the bands associated with the last closed chart bar. Each shows the lower and upper prices, the opening time of the higher-timeframe pivot bar, and the source bar's confirmation time. Times use the symbol's exchange time zone.

A pivot is a candidate high or low identified using bars on both sides. With the default three right-side source bars, the pivot is only confirmed after those later source bars close. Its price can be associated with an earlier pivot bar, but it was not knowable at that earlier time. The request uses completed source values. The chart may receive them later when a session has a gap.

For example, imagine a four-hour pivot high opened on Monday at 08:00 and the third right-side bar closed at 00:00 Tuesday. The pivot's source confirmation is Tuesday 00:00. It cannot be used on Monday at 08:00. These times are hypothetical and depend on the market's session schedule.

Each band uses the ATR from the pivot bar. A newer pivot replaces the latest band of that type. The gray older bands remain reference-only. When a chart bar is open, the origin rows refer to the previous closed chart bar, so a newly delivered band may not yet appear in these rows.

## Reading a pending wait

The **Pending band** row shows the frozen lower and upper edges, elapsed chart bars and the configured age limit. A long wait requires a later bar whose high-to-low range overlaps the band, whose close is above the top, and whose close is above its open. A close strictly below the bottom cancels it. A short wait uses the opposite conditions and cancels on a close strictly above the top.

The break bar has age zero and cannot be its own retest. With a limit of 20, age 20 can still qualify. At age 21 the wait expires before a candidate is evaluated. The count is chart bars, not elapsed minutes. A new break can replace an existing wait.

For a hypothetical long band of 98–102, a later candle with a low of 101, a high of 104, an open of 102.5 and a close of 103.5 overlaps the band and closes above both 102 and 102.5. It can qualify as a retest candidate if the other candidate checks pass. A close of 101.5 remains inside the band. A close of 97.9 cancels the wait. These are invented prices.

## Reading the last ended wait

**Last wait ended** retains one receipt with direction, frozen band, age, reason and the ending chart bar's opening time. The event is evaluated at the chart bar's close. The receipt can describe an older wait while a new one is active.

Reasons include expiry, a close beyond the cancellation edge, replacement by a new same-direction break, clearing by an opposite break, a retest candidate, and a rejection candidate clearing a same-direction wait. The last case follows the existing study's state rules and can occur without a retest candidate. If multiple transitions occur on a bar, the receipt describes the last recorded end.

The **Why this bar** row describes the most recent closed chart bar. **Last candidate** and **Last preview** can refer to an earlier bar. A candidate is a study observation. The preview uses the candidate close, a swing-based stop and a target multiple. No broker fill or actual position is recorded.

## Review and limits

Use regular time-based candles with a source timeframe higher than the chart timeframe. The original defaults are 5-minute chart bars and 4-hour source bars. The study pauses candidates on synthetic-price charts.

The receipt and origin rows are display-only additions. They do not alter pivot selection, candidate conditions, alert conditions, or the older reference bands. They do not track every historical transition, prove that a zone is important, or establish an edge.

Future review should inspect a newly confirmed pivot, a break followed by a later retest, an expiry, an invalidation and an opposite break. Compare candidate bars with the context study on identical settings. Ask a beginner to explain the difference between pivot time and confirmation time, and why a wait ended. No compilation, replay, comparison or novice session was performed for this draft.

[TradingView's higher-timeframe data guide](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) explains the completed-value offset used with `lookahead_on`. [Its repainting guide](https://www.tradingview.com/pine-script-docs/concepts/repainting/) discusses the visual risk of plotting pivots into the past.
```


## First chart practice lesson · 2026-12-18

Created a self-contained local lesson for the zone-retest foundation. It teaches candle prices, confirmed pivots, a break, an unsuccessful touch, a later candidate or cancellation, and hypothetical gap/cost arithmetic. Learners can switch between mirrored long and short examples and record a chart observation locally. All prices are invented. No account connection, orders or performance claims are involved.

TradingView's Bar Replay guide warns that broker and Paper Trading orders use real-time data. Its separate historical-trading guide describes replay trading mode. The SEC's stock-order bulletin explains why a stop trigger can differ from execution price. Links and limits appear in the lesson. The lesson has not been rendered or evaluated with beginners.

### Reconstruct outputs/qss_first_chart_practice.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS | Your first chart practice</title>
<style>
:root{color-scheme:dark;--bg:#101722;--card:#192434;--line:#3a4b60;--ink:#f0f5fa;--muted:#b7c7d8;--blue:#8ec5ff;--zone:#f0c66d;--up:#6ce0af;--down:#ff929a;--focus:#a3d1ff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,sans-serif}
main{max-width:1150px;margin:auto;padding:28px 20px 50px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(30px,5vw,48px);line-height:1.12;letter-spacing:-.035em}h2{font-size:clamp(23px,3vw,31px);line-height:1.2}h3{font-size:18px}
.eyebrow{color:var(--blue);font-size:12px;letter-spacing:.11em;text-transform:uppercase;font-weight:750}.muted,small{color:var(--muted)}.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin-top:18px}.notice{border-left:4px solid var(--zone);padding:9px 14px;background:#272737;color:var(--ink);margin-top:16px}.layout{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(255px,.9fr);gap:18px;margin-top:15px}.chart{display:block;width:100%;height:auto;background:#111a26;border-radius:10px}.legend,.nav,.progress{display:flex;align-items:center;gap:10px;flex-wrap:wrap}.legend{font-size:13px;color:var(--muted);margin:10px 0}.key{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:5px}.key.up{background:var(--up)}.key.down{background:var(--down)}.key.zone{background:var(--zone)}.progress{gap:5px;margin:13px 0}.progress span{height:7px;flex:1;background:#405068;border-radius:9px}.progress span.done{background:var(--blue)}
button,select,textarea{font:inherit;color:var(--ink);background:#25354a;border:1px solid #637890;border-radius:9px;padding:10px 14px}button{cursor:pointer}button:disabled{opacity:.45;cursor:default}button:focus-visible,select:focus-visible,textarea:focus-visible,a:focus-visible{outline:3px solid var(--focus);outline-offset:3px}.primary{background:#185d9d;border-color:#80baff}.nav{justify-content:space-between;margin-top:16px}.choices{display:grid;gap:8px;margin:10px 0}.choices button{text-align:left}.choices button[aria-pressed=true]{border:2px solid var(--blue);background:#203c59}.feedback{min-height:2em;color:var(--blue);font-weight:600}.status{display:inline-block;padding:4px 10px;border-radius:18px;background:#263a4e;color:var(--blue);font-weight:700;font-size:13px;margin-bottom:10px}textarea{width:100%;min-height:150px;resize:vertical}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{text-align:left;padding:7px 8px;border-bottom:1px solid var(--line)}th{color:var(--muted)}.tablewrap{overflow-x:auto;margin-top:12px}details{margin-top:14px}summary{cursor:pointer;color:var(--blue);font-weight:650}a{color:var(--blue)}.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.mini{border:1px solid var(--line);border-radius:10px;padding:14px}.mini p:last-child{margin-bottom:0}.risk{font-variant-numeric:tabular-nums}.path{margin:12px 0}footer{margin-top:20px;color:var(--muted);font-size:14px}
@media(max-width:760px){main{padding:18px 12px 35px}.card{padding:14px}.layout,.split{grid-template-columns:1fr}}
</style>
</head>
<body>
<main>
<header>
<p class="eyebrow">QSS beginner practice</p>
<h1>Your first chart</h1>
<p class="muted">Follow a fictional zone break and retest, one closed candle at a time. Learn what the chart shows, what the study knows and what remains uncertain.</p>
<p class="notice"><strong>Practice only.</strong> All prices are invented. This lesson sends no orders or alerts. In TradingView Bar Replay, broker and Paper Trading orders use real-time data. Avoid the Buy and Sell controls during this exercise.</p>
</header>
<section class="card" aria-labelledby="lesson-heading">
<p class="eyebrow" id="progress-label">Practice step 1</p>
<h2 id="lesson-heading">Read one candle</h2>
<div class="path">
<label for="direction">Practice direction</label>
<select id="direction"><option value="long">Long break and retest</option><option value="short">Short break and retest</option></select>
<small>Changing direction restarts the lesson.</small>
</div>
<div class="progress" id="progress" aria-hidden="true"></div>
<div class="layout">
<div>
<svg class="chart" id="chart" viewBox="0 0 600 355" role="img" aria-label="Illustrative candle chart"></svg>
<div class="legend"><span><i class="key up"></i>Close above open</span><span><i class="key down"></i>Close below open</span><span><i class="key zone"></i>Zone 98–102</span></div>
<div class="tablewrap">
<table><caption class="muted">Prices for the candles shown</caption><thead><tr><th scope="col">Bar</th><th scope="col">Open</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Close</th></tr></thead><tbody id="prices"></tbody></table>
</div>
</div>
<div>
<span class="status" id="state"></span>
<p id="explanation"></p>
<div class="mini risk" id="risk-summary" hidden>
<h3>Hypothetical loss illustration</h3>
<p id="risk-math"></p>
<small>Assumptions are invented. No order, position or execution is represented.</small>
</div>
<div class="path" id="path-wrap" hidden>
<label for="path">Choose the next example</label><br>
<select id="path"><option value="retest">Later retest confirms</option><option value="cancel">Price closes beyond the cancellation edge</option></select>
</div>
<div id="question-area">
<h3 id="question">Check your understanding</h3>
<div class="choices" id="choices"></div>
<p class="feedback" id="feedback" role="status" aria-live="polite"></p>
</div>
</div>
</div>
<div class="nav"><button id="back" type="button">Previous</button><span class="muted" id="step-count"></span><button class="primary" id="next" type="button">Next step</button></div>
</section>
<section class="card">
<p class="eyebrow">Chart vocabulary</p><h2>Four prices, one candle</h2>
<div class="split">
<div class="mini"><h3>Open and close</h3><p>The open is the first price in the interval. The close is the last. The candle body spans these two prices.</p></div>
<div class="mini"><h3>High and low</h3><p>The high and low are the extremes of the interval. The thin lines show those extremes. A candle alone cannot tell you the full order of price moves.</p></div>
<div class="mini"><h3>Zone and pivot</h3><p>A zone is a price band. A pivot is a high or low identified after the required surrounding source bars have closed.</p></div>
<div class="mini"><h3>Candidate and fill</h3><p>A candidate is a pattern the study recognized. A fill is an execution. A chart marker does not confirm an order or fill.</p></div>
<div class="mini"><h3>Long and short</h3><p>A long idea anticipates a rise. A short idea anticipates a fall. Actual short selling has additional risks and availability constraints.</p></div>
<div class="mini"><h3>Stop and target</h3><p>A stop level marks a planned exit trigger. A target is a planned favorable level. Neither guarantees an execution price. ATR describes recent price movement.</p></div>
</div>
</section>
<section class="card">
<p class="eyebrow">Move to a chart</p><h2>Practice without orders</h2>
<ol>
<li>Choose a specific price feed and regular, time-based candles in TradingView. The zone study defaults to 5-minute chart bars and 4-hour source bars.</li>
<li>Review the zone study's panel. Find the latest band, its source confirmation time and any frozen pending band.</li>
<li>Use Bar Replay to advance one candle at a time. Keep away from Buy, Sell and broker controls. Replay and live order execution are separate.</li>
<li>Record the bar time, band, current state and reason for a candidate or cancellation. Check whether you can explain the result before changing settings.</li>
</ol>
<p class="muted">The <a href="qss_zone_lifecycle_study_draft.pine">zone study</a> is an uncompiled review draft. Its markers are educational candidates. If no band appears, allow for the required source bars to confirm a pivot and check that the source timeframe is higher than the chart timeframe. The separate QSS FVG model uses different rules and is not part of this example.</p>
<label for="notes"><strong>Practice notes</strong></label>
<p class="muted">Use this optional sheet to describe one closed chart bar. Notes stay in this page and disappear when it is closed or refreshed. Copy them elsewhere if you want to keep them. Leave account details out.</p>
<textarea id="notes" placeholder="Price feed and chart timeframe&#10;Chart bar time and time zone&#10;Band and source confirmation time&#10;Current state and reason&#10;What remains uncertain"></textarea>
<details><summary>Sources and limits</summary>
<p><a href="https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/">TradingView's Bar Replay guide</a> explains that broker and Paper Trading orders use real-time data. Its <a href="https://www.tradingview.com/support/solutions/43000691889-learn-to-trade-on-historical-data/">historical trading guide</a> describes a separate replay trading mode.</p>
<p>The <a href="https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15">SEC investor bulletin</a> explains that a stock stop order's trigger price can differ from the execution price. Order rules and availability vary by instrument and broker. The example does not model actual execution.</p>
</details>
</section>
<footer>Learning material for the QSS draft. No live prices, account connection, orders, performance results or certification of trading skill.</footer>
</main>
<script>
const bars=[
 {o:100.2,h:101.5,l:99.8,c:101.0,label:'Before'},
 {o:101.0,h:104.5,l:100.6,c:103.0,label:'Break'},
 {o:103.0,h:105.0,l:102.5,c:104.2,label:'Away'},
 {o:104.2,h:104.4,l:100.8,c:101.4,label:'Touch'},
 {o:101.4,h:104.3,l:100.9,c:103.6,label:'Retest'}
];
const cancelled={o:101.4,h:101.8,l:97.3,c:97.6,label:'Cancel'};
const gap={o:97.0,h:98.0,l:96.6,c:97.4,label:'Gap'};
const el=id=>document.getElementById(id);
let step=0,answers={};
const mirrorPrice=n=>Number((200-n).toFixed(1));
const mirror=b=>({o:mirrorPrice(b.o),h:mirrorPrice(b.l),l:mirrorPrice(b.h),c:mirrorPrice(b.c),label:b.label});
const price=n=>n.toFixed(1);
function current(){
 const path=el('path').value,short=el('direction').value==='short';
 const side=short?'short':'long',sideTitle=short?'Short':'Long',mark=short?'RT-':'RT+';
 const transform=b=>short?mirror(b):b;
 const all=bars.map(transform).concat([transform(path==='cancel'?cancelled:gap)]);
 const first=all[0],breakBar=all[1],touch=all[3],candidate=all[4];
 const entry=short?96.4:103.6,stop=short?100.4:99.6,target=short?88.4:111.6,gapOpen=short?103:97;
 const edge=short?'lower edge of 98':'upper edge of 102';
 const cancelEdge=short?'above the top of 102':'below the bottom of 98';
 const away=short?'below':'above';
 const stages=[
  {title:'Read one candle',state:'Chart basics',text:'The first candle opened at '+price(first.o)+' and closed at '+price(first.c)+'. Its highest price was '+price(first.h)+' and its lowest was '+price(first.l)+'. A five-minute candle summarizes five minutes.',count:1,
   q:'Which price is the start of this candle?',answers:[price(first.o)+', the open',price(first.h)+', the high',price(first.c)+', the close'],correct:0,why:'The open is the first price in the interval.'},
  {title:'Know when the band exists',state:'Confirmed zone',text:'Assume a higher-timeframe '+(short?'support':'resistance')+' pivot at 100 has already been confirmed. With an assumed source ATR of 10 and a 0.2 half-width multiplier, its example band is 98–102. The default pivot needs three later source bars to close for confirmation.',count:1,
   q:'Could the study know this pivot when its pivot bar opened?',answers:['Yes, its later confirmation was already known','No, the right-side source bars had to close'],correct:1,why:'The pivot becomes known only after the required later source bars close.'},
  {title:'A break starts a wait',state:'Waiting for a later retest',text:'The previous close was '+price(first.c)+'. The break candle closed at '+price(breakBar.c)+', '+away+' the band’s '+edge+'. Its range overlaps the band. The study freezes the band and waits for a later candle.',count:2,
   q:'Does the break candle also count as its own retest?',answers:['Yes, its range touched the band','No, the retest must be on a later bar'],correct:1,why:'The break bar has age zero. Only a later bar can qualify.'},
  {title:'A touch alone is insufficient',state:'Still waiting',text:'The next candle stayed '+away+' the band. The following candle touched it but closed at '+price(touch.c)+', inside the band. The '+side+' retest requires a close '+away+' the '+edge+' and '+away+' the candle open.',count:4,path:true,
   q:'What does the study record on the touch candle?',answers:['A confirmed retest','A wait, because the close is inside the band','A broker fill'],correct:1,why:'The range overlaps the band, but the close did not return to the breakout side.'}
 ];
 const branch=path==='cancel'?[
  {title:'The wait is cancelled',state:'Cancelled',text:'The next candle closes at '+price(all[4].c)+', strictly '+cancelEdge+'. The '+side+' wait ends. A new break would be needed for another wait.',count:5,q:'What happened?',answers:['A retest candidate formed','The wait was cancelled','A real stop order filled'],correct:1,why:'A close beyond the cancellation edge ends this wait. There was no order.'},
  {title:'Review the cancelled path',state:'Practice recap',text:'The break occurred in this invented chart, and the later retest never qualified. Start again and choose the other path to explore a candidate and its risk preview.',count:5,final:true}
 ]:[
  {title:'A later candle qualifies',state:sideTitle+' retest candidate',text:'This later candle overlaps 98–102 and closes at '+price(candidate.c)+', '+away+' the '+edge+' and '+away+' its open of '+price(candidate.o)+'. It can qualify as a '+mark+' candidate if the other study checks pass. A candidate does not place an order.',count:5,
   q:'What does '+mark+' tell you?',answers:['A '+side+' candidate met the study rules','A broker executed at '+price(entry),'The next price move is guaranteed'],correct:0,why:mark+' is a study marker on a closed candle. It does not confirm a fill or predict the next move.'},
  {title:'Read the preview and the gap',state:'Illustrative risk',text:'Assume the five-bar '+(short?'high':'low')+' is '+(short?'100.2':'99.8')+' and chart ATR is 2.0. With 0.1 ATR padding, the stop preview is '+price(stop)+'. The distance from the candidate close is 4.0, so a 2× target preview is '+price(target)+'. The next example candle opens at '+price(gapOpen)+', beyond the stop.',count:6,risk:true,
   q:'Does a stop level of '+price(stop)+' guarantee execution at that price?',answers:['Yes, the line guarantees that price','No, available prices can differ after a gap'],correct:1,why:'A stop can trigger at a price and execute at a different price. This study does not place a stop order.'},
  {title:'Compare planned and gap risk',state:'Hypothetical arithmetic',text:'The preview distance is 4 points. For illustration, assume 10 units worth $1 per point each and $2 total costs. If an exit happened at the gap open of '+price(gapOpen)+', the price difference would be 6.6 points.',count:6,risk:true,
   q:'Under those assumptions, what is the hypothetical loss including costs?',answers:['$40','$68','$2'],correct:1,why:'6.6 points × 10 units × $1, plus $2 costs, equals $68. The planned distance implied $40 before costs.'},
  {title:'Review what you learned',state:'Practice recap',text:'You followed a confirmed band, a break, an unsuccessful touch and a later candidate. The preview is a calculation. No fill, exit or profit was established. Try the cancelled path or the other direction.',count:6,risk:true,final:true}
 ];
 return {stages:stages.concat(branch),all,short,entry,stop,target,gapOpen};
}
function draw(visible,stage,data){
 const left=45,right=500,top=20,bottom=310;
 const min=stage.risk?(data.short?86:96):(data.short?94:96);
 const max=stage.risk?(data.short?104:114):(data.short?104:106);
 const y=v=>top+(max-v)/(max-min)*(bottom-top),x=i=>left+37+i*70;
 let s='';
 const ticks=stage.risk?(data.short?[86,90,94,98,102,104]:[96,100,104,108,112,114]):(data.short?[94,96,98,100,102,104]:[96,98,100,102,104,106]);
 for(const v of ticks){const yy=y(v);s+='<line x1="'+left+'" x2="'+right+'" y1="'+yy+'" y2="'+yy+'" stroke="#344355"/><text x="35" y="'+(yy+4)+'" text-anchor="end" fill="#b7c7d8" font-size="13">'+v+'</text>';}
 if(step>=1){
  s+='<rect x="'+left+'" y="'+y(102)+'" width="'+(right-left)+'" height="'+(y(98)-y(102))+'" fill="#f0c66d" opacity=".16"/>';
  for(const v of [98,102])s+='<line x1="'+left+'" x2="'+right+'" y1="'+y(v)+'" y2="'+y(v)+'" stroke="#f0c66d" stroke-dasharray="5 4"/>';
  if(!stage.risk)s+='<text x="508" y="'+(y(102)+4)+'" fill="#f0c66d" font-size="12">Top 102</text><text x="508" y="'+(y(98)+4)+'" fill="#f0c66d" font-size="12">Base 98</text>';
 }
 if(stage.risk){
  for(const [v,label,color] of [[data.entry,'Entry','#8ec5ff'],[data.stop,'Stop','#ff929a'],[data.target,'Target','#6ce0af']]){
   s+='<line x1="'+left+'" x2="'+right+'" y1="'+y(v)+'" y2="'+y(v)+'" stroke="'+color+'" stroke-dasharray="4 3"/><text x="508" y="'+(y(v)+4)+'" fill="'+color+'" font-size="12">'+label+' '+price(v)+'</text>';
  }
 }
 visible.forEach((b,i)=>{
  const xx=x(i),color=b.c>=b.o?'#6ce0af':'#ff929a';
  if(i===visible.length-1)s+='<rect x="'+(xx-26)+'" y="'+top+'" width="52" height="'+(bottom-top)+'" rx="4" fill="#8ec5ff" opacity=".08"/>';
  s+='<line x1="'+xx+'" x2="'+xx+'" y1="'+y(b.h)+'" y2="'+y(b.l)+'" stroke="'+color+'" stroke-width="3"/>';
  s+='<rect x="'+(xx-14)+'" y="'+Math.min(y(b.o),y(b.c))+'" width="28" height="'+Math.max(2,Math.abs(y(b.o)-y(b.c)))+'" rx="2" fill="'+color+'"/>';
  s+='<text x="'+xx+'" y="335" text-anchor="middle" font-size="12" fill="#b7c7d8">'+b.label+'</text>';
 });
 el('chart').innerHTML=s;
 el('chart').setAttribute('aria-label','Illustrative chart, '+visible.length+' candles. '+(step>=1?'Zone from 98 to 102. ':'')+stage.state+'. Exact prices are in the table.');
}
function render(){
 const data=current(),stage=data.stages[step],visible=data.all.slice(0,stage.count);
 el('progress-label').textContent='Practice step '+(step+1)+' of '+data.stages.length;
 el('lesson-heading').textContent=stage.title;el('state').textContent=stage.state;el('explanation').textContent=stage.text;
 el('progress').innerHTML=data.stages.map((_,i)=>'<span class="'+(i<=step?'done':'')+'"></span>').join('');
 el('path-wrap').hidden=!stage.path;
 el('prices').innerHTML=visible.map(b=>'<tr><th scope="row">'+b.label+'</th>'+[b.o,b.h,b.l,b.c].map(v=>'<td>'+price(v)+'</td>').join('')+'</tr>').join('');
 draw(visible,stage,data);
 el('risk-summary').hidden=!stage.risk;
 if(stage.risk)el('risk-math').textContent='Preview entry '+price(data.entry)+', stop '+price(data.stop)+', target '+price(data.target)+'. Assume 10 units at $1 per point each. Planned distance: 4 × 10 = $40 before costs. If the hypothetical exit were at '+price(data.gapOpen)+', the loss would be 6.6 × 10 + $2 costs = $68.';
 el('question-area').hidden=!!stage.final;
 if(!stage.final){
  el('question').textContent=stage.q;el('choices').innerHTML='';
  stage.answers.forEach((answer,i)=>{
   const button=document.createElement('button');button.type='button';button.textContent=answer;
   button.setAttribute('aria-pressed',String(answers[step]===i));
   button.addEventListener('click',()=>{answers[step]=i;render();el('choices').children[i].focus();});
   el('choices').appendChild(button);
  });
  el('feedback').textContent=answers[step]===undefined?'Choose an answer to continue.':answers[step]===stage.correct?'Correct. '+stage.why:'Try again. '+stage.why;
 }
 el('back').disabled=step===0;
 el('next').disabled=!stage.final&&answers[step]!==stage.correct;
 el('next').textContent=stage.final?'Start again':'Next step';
 el('step-count').textContent=(step+1)+' / '+data.stages.length;
}
el('back').addEventListener('click',()=>{step=Math.max(0,step-1);render();});
el('next').addEventListener('click',()=>{const data=current();if(data.stages[step].final){step=0;answers={};}else if(answers[step]===data.stages[step].correct){step++;}render();el('lesson-heading').focus();});
el('path').addEventListener('change',()=>{for(const key of Object.keys(answers)){if(Number(key)>step)delete answers[key];}render();});
el('direction').addEventListener('change',()=>{step=0;answers={};el('path').value='retest';render();});
el('lesson-heading').setAttribute('tabindex','-1');
render();
</script>
</body>
</html>
```


## Guided no-setup reasons and selective classification · 2026-12-18

The local decision-guide draft explains the latest completed source candle in the Guided panel. It distinguishes unusable source history, a nonmatching pattern, a blocking volume gate and a skipped qualifying signal. The existing model rules are intended to remain unchanged. This is a review draft and has not been compiled, performance-tested, viewed in TradingView or evaluated with beginners. The repository indicator is unchanged.

Recreate the prior `qss_fvg_dashboard_draft.pine` using the consolidated dashboard instructions above. Save the following unified diff beside it as `qss_fvg_decision_guide_draft.patch` and apply it with `patch -o qss_fvg_decision_guide_draft.pine qss_fvg_dashboard_draft.pine qss_fvg_decision_guide_draft.patch`. Save the guide below as `README_qss_stand_aside_research.md` in the same directory.

### Decision-guide draft patch

```diff
--- qss_fvg_dashboard_draft.pine
+++ qss_fvg_decision_guide_draft.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS FVG C2a [Display Draft]", shorttitle="QSS Draft", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
+indicator("QSS FVG C2a [Decision Guide Draft]", shorttitle="QSS Guide", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
 
 // ==========================================
 // --- A. INPUTS
@@ -141,6 +141,7 @@
 string pending_end_this_bar = ""
 // Display only. Records the most recent qualifying signal and how the model handled it.
 var int last_candidate_time = na
+var int last_candidate_source_time = na
 var string last_candidate_note = "No qualifying signal in loaded history"
 var int hist_armed = 0
 var int hist_filled = 0
@@ -472,6 +473,7 @@
     bool can_arm = (not trade_closed_this_bar) and ((state == 0) or (state == 1 and overlap_mode == "Replace Pending"))
     if raw_sig_bull or raw_sig_bear
         last_candidate_time := time
+        last_candidate_source_time := htf_t
         last_candidate_note := can_arm ? (state == 1 ? "Replaced the waiting setup" : "Armed a setup") : (trade_closed_this_bar ? "Skipped on the model exit bar" : (state == 1 ? "Skipped while a setup was waiting" : "Skipped while a model fill was active"))
     if can_arm and (raw_sig_bull or raw_sig_bear)
         if state == 1
@@ -703,20 +705,32 @@
             receipt_txt += " · No modeled fill"
         if last_receipt.detail != ""
             receipt_txt += "\n" + last_receipt.detail
+    // Display only. These reasons describe the latest completed source candle.
+    // They never participate in the setup, fill, exit, or alert conditions.
+    string guided_status_txt = status_txt
     string guided_next_txt = ""
+    bool source_ready = htf_gap_history_ok and not na(htf_t) and not na(htf_atr) and htf_atr > 0 and not na(htf_bull_gap_atr) and not na(htf_bear_gap_atr)
+    bool source_pattern = (htf_bull_gap_ok and htf_bull_middle_dir) or (htf_bear_gap_ok and htf_bear_middle_dir)
+    bool source_signal_skipped = not na(last_candidate_source_time) and last_candidate_source_time == htf_t and (last_candidate_note == "Skipped on the model exit bar" or last_candidate_note == "Skipped while a setup was waiting" or last_candidate_note == "Skipped while a model fill was active")
     if state == 0
-        if na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
-            guided_next_txt := "Wait for enough confirmed signal candles."
+        if not source_ready
+            guided_status_txt := "Unable to evaluate · source history"
+            guided_next_txt := "Wait for enough confirmed signal candles and a usable ATR."
+        else if not source_pattern
+            guided_status_txt := "No setup · gap or direction rule"
+            guided_next_txt := "The latest closed source candle did not meet the gap and middle-candle direction rules. Wait for a new source candle."
         else if use_rvol and not htf_vol_ok and fail_closed_vol
-            guided_next_txt := "Volume is unavailable. The volume filter blocks new setups."
+            guided_status_txt := "Blocked · volume unavailable"
+            guided_next_txt := "The gap and direction checks passed. The volume filter blocks new setups because usable volume is unavailable."
         else if use_rvol and htf_vol_ok and htf_rvol < rvol_thresh
-            guided_next_txt := "Volume is below the required level. Wait for the next confirmed signal candle."
-        else if not na(last_candidate_time) and last_candidate_time == time and last_candidate_note == "Skipped on the model exit bar"
-            guided_next_txt := "A signal was skipped on the model exit bar. Wait for a new confirmed signal."
-        else if not ((htf_bull_gap_atr >= fvg_min_atr and htf_bull_middle_dir) or (htf_bear_gap_atr >= fvg_min_atr and htf_bear_middle_dir))
-            guided_next_txt := "Wait for a three-candle gap that meets the size and direction rules."
-        else
-            guided_next_txt := "The last signal candle met the gap checks. Wait for a new confirmed signal candle."
+            guided_status_txt := "Blocked · volume below minimum"
+            guided_next_txt := "The gap and direction checks passed. The selected volume reading is below the required threshold."
+        else if source_signal_skipped
+            guided_status_txt := "No active setup · signal skipped"
+            guided_next_txt := last_candidate_note + ". Wait for a new confirmed source signal."
+        else
+            guided_status_txt := "No active setup · source checks passed"
+            guided_next_txt := "The latest closed source passed the checks. A new setup is considered when a new source candle becomes available on a confirmed chart bar."
     else if state == 1
         string cancel_levels = " Before fill, cancel levels are " + str.tostring(inv_sl_px, format.mintick) + " and " + str.tostring(inv_tp_px, format.mintick) + "."
         if entry_mode == "Passive Limit (Recommended)"
@@ -732,7 +746,7 @@
         table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
         table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
         table.cell(tab, 0, 1, "Current state", bgcolor=state_bg, text_color=color.white)
-        table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
+        table.cell(tab, 1, 1, guided_status_txt, bgcolor=state_bg, text_color=color.white)
         table.cell(tab, 0, 2, "What to watch", bgcolor=color.black, text_color=color.white)
         table.cell(tab, 1, 2, guided_next_txt, bgcolor=color.black, text_color=color.white)
         table.cell(tab, 0, 3, entry_label, bgcolor=color.black, text_color=color.white)
```

### Stand-aside research guide

```markdown
# QSS beginner guidance and the decision to stand aside

## The gap

The existing C2a display draft already shows setup checks, volume, the next condition, modeled fills, an ended-setup receipt and a timing warning. The zone study also explains pending retests and ended waits. The remaining issue is how the idle FVG panel presents the reason for having no active setup. It can lead with a missing or low volume reading even when the gap and direction rules also failed. A beginner may conclude that volume was the only thing missing.

The proposed improvement gives the latest completed source candle a plain-language status in the Guided view. It checks whether source data are usable, whether the gap and direction match, and then whether the configured volume gate blocks a matching pattern. An already-skipped qualifying signal has its own explanation. The existing last-signal and ended-setup receipts retain the historical context.

This is a display proposal. It does not establish that any setup is profitable or that a person should trade. The full-detail view retains the earlier presentation.

## What the evidence suggests

Chalkidis and Savani studied selective classification using 30-minute data from five CME metal futures markets, including gold and silver. A selective classifier can abstain from predicting. They used walk-forward training, validation and testing. For their binary logistic regression with feature set FS1, the paper reports 53.24% non-selective accuracy and 54.64% selective accuracy at 63.17% coverage. Coverage is the fraction of samples receiving a prediction. The accuracy figures apply to different sets of observations. They do not show that every skipped prediction would have lost money.

The authors also backtested strategies with modeled slippage and explain that classification accuracy alone cannot determine profit because errors can have different financial consequences. Their experiment used futures, a different time interval and trained classifiers. It supplies a reason to measure selection and trading outcomes separately. It does not validate QSS, C2a, a zone filter or a retail CFD execution model.

Read [Chalkidis and Savani, Trading via Selective Classification, sections 4–5](https://arxiv.org/html/2110.14914).

TradingView explains how requested higher-timeframe data and lookahead behave. The draft uses prior completed source values with a lookahead request. A future review needs to establish the actual timing on historical and live chart bars. [TradingView, Other timeframes and data](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/).

W3C guidance recommends text or shape in addition to color for conveying meaning. This supports explicit status words alongside existing chart marks. It does not certify the panel as accessible. [W3C, Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color).

## How to read the new draft

Open [qss_fvg_decision_guide_draft.pine](qss_fvg_decision_guide_draft.pine) as a separate review copy. It is based on the local [dashboard draft](qss_fvg_dashboard_draft.pine). The indicator title is **QSS FVG C2a [Decision Guide Draft]**. The Guided view is the intended view for this change.

| Guided status with no active setup | Meaning | What to inspect |
| --- | --- | --- |
| Unable to evaluate · source history | The source history or ATR is not usable yet. | Wait for enough confirmed source candles. |
| No setup · gap or direction rule | Neither direction meets the existing gap-size and middle-candle direction checks. | Read Last closed source for the component checks. |
| Blocked · volume unavailable | A pattern matched, but the enabled volume gate is configured to block unavailable volume. | Read Volume gate and the feed settings. |
| Blocked · volume below minimum | A pattern matched, but the selected usable RVOL is below the configured threshold. | Read the selected reading and threshold. |
| No active setup · signal skipped | The latest qualifying source signal was skipped by the existing model state rules. | Read Last qualifying signal. |
| No active setup · source checks passed | The latest completed source passed the pattern and applicable volume checks. No setup is currently active. | Review the last signal and ended-setup receipt. A future setup requires a new source signal and the model's normal eligibility checks. |

The last row does not promise an entry. If volume filtering is off, or the configured gate permits unavailable volume, the display follows those existing rules. A qualifying source can also be waiting for the confirmed chart bar on which the engine evaluates it. Active waiting and modeled-fill states retain the prior guidance. The status describes the latest completed source candle and can differ from the reason a prior setup ended.

For an illustrative example, suppose an upward gap measures 0.20 ATR against a 0.30 ATR minimum and RVOL is 1.1 against a 1.5 threshold. The Guided panel leads with the gap or direction rule. The detailed volume row still shows the low reading. If the gap were 0.35 ATR and the middle candle had the required direction, the volume block would become the first unmet rule. These numbers are invented for explanation.

## Measurement plan

Keep the current baseline and the display draft separate. The new field records the source timestamp associated with a qualifying signal so the guide can connect a skip reason to the correct source candle. That field and the new text do not determine signal, fill, exit, sizing or alert behavior. A visual explanation cannot prove behavioral parity.

If a later study considers an additional abstention rule, define the decision unit before looking at outcomes. For C2a, one option is one newly completed source candle during the specified session. Record whether source data were usable, whether the gap and direction matched, the volume gate result, whether a qualifying signal was skipped because the model was busy, and the eventual model outcome if a fill occurred. Keep unavailable data separate from a valid non-match. Define whether coverage is over all usable source candles or only over qualifying candidates and report both denominators where useful. Repeated 5-minute bars for one 1-hour candle must not become separate source decisions.

Report counts and overlap for reasons that coexist. A first-reason display is a reading aid and does not show that removing that condition would produce a trade. Compare candidate coverage, fills, trades per month, exposure, net R per filled trade, net R per eligible opportunity, drawdown and sensitivity to costs. Include unfilled and skipped opportunities in the denominator where the metric requires them. Separate the effect of a proposed rule from changes in entry or exit assumptions. A skipped opportunity has no realized trade return; any counterfactual result needs a separately specified simulation.

Freeze any proposed rule on training data, then evaluate it on an untouched period using the same instruments, sessions, execution assumptions and cost scenarios as the baseline. Include uncertainty and results by market. More accurate direction calls can still lose money after costs. Do not promote a new veto from an attractive in-sample result alone.

## Beginner review plan

Ask a first-time chart reader to explain what the panel says in four situations: no matching pattern, unavailable volume, a skipped signal and a pending setup. Ask them to identify which facts refer to the latest completed source candle and which refer to a previous setup. Ask what the model can establish about fills and what still needs broker confirmation. Observe errors without coaching first. Check text fit, screen size, light and dark themes and reading without color.

This is a proposed review. No novice study, TradingView compilation, performance test or broker action was performed for this draft. The original repository indicator remains unchanged. The draft has not been uploaded or published.
```


## Zone beginner panel and information depth · 2026-12-18

A separate local zone draft offers an eight-row Guided view and the prior 15-row Full detail view. Guided shows the last closed bar, its explanation, next condition, pending band, current candidate preview and latest zone confirmations. Older context bands default to zero. Candidate and alert rules are intended to remain unchanged. This has not been compiled, rendered, compared or reviewed with beginners. The original repository indicator is unchanged.

A 32-participant study of AI training-data explanations found that detailed explanations were preferred despite greater cognitive load, and progressive disclosure did not effectively reduce that load. This is a design caution, not a trading-chart validation. The guide below specifies a proposed first-use review and critical misunderstandings to observe.

Recreate `qss_zone_lifecycle_study_draft.pine` using the earlier lifecycle instructions. Save the diff below beside it as `qss_zone_beginner_panel_draft.patch` and apply it with `patch -o qss_zone_beginner_panel_draft.pine qss_zone_lifecycle_study_draft.pine qss_zone_beginner_panel_draft.patch`. Save the guide as `README_qss_zone_beginner_panel.md` in the same directory.

### Beginner-panel draft patch

```diff
--- qss_zone_lifecycle_study_draft.pine
+++ qss_zone_beginner_panel_draft.pine
@@ -1,7 +1,8 @@
 //@version=6
-indicator("QSS Zone Retest [Lifecycle Study Draft]", shorttitle="QSS Z LC", overlay=true, max_labels_count=20)
+indicator("QSS Zone Retest [Beginner Panel Draft]", shorttitle="QSS ZG", overlay=true, max_labels_count=20)
 
 // Educational candidate study. This script does not submit or simulate orders.
+// Guided and full panel views share the same candidate and alert conditions.
 // Derived from the local context study draft. Candidate rules are unchanged.
 // Original source: zone_retest_module.pine, blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0.
 // See README_qss_zone_lifecycle_study.md for differences and limitations.
@@ -20,7 +21,8 @@
 bool showZones = input.bool(true, "Show zone bands", group="Display")
 bool showMarkers = input.bool(true, "Show candidate markers", group="Display")
 bool showPanel = input.bool(true, "Show guided panel", group="Display")
-int olderPerSide = input.int(1, "Older pivots per side", minval=0, maxval=2, group="Context only", tooltip="Older bands are reference only. They never trigger a candidate.")
+string panelView = input.string("Guided", "Panel view", options=["Guided", "Full detail"], group="Display", tooltip="Guided shows the latest closed-bar explanation. Full detail shows the complete lifecycle and source receipts.")
+int olderPerSide = input.int(0, "Older pivots per side", minval=0, maxval=2, group="Context only", tooltip="Older bands are reference only. They never trigger a candidate.")
 bool showContextLabels = input.bool(true, "Label older bands", group="Context only")
 
 // Each pivot's band uses the ATR from its own pivot bar. The one-bar offset
@@ -393,7 +395,8 @@
 int guideHighConfirmed = barstate.isconfirmed ? highConfirmedAt : highConfirmedAt[1]
 int guideLowConfirmed = barstate.isconfirmed ? lowConfirmedAt : lowConfirmedAt[1]
 
-var table panel = table.new(position.top_right, 2, 15, border_width=1, border_color=color.new(color.gray, 55))
+int panelRows = panelView == "Guided" ? 8 : 15
+var table panel = table.new(position.top_right, 2, panelRows, border_width=1, border_color=color.new(color.gray, 55))
 if barstate.islast
     if showPanel
         color labelBg = color.rgb(34, 43, 55)
@@ -410,46 +413,88 @@
         string transitionText = lastTransition + (transitionTime == "" ? "" : " · " + transitionTime + " " + syminfo.timezone)
         string levelsText = na(lastEntry) ? "No preview yet" : "Entry " + f_price(lastEntry) + " / stop " + f_price(lastStop) + " / target " + f_price(lastTarget)
         string contextText = not usableChart ? "Paused on synthetic-price chart" : "Close " + f_price(guideClose) + " · " + f_bandPosition(guideClose, guideSupportBottom, guideSupportTop, "support pivot") + " · " + f_bandPosition(guideClose, guideResistanceBottom, guideResistanceTop, "resistance pivot")
-        table.cell(panel, 0, 0, "QSS Zone Context", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 0, "Study draft · " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 1, stateText, bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 2, "What to watch", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 2, nextText, bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 3, "Pending band", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 3, bandText, bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 4, "Last candidate", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 4, lastText, bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 5, "Last preview", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 5, levelsText, bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 6, "Last transition", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 6, transitionText, bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 7, "Close vs pivot bands", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 7, contextText, bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 8, "Markers", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 8, "ZR = rejection · RT = break retest · + long / − short", bgcolor=valueBg, text_color=color.white)
-        table.cell(panel, 0, 9, "Study only", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 9, "No orders. Preview uses the candidate close.", bgcolor=valueBg, text_color=color.silver)
-        int contextCount = (drawH1 ? 1 : 0) + (drawH2 ? 1 : 0) + (drawL1 ? 1 : 0) + (drawL2 ? 1 : 0)
-        string contextNote = not drawBands ? "Bands hidden or paused" : str.tostring(contextCount) + " gray bands · reference only"
-        table.cell(panel, 0, 10, "Older pivots", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 10, contextNote, bgcolor=valueBg, text_color=color.silver)
-        table.cell(panel, 0, 11, "Why this bar", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 11, usableChart ? lastExplanation : "Switch to regular candles.", bgcolor=valueBg, text_color=color.white)
-        string supportOrigin = usableChart ? f_origin(guideSupportBottom, guideSupportTop, guideLowTime, guideLowConfirmed) : "Paused on synthetic-price chart"
-        string resistanceOrigin = usableChart ? f_origin(guideResistanceBottom, guideResistanceTop, guideHighTime, guideHighConfirmed) : "Paused on synthetic-price chart"
-        string endText = "No ended wait in loaded history"
-        if not na(lastWaitReceipt)
-            string direction = lastWaitReceipt.side == 1 ? "Long" : "Short"
-            endText := direction + " · " + lastWaitReceipt.reason + "\nBand " + f_price(lastWaitReceipt.bottom) + "–" + f_price(lastWaitReceipt.top) + " · age " + str.tostring(lastWaitReceipt.age) + " chart bars\nChart bar opened " + f_stamp(lastWaitReceipt.chartTime) + " " + syminfo.timezone
-        table.cell(panel, 0, 12, "Support origin", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 12, supportOrigin, bgcolor=valueBg, text_color=color.silver)
-        table.cell(panel, 0, 13, "Resistance origin", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 13, resistanceOrigin, bgcolor=valueBg, text_color=color.silver)
-        table.cell(panel, 0, 14, "Last wait ended", bgcolor=labelBg, text_color=color.white)
-        table.cell(panel, 1, 14, endText, bgcolor=valueBg, text_color=color.silver)
+        if panelView == "Guided"
+            int guideBarTime = barstate.isconfirmed ? time : time[1]
+            string guideState = usableChart and currentState == "Candidate on last closed bar" ? lastKind + " candidate" : stateText
+            string guidePreview = "No candidate on the last closed bar."
+            if usableChart and currentState == "Candidate on last closed bar"
+                guidePreview := lastKind + " · chart bar opened " + lastTime + " " + syminfo.timezone
+                guidePreview += "\nClose " + f_price(lastEntry) + " / stop " + f_price(lastStop) + " / target " + f_price(lastTarget)
+                guidePreview += "\n1R price distance " + f_price(math.abs(lastEntry - lastStop)) + ". Actual loss can differ."
+            else if not usableChart
+                guidePreview := "Candidates are paused on this chart."
+            string guideBand = "No pending retest."
+            if usableChart and (waitLong or waitShort)
+                int breakIndex = waitLong ? longBreakBar : shortBreakBar
+                guideBand := (waitLong ? "Long " : "Short ") + f_price(waitLong ? flippedSupportBottom : flippedResistanceBottom) + "–" + f_price(waitLong ? flippedSupportTop : flippedResistanceTop)
+                guideBand += " · " + str.tostring(lastClosedIndex - breakIndex) + "/" + str.tostring(retestBars) + " chart bars"
+            string guideZones = usableChart ? "No confirmed bands available." : "Paused on synthetic-price chart."
+            if usableChart
+                string supportText = na(guideSupportBottom) ? "Support unavailable" : "Support " + f_price(guideSupportBottom) + "–" + f_price(guideSupportTop) + " · confirmed " + f_stamp(guideLowConfirmed)
+                string resistanceText = na(guideResistanceBottom) ? "Resistance unavailable" : "Resistance " + f_price(guideResistanceBottom) + "–" + f_price(guideResistanceTop) + " · confirmed " + f_stamp(guideHighConfirmed)
+                guideZones := supportText + "\n" + resistanceText + " · " + syminfo.timezone
+            string guideNext = nextText
+            if usableChart and waitLong and currentState != "Candidate on last closed bar"
+                guideNext := "A later bar must touch the frozen band and close above its top and its open."
+            else if usableChart and waitShort and currentState != "Candidate on last closed bar"
+                guideNext := "A later bar must touch the frozen band and close below its bottom and its open."
+            table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 0, "Chart " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 1, guideState + "\nOpened " + f_stamp(guideBarTime) + " " + syminfo.timezone, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 2, "Why", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 2, usableChart ? lastExplanation : "Switch to regular candles.", bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 3, "What to watch", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 3, guideNext, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 4, "Pending band", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 4, guideBand, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 5, "Preview only", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 5, guidePreview, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 6, "Latest zones", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 6, guideZones, bgcolor=valueBg, text_color=color.silver)
+            table.cell(panel, 0, 7, "Study only", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 7, "No orders or position tracking. Select Full detail in settings for receipts and pivot times.", bgcolor=valueBg, text_color=color.silver)
+        else
+            table.cell(panel, 0, 0, "QSS Zone Context", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 0, "Study draft · " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 1, stateText, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 2, "What to watch", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 2, nextText, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 3, "Pending band", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 3, bandText, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 4, "Last candidate", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 4, lastText, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 5, "Last preview", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 5, levelsText, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 6, "Last transition", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 6, transitionText, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 7, "Close vs pivot bands", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 7, contextText, bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 8, "Markers", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 8, "ZR = rejection · RT = break retest · + long / − short", bgcolor=valueBg, text_color=color.white)
+            table.cell(panel, 0, 9, "Study only", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 9, "No orders. Preview uses the candidate close.", bgcolor=valueBg, text_color=color.silver)
+            int contextCount = (drawH1 ? 1 : 0) + (drawH2 ? 1 : 0) + (drawL1 ? 1 : 0) + (drawL2 ? 1 : 0)
+            string contextNote = not drawBands ? "Bands hidden or paused" : str.tostring(contextCount) + " gray bands · reference only"
+            table.cell(panel, 0, 10, "Older pivots", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 10, contextNote, bgcolor=valueBg, text_color=color.silver)
+            table.cell(panel, 0, 11, "Why this bar", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 11, usableChart ? lastExplanation : "Switch to regular candles.", bgcolor=valueBg, text_color=color.white)
+            string supportOrigin = usableChart ? f_origin(guideSupportBottom, guideSupportTop, guideLowTime, guideLowConfirmed) : "Paused on synthetic-price chart"
+            string resistanceOrigin = usableChart ? f_origin(guideResistanceBottom, guideResistanceTop, guideHighTime, guideHighConfirmed) : "Paused on synthetic-price chart"
+            string endText = "No ended wait in loaded history"
+            if not na(lastWaitReceipt)
+                string direction = lastWaitReceipt.side == 1 ? "Long" : "Short"
+                endText := direction + " · " + lastWaitReceipt.reason + "\nBand " + f_price(lastWaitReceipt.bottom) + "–" + f_price(lastWaitReceipt.top) + " · age " + str.tostring(lastWaitReceipt.age) + " chart bars\nChart bar opened " + f_stamp(lastWaitReceipt.chartTime) + " " + syminfo.timezone
+            table.cell(panel, 0, 12, "Support origin", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 12, supportOrigin, bgcolor=valueBg, text_color=color.silver)
+            table.cell(panel, 0, 13, "Resistance origin", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 13, resistanceOrigin, bgcolor=valueBg, text_color=color.silver)
+            table.cell(panel, 0, 14, "Last wait ended", bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 14, endText, bgcolor=valueBg, text_color=color.silver)
     else
-        table.clear(panel, 0, 0, 1, 14)
+        table.clear(panel, 0, 0, 1, panelRows - 1)
 
 alertcondition(longCandidate, "Long zone candidate", "QSS Zone Context: long candidate on a closed chart bar. Study only.")
 alertcondition(shortCandidate, "Short zone candidate", "QSS Zone Context: short candidate on a closed chart bar. Study only.")
```

### Beginner-panel guide

```markdown
# QSS Zone Retest beginner panel

## What changed

The separate [beginner-panel draft](qss_zone_beginner_panel_draft.pine) starts from [the lifecycle study](qss_zone_lifecycle_study_draft.pine). It keeps the same pattern and alert conditions by design. The original repository files remain unchanged.

The default **Guided** panel presents eight rows for a first chart session. It shows the last closed bar and its opening time, the reason for the state, what to watch next, any pending band, a preview for a candidate on that bar, the latest confirmed zones, and the study-only boundary. The previous 15-row panel remains available through **Settings → Inputs → Display → Panel view → Full detail**. Its receipts identify earlier candidates, transitions, pivot times and ended waits.

Older reference bands default to zero in the new draft to reduce clutter. Set **Older pivots per side** to one or two to show eligible older bands. They are context only and do not trigger candidates. This changes the default display from the lifecycle draft.

The draft has not been compiled or viewed in TradingView. No chart comparison, performance test or beginner session has been performed. Its intended preservation of candidate and alert behavior is a source-level design claim and needs verification.

## First chart session

1. In TradingView, choose a specific symbol and feed with regular time-based candles. Start with a 5-minute chart and the default 4-hour zone source. The source timeframe must be higher than the chart timeframe.
2. Open the draft only when you are ready to review it. Keep **Panel view** on **Guided** and leave older pivots at zero. The panel reads the last completed chart bar. During an open bar it can describe the preceding bar.
3. Locate the latest support and resistance bands. The source confirmation time tells you when the pivot became available. A pivot's price may belong to an earlier bar. The full view also shows the pivot bar time.
4. Read **Why** and **What to watch**. A pending band is a frozen price range from a break. For a long retest, a later candle must touch the band and close above both its top and its own open. A short retest uses the opposite conditions. A break candle cannot be its own retest.
5. If a candidate appears, read its marker and **Preview only**. ZR+ and ZR− mean zone rejection candidates. RT+ and RT− mean break-and-retest candidates. The preview uses the candidate close, a stop level and a target level. One R is the distance between the preview close and stop. A price distance is not a dollar loss or a guarantee of the eventual execution price.
6. Use Bar Replay to advance closed bars if you choose to review historical chart behavior. Avoid Buy, Sell, Paper Trading and broker controls. TradingView states that broker and Paper Trading orders use real-time data during ordinary Bar Replay. The study itself places no orders and tracks no position.
7. Select **Full detail** to inspect a prior transition or the reason a wait ended. A last candidate or preview can be older than the current bar. Return to **Guided** for the short view.

## Example of a waiting state

Suppose a confirmed resistance band spans 98 to 102 and a candle closes through its upper edge. A long wait can start. On a later bar, a low of 101, high of 104, open of 102.5 and close of 103.5 meet the touch and close conditions. A close inside the band leaves the wait pending unless another rule ends it. A close below 98 cancels the long wait. A wait also expires after its configured chart-bar age is exceeded.

These prices are invented. A candidate still requires a usable stop distance and no conflicting opposite pattern. A chart candle does not establish the order of all intrabar price movements. No candidate guarantees an entry or a profitable outcome.

## Why offer two views

Nielsen Norman Group describes progressive disclosure as showing important functions first and making specialized detail available on request. A 2026 study of AI training-data explanations with 32 participants found that people preferred detailed explanations despite greater cognitive load. Progressive disclosure improved perceived learning and did not effectively reduce cognitive load in that study. The study did not evaluate trading charts or QSS.

The design therefore keeps the reason, next condition, pending band and study limitation visible in Guided view. Full detail preserves the explanation of provenance and ended waits. A shorter panel is a design hypothesis. Its value depends on whether users correctly interpret the chart.

Sources include [Nielsen Norman Group on progressive disclosure](https://www.nngroup.com/articles/progressive-disclosure/), [Anik and Bunt on information depth](https://hcirxiv.org/2026.iui.28/), [TradingView on tables](https://www.tradingview.com/pine-script-docs/visuals/tables/), [TradingView on higher-timeframe data](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) and [TradingView on Bar Replay](https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/).

## Proposed novice review

First confirm that the draft compiles and renders and that the original and new copies mark the same candidates on identical closed bars. Record the feed, timeframes, settings and source revisions. Exercise both directions, a pending wait, a retest, cancellation, expiry, missing zones and a synthetic-price chart. The earlier zone replay did not establish pending-retest or minimum-tick coverage.

Then invite first-time chart readers to describe the last closed bar without coaching. Ask them to point to the active band, explain when its pivot became known, identify what would end a wait, and distinguish a candidate preview from a real order. Ask them to locate a prior ended wait in Full detail and return to Guided. Include a case with no candidate and a case where the last candidate is old.

Record task completion, incorrect interpretations, requests for help and the words participants use. Treat a belief that a candidate placed an order or guaranteed a loss limit as a critical misunderstanding. Revise wording and layout before a broader review if it occurs. Review light and dark charts, small displays and text without relying on color. A preferred layout or a self-reported confidence score alone cannot establish comprehension.

This is a proposed review plan. No participants were recruited and no results are claimed.
```


## First-use chart setup readouts · 2026-12-18

Separate local zone and C2a drafts now explain differences from the example chart intervals and selected settings in the panel header. They identify hidden chart marks and nonstandard chart limitations. A match is a configuration comparison only. It does not establish chart style, data quality, parity or profitability. The zone study already pauses candidates on nonstandard charts; the C2a model can continue using standard-price requests, with potentially different chart timing. No model rule was changed by design. The drafts have not been compiled, rendered or tested.

Recreate the preceding `qss_zone_beginner_panel_draft.pine` and `qss_fvg_decision_guide_draft.pine` using the instructions above. Save each diff beside its source and apply it with the corresponding command.

```sh
patch -o qss_zone_first_use_draft.pine qss_zone_beginner_panel_draft.pine qss_zone_first_use_draft.patch
patch -o qss_fvg_first_use_draft.pine qss_fvg_decision_guide_draft.pine qss_fvg_first_use_draft.patch
```

### qss_zone_first_use_draft.patch

```diff
--- qss_zone_beginner_panel_draft.pine
+++ qss_zone_first_use_draft.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS Zone Retest [Beginner Panel Draft]", shorttitle="QSS ZG", overlay=true, max_labels_count=20)
+indicator("QSS Zone Retest [First Use Draft]", shorttitle="QSS ZFU", overlay=true, max_labels_count=20)
 
 // Educational candidate study. This script does not submit or simulate orders.
 // Guided and full panel views share the same candidate and alert conditions.
@@ -413,6 +413,22 @@
         string transitionText = lastTransition + (transitionTime == "" ? "" : " · " + transitionTime + " " + syminfo.timezone)
         string levelsText = na(lastEntry) ? "No preview yet" : "Entry " + f_price(lastEntry) + " / stop " + f_price(lastStop) + " / target " + f_price(lastTarget)
         string contextText = not usableChart ? "Paused on synthetic-price chart" : "Close " + f_price(guideClose) + " · " + f_bandPosition(guideClose, guideSupportBottom, guideSupportTop, "support pivot") + " · " + f_bandPosition(guideClose, guideResistanceBottom, guideResistanceTop, "resistance pivot")
+        // Display-only comparison with the default review configuration.
+        // A match does not establish data quality, parity or profitability.
+        string setupDifferences = ""
+        if timeframe.period != "5"
+            setupDifferences += "\nChart interval differs from the 5-minute example."
+        if zoneTf != "240"
+            setupDifferences += "\nZone source differs from the 4-hour example."
+        if pivotLeft != 3 or pivotRight != 3 or atrLength != 14 or zoneAtrWidth != 0.20
+            setupDifferences += "\nPivot or zone-width settings differ."
+        if retestBars != 20 or stopLookback != 5 or stopAtrPad != 0.10 or targetR != 2.0 or not useRejections or not useBreakRetest
+            setupDifferences += "\nPattern or preview settings differ."
+        string setupReadout = not usableChart ? "Nonstandard chart. Candidates are paused." : setupDifferences == "" ? "Default review settings. Use regular candles. Draft unverified." : "Custom review settings. Use regular candles." + setupDifferences
+        if not showZones
+            setupReadout += "\nZone bands are hidden."
+        if not showMarkers
+            setupReadout += "\nCandidate markers are hidden."
         if panelView == "Guided"
             int guideBarTime = barstate.isconfirmed ? time : time[1]
             string guideState = usableChart and currentState == "Candidate on last closed bar" ? lastKind + " candidate" : stateText
@@ -439,7 +455,7 @@
             else if usableChart and waitShort and currentState != "Candidate on last closed bar"
                 guideNext := "A later bar must touch the frozen band and close below its bottom and its open."
             table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=labelBg, text_color=color.white)
-            table.cell(panel, 1, 0, "Chart " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 0, syminfo.tickerid + " · chart " + timeframe.period + " / source " + zoneTf + "\n" + setupReadout, bgcolor=labelBg, text_color=color.white)
             table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
             table.cell(panel, 1, 1, guideState + "\nOpened " + f_stamp(guideBarTime) + " " + syminfo.timezone, bgcolor=valueBg, text_color=color.white)
             table.cell(panel, 0, 2, "Why", bgcolor=labelBg, text_color=color.white)
@@ -456,7 +472,7 @@
             table.cell(panel, 1, 7, "No orders or position tracking. Select Full detail in settings for receipts and pivot times.", bgcolor=valueBg, text_color=color.silver)
         else
             table.cell(panel, 0, 0, "QSS Zone Context", bgcolor=labelBg, text_color=color.white)
-            table.cell(panel, 1, 0, "Study draft · " + timeframe.period + " / source " + zoneTf, bgcolor=labelBg, text_color=color.white)
+            table.cell(panel, 1, 0, syminfo.tickerid + " · chart " + timeframe.period + " / source " + zoneTf + "\n" + setupReadout, bgcolor=labelBg, text_color=color.white)
             table.cell(panel, 0, 1, "Last closed bar", bgcolor=labelBg, text_color=color.white)
             table.cell(panel, 1, 1, stateText, bgcolor=valueBg, text_color=color.white)
             table.cell(panel, 0, 2, "What to watch", bgcolor=labelBg, text_color=color.white)
```

### qss_fvg_first_use_draft.patch

```diff
--- qss_fvg_decision_guide_draft.pine
+++ qss_fvg_first_use_draft.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS FVG C2a [Decision Guide Draft]", shorttitle="QSS Guide", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
+indicator("QSS FVG C2a [First Use Draft]", shorttitle="QSS FFU", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
 
 // ==========================================
 // --- A. INPUTS
@@ -638,9 +638,28 @@
         sl_buffer_atr == 0.20 and min_risk_atr == 0.50 and max_risk_atr == 2.50 and
         tp1_rr == 1.50 and tp2_rr == 2.50 and overlap_mode == "Ignore While Active"
     )
-    bool research_profile_match = c2a_rules_match and timeframe.period == "5"
+    bool research_profile_match = c2a_rules_match and timeframe.period == "5" and chart.is_standard
     color header_bg = research_profile_match ? color.gray : color.new(color.orange, 20)
     string profile_hint = research_profile_match ? "Draft • Pine/Python parity pending" : "CUSTOM — baseline may not apply"
+    // Display only. Chart checks never change the model's events.
+    string setup_differences = ""
+    if not chart.is_standard
+        setup_differences += "\nNonstandard chart. Chart timing can differ."
+    if timeframe.period != "5"
+        setup_differences += "\nChart interval differs from the 5-minute example."
+    if signal_tf != "60"
+        setup_differences += "\nSignal source differs from the 1-hour example."
+    if fvg_min_atr != 0.30 or atr_len != 14
+        setup_differences += "\nGap size or ATR length differs."
+    if not use_rvol or vol_len != 20 or rvol_thresh != 1.50 or not rvol_lookback2 or not fail_closed_vol
+        setup_differences += "\nVolume settings differ."
+    if entry_mode != "Passive Limit (Recommended)" or entry_depth_pct != 0.0 or reclaim_band != 0.25 or mit_bars != 16
+        setup_differences += "\nEntry or waiting settings differ."
+    if sl_buffer_atr != 0.20 or min_risk_atr != 0.50 or max_risk_atr != 2.50 or tp1_rr != 1.50 or tp2_rr != 2.50 or overlap_mode != "Ignore While Active"
+        setup_differences += "\nStop, target or overlap settings differ."
+    if not show_chart_marks
+        setup_differences += "\nModel event labels are hidden."
+    string setup_readout = setup_differences == "" ? "Default review settings. Use regular candles. Draft unverified." : "Review setup · use regular candles." + setup_differences
     color state_bg = state == 0 ? color.new(color.gray, 60) : (state == 1 ? color.new(color.orange, 40) : (active_side == 1 ? color.new(color.green, 55) : color.new(color.red, 55)))
 
     string entry_label = state == 2 ? "Modeled fill (not broker)" : "Entry level"
@@ -744,7 +763,7 @@
 
     if dashboard_detail == "Guided"
         table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
-        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint + "\n" + setup_readout, bgcolor=header_bg, text_color=color.white)
         table.cell(tab, 0, 1, "Current state", bgcolor=state_bg, text_color=color.white)
         table.cell(tab, 1, 1, guided_status_txt, bgcolor=state_bg, text_color=color.white)
         table.cell(tab, 0, 2, "What to watch", bgcolor=color.black, text_color=color.white)
@@ -771,7 +790,7 @@
         table.cell(tab, 1, 12, receipt_txt, bgcolor=color.black, text_color=color.silver)
     else
         table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
-        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint, bgcolor=header_bg, text_color=color.white)
+        table.cell(tab, 1, 0, syminfo.tickerid + " • chart " + f_timeframe_label(timeframe.period) + " / signal " + f_timeframe_label(signal_tf) + " • " + profile_hint + "\n" + setup_readout, bgcolor=header_bg, text_color=color.white)
 
         table.cell(tab, 0, 1, "What is happening?", bgcolor=state_bg, text_color=color.white)
         table.cell(tab, 1, 1, status_txt, bgcolor=state_bg, text_color=color.white)
```

### README_qss_first_use_setup.md

```markdown
# QSS first-use chart setup

## What the readout does

The separate [zone draft](qss_zone_first_use_draft.pine) and [C2a FVG draft](qss_fvg_first_use_draft.pine) add a setup readout to the panel header. They remain separate models. The readout compares the chart and selected inputs with the examples used for review. It does not establish that a setup is profitable, that a broker can execute it, or that the current chart matches a historical research feed.

The zone readout identifies a different chart interval, source interval, pivot settings, pattern or preview settings, and hidden zone or candidate drawings. The zone study already pauses candidates on nonstandard charts.

The FVG readout identifies a different chart interval or signal source and changes to gap, volume, entry, stop, target or overlap settings. It also identifies hidden model labels. The FVG model uses standard OHLC requests for its calculations, but it can still run on a nonstandard chart and chart timing may differ. Use regular time-based candles for the intended review.

TradingView's `chart.is_standard` distinguishes standard price charts from calculated-price chart types. It can also be true for line and bar charts. It cannot establish that the user selected candlesticks. Confirm the chart style manually. If the source timeframe is not higher than the chart timeframe, the existing script can stop with an error before the readout appears.

The readouts do not compare every setting. Account size, contract specifications, feed quality, session settings, displayed price adjustments and broker costs require separate review. Matching the example settings does not verify Pine/Python parity, a live fill or performance.

## Start a chart-only review

1. Choose which model to review. The zone study uses confirmed higher-timeframe pivot bands and separate rejection or break-and-retest candidates. C2a uses a higher-timeframe three-candle gap with a volume condition and tracks a modeled entry. Their signals and evidence remain separate.
2. In TradingView, choose a specific exchange-prefixed symbol and regular candlesticks. Check the symbol's session and time zone. Use a 5-minute chart for the example configurations.
3. For the zone example, the default source is 4 hours, with 3 pivot bars on each side, ATR length 14, zone half-width 0.20 ATR and a 20-chart-bar retest wait. The stop preview uses 5 chart bars and 0.10 chart ATR padding, with a 2R target. Both pattern types are enabled.
4. For the C2a example, the default signal source is 1 hour, gap minimum 0.30 ATR, ATR length 14 and RVOL threshold 1.50 with a 20-bar volume average. The default entry is passive limit, with a 16-source-bar wait, stop settings of 0.20 ATR buffer and 0.50–2.50 ATR distance bounds, and a 2.50R main target. Read the input descriptions for the remaining settings.
5. If you choose to review a draft in TradingView, open Pine Editor and use a new indicator draft. Paste the local source and select **Add to chart**. This sends the source to TradingView and creates a temporary draft. Saving and publishing are separate choices. These drafts have not been sent to TradingView or compiled.
6. Keep the panel visible. Read the header and confirm the actual chart style, feed and settings. If a setting differs, decide whether the change is intentional. You can restore inputs using TradingView's settings controls or enter the example values manually. A matching header only describes the checked settings.
7. Read the latest closed-bar state. The zone study's candidates are observations with preview levels. The FVG indicator's modeled fill is an inference from bar prices. Neither confirms a broker order or execution.
8. For a historical chart-only walkthrough, use Bar Replay and advance one bar at a time. Avoid Buy, Sell, Paper Trading and broker controls. TradingView notes that orders in connected brokers and Paper Trading use real-time data during ordinary Bar Replay.

## What the readout cannot tell you

It cannot verify spreads, liquidity, order acceptance, execution prices, contract size, profitability, or the correctness of the research results. A stop is a planned level, and actual loss can exceed the estimate. An alert is a notification. Existing TradingView alerts retain the script and inputs captured when they were created, so changes to a chart do not update those alerts.

If the panel is absent, check the panel input and any Pine Editor error. A chart/source timeframe conflict can stop the script. If a source band or signal has not appeared, sufficient confirmed history may be required. The readout is not a data-quality test.

## Review status

These are local review drafts derived from the previous zone beginner panel and C2a decision guide. Their setup readouts are display-only by design. No TradingView compilation, chart rendering, event comparison, user study, performance test, publication or broker action was performed for them.

The next verification needs the exact symbol, chart style, timeframe, source and settings recorded alongside the source revision. Check a matching setup, an altered interval, altered settings, hidden drawings and a nonstandard chart. Compare candidate or model events against the preceding draft on identical closed bars. Then observe a first-time reader setting up a chart and explaining what a candidate means. These are proposed checks.

Platform references include [TradingView on chart information](https://www.tradingview.com/pine-script-docs/concepts/chart-information/), [nonstandard chart data](https://www.tradingview.com/pine-script-docs/concepts/non-standard-charts-data/), [creating a script](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/), [Bar Replay](https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/) and [alerts](https://www.tradingview.com/pine-script-docs/concepts/alerts/).
```


## C2a execution reference · 2026-12-18

Separate local indicator, Strategy Tester and Python drafts propose a price-event comparison for standard 5-minute charts, 1-hour source, passive limits and full TP2. The indicator retains planned brackets and follows an assumed OHLC path. The strategy keeps its order logic with explicit diagnostic defaults. The Python bar resolver is standalone and has not been integrated into the research lab. Sizing, margin, marketable submissions, equal-distance paths and emulator behavior remain unverified. Reclaim and partial exits need separate contracts. No compile, replay, comparison or performance test was run.

Recreate `qss_fvg_first_use_draft.pine` from the earlier instructions. The strategy source is repository `qss_fvg_strategy.pine`, blob `277c32cd74970d82c7b9fb83c813727cefe1919c`. Save the following patches beside their sources and apply them with the commands below.

```sh
patch -o qss_fvg_execution_reference.pine qss_fvg_first_use_draft.pine qss_fvg_execution_reference.patch
patch -o qss_fvg_execution_reference_strategy.pine qss_fvg_strategy.pine qss_fvg_execution_reference_strategy.patch
```

### qss_fvg_execution_reference.patch

```diff
--- qss_fvg_first_use_draft.pine
+++ qss_fvg_execution_reference.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS FVG C2a [First Use Draft]", shorttitle="QSS FFU", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
+indicator("QSS FVG [Execution Reference]", shorttitle="QSS XR", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
 
 // ==========================================
 // --- A. INPUTS
@@ -18,9 +18,9 @@
 
 // Entry & Trade Management
 grp_trade = "2. 5m Execution, Stop & Targets"
-entry_mode      = input.string("Passive Limit (Recommended)", "Entry Trigger Mode", options=["Passive Limit (Recommended)", "5m Reclaim Confirm"], group=grp_trade, tooltip="Passive Limit waits for price to touch or cross the entry level. Reclaim Confirm waits for a touch, a close back to the trade side, then a qualifying next-bar open.")
+string entry_mode = "Passive Limit (Recommended)"
 entry_depth_pct = input.float(0.0, "Limit Depth % Inside FVG (0=Front Edge)", minval=0.0, maxval=80.0, step=5.0, group=grp_trade, tooltip="Moves the planned entry farther inside the marked gap. Zero uses its front edge. Changing this creates a custom setup.")
-reclaim_band    = input.float(0.25, "Reclaim Max Open Dist (Signal ATR)", minval=0.05, step=0.05, group=grp_trade, tooltip="Maximum distance from the entry level for the next chart bar's open in Reclaim Confirm mode.")
+float reclaim_band = 0.25  // Unused in this passive-only reference.
 mit_bars        = input.int(16, "Max Signal-TF Bars Waiting For Fill", minval=1, maxval=100, group=grp_trade, tooltip="How many signal-timeframe bars a pending setup may wait. With the default 1-hour signal timeframe, 16 bars is up to 16 hours, not 16 five-minute bars.")
 sl_buffer_atr   = input.float(0.20, "Structural SL Buffer (Signal ATR)", minval=0.0, step=0.05, group=grp_trade, tooltip="Extra distance beyond the setup's structural stop anchor, measured in signal-timeframe ATR. Changes the planned stop.")
 min_risk_atr    = input.float(0.50, "Min Stop Distance (Signal ATR)", minval=0.1, step=0.05, group=grp_trade, tooltip="Minimum entry-to-stop distance. If the structural stop would be closer, the model moves the stop farther away to meet this minimum. This changes stop, target, and size estimates.")
@@ -216,6 +216,63 @@
     label _t2b = label.new(_line_end, _tp2, "TP2 (" + str.tostring(tp2_rr, "#.##") + "R)", style=label.style_label_left, color=color.teal, textcolor=color.white, size=size.tiny)
     [_gbox, _ebox, _sll, _t1l, _t2l, _slb, _t1b, _t2b]
 
+// Reference assumptions: zero-tick limit verification, no Bar Magnifier,
+// planned brackets, and a documented OHLC path. Equal-distance paths use
+// the adverse extreme first and are flagged for separate review.
+if not chart.is_standard or timeframe.period != "5" or signal_tf != "60"
+    runtime.error("Execution reference requires a standard 5-minute chart and 1-hour source.")
+
+f_walk(int side, bool pending, bool marketable, float entry, float stop, float target, float o, float h, float l, float c) =>
+    float toHigh = math.abs(o - h)
+    float toLow = math.abs(o - l)
+    bool tied = toHigh == toLow
+    bool highFirst = toHigh < toLow or (tied and side == -1)
+    float first = highFirst ? h : l
+    float second = highFirst ? l : h
+    bool inPosition = not pending
+    bool didFill = false
+    float fillPrice = na
+    int exitKind = 0
+    float exitPrice = na
+    if pending and (marketable or (side == 1 ? o <= entry : o >= entry))
+        inPosition := true
+        didFill := true
+        fillPrice := o
+    if inPosition
+        if side * (o - stop) <= 0
+            exitKind := 1
+            exitPrice := o
+        else if side * (o - target) >= 0
+            exitKind := 2
+            exitPrice := o
+    for k = 0 to 2
+        if exitKind == 0
+            float a = k == 0 ? o : k == 1 ? first : second
+            float b = k == 0 ? first : k == 1 ? second : c
+            if not inPosition
+                bool crossesEntry = side == 1 ? a > entry and b <= entry : a < entry and b >= entry
+                if crossesEntry
+                    inPosition := true
+                    didFill := true
+                    fillPrice := entry
+                    a := entry
+            if inPosition
+                bool stopCross = side == 1 ? b <= stop and a >= stop : b >= stop and a <= stop
+                bool targetCross = side == 1 ? a <= target and b >= target : a >= target and b <= target
+                if stopCross
+                    exitKind := 1
+                    exitPrice := stop
+                else if targetCross
+                    exitKind := 2
+                    exitPrice := target
+    [didFill, fillPrice, exitKind, exitPrice, tied]
+
+var bool marketableAtArm = false
+float eventFill = na
+float eventStop = na
+float eventTarget = na
+float eventExit = na
+
 bool ev_arm_long = false
 bool ev_arm_short = false
 bool ev_fill_long = false
@@ -227,78 +284,47 @@
 bool mark_same_bar_fill_stop = false
 
 if barstate.isconfirmed
-    // 1. Pending state on standard OHLC
-    if state == 1 and bar_index > armed_bar
-        if is_new_htf
+    // The resting order remains active during this bar. Cancellation and
+    // expiry are evaluated at the close only if no fill occurred.
+    bool eligibleBar = state == 2 or (state == 1 and bar_index > armed_bar)
+    bool usablePrices = not na(std_o) and not na(std_h) and not na(std_l) and not na(std_c)
+    if eligibleBar and usablePrices
+        bool wasPending = state == 1
+        if wasPending and is_new_htf
             htf_bars_waiting += 1
-
-        bool filled_now = false
-        bool invalidated_now = false
-        float px_fill = na
-        string cancel_reason_now = ""
-
-        if entry_mode == "Passive Limit (Recommended)"
-            if active_side == 1
-                if std_o <= inv_sl_px or std_o >= inv_tp_px
-                    invalidated_now := true
-                    cancel_reason_now := "The candle opened at or beyond a cancellation level."
-                else if std_o <= limit_px
-                    filled_now := true
-                    px_fill := std_o
-                else if std_l <= limit_px
-                    filled_now := true
-                    px_fill := limit_px
-                else if std_l <= inv_sl_px or std_h >= inv_tp_px
-                    invalidated_now := true
-                    cancel_reason_now := "The candle reached a cancellation level without a modeled entry."
+        [didFill, walkedFill, exitKind, walkedExit, tied] = f_walk(active_side, wasPending, marketableAtArm, limit_px, sl_px, tp2_px, std_o, std_h, std_l, std_c)
+        if tied
+            path_note_this_bar := "Equal distance to both extremes. This reference uses the adverse extreme first."
+        if wasPending and marketableAtArm
+            path_note_this_bar += (path_note_this_bar == "" ? "" : " ") + "Marketable at submission. The reference assumes the next open."
+        if didFill
+            hist_filled += 1
+            fill_px := walkedFill
+            eventFill := walkedFill
+            eventStop := sl_px
+            eventTarget := tp2_px
+            ev_fill_long := active_side == 1
+            ev_fill_short := active_side == -1
+            state := 2
+            last_event := active_side == 1 ? "OPEN LONG" : "OPEN SHORT"
+        if exitKind != 0
+            eventExit := walkedExit
+            string outcome = exitKind == 1 ? "Model counted stop" : "Model counted main target"
+            string detail = "Assumed exit price " + str.tostring(walkedExit, format.mintick) + "."
+            if path_note_this_bar != ""
+                detail += " " + path_note_this_bar
+            last_receipt := ModelReceipt.new(time, active_side, outcome, limit_px, fill_px, sl_px, tp2_px, detail)
+            f_close_drawings(keep_history, bar_index)
+            if exitKind == 1
+                hist_losses += 1
+                ev_loss_sl := true
+                mark_same_bar_fill_stop := didFill
+                last_event := active_side == 1 ? "SL LONG" : "SL SHORT"
             else
-                if std_o >= inv_sl_px or std_o <= inv_tp_px
-                    invalidated_now := true
-                    cancel_reason_now := "The candle opened at or beyond a cancellation level."
-                else if std_o >= limit_px
-                    filled_now := true
-                    px_fill := std_o
-                else if std_h >= limit_px
-                    filled_now := true
-                    px_fill := limit_px
-                else if std_h >= inv_sl_px or std_l <= inv_tp_px
-                    invalidated_now := true
-                    cancel_reason_now := "The candle reached a cancellation level without a modeled entry."
-        else
-            // 5m Reclaim Confirm (GPT Spec A):
-            // Previous bar closed after reclaiming edge -> enter at this bar's standard open if inside band
-            if reclaim_armed
-                bool in_band = active_side == 1 ? (std_o >= limit_px and std_o <= limit_px + reclaim_band * sig_atr) : (std_o <= limit_px and std_o >= limit_px - reclaim_band * sig_atr)
-                bool sl_broken = active_side == 1 ? (std_o <= struct_sl_anchor) : (std_o >= struct_sl_anchor)
-                if in_band and not sl_broken
-                    filled_now := true
-                    px_fill := std_o
-                else
-                    invalidated_now := true
-                    cancel_reason_now := "The next open was outside the allowed reclaim range or beyond the structural stop."
-            else
-                // Check if parent SL or TP broken before first touch, or first touch fails reclaim
-                bool pre_inv = active_side == 1 ? (std_l <= struct_sl_anchor or std_h >= inv_tp_px) : (std_h >= struct_sl_anchor or std_l <= inv_tp_px)
-                bool touched = active_side == 1 ? (std_l <= limit_px) : (std_h >= limit_px)
-                if pre_inv
-                    if touched
-                        path_note_this_bar := "Entry-touch and cancellation conditions occurred on one candle. Reclaim mode cancels before evaluating the reclaim."
-                    invalidated_now := true
-                    cancel_reason_now := "A cancellation level was in the candle range before reclaim evaluation."
-                else if touched
-                    bool reclaimed = active_side == 1 ? (std_c > limit_px) : (std_c < limit_px)
-                    if reclaimed
-                        reclaim_armed := true
-                    else
-                        invalidated_now := true
-                        cancel_reason_now := "Price touched the entry, but the candle did not close back on the trade side."
-
-        if invalidated_now
-            last_receipt := ModelReceipt.new(time, active_side, "Cancelled before modeled fill", limit_px, na, na, na, cancel_reason_now + (path_note_this_bar == "" ? "" : "\n" + path_note_this_bar)
-            f_close_drawings(keep_history, bar_index)
-            ev_expired := true
-            pending_end_this_bar := "previous setup invalidated"
-            last_event := "INVALIDATED"
+                hist_wins += 1
+                ev_win_tp2 := true
+                last_event := active_side == 1 ? "TP2 LONG" : "TP2 SHORT"
+            trade_closed_this_bar := true
             state := 0
             active_side := 0
             armed_bar := na
@@ -313,34 +339,16 @@
             tp2_px := na
             trade_risk_pts := na
             trade_risk_atr := na
-        else if filled_now
-            float raw_d = active_side == 1 ? (px_fill - struct_sl_anchor) : (struct_sl_anchor - px_fill)
-            float clamped_d = math.max(min_risk_atr * sig_atr, math.min(max_risk_atr * sig_atr, raw_d))
-            float live_sl = px_fill - active_side * clamped_d
-            float live_tp1 = px_fill + active_side * clamped_d * tp1_rr
-            float live_tp2 = px_fill + active_side * clamped_d * tp2_rr
-
-            bool same_bar_sl = active_side == 1 ? (std_l <= live_sl) : (std_h >= live_sl)
-            bool same_bar_target = active_side == 1 ? (std_h >= live_tp2) : (std_l <= live_tp2)
-            bool entry_inside_bar = active_side == 1 ? std_o > limit_px : std_o < limit_px
-            bool cancel_in_range = active_side == 1 ? (std_l <= inv_sl_px or std_h >= inv_tp_px) : (std_h >= inv_sl_px or std_l <= inv_tp_px)
-            if same_bar_sl and same_bar_target
-                path_note_this_bar := "Entry, stop and main target were in the candle range. The model counts the stop. The price sequence is unknown."
-            else if same_bar_sl
-                path_note_this_bar := "Entry and stop were in the candle range. The model counts the stop on the entry candle."
-            else if same_bar_target
-                path_note_this_bar := "Entry and main target were in the candle range. The model keeps the fill open and does not count the target on the entry candle."
-            else if entry_mode == "Passive Limit (Recommended)" and entry_inside_bar and cancel_in_range
-                path_note_this_bar := "Entry and a pending cancellation level were in the candle range. After opening checks, the model gives the intrabar entry priority."
-            hist_filled += 1
-            if same_bar_sl
-                mark_same_bar_fill_stop := true
-                last_receipt := ModelReceipt.new(time, active_side, "Modeled fill and stop on one candle", limit_px, px_fill, live_sl, live_tp2, path_note_this_bar)
+        else if wasPending and not didFill
+            bool invalidated = active_side == 1 ? (std_l <= inv_sl_px or std_h >= inv_tp_px) : (std_h >= inv_sl_px or std_l <= inv_tp_px)
+            if invalidated or htf_bars_waiting >= mit_bars
+                string outcome = invalidated ? "Cancelled before modeled fill" : "Expired before modeled fill"
+                string detail = invalidated ? "Cancellation level reached by the close of this bar." : "Signal-interval waiting limit reached."
+                last_receipt := ModelReceipt.new(time, active_side, outcome, limit_px, na, na, na, detail)
                 f_close_drawings(keep_history, bar_index)
-                hist_losses += 1
-                ev_loss_sl := true
-                trade_closed_this_bar := true
-                last_event := active_side == 1 ? "FILL+SL LONG" : "FILL+SL SHORT"
+                ev_expired := true
+                pending_end_this_bar := invalidated ? "previous setup invalidated" : "previous setup expired"
+                last_event := invalidated ? "INVALIDATED" : "EXPIRED"
                 state := 0
                 active_side := 0
                 armed_bar := na
@@ -355,119 +363,20 @@
                 tp2_px := na
                 trade_risk_pts := na
                 trade_risk_atr := na
-            else
-                state := 2
-                reclaim_armed := false
-                fill_px := px_fill
-                sl_px := live_sl
-                tp1_px := live_tp1
-                tp2_px := live_tp2
-                trade_risk_pts := clamped_d
-                trade_risk_atr := clamped_d / sig_atr
-                if active_side == 1
-                    ev_fill_long := true
-                    last_event := "OPEN LONG"
-                else
-                    ev_fill_short := true
-                    last_event := "OPEN SHORT"
-                int x_end = math.max(bar_index + line_extend_bars, armed_bar + box_bars_fwd)
-                if not na(sl_line)
-                    line.set_xy1(sl_line, armed_bar, sl_px)
-                    line.set_xy2(sl_line, x_end, sl_px)
-                if not na(sl_lbl)
-                    label.set_xy(sl_lbl, x_end, sl_px)
-                if not na(tp1_line)
-                    line.set_xy1(tp1_line, armed_bar, tp1_px)
-                    line.set_xy2(tp1_line, x_end, tp1_px)
-                if not na(tp1_lbl)
-                    label.set_xy(tp1_lbl, x_end, tp1_px)
-                if not na(tp2_line)
-                    line.set_xy1(tp2_line, armed_bar, tp2_px)
-                    line.set_xy2(tp2_line, x_end, tp2_px)
-                if not na(tp2_lbl)
-                    label.set_xy(tp2_lbl, x_end, tp2_px)
-        else if htf_bars_waiting >= mit_bars and not reclaim_armed
-            last_receipt := ModelReceipt.new(time, active_side, "Expired before modeled fill", limit_px, na, na, na, "The configured signal-bar waiting limit was reached.")
-            f_close_drawings(keep_history, bar_index)
-            ev_expired := true
-            pending_end_this_bar := "previous setup expired"
-            last_event := "EXPIRED"
-            state := 0
-            active_side := 0
-            armed_bar := na
-            htf_bars_waiting := 0
-            reclaim_armed := false
-            limit_px := na
-            inv_sl_px := na
-            inv_tp_px := na
-            fill_px := na
-            sl_px := na
-            tp1_px := na
-            tp2_px := na
-            trade_risk_pts := na
-            trade_risk_atr := na
-
-    // 2. Open trade state on standard OHLC
-    else if state == 2
-        int live_end = bar_index + line_extend_bars
+    if state == 2
+        int liveEnd = bar_index + line_extend_bars
         if not na(sl_line)
-            line.set_x2(sl_line, live_end)
+            line.set_x2(sl_line, liveEnd)
         if not na(sl_lbl)
-            label.set_x(sl_lbl, live_end)
+            label.set_x(sl_lbl, liveEnd)
         if not na(tp1_line)
-            line.set_x2(tp1_line, live_end)
+            line.set_x2(tp1_line, liveEnd)
         if not na(tp1_lbl)
-            label.set_x(tp1_lbl, live_end)
+            label.set_x(tp1_lbl, liveEnd)
         if not na(tp2_line)
-            line.set_x2(tp2_line, live_end)
+            line.set_x2(tp2_line, liveEnd)
         if not na(tp2_lbl)
-            label.set_x(tp2_lbl, live_end)
-
-        bool sl_hit = active_side == 1 ? (std_l <= sl_px) : (std_h >= sl_px)
-        bool tp2_hit = active_side == 1 ? (std_h >= tp2_px) : (std_l <= tp2_px)
-
-        if sl_hit and tp2_hit
-            path_note_this_bar := "Stop and main target were in the same candle range. The model counts the stop. The price sequence is unknown."
-        if sl_hit
-            last_receipt := ModelReceipt.new(time, active_side, "Model counted stop", limit_px, fill_px, sl_px, tp2_px, path_note_this_bar)
-            f_close_drawings(keep_history, bar_index)
-            hist_losses += 1
-            ev_loss_sl := true
-            trade_closed_this_bar := true
-            last_event := active_side == 1 ? "SL LONG" : "SL SHORT"
-            state := 0
-            active_side := 0
-            armed_bar := na
-            htf_bars_waiting := 0
-            limit_px := na
-            inv_sl_px := na
-            inv_tp_px := na
-            fill_px := na
-            sl_px := na
-            tp1_px := na
-            tp2_px := na
-            trade_risk_pts := na
-            trade_risk_atr := na
-        else if tp2_hit
-            last_receipt := ModelReceipt.new(time, active_side, "Model counted main target", limit_px, fill_px, sl_px, tp2_px, path_note_this_bar)
-            f_close_drawings(keep_history, bar_index)
-            hist_wins += 1
-            ev_win_tp2 := true
-            trade_closed_this_bar := true
-            last_event := active_side == 1 ? "TP2 LONG" : "TP2 SHORT"
-            state := 0
-            active_side := 0
-            armed_bar := na
-            htf_bars_waiting := 0
-            limit_px := na
-            inv_sl_px := na
-            inv_tp_px := na
-            fill_px := na
-            sl_px := na
-            tp1_px := na
-            tp2_px := na
-            trade_risk_pts := na
-            trade_risk_atr := na
+            label.set_x(tp2_lbl, liveEnd)
 
     // 3. Arm new 1h C2a setup on standard OHLC
     bool can_arm = (not trade_closed_this_bar) and ((state == 0) or (state == 1 and overlap_mode == "Replace Pending"))
@@ -502,6 +411,7 @@
         float eff_inv_sl = new_side == 1 ? zb : zt
         float eff_inv_tp = s_close + new_side * 2.50 * r_ref
 
+        marketableAtArm := new_side == 1 ? std_c < eff_lim : std_c > eff_lim
         state := 1
         hist_armed += 1
         active_side := new_side
@@ -659,7 +569,7 @@
         setup_differences += "\nStop, target or overlap settings differ."
     if not show_chart_marks
         setup_differences += "\nModel event labels are hidden."
-    string setup_readout = setup_differences == "" ? "Default review settings. Use regular candles. Draft unverified." : "Review setup · use regular candles." + setup_differences
+    string setup_readout = (setup_differences == "" ? "Default review settings. Use regular candles. Draft unverified." : "Review setup · use regular candles." + setup_differences) + "\nPassive limit / full TP2 reference. Planned brackets."
     color state_bg = state == 0 ? color.new(color.gray, 60) : (state == 1 ? color.new(color.orange, 40) : (active_side == 1 ? color.new(color.green, 55) : color.new(color.red, 55)))
 
     string entry_label = state == 2 ? "Modeled fill (not broker)" : "Entry level"
@@ -686,6 +596,9 @@
     size_risk_txt := size_risk_txt + (syminfo.currency != "USD" and not na(quote_to_usd_rate) ? "\n" + syminfo.currency + " converted to USD at TradingView's daily rate." : "")
     size_risk_txt := size_risk_txt + "\nConfigured step " + str.tostring(lot_step, "#.##########") + " and minimum " + str.tostring(min_lot, "#.##########") + ". Rounded down from zero in step increments. Verify the broker's unit, point value and size rules. Costs and gaps can change losses."
 
+    size_risk_txt += "\nSizing uses the planned entry-to-stop distance."
+    if state == 2 and not na(fill_px) and not na(sl_px)
+        size_risk_txt += " Modeled fill-to-stop distance " + str.tostring(math.abs(fill_px - sl_px), format.mintick) + "."
     color vol_bg = not use_rvol ? color.black : (not htf_vol_ok ? (fail_closed_vol ? color.new(color.red, 35) : color.new(color.orange, 35)) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black))
     string vol_txt = ""
     if not use_rvol
@@ -708,7 +621,7 @@
         source_checks_txt += "\nUp gap " + str.tostring(htf_bull_gap_atr, "#.####") + " / " + str.tostring(fvg_min_atr, "#.####") + " ATR · " + (htf_bull_gap_ok ? "size pass" : "below minimum")
         source_checks_txt += "\nDown gap " + str.tostring(htf_bear_gap_atr, "#.####") + " / " + str.tostring(fvg_min_atr, "#.####") + " ATR · " + (htf_bear_gap_ok ? "size pass" : "below minimum")
         source_checks_txt += "\nMiddle candle " + middle_dir
-    string terms_txt = "FVG = 3-candle gap; RVOL = volume vs average; ATR = recent movement; 1R = entry-to-stop; TP1 = reference, TP2 = main.\nCalculations use standard OHLC, even on Heikin Ashi charts."
+    string terms_txt = "FVG = 3-candle gap; RVOL = volume vs average; ATR = recent movement; 1R = planned entry-to-stop; TP1 = reference, TP2 = main.\nCalculations use standard OHLC, even on Heikin Ashi charts."
 
     string last_signal_txt = na(last_candidate_time) ? last_candidate_note : last_candidate_note + " · Chart bar opened " + str.format_time(last_candidate_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
     string path_note_txt = na(last_path_time) ? last_path_note : last_path_note + "\nChart bar opened " + str.format_time(last_path_time, "yyyy-MM-dd HH:mm", syminfo.timezone) + " " + syminfo.timezone
@@ -807,7 +720,7 @@
         table.cell(tab, 0, 5, "Targets (reference / main)", bgcolor=color.black, text_color=color.white)
         table.cell(tab, 1, 5, target_txt, bgcolor=color.black, text_color=color.teal)
 
-        table.cell(tab, 0, 6, "Stop distance", bgcolor=color.black, text_color=color.white)
+        table.cell(tab, 0, 6, "Planned stop distance", bgcolor=color.black, text_color=color.white)
         table.cell(tab, 1, 6, stop_dist_txt, bgcolor=color.black, text_color=color.white)
 
         table.cell(tab, 0, 7, "Risk / size estimate", bgcolor=color.black, text_color=color.white)
@@ -852,12 +765,13 @@
 if ev_arm_short
     alert("QSS FVG MODEL SETUP ARMED SHORT | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Estimated size " + size_str + " | Verify broker units. Costs excluded." + prior_setup_alert_note + timing_alert_note, alert.freq_once_per_bar_close)
 
-if ev_fill_long
-    alert("QSS FVG MODELED FILL LONG (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + timing_alert_note, alert.freq_once_per_bar_close)
-
-if ev_fill_short
-    alert("QSS FVG MODELED FILL SHORT (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + timing_alert_note, alert.freq_once_per_bar_close)
+if ev_fill_long and not ev_loss_sl and not ev_win_tp2
+    alert("QSS FVG MODELED FILL LONG (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(eventFill, format.mintick) + " | SL " + str.tostring(eventStop, format.mintick) + " | TP2 " + str.tostring(eventTarget, format.mintick) + timing_alert_note, alert.freq_once_per_bar_close)
+
+if ev_fill_short and not ev_loss_sl and not ev_win_tp2
+    alert("QSS FVG MODELED FILL SHORT (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(eventFill, format.mintick) + " | SL " + str.tostring(eventStop, format.mintick) + " | TP2 " + str.tostring(eventTarget, format.mintick) + timing_alert_note, alert.freq_once_per_bar_close)
 
 if (ev_win_tp2 or ev_loss_sl or ev_expired) and not ev_arm_long and not ev_arm_short
     string event_text = ev_win_tp2 or ev_loss_sl ? last_event : pending_end_this_bar
-    alert("QSS FVG MODEL EVENT: " + event_text + " | " + syminfo.tickerid + " | not a broker event" + timing_alert_note, alert.freq_once_per_bar_close)
+    string sameBar = (ev_fill_long or ev_fill_short) ? " | Fill " + str.tostring(eventFill, format.mintick) + " | Exit " + str.tostring(eventExit, format.mintick) : ""
+    alert("QSS FVG MODEL EVENT: " + event_text + " | " + syminfo.tickerid + sameBar + " | not a broker event" + timing_alert_note, alert.freq_once_per_bar_close)
```

### qss_fvg_execution_reference_strategy.patch

```diff
--- qss_fvg_strategy.pine
+++ qss_fvg_execution_reference_strategy.pine
@@ -1,6 +1,7 @@
 //@version=6
-strategy("QSS FVG C2a Strategy Tester [Simulation Only]", shorttitle="QSS Sim", overlay=true, initial_capital=10000, currency=currency.USD, default_qty_type=strategy.cash, default_qty_value=10000, margin_long=100, margin_short=100, calc_on_every_tick=false, process_orders_on_close=false, fill_orders_on_standard_ohlc=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
-// Strategy Tester / broker-emulator simulation only. This script does not submit orders to a broker.
+strategy("QSS FVG [Execution Reference Strategy]", shorttitle="QSS XRS", overlay=true, initial_capital=10000, currency=currency.USD, default_qty_type=strategy.cash, default_qty_value=10000, margin_long=100, margin_short=100, calc_on_every_tick=false, calc_on_order_fills=false, process_orders_on_close=false, fill_orders_on_standard_ohlc=true, use_bar_magnifier=false, backtest_fill_limits_assumption=0, commission_type=strategy.commission.percent, commission_value=0, slippage=0, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
+// Reference configuration for price-event comparison only. No broker orders.
+// Zero costs are diagnostic defaults. Record and review all Properties overrides.
 
 // ==========================================
 // --- A. INPUTS
@@ -17,18 +18,21 @@
 rvol_lookback2  = input.bool(true, "Use max(RVOL[0], RVOL[1]) (C2a Spec)?", group=grp_sig, tooltip="When on, either the latest or immediately prior signal bar may meet the volume threshold. This is part of the C2a research default.")
 fail_closed_vol = input.bool(true, "Fail-Closed When Volume Unavailable?", group=grp_sig, tooltip="When on, do not arm a new setup if the feed does not provide usable volume data.")
 
+if not chart.is_standard or timeframe.period != "5" or signal_tf != "60"
+    runtime.error("Execution reference requires a standard 5-minute chart and 1-hour source.")
+
 // Entry & Trade Management
 grp_trade = "2. 5m Execution, Stop & Targets"
-entry_mode      = input.string("Passive Limit (Recommended)", "Entry Trigger Mode", options=["Passive Limit (Recommended)", "5m Reclaim Confirm"], group=grp_trade, tooltip="Passive Limit is the C2a research default. 5m Reclaim Confirm is experimental in this Strategy Tester draft: bracket prices use the signal-bar close while the market order can fill at the next bar open. A gap can change actual risk and targets; do not rely on this mode until corrected and verified.")
+string entry_mode = "Passive Limit (Recommended)"
 entry_depth_pct = input.float(0.0, "Limit Depth % Inside FVG (0=Front Edge)", minval=0.0, maxval=80.0, step=5.0, group=grp_trade, tooltip="Moves a passive limit farther into the marked gap. Zero uses the front edge. Changing this departs from the C2a research default.")
-reclaim_band    = input.float(0.25, "Reclaim Max Close Dist (Signal ATR)", minval=0.05, step=0.05, group=grp_trade, tooltip="Experimental Reclaim Confirm setting: limits how far the reclaim close may be from the entry, measured in signal-timeframe ATR. This mode is not verified.")
+float reclaim_band = 0.25  // Unused in this reference.
 mit_bars        = input.int(16, "Max Signal-TF Bars Waiting For Fill", minval=1, maxval=100, group=grp_trade, tooltip="Number of signal-timeframe bars a pending entry may wait before expiring. At the default 1-hour timeframe, 16 bars is up to 16 hours.")
 sl_buffer_atr   = input.float(0.20, "Structural SL Buffer (Signal ATR)", minval=0.0, step=0.05, group=grp_trade, tooltip="Extra space beyond the structural stop anchor, measured in signal-timeframe ATR. This changes the planned stop and risk.")
 min_risk_atr    = input.float(0.50, "Min Stop Distance (Signal ATR)", minval=0.1, step=0.05, group=grp_trade, tooltip="Minimum planned stop distance, in signal-timeframe ATR. The strategy clamps distances into the configured minimum/maximum range.")
 max_risk_atr    = input.float(2.50, "Max Stop Distance (Signal ATR)", minval=0.5, step=0.1, group=grp_trade, tooltip="Maximum planned stop distance, in signal-timeframe ATR. The strategy clamps distances into the configured minimum/maximum range.")
 tp1_rr          = input.float(1.50, "TP1 R-Multiple", minval=0.5, step=0.25, group=grp_trade, tooltip="Reference target at this multiple of planned entry-to-stop distance. TP1 is used by the optional partial-exit modes.")
 tp2_rr          = input.float(2.50, "TP2 Primary Target R-Multiple (C2a=2.5)", minval=0.5, step=0.25, group=grp_trade, tooltip="Main target measured in multiples of planned entry-to-stop distance. 2.5R is not a 2.5% return or a win probability.")
-exit_mode       = input.string("Full TP2 (C2a research default)", "Exit Mode", options=["Full TP2 (C2a research default)", "50% TP1 + 50% TP2 (No BE)", "50% TP1 + 50% TP2 (Move BE)"], group=grp_trade, tooltip="Choose one full-position TP2 exit or a two-part TP1/TP2 exit. Partial exits and moving the remaining stop to breakeven are alternatives, not the C2a research default.")
+string exit_mode = "Full TP2 (C2a research default)"
 overlap_mode    = input.string("Ignore While Active", "New Signal While Setup Active", options=["Ignore While Active", "Replace Pending"], group=grp_trade, tooltip="Ignore new setups while one is pending, or cancel and replace the pending setup. This changes which setups are traded.")
 keep_history    = input.bool(true, "Keep Historical Golden Zones on Chart?", group=grp_trade, tooltip="Display preference only. It does not change entries, stops, targets, or Strategy Tester results.")
 
```

### qss_execution_reference.py

```python
"""QSS passive-limit/full-target OHLC reference model.

Research draft. This models a named set of assumptions, not broker executions.
It does not generate signals, size positions, charge costs, or run a backtest.
"""

from dataclasses import dataclass
from math import isfinite
from typing import Literal

State = Literal["pending", "open"]
NextState = Literal["pending", "open", "ended"]


@dataclass(frozen=True)
class Bar:
    open: float
    high: float
    low: float
    close: float


@dataclass(frozen=True)
class Plan:
    side: Literal[1, -1]
    entry: float
    stop: float
    target: float
    invalidation_stop: float
    invalidation_target: float
    marketable_at_submission: bool = False


@dataclass(frozen=True)
class BarResult:
    state: NextState
    new_fill: float | None = None
    exit_price: float | None = None
    end_reason: str | None = None
    equal_distance_path: bool = False


def advance_bar(
    plan: Plan,
    bar: Bar,
    state: State,
    signal_intervals_waited: int,
    max_wait_intervals: int,
) -> BarResult:
    """Advance one confirmed bar after the arm bar.

    The caller supplies the signal-interval age and retains the original plan.
    On a tie in distance from open to the extremes, the model chooses the
    adverse extreme first and reports the tie for separate review.
    """
    if plan.side not in (1, -1) or state not in ("pending", "open"):
        raise ValueError("Side and state must be valid.")
    values = (bar.open, bar.high, bar.low, bar.close, plan.entry, plan.stop,
              plan.target, plan.invalidation_stop, plan.invalidation_target)
    if not all(isfinite(value) for value in values):
        raise ValueError("Prices must be finite.")
    if not (bar.low <= min(bar.open, bar.close) <= max(bar.open, bar.close) <= bar.high):
        raise ValueError("OHLC values must describe a valid bar.")
    if plan.side * (plan.entry - plan.stop) <= 0 or plan.side * (plan.target - plan.entry) <= 0:
        raise ValueError("Stop and target must be on opposite sides of planned entry.")
    if signal_intervals_waited < 0 or max_wait_intervals < 1:
        raise ValueError("Waiting counts must be valid.")

    to_high = abs(bar.open - bar.high)
    to_low = abs(bar.open - bar.low)
    tied = to_high == to_low
    high_first = to_high < to_low or (tied and plan.side == -1)
    points = (bar.open, bar.high, bar.low, bar.close) if high_first else (
        bar.open, bar.low, bar.high, bar.close
    )
    in_position = state == "open"
    new_fill = None

    if not in_position:
        at_limit = plan.side * (bar.open - plan.entry) <= 0
        if plan.marketable_at_submission or at_limit:
            in_position = True
            new_fill = bar.open

    if in_position:
        if plan.side * (bar.open - plan.stop) <= 0:
            return BarResult("ended", new_fill, bar.open, "stop", tied)
        if plan.side * (bar.open - plan.target) >= 0:
            return BarResult("ended", new_fill, bar.open, "target", tied)

    for start, end in zip(points, points[1:]):
        if not in_position:
            crosses_entry = (
                start > plan.entry >= end if plan.side == 1
                else start < plan.entry <= end
            )
            if crosses_entry:
                in_position = True
                new_fill = plan.entry
                start = plan.entry
        if in_position:
            stop_crossed = (
                end <= plan.stop <= start if plan.side == 1
                else start <= plan.stop <= end
            )
            target_crossed = (
                start <= plan.target <= end if plan.side == 1
                else end <= plan.target <= start
            )
            if stop_crossed:
                return BarResult("ended", new_fill, plan.stop, "stop", tied)
            if target_crossed:
                return BarResult("ended", new_fill, plan.target, "target", tied)

    if in_position:
        return BarResult("open", new_fill, equal_distance_path=tied)

    invalidated = (
        bar.low <= plan.invalidation_stop or bar.high >= plan.invalidation_target
        if plan.side == 1 else
        bar.high >= plan.invalidation_stop or bar.low <= plan.invalidation_target
    )
    if invalidated:
        return BarResult("ended", end_reason="invalidated", equal_distance_path=tied)
    if signal_intervals_waited >= max_wait_intervals:
        return BarResult("ended", end_reason="expired", equal_distance_path=tied)
    return BarResult("pending", equal_distance_path=tied)
```

### README_qss_execution_reference.md

```markdown
# QSS C2a execution reference

## Purpose and status

The separate [indicator](qss_fvg_execution_reference.pine), [Strategy Tester draft](qss_fvg_execution_reference_strategy.pine) and [Python reference](qss_execution_reference.py) describe a proposed first comparison for C2a. They do not replace the repository scripts. The reference keeps the existing 1-hour FVG and volume hypothesis and focuses on price events on standard 5-minute charts, passive limits and a full TP2 exit.

The indicator follows an assumed OHLC path and retains the bracket calculated when the setup arms. The strategy draft retains the existing Strategy Tester's order logic, fixes the available entry and exit modes to the comparison configuration, and declares the diagnostic emulator defaults. The Python function accepts an already constructed plan and one bar at a time. It is not connected to `m5_mtf_c2a_lab.py` and does not change any historical result.

These drafts have not been compiled, replayed, compared or performance-tested. They do not establish Pine/Python parity or live execution quality. The full product still needs separate work for reclaim entries, partial exits, sizing and costs, as well as the existing beginner-use and performance gates.

## The proposed price-event contract

1. Use a confirmed source signal and arm at the close of the first eligible 5-minute bar. The arm bar cannot fill the setup.
2. Save the planned entry, stop, TP2, invalidation levels and risk distance at arm time. The stop and target stay at those prices after a fill. Record the modeled fill price separately.
3. On a later bar, treat the passive limit as resting until the model fills it or the close-time cancellation/expiry decision removes it. A price touch can fill the order even if a pending cancellation level was also within that bar. The cancellation decision is made at the close when no fill occurred.
4. Use the open, then the nearer extreme, then the farther extreme, then the close as the assumed path. Traverse the remaining path after entry. A stop or target crossed in an interbar gap is modeled at the new open. This path is a simulation assumption.
5. If the open is exactly equally distant from the extremes, the reference chooses the adverse extreme first and flags the tie. TradingView's public description does not establish that tie-break. Review such bars separately.
6. A limit strictly marketable at submission is assumed to execute at the next open. A gap can put that open beyond the requested limit or the bracket. These cases require direct emulator review and may disagree with the reference.
7. If there is no fill, evaluate the pending invalidation levels and then the signal-interval expiry count at the bar close. The price-event path takes precedence over expiry. A new qualifying setup is handled under the configured overlap rule.

For an illustrative long, a planned entry of 100, stop of 98 and target of 105 imply a planned risk distance of 2. A modeled fill at 99.5 leaves a fill-to-stop distance of 1.5 while the stop remains 98. A target exit at 105 would yield 5.5 price units, or 2.75 planned R before costs. The example does not establish a real fill, size or return.

## What differs from the previous draft

The previous indicator rebased its stop and targets around the modeled fill. This reference preserves the planned bracket, models the remaining intrabar path after a fill and can count a target on the fill bar. A gap can change the price distance from fill to stop. The panel distinguishes that distance from the planned sizing basis.

The strategy's existing order quantity can be skipped for minimum size or missing currency conversion, and the emulator can reject orders because of capital or margin. The indicator does not reproduce those strategy eligibility checks. Its size is an estimate. Matching price events therefore requires separately explaining any size or margin divergence.

The strategy's zero commission and slippage are diagnostic defaults. A price-only comparison does not establish net results. Chart settings can override declaration defaults. Record the effective properties, including historical bar detail, limit verification, costs, slippage, margin, order timing, initial capital and account currency.

## Python integration boundary

`advance_bar` expects a `Plan`, a valid `Bar`, the current `pending` or `open` state, and the elapsed signal-interval count. Call it only on bars after the arm bar. Retain the same plan across calls and record `new_fill` when it is present. An `ended` result has a stop, target, invalidation or expiry reason. For an existing open position, the caller retains its earlier fill price.

Set `marketable_at_submission` from the standard close on the arm bar, using a strict comparison with the planned limit. Use the same source-interval boundary count as the Pine strategy. The function does not generate FVGs, calculate quantity, apply costs, infer a calendar, or handle partial fills. Its output needs integration with the existing lab before it can support a comparison.

## Review sequence

1. Record the exact source revisions, symbol and feed, session, standard chart style, 5-minute chart, 1-hour signal source and all inputs. Use passive limit and full TP2. Confirm the effective Strategy Tester Properties match the reference assumptions.
2. Compare the signal and arm timestamps first. Then compare planned entry, stop and target, fill time and price, exit time and price, and exit reason. Record size, planned R, fill-to-stop distance, costs and any rejected orders separately.
3. Examine long and short opening gaps, marketable submissions, same-bar entry and exit, both extremes at equal distance, expiry and cancellation, and overlapping signals. Treat any unexplained divergence as unresolved.
4. Adapt the Python lab to the same signal data and plan construction before comparing its event ledger. The existing lab uses its own resolver and has not been updated by this draft.
5. Review reclaim and partial exits as separate behavior after specifying their timing and bracket rules. Complete the remaining validation and novice review before making a release or profitability claim.

TradingView documents its [broker-emulator assumptions and limit orders](https://www.tradingview.com/pine-script-docs/concepts/strategies/). The exact price sequence, actual liquidity and broker execution remain unknown from OHLC bars alone.
```

## C2a lab adapter draft · 2026-12-18

A separate local adapter reconstructs the chart draft's 1-hour signal conditions, maps completed source candles to 5-minute bars and uses the adjacent Python execution reference. It returns a receipt for each visible qualifying signal. The existing lab and Pine scripts are unchanged. This draft has not been executed or compared with TradingView. The reference omits costs, sizing and margin. Signal parity and profitability remain unverified.

The files below can be reconstructed alongside the previously documented `qss_execution_reference.py`. The adapter accepts the existing lab's `prepare_market_phase6` data packs and deliberately rebuilds signals instead of consuming `parents_1h`.

### qss_c2a_lab_adapter.py

```python
"""Research-only C2a signal-to-execution adapter for the QSS drafts.

Requires pandas and the adjacent qss_execution_reference.py. No files are
loaded or written, and no simulation runs on import. Prices must be standard
OHLCV, with timezone-aware bar-open indexes. See the accompanying guide.
"""

from __future__ import annotations

from bisect import bisect_right
from collections import deque
from dataclasses import dataclass
from math import isfinite
from typing import Literal, Sequence

import pandas as pd

from qss_execution_reference import Bar, Plan, advance_bar

RECEIPT_COLUMNS = [
    "source_open", "source_close", "observed_bar", "side", "status", "fill_bar",
    "fill_price", "end_bar", "exit_price", "gross_planned_r", "equal_distance_bars",
    "planned_entry", "stop", "target", "marketable_at_arm",
]


@dataclass(frozen=True)
class Settings:
    atr_length: int = 14
    volume_length: int = 20
    minimum_gap_atr: float = 0.30
    relative_volume: float = 1.50
    use_volume: bool = True
    previous_volume: bool = True
    fail_closed_volume: bool = True
    stop_buffer_atr: float = 0.20
    minimum_risk_atr: float = 0.50
    maximum_risk_atr: float = 2.50
    entry_depth_percent: float = 0.0
    target_r: float = 2.50
    wait_intervals: int = 16
    overlap: Literal["ignore", "replace_pending"] = "ignore"

    def validate(self) -> None:
        if self.atr_length < 1 or self.volume_length < 1 or self.wait_intervals < 1:
            raise ValueError("Lengths and waiting intervals must be positive.")
        numbers = (self.minimum_gap_atr, self.relative_volume, self.stop_buffer_atr,
                   self.minimum_risk_atr, self.maximum_risk_atr,
                   self.entry_depth_percent, self.target_r)
        if not all(isfinite(x) for x in numbers):
            raise ValueError("Settings must be finite.")
        if (self.minimum_gap_atr <= 0 or self.relative_volume <= 0 or
                self.stop_buffer_atr < 0 or self.minimum_risk_atr <= 0 or
                self.maximum_risk_atr < self.minimum_risk_atr or
                not 0 <= self.entry_depth_percent <= 80 or self.target_r <= 0):
            raise ValueError("Settings are outside the supported range.")
        if self.overlap not in ("ignore", "replace_pending"):
            raise ValueError("Unsupported overlap setting.")


def _prices(frame: pd.DataFrame, volume: bool) -> pd.DataFrame:
    required = ["open", "high", "low", "close"] + (["volume"] if volume else [])
    if not isinstance(frame.index, pd.DatetimeIndex) or frame.index.tz is None:
        raise ValueError("Use a timezone-aware DatetimeIndex of bar opens.")
    if not frame.index.is_unique or not frame.index.is_monotonic_increasing or frame.index.hasnans:
        raise ValueError("Bar opens must be unique, ordered, and nonmissing.")
    if not set(required).issubset(frame.columns):
        raise ValueError("Missing required OHLCV columns.")
    out = frame[required].astype(float).copy()
    out.index = out.index.tz_convert("UTC")
    for o, h, l, c in out[["open", "high", "low", "close"]].itertuples(index=False, name=None):
        if not all(isfinite(x) for x in (o, h, l, c)) or not l <= min(o, c) <= max(o, c) <= h:
            raise ValueError("Each bar must have finite, valid OHLC prices.")
    return out


def _source_features(source: pd.DataFrame, cfg: Settings) -> list[dict]:
    """Reconstruct the draft's source conditions using only current/past bars.

    RMA starts with the arithmetic mean of the first full TR window. Volume
    averages use the last N nonmissing values, including the current bar.
    """
    rows = list(source.itertuples(index=False, name=None))
    volume_window: deque[float] = deque(maxlen=cfg.volume_length)
    tr_seed: list[float] = []
    atr = None
    previous_rvol = 0.0
    features = []
    for i, (o, h, l, c, v) in enumerate(rows):
        previous_close = rows[i - 1][3] if i else c
        tr = max(h - l, abs(h - previous_close), abs(l - previous_close))
        if atr is None:
            tr_seed.append(tr)
            if len(tr_seed) == cfg.atr_length:
                atr = sum(tr_seed) / cfg.atr_length
        else:
            atr += (tr - atr) / cfg.atr_length
        if isfinite(v):
            volume_window.append(v)
        average = sum(volume_window) / cfg.volume_length if len(volume_window) == cfg.volume_length else None
        volume_ok = isfinite(v) and v > 0 and average is not None and average > 0
        rvol = v / average if volume_ok else 0.0
        effective_rvol = max(rvol, previous_rvol) if cfg.previous_volume else rvol
        gate = (not cfg.use_volume or
                (effective_rvol >= cfg.relative_volume if volume_ok else not cfg.fail_closed_volume))
        feature = dict(side=0)
        if atr is not None and i >= 2:
            a = max(atr, c * 1e-7, 1e-9)
            o1, h1, l1, c1, _ = rows[i - 1]
            _, h2, l2, _, _ = rows[i - 2]
            bull = l - h2 >= cfg.minimum_gap_atr * a and c1 > o1
            bear = l2 - h >= cfg.minimum_gap_atr * a and c1 < o1
            if gate and (bull or bear):
                side = 1 if bull else -1
                feature = dict(side=side, close=c, atr=a, rvol=effective_rvol,
                               top=l if side == 1 else l2,
                               bottom=h2 if side == 1 else h,
                               anchor=l1 - cfg.stop_buffer_atr * a if side == 1
                               else h1 + cfg.stop_buffer_atr * a)
        features.append(feature)
        previous_rvol = rvol
    return features


def _make_plan(feature: dict, chart_close: float, cfg: Settings) -> Plan:
    side = feature["side"]
    top, bottom, atr = feature["top"], feature["bottom"], feature["atr"]
    depth = cfg.entry_depth_percent / 100.0
    width = max(top - bottom, 1e-9)
    raw_entry = top - depth * width if side == 1 else bottom + depth * width
    entry = min(raw_entry, feature["close"]) if side == 1 else max(raw_entry, feature["close"])
    risk = max(cfg.minimum_risk_atr * atr,
               min(cfg.maximum_risk_atr * atr, side * (entry - feature["anchor"])))
    ref = max(0.60 * atr, min(2.80 * atr, side * (feature["close"] - feature["anchor"])))
    return Plan(side=side, entry=entry, stop=entry - side * risk,
                target=entry + side * cfg.target_r * risk,
                invalidation_stop=bottom if side == 1 else top,
                invalidation_target=feature["close"] + side * 2.50 * ref,
                marketable_at_submission=side * (chart_close - entry) < 0)


def simulate_c2a_reference(
    source_1h: pd.DataFrame,
    chart_5m: pd.DataFrame,
    *,
    source_close_times: Sequence | None = None,
    settings: Settings = Settings(),
) -> pd.DataFrame:
    """Return one receipt per visible qualifying source signal.

    Source timestamps default to open plus one hour, matching the existing
    lab's resampling convention. Supply actual close timestamps for sessions
    with shortened bars. Input source bars must already be completed.
    The chart bar that first sees the source signal is the arm bar. Its range
    cannot fill the new order. Gross R uses the planned entry-to-stop distance.
    """
    settings.validate()
    source = _prices(source_1h, volume=True)
    chart = _prices(chart_5m, volume=False)
    if source_close_times is None:
        closes = list(source.index + pd.Timedelta(hours=1))
    else:
        closes = [pd.Timestamp(t) for t in source_close_times]
        if any(t.tzinfo is None or pd.isna(t) for t in closes):
            raise ValueError("Source close times must be timezone-aware and nonmissing.")
        closes = [t.tz_convert("UTC") for t in closes]
    if len(closes) != len(source):
        raise ValueError("Provide one close timestamp per source bar.")
    if any(t <= o for o, t in zip(source.index, closes)):
        raise ValueError("Source closes must follow their opens.")
    if any(closes[i] > source.index[i + 1] for i in range(len(closes) - 1)):
        raise ValueError("Source bars must not overlap.")
    features = _source_features(source, settings)
    receipts: list[dict] = []
    active = None
    previous_source = None
    chart_rows = chart.itertuples(index=False, name=None)
    for chart_time, values in zip(chart.index, chart_rows):
        o, h, l, c = values
        source_i = bisect_right(closes, chart_time) - 1
        changed = previous_source is not None and source_i >= 0 and source_i != previous_source
        closed_this_bar = False

        if active is not None:
            receipt = active["receipt"]
            if receipt["status"] == "pending" and changed:
                active["waited"] += 1
            result = advance_bar(active["plan"], Bar(o, h, l, c),
                                 receipt["status"], active["waited"], settings.wait_intervals)
            if result.equal_distance_path:
                receipt["equal_distance_bars"] += 1
            if result.new_fill is not None:
                receipt.update(fill_bar=chart_time, fill_price=result.new_fill, status="open")
            if result.state == "ended":
                receipt.update(end_bar=chart_time, status=result.end_reason,
                               exit_price=result.exit_price)
                if result.exit_price is not None:
                    receipt["gross_planned_r"] = (
                        receipt["side"] * (result.exit_price - receipt["fill_price"]) /
                        abs(receipt["planned_entry"] - receipt["stop"]))
                    closed_this_bar = True
                active = None
            else:
                receipt["status"] = result.state

        if changed and features[source_i]["side"]:
            feature = features[source_i]
            receipt = dict(source_open=source.index[source_i], source_close=closes[source_i],
                           observed_bar=chart_time, side=feature["side"],
                           status="", fill_bar=None, fill_price=None, end_bar=None,
                           exit_price=None, gross_planned_r=None, equal_distance_bars=0,
                           planned_entry=None, stop=None, target=None)
            receipts.append(receipt)
            can_replace = (active is not None and active["receipt"]["status"] == "pending"
                           and settings.overlap == "replace_pending")
            if closed_this_bar:
                receipt["status"] = "skipped_exit_bar"
            elif active is not None and not can_replace:
                receipt["status"] = "skipped_active"
            else:
                if can_replace:
                    active["receipt"].update(status="replaced", end_bar=chart_time)
                plan = _make_plan(feature, c, settings)
                receipt.update(status="pending", planned_entry=plan.entry, stop=plan.stop,
                               target=plan.target, marketable_at_arm=plan.marketable_at_submission)
                active = dict(plan=plan, receipt=receipt, waited=0)
        previous_source = source_i if source_i >= 0 else None
    return pd.DataFrame.from_records(receipts, columns=RECEIPT_COLUMNS)


def simulate_prepared_market(prep: dict, *, source_close_times: Sequence | None = None,
                             settings: Settings = Settings()) -> pd.DataFrame:
    """Accept the data packs returned by the existing prepare_market_phase6.

    This deliberately rebuilds source signals from OHLCV instead of using
    prep['parents_1h']; that lab detector has its own definitions and warmup.
    """
    return simulate_c2a_reference(prep["tf_packs"]["1h"]["df"],
                                  prep["tf_packs"]["5min"]["df"],
                                  source_close_times=source_close_times, settings=settings)
```

### README_qss_c2a_lab_adapter.md

```markdown
# C2a research adapter

## What this adds

The adapter connects the local Python execution reference to a reconstructed 1-hour C2a signal and 5-minute price history. It produces a row for each visible qualifying signal, including signals the model skipped. The existing repository lab and TradingView scripts remain unchanged. This is a research draft. It has not been run, compiled or compared with TradingView.

The beginner-facing goal is to make a chart explain what a setup means, when a limit is waiting, what would end it, and whether a displayed event is simulated. This adapter helps the research side investigate those states. A matching ledger would help explain differences between the chart and the lab before anyone relies on the displayed outcome counts.

## Files and inputs

Keep `qss_c2a_lab_adapter.py` beside `qss_execution_reference.py`. The adapter uses pandas. The original lab can continue using its own detector and resolver independently.

`simulate_c2a_reference` accepts two pandas DataFrames. Both need a unique, increasing, timezone-aware index containing bar opening times. The hourly frame needs `open`, `high`, `low`, `close`, and `volume`. The five-minute frame needs the four price columns. Supply standard candles for the same symbol, feed, session and adjustment policy. Smoothed chart prices would change the calculations. Supply complete source candles only. A missing or unusable current volume blocks signals by default.

By default, a source candle closes one hour after its opening timestamp. For shortened sessions, supply `source_close_times` in the same order as the hourly rows. Each timestamp must be timezone-aware. The function rejects overlapping source candles. The existing lab resamples five-minute candles into left-labeled hourly bars. A broker's native hourly series can differ from that resampling, especially around session boundaries or missing bars.

The adapter can also accept the dictionary returned by the existing lab's `prepare_market_phase6` through `simulate_prepared_market`. It reads `tf_packs['1h']['df']` and `tf_packs['5min']['df']`. It deliberately reconstructs the source signals instead of consuming `parents_1h`. This makes the signal calculation available for inspection and keeps the original experiment intact. It does not automatically run the lab or open any files.

## How the source signal is formed

At each completed hourly candle, the adapter compares its low with the high two candles earlier for a bullish gap. For a bearish gap it compares the low two candles earlier with the current high. The middle candle must close in the corresponding direction. By default the gap must be at least 0.30 times the hourly average true range. The range average starts with the mean of the first full window and then uses Wilder's smoothing over 14 bars.

The volume check uses a 20-observation average including the current candle. The larger of the current and previous relative-volume values must reach 1.50. The current volume and its average must also be usable. The settings expose the chart draft's volume and signal choices. Disabling the volume check or changing its settings creates a different experiment.

For a bullish gap the stop anchor is the middle candle's low minus 0.20 hourly ATR. The bearish version uses its high plus that buffer. The source close caps the planned limit on the appropriate side. The entry-depth setting can move the limit into the gap. The stop distance is clamped between 0.50 and 2.50 hourly ATR by default. The primary target is 2.50 times that planned distance. The plan is fixed when the setup is armed.

## When an event can happen

The source candle becomes visible when its supplied close time is at or before the opening time of a chart candle. The chart candle that first observes the new source is the arm candle. Its price range cannot fill the new setup. The first visible source value is treated as initialization, so it does not produce an arm event. If several source candles close between chart candles, only the latest visible one is considered.

On later chart candles the adjacent execution reference models the assumed path through the open, extremes and close. A marketable submission is assumed to fill at the next open. A limit reached within the assumed path fills at the limit. A gap through an active stop or target is modeled at the open. A tie between the open's distances to the two extremes uses the adverse extreme first and is counted for review. These are explicit assumptions. Actual tick order and liquidity cannot be recovered from a candle.

An unfilled setup can be invalidated or expire. Waiting is counted when a new source candle becomes visible, including source candles without a qualifying signal. A fill is processed before end-of-bar cancellation. An open position cannot be replaced. A pending setup is ignored by default when a new signal arrives, or can be replaced through the setting. A new signal on a modeled trade's exit candle is skipped.

## Reading the receipt table

Each row identifies the source opening and closing times, the chart bar that observed it, direction and final known status. A pending or open status at the end of the data remains unresolved. Skipped, replaced, expired and invalidated rows are useful for measuring how often a candidate never became a modeled trade.

For an armed setup, `planned_entry`, `stop` and `target` are the fixed levels. `fill_bar` and `fill_price` record a modeled fill when one occurs. `end_bar` and `exit_price` identify an exit or the end of a waiting setup. Bar timestamps identify the bar opening, not an exact intrabar execution time. `equal_distance_bars` counts flagged bars while the model was active.

`gross_planned_r` divides the signed price change from modeled fill to modeled exit by the original planned entry-to-stop distance. A gap can make the actual fill-to-stop distance differ. No commission, spread, slippage, quantity, margin, currency conversion or financing is included. The column is not net profit and should not be treated as account return.

## Differences to investigate

The existing lab's `parents_1h` comes from `detect_smc_signals`. Its detector starts after a 120-bar warmup, omits the final two bars and uses the lab's own range-average initialization and price floor. The lab calculates that floor from the median close of the supplied series. Because the median can include later bars, this is a potential source of future-data dependence. Its effect on historical signals has not been measured. This adapter uses a per-bar price floor and a seeded Wilder average. Even when the gap and direction formulas agree, the resulting signal lists may differ.

The older passive lab branch can re-anchor the stop distance at the modeled fill and uses its existing trade resolver. The reference fixes the bracket on the arm bar and follows the documented price path. Its single active setup also differs from experiments that allow overlapping trades. Do not combine these outputs with historical lab statistics without identifying the model used.

The chart requests completed higher-timeframe values. Session calendars, the amount of earlier history, bar aggregation, feed volume and the chart's available data can affect the comparison. A close-time mapping alone does not establish exact TradingView parity. The adapter also does not model broker order rejection, position sizing, partial exits or reclaim entries.

## Recommended review sequence

1. Choose one symbol and feed, record the session and use standard 5-minute candles with a 1-hour source. Record all input settings and the source revisions.
2. Compare hourly OHLCV and source timestamps. Then compare gap, ATR, relative volume and the first observed qualifying signal. Investigate mismatches before comparing trades.
3. Compare planned levels, arm and fill bars, fill and exit prices, cancellation, expiry and overlap decisions. Review opening gaps, marketable submissions, same-bar fills and exits, and equal-distance candles separately.
4. Record any differences in strategy sizing, margin and costs outside this adapter. Review the Strategy Tester properties used for any comparison. Use an untouched period and realistic costs for a later performance evaluation.
5. Have a novice explain a waiting setup, an invalidated setup and a modeled exit in their own words. If they confuse a planned level with an executed order, revise the wording and visual hierarchy before release.

TradingView explains its [higher-timeframe data behavior](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) and [broker emulator assumptions](https://www.tradingview.com/pine-script-docs/concepts/strategies/). Its [table documentation](https://www.tradingview.com/pine-script-docs/visuals/tables/) describes fixed-position displays and tooltips that can support a guided panel. The SEC's [order types guide](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders) explains why stop prices and execution prices can differ.

## Status and next decision

The draft has not been executed or compared with chart data. No performance result follows from it. The next useful decision is whether the chart reference or the existing lab should be the canonical model after a documented event-by-event comparison. Keep the beginner panel educational until that comparison and a usability review are complete.
```

## C2a first-chart lesson and learning research · 2026-12-18

The existing first-chart lesson covers zone retests. A separate local C2a lesson now illustrates the proposed execution reference using fictional one-hour and five-minute candles. It covers source checks, waiting, modeled fill, cancellation, a gap beyond the stop, and long/short examples. It sends no orders or alerts. The current repository Pine can differ from the proposed reference. The lesson has not been browser-reviewed or evaluated with participants.

Two TradingView tutorials were reviewed from English auto-generated captions through Firecrawl. [Chart types](https://www.youtube.com/watch?v=I8dZ7YwD9to) demonstrates candle anatomy. [Bar Replay](https://www.youtube.com/watch?v=_Lgh-5kD7tw) demonstrates predeclared practice conditions and later revises a rule after a loss. That revision is a new hypothesis. The [FCA trading-app experiment](https://www.fca.org.uk/publications/fca-research/research-note-digital-engagement-practices-trading-apps-experiment) supports caution about engagement incentives. A [financial education RCT](https://doi.org/10.1016/j.jce.2024.08.001) supports investigating active learning, with limits on transfer to trading. No new strategy performance was measured.

The next evidence gates remain TradingView compile and visual review, chart/strategy/lab event reconciliation, an uncoached novice walkthrough and independent evaluation of frozen rules. The lesson cannot establish any of these. Local files are in the projectless chat's outputs directory. The drafts below allow reconstruction in another chat.

### qss_c2a_first_chart_lesson.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS | Learn the C2a chart</title>
<style>
:root{color-scheme:dark;--bg:#101722;--card:#192435;--line:#43566d;--ink:#f1f5fa;--muted:#bbccdb;--blue:#95caff;--gold:#ffd580;--up:#6de0b0;--down:#ff9da7;--focus:#a3d1ff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,-apple-system,sans-serif}main{max-width:1080px;margin:auto;padding:28px 20px 50px}
h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(32px,5vw,48px);line-height:1.1;letter-spacing:-.035em}h2{font-size:clamp(23px,3vw,32px);line-height:1.2}h3{font-size:19px}
.eyebrow{color:var(--blue);font-size:13px;letter-spacing:.09em;text-transform:uppercase;font-weight:700}.muted,small,caption{color:var(--muted)}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;margin-top:18px}.notice{border-left:4px solid var(--gold);padding:10px 14px;background:#28271f;margin:16px 0}
.layout{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(245px,1fr);gap:20px;align-items:start}.chart{width:100%;height:auto;display:block;background:#111b28;border:1px solid var(--line);border-radius:10px}
label,legend{font-weight:650}select,button{font:inherit;color:var(--ink);background:#26364a;border:1px solid #70849b;border-radius:9px;padding:10px 14px}select{max-width:100%}button{cursor:pointer}button:disabled{opacity:.48;cursor:default}button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--focus);outline-offset:3px}
.primary{background:#a5d1ff;color:#101722;font-weight:700}.controls{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:16px}.controls span{flex:1;text-align:center}
.status{display:inline-block;border:1px solid var(--line);border-radius:20px;padding:3px 10px;color:var(--gold);font-weight:700;font-size:14px;margin:0 0 10px}
.facts{padding:12px;background:#111b28;border-radius:10px;margin:12px 0}.facts p:last-child{margin-bottom:0}.facts strong{color:var(--blue)}
fieldset{border:1px solid var(--line);border-radius:10px;padding:12px;margin:14px 0}legend{padding:0 5px}.choice{display:flex;gap:9px;align-items:baseline;font-weight:500;padding:7px 2px}.feedback{min-height:2em;color:var(--muted);margin-top:9px}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:14px}caption{text-align:left;padding:7px 0}th,td{text-align:left;padding:5px 7px;border-bottom:1px solid var(--line)}th{color:var(--muted)}.tablewrap{overflow:auto}.legend{display:flex;flex-wrap:wrap;gap:12px;font-size:14px;color:var(--muted);margin:8px 0}.swatch{display:inline-block;width:12px;height:12px;margin-right:5px;border-radius:2px}
details{margin-top:14px}summary{cursor:pointer;color:var(--blue);font-weight:650}li{margin-bottom:6px}a{color:var(--blue)}
@media(max-width:760px){.layout{grid-template-columns:1fr}main{padding:16px 10px 35px}.card{padding:14px}}
</style>
</head>
<body>
<main>
<header>
<p class="eyebrow">QSS chart practice</p>
<h1>Learn the C2a chart</h1>
<p class="muted">Read a higher-timeframe setup and follow its possible outcomes one closed candle at a time.</p>
<p class="notice"><strong>Fictional, order-free practice.</strong> This lesson illustrates the proposed C2a execution reference. It sends no orders or alerts, and it does not establish a profitable strategy. The current TradingView scripts can behave differently.</p>
</header>
<section class="card">
<label for="scenario">Choose a practice case</label><br>
<select id="scenario">
<option value="long">Long setup, modeled target</option>
<option value="volume">Gap found, volume check fails</option>
<option value="missing">Gap found, current volume unavailable</option>
<option value="small">Gap below the minimum</option>
<option value="cancel">Waiting setup is cancelled</option>
<option value="gap">Open setup gaps beyond its stop</option>
<option value="short">Short setup, modeled target</option>
</select>
<p class="muted"><small>Changing the case restarts the lesson. All prices and volume readings are invented.</small></p>
</section>
<section class="card" aria-labelledby="stage-title">
<p class="eyebrow" id="progress"></p>
<h2 id="stage-title" tabindex="-1"></h2>
<div class="layout">
<div>
<svg id="chart" class="chart" viewBox="0 0 660 315" role="img" aria-label="Illustrative price candles"></svg>
<div class="legend"><span><i class="swatch" style="background:var(--up)"></i>Close above open</span><span><i class="swatch" style="background:var(--down)"></i>Close below open</span><span><i class="swatch" style="background:var(--gold)"></i>Gap band when shown</span></div>
<div class="tablewrap">
<table><caption id="caption">Visible candle prices</caption><thead><tr><th scope="col">Bar</th><th scope="col">Open</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Close</th></tr></thead><tbody id="prices"></tbody></table>
</div>
</div>
<div>
<span class="status" id="status"></span>
<p id="explain"></p>
<div class="facts" id="facts"></div>
<fieldset id="question-box">
<legend id="question"></legend>
<div id="choices"></div>
<button id="check" type="button">Check answer</button>
<p class="feedback" id="feedback" role="status" aria-live="polite"></p>
</fieldset>
</div>
</div>
<div class="controls">
<button id="back" type="button">Previous</button>
<span class="muted" id="count"></span>
<button class="primary" id="next" type="button">Next step</button>
<button id="restart" type="button">Restart</button>
</div>
</section>
<section class="card">
<h2>Words used in this lesson</h2>
<details><summary>Price candles and timeframes</summary><p>A candle records the first, highest, lowest and last prices in an interval. A 1-hour candle summarizes one hour. A 5-minute candle summarizes five minutes. A candle does not reveal the complete order of price moves inside it.</p></details>
<details><summary>Gap, ATR and relative volume</summary><p>This model looks for a three-candle price gap with a direction-matching middle candle. ATR is an average of recent true ranges. Relative volume compares volume with its recent average. The example uses a gap of at least 0.30 ATR and requires the larger of current and previous relative volume to reach 1.50.</p></details>
<details><summary>Planned entry, stop, target and R</summary><p>The planned entry is a proposed limit price. The stop and target are planned exit levels. One R is the planned entry-to-stop distance. A target of 2.5R is 2.5 times that distance. Real fills and losses can differ, and costs reduce returns.</p></details>
<details><summary>Model events and real orders</summary><p>A model marker describes an assumption about a historical or simulated price path. It does not confirm a broker order. A stop can execute at a different price, and a limit might never fill. TradingView Bar Replay and live-data Paper Trading are separate workflows.</p></details>
<p class="muted">More reading on <a href="https://www.tradingview.com/pine-script-docs/concepts/strategies/">TradingView's broker emulator</a> and <a href="https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders">order types from Investor.gov</a>.</p>
</section>
</main>
<script>
const el=id=>document.getElementById(id);
const base=[
 {o:97,h:100,l:96,c:99},
 {o:99,h:105,l:98,c:104},
 {o:105,h:108,l:103,c:107}
];
const arm={o:107,h:108,l:104,c:106};
const wait={o:106,h:107,l:105,c:106};
const fill={o:106,h:107,l:102,c:104};
const bridge={o:104,h:112,l:103,c:110};
const win={o:110,h:119,l:109,c:117};
const gapExit={o:94,h:96,l:92,c:95};
const cancel={o:106,h:133,l:105,c:125};
const mirror=b=>({o:210-b.o,h:210-b.l,l:210-b.h,c:210-b.c});
const fmt=x=>Number(x.toFixed(2)).toString();
let stage=0,accepted=false;
function caseData(){
 const id=el('scenario').value, short=id==='short',side=short?-1:1;
 let source=base.map(b=>({...b}));
 if(id==='small')source[2].l=100.8;
 let chart=id==='cancel'?[arm,wait,cancel]:id==='gap'?[arm,wait,fill,gapExit]:[arm,wait,fill,bridge,win];
 if(short){source=source.map(mirror);chart=chart.map(mirror);}
 const atr=5,usable=id!=='missing',now=usable?1.1:null,prev=id==='volume'?1.2:1.7;
 const gap=side===1?source[2].l-source[0].h:source[0].l-source[2].h;
 const direction=side*(source[1].c-source[1].o)>0;
 const gapPass=gap>=.30*atr&&direction,volPass=usable&&Math.max(now,prev)>=1.5;
 const top=side===1?source[2].l:source[0].l;
 const bottom=side===1?source[0].h:source[2].h;
 const anchor=side===1?source[1].l-.2*atr:source[1].h+.2*atr;
 const entry=side===1?Math.min(top,source[2].c):Math.max(bottom,source[2].c);
 const risk=Math.max(.5*atr,Math.min(2.5*atr,side*(entry-anchor)));
 const stop=entry-side*risk,target=entry+side*2.5*risk;
 const ref=Math.max(.6*atr,Math.min(2.8*atr,side*(source[2].c-anchor)));
 const invalidTarget=source[2].c+side*2.5*ref;
 return {id,short,side,source,chart,atr,now,prev,usable,gap,direction,gapPass,volPass,top,bottom,anchor,entry,risk,stop,target,invalidTarget};
}
function lessons(d){
 const side=d.short?'short':'long';
 const s=[
  {title:'Read one candle',status:'Chart basics',tf:'source',n:1,
   text:'Time runs left to right and price runs vertically. This is the first of three one-hour candles. Its body runs from the open to the close. The thin lines reach the high and low.',
   facts:['Open '+fmt(d.source[0].o)+' · Close '+fmt(d.source[0].c),'High '+fmt(d.source[0].h)+' · Low '+fmt(d.source[0].l)],
   q:'Which number is the first price in this hour?',answers:[fmt(d.source[0].o)+' — open',fmt(d.source[0].h)+' — high',fmt(d.source[0].c)+' — close'],correct:0,why:'The open is the first price in the interval.'},
  {title:'Check the three-candle gap',status:d.gapPass?'Gap check passes':'No setup',tf:'source',n:3,band:true,
   text:'The study compares the first and third candles and checks the direction of the middle candle. Here the assumed one-hour ATR is 5. The minimum gap is 0.30 × 5 = 1.5.',
   facts:['Measured gap '+fmt(d.gap)+' · Minimum 1.5','Middle candle direction '+(d.direction?'matches':'does not match')],
   q:'Does this example pass the gap and direction check?',answers:['Yes, the gap reaches the minimum and direction matches','No, at least one condition fails'],correct:d.gapPass?0:1,why:d.gapPass?'The gap is at least 1.5 and the middle candle matches.':'The gap is below the required 1.5, so the study does not arm a setup.'}
 ];
 if(!d.gapPass){s.push({title:'Review the no-setup result',status:'No setup',tf:'source',n:3,band:true,text:'A visible price gap can be too small for the study. There is no pending entry in this example. Wait for a new completed source candle.',facts:['No entry, stop or target was armed.'],final:true});return s;}
 s.push({title:'Check relative volume',status:d.volPass?'Source checks pass':'No setup',tf:'source',n:3,band:true,
  text:'Relative volume compares a candle’s volume with its recent average. This example requires usable current volume and uses the larger of the current and previous readings.',
  facts:d.usable?['Current '+fmt(d.now)+' · Previous '+fmt(d.prev),'Maximum '+fmt(Math.max(d.now,d.prev))+' · Required 1.50']:['Current unavailable · Previous '+fmt(d.prev),'The default requires usable current volume.'],
  q:'Does the volume check pass?',answers:['Yes, the required checks pass','No, the required checks do not pass'],correct:d.volPass?0:1,
  why:d.volPass?'The previous reading is 1.70, so the maximum passes.':d.usable?'The largest reading is 1.20. The source does not qualify.':'The current volume is unusable. The previous reading alone cannot pass the default gate.'});
 if(!d.volPass){s.push({title:'Review the no-setup result',status:'No setup',tf:'source',n:3,band:true,text:'The price pattern passed, but the volume requirement did not. No setup is armed. A quiet chart can be the correct model state.',facts:['Gap passes · Volume fails'],final:true});return s;}
 s.push({title:'Read the first five-minute bar',status:'Setup armed after close',tf:'chart',n:1,levels:true,
  text:'The completed hourly source passes both checks. The first five-minute bar that sees it closes and arms a '+side+' setup. This arm bar cannot fill the new limit.',
  facts:['Structural anchor '+fmt(d.anchor)+' · Hourly ATR '+fmt(d.atr),'Planned entry '+fmt(d.entry)+' · Stop '+fmt(d.stop),'Target '+fmt(d.target)+' · Planned distance '+fmt(d.risk)+' = 1R'],
  q:'Did the arm bar fill the new order?',answers:['Yes, any price on it can fill','No, the order becomes eligible on a later bar'],correct:1,why:'The reference arms at the close. The arm bar’s earlier prices cannot fill it.'});
 s.push({title:'Watch the pending limit',status:'Waiting',tf:'chart',n:2,levels:true,
  text:'The next candle stays away from the planned entry. A setup can wait without becoming a position. The reference can also cancel or expire an unfilled setup.',
  facts:['Entry '+fmt(d.entry)+' · Candle range '+fmt(d.chart[1].l)+'–'+fmt(d.chart[1].h),'Cancellation level '+fmt(d.invalidTarget)+' on the favorable side'],
  q:'What is the current model state?',answers:['A position is open','A limit is still waiting'],correct:1,why:'The candle did not reach the limit, so no fill is modeled.'});
 if(d.id==='cancel'){
  s.push({title:'The waiting setup ends',status:'Cancelled before fill',tf:'chart',n:3,levels:true,
   text:'The candle reaches the cancellation level without reaching the entry. At the close, the reference ends the waiting setup.',
   facts:['Cancellation level '+fmt(d.invalidTarget)+' · Entry '+fmt(d.entry),'No modeled fill or trade return'],
   q:'What did the model record?',answers:['A cancelled setup with no fill','A winning trade'],correct:0,why:'The entry was never reached. A cancelled setup is not a winning trade.'});
 }else{
  s.push({title:'A later bar reaches the limit',status:'Modeled fill',tf:'chart',n:3,levels:true,
   text:'This bar reaches the planned limit. Under the reference’s assumed price path, the limit fills at '+fmt(d.entry)+'. A real limit order may not fill at that price or at all.',
   facts:['Modeled fill '+fmt(d.entry)+' · Planned stop '+fmt(d.stop),'The stop and target remain at the levels set when armed.'],
   q:'What does a model fill confirm?',answers:['A broker executed an order','The reference assumed a fill from the candle'],correct:1,why:'The model uses candle prices. It cannot confirm a broker execution.'});
  if(d.id!=='gap'){
   s.push({title:'The position remains open in the model',status:'Modeled position open',tf:'chart',n:4,levels:true,
    text:'The next candle reaches neither the stop nor the target. The model keeps the position open. Its eventual outcome is still unknown.',
    facts:['Stop '+fmt(d.stop)+' · Target '+fmt(d.target),'The displayed levels are planned prices.'],
    q:'Has the target been reached yet?',answers:['Yes','No'],correct:1,why:'This candle has not reached the target.'});
  }
  const gap=d.id==='gap',end=d.chart[d.chart.length-1];
  const exit=gap?end.o:d.target,rr=d.side*(exit-d.entry)/d.risk;
  s.push({title:gap?'A gap crosses the stop':'The modeled target is reached',status:gap?'Modeled stop':'Modeled target',tf:'chart',n:d.chart.length,levels:true,
   text:gap?'The next candle opens beyond the stop. This reference uses the opening price for that gap. A real execution can differ further.':'The later candle reaches the primary target under the assumed price path. The reference closes the modeled position.',
   facts:['Modeled exit '+fmt(exit)+' · Gross result '+fmt(rr)+'R','Costs, sizing, spread and slippage are excluded.'],
   q:gap?'Was the loss limited to exactly 1R?':'What does 2.5R mean here?',
   answers:gap?['Yes, the line guarantees 1R','No, the modeled gap produced a larger loss']:['The gross price gain is 2.5 times planned risk','The strategy wins 2.5 out of 10 trades'],correct:gap?1:0,
   why:gap?'A gap can produce a loss greater than the planned distance.':'R measures the price change relative to planned risk. It is not a win rate.'});
 }
 s.push({title:'Review the complete path',status:'Practice recap',tf:'chart',n:d.chart.length,levels:true,
  text:'You followed a completed hourly source, a five-minute arm bar and the later outcome. The chart illustrates one possible path. It provides no evidence of a trading edge.',
  facts:['Source checks → armed → waiting → '+(d.id==='cancel'?'cancelled':d.id==='gap'?'modeled stop':'modeled target')],final:true});
 return s;
}
function draw(d,s){
 const bars=s.tf==='source'?d.source.slice(0,s.n):d.chart.slice(0,s.n);
 const levels=s.levels?[{v:d.entry,t:'Entry',color:'#95caff'},{v:d.stop,t:'Stop',color:'#ff9da7'},{v:d.target,t:'Target',color:'#6de0b0'}]:[];
 const band=s.band&&d.gap>0;
 const vals=bars.flatMap(b=>[b.h,b.l]).concat(levels.map(x=>x.v));
 if(band)vals.push(d.top,d.bottom);
 let lo=Math.min(...vals),hi=Math.max(...vals);const pad=Math.max((hi-lo)*.12,1);lo-=pad;hi+=pad;
 const left=45,right=530,top=18,bottom=273;
 const y=v=>top+(hi-v)/(hi-lo)*(bottom-top);
 const step=(right-left)/Math.max(5,bars.length),x=i=>left+step*(i+.5);
 let svg='';
 for(let j=0;j<=5;j++){const v=lo+(hi-lo)*j/5,yy=y(v);svg+='<line x1="'+left+'" x2="'+right+'" y1="'+yy+'" y2="'+yy+'" stroke="#34465b"/><text x="39" y="'+(yy+4)+'" text-anchor="end" fill="#bbccdb" font-size="12">'+fmt(v)+'</text>';}
 if(band){svg+='<rect x="'+left+'" y="'+y(d.top)+'" width="'+(right-left)+'" height="'+(y(d.bottom)-y(d.top))+'" fill="#ffd580" opacity=".24"/>';}
 for(const a of levels){svg+='<line x1="'+left+'" x2="'+right+'" y1="'+y(a.v)+'" y2="'+y(a.v)+'" stroke="'+a.color+'" stroke-dasharray="5 4"/><text x="538" y="'+(y(a.v)+4)+'" fill="'+a.color+'" font-size="13">'+a.t+' '+fmt(a.v)+'</text>';}
 bars.forEach((b,i)=>{const xx=x(i),color=b.c>=b.o?'#6de0b0':'#ff9da7';svg+='<line x1="'+xx+'" x2="'+xx+'" y1="'+y(b.h)+'" y2="'+y(b.l)+'" stroke="'+color+'" stroke-width="2"/><rect x="'+(xx-13)+'" y="'+Math.min(y(b.o),y(b.c))+'" width="26" height="'+Math.max(2,Math.abs(y(b.o)-y(b.c)))+'" fill="'+color+'"/><text x="'+xx+'" y="295" text-anchor="middle" fill="#bbccdb" font-size="13">'+(i+1)+'</text>';});
 el('chart').innerHTML=svg;el('chart').setAttribute('aria-label',(s.tf==='source'?'One-hour':'Five-minute')+' fictional candles, '+bars.length+' visible. Prices are in the table below.');
 el('caption').textContent=(s.tf==='source'?'One-hour':'Five-minute')+' candle prices';
 el('prices').innerHTML=bars.map((b,i)=>'<tr><th scope="row">'+(i+1)+'</th><td>'+fmt(b.o)+'</td><td>'+fmt(b.h)+'</td><td>'+fmt(b.l)+'</td><td>'+fmt(b.c)+'</td></tr>').join('');
}
function render(){
 const d=caseData(),steps=lessons(d),s=steps[stage];accepted=false;
 el('progress').textContent='Practice step '+(stage+1)+' of '+steps.length;
 el('stage-title').textContent=s.title;el('status').textContent=s.status;el('explain').textContent=s.text;
 el('facts').replaceChildren();
 for(const f of s.facts){const p=document.createElement('p');p.textContent=f;el('facts').appendChild(p);}
 el('question-box').hidden=!!s.final;el('feedback').textContent='';el('check').disabled=false;
 el('question').textContent=s.q||'';el('choices').replaceChildren();
 if(!s.final){s.answers.forEach((answer,i)=>{const label=document.createElement('label');label.className='choice';const input=document.createElement('input');input.type='radio';input.name='answer';input.value=String(i);label.append(input,document.createTextNode(answer));el('choices').appendChild(label);});}
 draw(d,s);el('back').disabled=stage===0;el('next').disabled=!s.final;el('next').textContent=s.final?'Finished':'Next step';el('count').textContent=(stage+1)+' / '+steps.length;
 if(s.final)el('next').disabled=true;
}
el('check').addEventListener('click',()=>{
 const chosen=document.querySelector('input[name="answer"]:checked');
 if(!chosen){el('feedback').textContent='Choose an answer first.';return;}
 const s=lessons(caseData())[stage];accepted=Number(chosen.value)===s.correct;
 el('feedback').textContent=(accepted?'Correct. ':'Review this step. ')+s.why;
 el('next').disabled=!accepted;
});
el('choices').addEventListener('change',()=>{accepted=false;el('next').disabled=true;el('feedback').textContent='';});
el('next').addEventListener('click',()=>{const steps=lessons(caseData());if(accepted&&stage<steps.length-1){stage++;render();el('stage-title').focus();}});
el('back').addEventListener('click',()=>{if(stage>0){stage--;render();}});
el('restart').addEventListener('click',()=>{stage=0;render();});
el('scenario').addEventListener('change',()=>{stage=0;render();});
render();
</script>
</body>
</html>
```

### README_qss_novice_research.md

```markdown
# QSS beginner learning and decision research

## Finding

The most useful next product improvement is a first-use path for the actual C2a chart study. The existing zone-retest lesson teaches a different setup. A new user needs to understand the price chart, the hourly source, the five-minute waiting state and the difference between a planned level and a real execution. A chart can correctly show no setup. More signals and more trading activity are poor measures of learning.

The separate [C2a practice lesson](qss_c2a_first_chart_lesson.html) illustrates that path with invented candles. It includes long and short target examples, a failed gap check, low or unavailable volume, cancellation before fill, and a gap beyond a planned stop. It is an educational reference, not a replica of the current repository script or a performance demonstration.

## What was reviewed

This pass is a focused addition to the existing QSS research, not a complete survey of YouTube. Public English auto-generated captions were reviewed through Firecrawl on 2026-12-18. Captions can misrecognize words. No video or audio was downloaded.

- TradingView, [How to Choose a Chart Type: Tutorial for Beginners](https://www.youtube.com/watch?v=I8dZ7YwD9to), published October 2026. Around 1:31–2:23 the presenter identifies open, high, low and close on a candle and describes what a wick shows. The lesson separates line, candle, bar and Renko views. QSS can show the same candle both visually and in a price table, then explain the timeframe before asking about a setup. A wick alone does not reveal the order of all intrabar moves.
- TradingView, [Bar Replay Trading for Pros: Tutorial](https://www.youtube.com/watch?v=_Lgh-5kD7tw), published February 2024. The presenter shows replay controls, speed and an example with practice orders. Around 7:43–8:05 the presenter describes setting conditions before advancing. Around 11:28–12:50 a stopped trade and missed move lead to a revised idea. Around 16:26–17:38 the presenter discusses session results and payoff size. That is a useful learning demonstration. Changing a rule after seeing its outcome creates a new hypothesis and does not validate it. The present QSS lesson remains order-free.
- The [FCA trading-app experiment](https://www.fca.org.uk/publications/fca-research/research-note-digital-engagement-practices-trading-apps-experiment) tested flashing prices, push notifications, leaderboards, and points/prize draws with over 9,000 consumers. The regulator reports that digital engagement practices can change trading frequency and investment risk, with some evidence of larger effects in lower-literacy groups. This supports caution about engagement incentives. It does not establish how QSS users would respond. Avoid trade-count streaks, leaderboards, urgency and celebratory profit effects in the learning path.
- [Cannistrà and colleagues, Journal of Comparative Economics](https://doi.org/10.1016/j.jce.2024.08.001) report a randomized study of a game-based financial education course involving 2,220 students in four countries and a 0.313-standard-deviation gain in measured financial literacy. This is evidence for one educational intervention in students. It does not show that a trading game improves trading outcomes. QSS can use active questions and feedback without rewarding risk-taking.

## What the current project already provides

The repository has a short first-session guide, a fuller reference, a dashboard with state and gate explanations, a separate strategy simulation and a novice validation plan. The current Pine source distinguishes model setup and fill alerts from broker orders. These are source-level features. The current script's compilation, visual behavior, event parity and novice comprehension remain unverified.

The proposed execution reference and the repository's current script may differ on price-event ordering and fill assumptions. The practice lesson explicitly uses the proposed reference. A learner should be told which version they are viewing before comparing the lesson with a TradingView chart.

## Priority gaps and proposed decisions

| Priority | Gap | Action and evidence needed |
| --- | --- | --- |
| 1 | Chart literacy before the first signal | Show price and time axes, one candle's four prices and the 1-hour versus 5-minute distinction. Ask a neutral question before revealing the next candle. Observe whether an actual beginner can explain it. |
| 2 | No setup can be hard to interpret | Show the specific failed gate with the latest completed source values, including missing volume. Ask what would need to change. Verify the displayed explanation against the actual script and chart. |
| 3 | Planned prices can look like fills | Label armed, waiting, modeled fill, cancellation and modeled exit separately. Demonstrate a gap beyond the stop and a limit that never fills. Compare the script, strategy and lab event by event on the same data. |
| 4 | Performance can look more certain than it is | Show sample size, losses, costs, drawdown, the test period and assumptions. Keep historical, untouched evaluation and forward results separate. Record all candidate searches. |
| 5 | Practice can accidentally encourage action | Use neutral feedback for correct explanations, including correct decisions to wait. Avoid incentives for trade frequency. Observe comprehension and critical misunderstandings in uncoached sessions. |

## How to read the examples

In the long example the first hour's high is 100 and the third hour's low is 103. The gap is 3. With an assumed hourly ATR of 5, the minimum is 1.5. The middle candle closes above its open. The current relative-volume reading is 1.1 and the previous is 1.7, so the maximum passes the default 1.5 threshold when current volume is usable.

The illustrative planned entry is 103, the stop is 97 and the primary target is 118. One planned R is 6 points. A modeled target at 118 is 2.5R before costs. In the gap example, a later bar opens at 94 after the modeled entry. The reference counts a 9-point loss, or 1.5R. Actual execution can differ further. The cancellation example reaches the reference's favorable-side cancellation level without reaching the entry. It produces no modeled trade.

These numbers are fictional. The example assumes a usable ATR and supplied relative-volume readings from earlier history. It does not calculate a market's full indicator history, commissions, position size or broker fills.

## Release and research boundaries

1. Compile and visually review the current Pine drafts in TradingView when authorized. Compare exact feed, session, settings, timestamps and standard candles across the chart, strategy and lab. Keep unexplained differences open.
2. Follow the existing novice validation plan. Ask participants to identify a candle, explain a failed gate, distinguish a modeled fill from an actual order and describe a gap loss. Record prompts, observed errors and whether help was needed. Revise and retest comprehension before describing the product as beginner-ready.
3. Evaluate the frozen strategy separately with realistic costs, uncertainty, search history and an untouched period. The earlier research result does not establish that this indicator revision is profitable. The zone-retest track remains a separate hypothesis.
4. Keep automation outside the present lesson. Any later bot needs its own execution reconciliation, operational controls and authorization.

TradingView documents [historical fill assumptions](https://www.tradingview.com/pine-script-docs/concepts/strategies/). [Investor.gov's order guide](https://www.investor.gov/introduction-investing/investing-basics/how-stock-markets-work/types-orders) explains that stop prices and execution prices can differ. The lesson follows the proposed reference's simplified OHLC assumptions and cannot determine actual liquidity or tick order.

## Status

The lesson is a local draft. Its visual presentation and interactive behavior have not been reviewed in a browser or with participants. No new backtest, TradingView upload, broker action or performance result was produced.
```

## C2a TradingView compile check · 2026-12-18

The user authorized compiling the two current scripts in fresh unsaved editors. `qss_fvg.pine` blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80` and `qss_fvg_strategy.pine` blob `277c32cd74970d82c7b9fb83c813727cefe1919c` both appeared under their source titles after Add to chart. No compiler error was displayed. Both showed the source's bar-0 runtime guard because the temporary chart was 1 hour and the signal setting was also 1 hour. TradingView displayed `Chart timeframe must be lower than the signal timeframe. Default: 5m chart with 1h signal.` The intended 5-minute display, replay, alerts and event parity were not checked. The temporary chart was closed using Close without saving. No script or layout was saved or published, no broker orders were placed, and repository trading scripts were unchanged.

## C2a relative-volume explanation · 2026-12-18

The current indicator's volume ratio includes each source candle in its own moving average. The default takes the higher of the latest and previous ratios. TradingView's support example uses preceding bars instead. The dashboard currently hardcodes 20 bars and does not identify the best-of-two reading. A local display-only patch proposes dynamic length and clearer wording. It has not been applied or compiled. The script and its signal rules are unchanged.

Two additional sources are summarized below. The Bitcoin study reports out-of-sample risk-adjusted outperformance for some rule portfolios, with daily rules more cost-robust. The MNQ preprint reports no family meeting all its criteria in its specific five-minute study. Neither validates or disproves C2a. The interactive example uses fictional volume and does not produce trade signals.

### README_qss_volume_clarity.md

```text
# QSS volume clarity and model evidence

## What was found

The current C2a indicator uses a completed signal-timeframe candle. Its volume calculation divides that candle's volume by a moving average that includes the candle itself. By default it takes the higher of this ratio and the previous candle's ratio. The decision also requires usable current volume when the default missing-volume setting is enabled.

TradingView's support example divides current volume by the average of the preceding 10 bars, excluding the current bar. Its screener also has session and data restrictions. A different number on the same chart can therefore be legitimate. Feed, interval, session, average length, and whether a previous candle is included all matter.

The current dashboard says “20-bar average” even when the user changes the average length. It also presents the effective maximum without saying that the previous candle can be the reason the filter passed. These are communication problems for a beginner. They do not establish that the trading rule is profitable or unprofitable.

## Try the explanation

Open [the interactive volume example](qss_relative_volume_explainer.html) in a browser. Start with the near-threshold example. If the older candles each have volume 100 and the latest has 150, the illustrative C2a current ratio is 150 / 102.5, or about 1.46. A preceding-20-bar comparison is 150 / 100, or 1.50. With the previous-hour spike example, the effective C2a value can pass even when the latest ratio is below the threshold. These are made-up volumes and the price-gap condition is not evaluated.

## Proposed display-only correction

[The draft patch](qss_fvg_rvol_clarity.patch) is based on indicator blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`. It labels the effective value as “Best of last 2” or “Latest,” uses the configured average length, and marks the filter as off when disabled. It does not change the signal calculation, order model, strategy file, or research defaults.

The patch is a local proposal and has not been compiled or applied to the repository. It does not yet show both individual ratios or the source candle time. Those would require additional values in the higher-timeframe request and a separate review. A useful follow-up would show the latest ratio, previous ratio, which one passed, and the completed source time together.

## Two research examples

Deprez and Frömmel studied 75,360 technical rules across six families and daily, 60-, 30-, and 10-minute Bitstamp BTC-USD data from 2012–2022. They accounted for fees and spreads, addressed multiple testing, and examined out-of-sample portfolios. Some rule combinations outperformed buy-and-hold, particularly on risk-adjusted measures. Daily rules were more robust to cost increases. Their on-balance volume rules applied moving-average methods to cumulative signed volume. This is a different model from QSS relative volume and does not validate C2a or five-minute trading.

For a concrete teaching example, on a chosen closed candle, add its volume to a running total if the close rose and subtract it if the close fell. Compare moving averages of that total. A candidate rule could enter long after the short average crosses above the long average and exit after it crosses below, using the next available execution price and costs. This is an illustrative candidate. The example is not a replication of a winning rule from the paper and has no measured QSS performance.

Mesfin's 2026 preprint examined 14 intraday signal families on 947 days of five-minute Micro E-mini Nasdaq-100 futures data. None met all of its stated walk-forward, sample-size, cost, significance, and stability criteria together. It used a fixed two-point round-trip cost and next-bar-open execution. This is one market, data set and cost model. The result does not prove that all intraday approaches fail.

## Direction for QSS

1. Make each check legible. Show the source interval, whether the bar is complete, the actual rule, and the reason it passed or failed.
2. Keep the researched C2a settings intact while explaining them. A different volume definition or an OBV filter is a new hypothesis and needs its own evaluation.
3. Separate setup detection, modeled entry, and broker execution. An indicator cannot confirm a broker fill or a maximum loss.
4. If the user later requests research testing, compare the unchanged baseline with one predeclared change at a time. Include costs, skipped opportunities, separate validation periods and the number of tried variants. Record feed and timing assumptions.
5. Ask a novice to explain the state and next condition in their own words before calling the interface beginner-ready. This comprehension check has not been conducted.

## Sources

- [TradingView relative volume calculation](https://www.tradingview.com/support/solutions/43000635874-how-do-we-calculate-relative-volume-and-relative-volume-at-time/)
- [TradingView on-balance volume calculation](https://www.tradingview.com/support/solutions/43000502593-on-balance-volume-obv/)
- [Deprez and Frömmel, full paper](https://backoffice.biblio.ugent.be/download/01HY3C3S169G1N6QNYR55NZMFB/01HY60XZGZYHNQ6188MSVJT0SG)
- [Mesfin, 2026 preprint](https://arxiv.org/abs/2605.04004)

No new strategy test, TradingView upload, broker action or performance result was produced for this note.
```

### qss_fvg_rvol_clarity.patch

```text
diff --git a/qss_fvg.pine b/qss_fvg.pine
--- a/qss_fvg.pine
+++ b/qss_fvg.pine
@@ -539,7 +539,7 @@
         if na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
             next_txt := "Waiting for enough confirmed " + f_timeframe_label(signal_tf) + " bars to evaluate the gap and volume."
         else
-            string volume_check_txt = not use_rvol ? "RVOL off" : (not htf_vol_ok ? (fail_closed_vol ? "RVOL unavailable; blocks" : "RVOL unavailable") : ("RVOL " + str.tostring(htf_rvol, "#.##") + "×/" + str.tostring(rvol_thresh, "#.##") + "× " + (htf_rvol >= rvol_thresh ? "pass" : "below min")))
+            string volume_check_txt = not use_rvol ? "RVOL off" : (not htf_vol_ok ? (fail_closed_vol ? "RVOL unavailable; blocks" : "RVOL unavailable") : ((rvol_lookback2 ? "Best of last 2 RVOL " : "Latest RVOL ") + str.tostring(htf_rvol, "#.##") + "×/" + str.tostring(rvol_thresh, "#.##") + "× " + (htf_rvol >= rvol_thresh ? "pass" : "below min")))
             string up_gap_result = htf_bull_gap_atr >= fvg_min_atr ? "pass" : (htf_bull_gap_atr <= 0 ? "no gap" : "below min")
             string down_gap_result = htf_bear_gap_atr >= fvg_min_atr ? "pass" : (htf_bear_gap_atr <= 0 ? "no gap" : "below min")
             next_txt := "Last " + f_timeframe_label(signal_tf) + " checks — Up gap " + str.tostring(htf_bull_gap_atr, "#.##") + "/" + str.tostring(fvg_min_atr, "#.##") + " ATR (" + up_gap_result + "); green middle candle " + (htf_bull_middle_dir ? "yes" : "no") + ". Down gap " + str.tostring(htf_bear_gap_atr, "#.##") + "/" + str.tostring(fvg_min_atr, "#.##") + " ATR (" + down_gap_result + "); red middle candle " + (htf_bear_middle_dir ? "yes" : "no") + ". " + volume_check_txt + "."
@@ -585,8 +585,8 @@
         size_risk_txt := size_risk_txt + (na(quote_to_usd_rate) ? "\nUSD conversion unavailable for " + syminfo.currency + "; size estimate disabled." : "\nSize estimate is unavailable until a setup is active.")
     size_risk_txt := size_risk_txt + (syminfo.currency != "USD" and not na(quote_to_usd_rate) ? "\n" + syminfo.currency + " converted to USD at TradingView's daily rate." : "") + " Verify broker point value, multiplier, and lot rules."
 
-    color vol_bg = not htf_vol_ok ? color.new(color.red, 35) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black)
+    color vol_bg = not use_rvol ? color.new(color.gray, 60) : (not htf_vol_ok ? color.new(color.orange, 35) : (htf_rvol >= rvol_thresh ? color.new(color.green, 55) : color.black))
-    string vol_txt = not htf_vol_ok ? "Unavailable — check the data feed" : (str.tostring(htf_rvol, "#.##") + "× vs 20-bar average" + (use_rvol ? ("; needs " + str.tostring(rvol_thresh, "#.#") + "×") : "; filter off"))
+    string vol_txt = not use_rvol ? "Volume filter off" : (not htf_vol_ok ? (fail_closed_vol ? "Unavailable — blocks new setups" : "Unavailable — filter permits setups") : ((rvol_lookback2 ? "Best of last 2: " : "Latest: ") + str.tostring(htf_rvol, "#.##") + "× vs " + str.tostring(vol_len) + "-bar average (includes each bar); needs " + str.tostring(rvol_thresh, "#.##") + "×"))
     string terms_txt = "FVG = 3-candle gap; RVOL = volume vs average; ATR = recent movement; 1R = entry-to-stop; TP1 = reference, TP2 = main.\nCalculations use standard OHLC, even on Heikin Ashi charts."
 
     table.cell(tab, 0, 0, "QSS FVG • C2a", bgcolor=header_bg, text_color=color.white)
```

### qss_relative_volume_explainer.html

```text
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS relative volume explorer</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101923;color:#e7eef6;font:16px/1.55 system-ui,sans-serif}main{max-width:900px;margin:auto;padding:28px 20px 48px}h1,h2,h3{line-height:1.2}h1{font-size:clamp(1.9rem,5vw,3rem);margin:8px 0}h2{font-size:1.3rem;margin:0 0 12px}p{margin:8px 0 14px}.muted{color:#b7c7d7}.eyebrow{color:#71d4c1;font-weight:700;letter-spacing:.08em;font-size:.8rem;text-transform:uppercase}.card{background:#192634;border:1px solid #344657;border-radius:15px;padding:20px;margin:18px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}label{display:block;font-weight:600}input[type=number]{width:100%;margin-top:5px;background:#101923;color:#fff;border:1px solid #53697e;border-radius:8px;padding:9px;font:inherit}input[type=checkbox]{accent-color:#64cfba;width:18px;height:18px;vertical-align:middle;margin-right:8px}button{background:#263a4e;color:#e7eef6;border:1px solid #58718a;border-radius:8px;padding:8px 12px;font:inherit;cursor:pointer}button:focus-visible,input:focus-visible,a:focus-visible{outline:3px solid #ffcd73;outline-offset:2px}.buttons{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.metric{font-size:2rem;font-weight:750;font-variant-numeric:tabular-nums}.ok{color:#7ee2ca}.warn{color:#ffd184}.bad{color:#ffb0ac}.bar{height:15px;background:#334557;border-radius:8px;overflow:hidden;margin:6px 0 12px}.bar span{display:block;height:100%;background:#64cfba;border-radius:8px}.bar.alt span{background:#8dbafa}.formula{font-family:ui-monospace,monospace;font-size:.9rem;overflow-wrap:anywhere;color:#c4d5e7}a{color:#9fc9ff}.small{font-size:.9rem}ul{padding-left:22px}li{margin:5px 0}
</style>
</head>
<body><main>
<div class="eyebrow">QSS · learning example</div>
<h1>Why does relative volume differ?</h1>
<p class="muted">Explore the volume check used by the current C2a script. These are made-up hourly volumes. The example only explains one check and cannot tell you whether to trade.</p>
<section class="card">
<h2>Set the example</h2>
<p class="small muted">Assume the 19 older hourly bars each have the same volume. Change the previous and latest completed hour to see how the averages move.</p>
<div class="grid">
<label>Older bars, each<input id="base" type="number" min="1" max="1000000" value="100"></label>
<label>Previous hour<input id="prev" type="number" min="1" max="1000000" value="100"></label>
<label>Latest hour<input id="now" type="number" min="1" max="1000000" value="150"></label>
<label>Required multiple<input id="threshold" type="number" min="1" max="20" step="0.1" value="1.5"></label>
</div>
<p><label><input id="either" type="checkbox" checked>Allow the previous hour to satisfy the check</label></p>
<div class="buttons"><button id="boundary">Near threshold</button><button id="prior">Previous hour spikes</button><button id="quiet">Both quiet</button></div>
</section>
<section class="card" aria-live="polite">
<h2>Current C2a calculation</h2>
<div id="qss" class="metric"></div>
<div class="bar"><span id="qbar"></span></div>
<p id="qformula" class="formula"></p>
<p id="priorratio" class="small muted"></p>
<p id="decision" style="font-weight:700"></p>
<p class="small muted">C2a uses a 20-bar average that includes the latest bar. With the previous-hour option on, it checks the larger of the latest and previous ratios. The decision uses unrounded values.</p>
</section>
<section class="card" aria-live="polite">
<h2>TradingView support example</h2>
<div id="tv" class="metric"></div>
<div class="bar alt"><span id="tbar"></span></div>
<p id="tformula" class="formula"></p>
<p id="tvdecision" style="font-weight:700"></p>
<p class="small muted">TradingView’s support example compares the latest volume with the preceding 10 bars. Here we use 20 preceding bars to isolate the effect of including the current bar. The actual screener can also differ by session and timeframe.</p>
</section>
<section class="card">
<h2>What this means on your chart</h2>
<ul><li>A multiple of 1.5 means volume is one and a half times the chosen average.</li><li>The C2a volume check can pass because of the previous completed hour. A pass alone does not mean a price gap was found or an entry occurred.</li><li>The script uses completed signal-timeframe values. Compare the same symbol, feed, timeframe and bar before comparing readings.</li><li>Missing or unusable volume is a separate case. With the default setting, C2a will not arm a new setup when current volume is unusable.</li></ul>
<p class="small muted">This example assumes positive, available volume and a full history. It does not model the complete signal or trading outcomes.</p>
<p class="small"><a href="https://www.tradingview.com/support/solutions/43000635874-how-do-we-calculate-relative-volume-and-relative-volume-at-time/">TradingView’s relative-volume explanation</a></p>
</section>
</main>
<script>
const el=id=>document.getElementById(id);
const fmt=n=>n.toFixed(2);
function value(id,min,max){const x=Number(el(id).value);return Number.isFinite(x)&&x>=min&&x<=max?x:null;}
function update(){
 const b=value('base',1,1000000),p=value('prev',1,1000000),v=value('now',1,1000000),t=value('threshold',1,20);
 if([b,p,v,t].some(x=>x===null)){for(const id of ['qss','tv','qformula','tformula','priorratio','decision','tvdecision'])el(id).textContent='Enter values within the allowed range.';el('qbar').style.width='0';el('tbar').style.width='0';return;}
 const previousMean=(19*b+p)/20,currentMean=(18*b+p+v)/20;
 const latest=v/currentMean,previous=p/previousMean,effective=el('either').checked?Math.max(latest,previous):latest,comparison=v/previousMean;
 el('qss').textContent=fmt(latest)+'× latest';el('tv').textContent=fmt(comparison)+'× latest';
 const scale=Math.max(t,effective,comparison,1)*1.1;
 el('qbar').style.width=100*latest/scale+'%';el('tbar').style.width=100*comparison/scale+'%';
 el('qformula').textContent='Latest '+v+' ÷ inclusive average '+fmt(currentMean)+' = '+fmt(latest)+'×';
 el('priorratio').textContent='Previous hour '+p+' ÷ its inclusive average '+fmt(previousMean)+' = '+fmt(previous)+'×. Effective C2a reading '+fmt(effective)+'×.';
 el('decision').textContent=(effective>=t?'Volume check passes':'Volume check does not pass')+' at '+t+'×.';el('decision').className=effective>=t?'ok':'warn';
 el('tformula').textContent='Latest '+v+' ÷ preceding-20 average '+fmt(previousMean)+' = '+fmt(comparison)+'×';
 el('tvdecision').textContent=(comparison>=t?'Meets':'Below')+' the same '+t+'× threshold.';el('tvdecision').className=comparison>=t?'ok':'warn';
}
function preset(p,v){el('base').value=100;el('prev').value=p;el('now').value=v;el('threshold').value=1.5;el('either').checked=true;update();}
for(const id of ['base','prev','now','threshold','either'])el(id).addEventListener('input',update);
el('boundary').onclick=()=>preset(100,150);el('prior').onclick=()=>preset(180,100);el('quiet').onclick=()=>preset(100,90);update();
</script>
</body></html>
```


## Jooviers Gems five-video review · 2026-12-18

Reviewed the five most recent uploads on the channel's Videos tab using English automatic captions. Shorts and live tabs were excluded. The support/resistance tutorial is directly relevant to the user's zone-retest foundation. It uses discretionary higher-timeframe selection and wick-to-body boundaries, while the current source uses symmetric pivot-ATR bands. The creator's Heikin Ashi and footprint confirmation examples are not equivalent to the current closed-bar rules. Reported returns and firm terms were not independently verified.

The full review and design mapping follow. The local visual lesson uses fictional prices to compare the two zone definitions and show a later retest, cancellation or expiry. The lesson is not a strategy or a trading signal. No repository trading scripts were changed and no new tests or orders were run.

### Jooviers Gems — five-video review and QSS design implications

#### Scope and main finding

The five most recent uploads on the channel's Videos tab were identified on December 18, 2026. Shorts and live-stream tabs were outside this selection. The review used the English auto-generated caption tracks and their timestamps. Captions can mishear numbers and terms. The chart images, order records, and live trade records were not independently inspected. The linked videos are the sources for the creator's statements, not proof of the claimed returns.

The clearest connection to the user's preferred zone-retest foundation is the support/resistance tutorial. The creator describes choosing higher-timeframe areas, drawing boundaries from candle bodies and wicks, and looking for a separate lower-timeframe confirmation. The current QSS zone source uses confirmed pivots with symmetric ATR bands and simple candle-close rules. Those are useful mechanical definitions, but they do not reproduce the creator's discretionary zone selection, wick-to-body boundaries, or footprint interpretation.

The proposed direction is a guided, closed-bar zone study with explicit provenance and reasons for waiting. Keep the existing C2a FVG model separate. A future wick/body or Heikin Ashi variant would be a new research hypothesis.

#### 1. This New Prop Firm Just Changed The Game (No Max Loss Limits)

[Video](https://www.youtube.com/watch?v=Vs36l36Msxg) · Published December 17, 2026 · 2:14

- **0:00–0:55** The video introduces a firm promotion built around the claim that its accounts have no maximum-loss limit. The creator contrasts it with accounts that can be lost after a bad day.
- **0:56–1:49** The creator describes a 90% share, up to five accounts and payout requests after five trading days. These are promotional statements. The review did not verify the firm's current terms, payout record, exclusions or financial condition.
- **1:50–end** The creator directs viewers to a purchase link.

**QSS implication.** This is a promotion with no testable chart-entry model. Do not treat account terms or a payout claim as proof that an indicator works. An educational interface should distinguish a risk budget from a guaranteed loss limit and should never imply that using a particular firm makes a trade safe.

#### 2. How I Made $11,700 On A Brutal Trading Day (Full Breakdown)

[Video](https://www.youtube.com/watch?v=Q95pA1fgae4) · Published December 15, 2026 · 8:14

- **0:00–1:39** The creator describes an initial NQ long idea near a prior London or premarket low, based on an earlier New York reaction. The anticipated move above a high-volume area did not hold.
- **1:40–3:19** After a break below the premarket low, the creator changed to a short idea. ES and YM were also considered. The described sequence is a break below a level, a return to it and a possible continuation downward.
- **3:20–5:25** The creator says footprint activity and negative delta helped confirm the short. The entry was made during a five-minute candle before its close. A finished candle alone cannot establish what the delta looked like at that moment.
- **5:26–6:33** The described stop was above the high-volume area and the full target at a daily support zone. The creator reports roughly $4,500 at risk and about 2.6R on the trade. These figures are self-reported.
- **6:34–end** The creator discusses the value of confirmation and promotes a paid group. The account includes an initial thesis that did not work as expected.

**QSS implication.** A break, retest, confirmation and target are distinct events. Record which one occurred and when. A closed-bar QSS candidate cannot be described as a replica of this intrabar entry. Ordinary OHLCV does not provide the trade-by-trade aggressor information described in a footprint.

#### 3. How To Find Support and Resistance Zones That Actually Work

[Video](https://www.youtube.com/watch?v=giarA_jcHDY) · Published December 11, 2026 · 29:05

- **0:00–2:20** Support and resistance are introduced as areas of prior rejection. The creator argues that a single exact price can miss reactions and that touching a zone alone is insufficient confirmation.
- **2:21–6:12** The creator favors higher-timeframe areas and explains role reversal after a break. One strong departure or several smaller rejections can make an area interesting in the creator's judgment. The claim that higher-timeframe zones are stronger is a hypothesis, not a demonstrated ranking here.
- **6:13–9:44** The tutorial distinguishes rejection from break-and-retest and warns about marking too many minor levels. A band can fail or price can turn before touching it.
- **10:51–13:54** The creator describes looking at 1-hour, 4-hour and daily charts. He uses Heikin Ashi as a visual aid for spotting changes of direction, then switches to regular candles to draw actual price zones.
- **13:55–16:59** For support, the described boundaries run from the lowest wick to the lowest body in the selected area. For resistance, they run from the highest body to the highest wick. The band is extended forward to watch a later reaction. Choosing the relevant candles remains discretionary.
- **17:12–21:50** The creator distinguishes 1-hour, 4-hour and daily zones with different colors. Overlapping zones are treated according to the highest timeframe where the area is visible. A broad daily zone may be refined using a lower timeframe while retaining its daily origin.
- **21:51–26:48** On the five-minute Heikin Ashi chart, the creator looks for a small-bodied doji or a directional candle with a flat side at a zone. A recent swing can inform a stop and an opposite area can inform a target. These shapes are examples of discretionary confirmation, and the transcript does not specify numerical thresholds.
- **26:49–end** The creator recommends repeated historical practice. The examples shown do not establish the frequency of failures, net expectancy, or whether a novice can apply the same selection consistently.

**QSS implication.** Preserve the useful distinction between finding a zone, confirming a reaction and considering a target. The current symmetric ATR band around a confirmed pivot is a different rule from the described wick-to-body band. A source-timeframe label and a confirmation timestamp would help a beginner understand why a zone is visible now. A daily label must not be presented as a proven probability advantage.

#### 4. I made $14,300 in ONE trade (Full Breakdown)

[Video](https://www.youtube.com/watch?v=GXODBtY19Zo) · Published December 7, 2026 · 10:46

- **0:00–2:08** The creator describes a YM short based on a higher-timeframe resistance area and context from NQ and ES. The cross-market directional expectation is discretionary and has not been established as a reliable rule.
- **2:09–4:16** A 1-hour resistance area and a separate 4-hour support possibility frame alternative plans. The creator waits for price to return to resistance after the cash open.
- **4:17–7:37** The described confirmation uses footprint volume and negative delta while the candle is forming. The creator says waiting for the close would have changed the potential reward-to-risk ratio. Intrabar data and entry timing are essential to that comparison.
- **7:38–8:42** The described stop sits beyond a high-volume area. The creator reports a target near a recent low, approximately $5,000 risk and about 2.7R on the trade. The amounts and ratio are unverified and approximate.
- **8:43–end** The creator describes multiple targets and a return toward the stop before the reported full target, then promotes the paid group.

**QSS implication.** A zone study can show alternative long and short scenarios without assuming either will work. A fixed 2R preview and a target at the next confirmed zone are different target policies. Label them separately and keep any cross-market or footprint input optional and unverified until its data source and timing are defined.

#### 5. I Finally Reveal My Most Effective Scalping Strategy

[Video](https://www.youtube.com/watch?v=5P8eKOIB7O8) · Published December 2, 2026 · 20:11

- **0:00–2:34** The creator presents a cash-open breakout idea and a nominal 3-to-1 reward-to-risk ratio. The reported monthly income is a claim without a verified trade ledger.
- **2:35–3:54** The described instrument is YM on a one-minute chart. Before the New York cash open, the creator identifies recent swing highs and lows.
- **3:55–5:21** The description uses stop-entry orders on both sides, with a nominal 20-tick stop and 60-tick target. The caption later says 26 ticks once, so the exact stop setting needs confirmation from the source chart or creator before any replication.
- **5:22–6:49** A side already broken during the preceding minute is considered invalid. Only the opening minute is eligible, and the creator describes a maximum of one trade per day. An untriggered setup is a no-trade day.
- **6:50–12:11** The creator uses a Heikin Ashi view to identify swings, describes preparing both sides, and explains canceling the unused side after a trigger. The chart drawing itself is not an order.
- **12:12–18:35** Several examples include winners, a loss and an explanation of the one-trade limit. A nominal 3R win offsets three 1R losses only before costs and if the assumed fills occur. The theoretical break-even rate is 25% with equal 1R losses and 3R wins, before costs.
- **18:36–end** The creator emphasizes the no-entry case, recommends historical practice and promotes a further video about funding.

**QSS implication.** This is a separate timed breakout hypothesis. It is not a zone retest or C2a signal. A future study would need an explicit exchange time zone with daylight-saving handling, a precise swing rule, an opening-minute eligibility rule, cost and slippage assumptions, and a rule for simultaneous triggers. Ordinary OHLC cannot establish which side triggered first inside one bar.

#### Map the ideas to the current QSS work

| Idea in the videos | Current source or draft | Design decision |
|---|---|---|
| Higher-timeframe zone origin | The original zone module uses one selected source timeframe and the latest high and low pivots | Show source timeframe, pivot time and confirmation time. Consider daily, 4-hour and 1-hour views as separate layers before treating them as a strength ranking. |
| Wick-to-body boundaries | The original source uses a symmetric band around a pivot, sized with pivot-bar ATR | Keep the current rule as the baseline. Define a separate wick-to-body variant using only confirmed standard-price candles. |
| Reject versus break-and-retest | Both exist as separate candidate paths in the zone source | Explain the difference with a frozen band and distinct break and later retest times. Show cancellations, expiry and no-candidate outcomes. |
| Heikin Ashi confirmation | The current zone source uses the chart candle direction and close relative to the band | Treat the creator's visual shapes as a separate hypothesis. If explored, calculate synthetic shapes for confirmation only and keep standard prices for levels and execution assumptions. |
| Footprint confirmation | No equivalent in the source's ordinary OHLC inputs | Do not infer actual bid/ask delta from candle color or volume alone. Show unavailable if suitable data is absent. A closed-bar proxy needs its own label and evaluation. |
| Opposing-zone target | The original source uses a fixed R target from a swing-based stop | Show the fixed-R preview as such. A target based on the next confirmed zone needs a defined selection rule and a separate comparison. |
| Beginner action | The local first-use study has Guided and Full detail views | Keep the guided explanation, add a clear reason when nothing qualifies, and identify the last closed bar. A candidate is a study observation and does not place an order. |

The source reviewed was `zone_retest_module.pine` blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0`. The local `qss_zone_first_use_draft.pine` is a separate unverified study. Its optional older pivots are reference bands from one selected source timeframe. They do not implement the creator's daily/4-hour/1-hour hierarchy.

#### Proposed next design

##### 1. Establish the learning flow

Start with a regular-candle chart and a specific feed. Explain time on the horizontal axis and price on the vertical axis. Show the selected higher timeframe and the lower chart timeframe. A zone is a price range, and a pivot is only available after its right-side confirmation bars close. Display when the pivot occurred and when it became known.

For each closed chart bar, use plain language for one of these states.

1. No confirmed zone yet. Explain that the source needs enough bars.
2. Zone available, no qualifying reaction. Show the band and the missing condition.
3. Break confirmed, waiting for a later retest. Show the frozen band, age in chart bars, expiration and cancellation edge.
4. Candidate observed. Label rejection or break-and-retest, direction and the bar time. Show the illustrative close, stop and target with the definition of one R.
5. Wait ended or conflicting conditions. Explain the reason and keep the last candidate visibly historical.

Keep the guided view short. Put pivot receipts, older reference zones and detailed calculations in a selectable detail view. Use text and line styles alongside colors. A target or stop is a preview and can differ from an actual execution.

##### 2. Define one change at a time

The existing baseline uses a confirmed pivot and a symmetric ATR band. A proposed single-pivot wick/body variant can define support as the pivot low through the lower of the pivot candle's open and close. Resistance can run from the higher of its open and close through its high. This is a mechanical approximation of the tutorial's discretionary multi-candle selection.

Specify how to handle a zero-width wick, missing data, overlapping bands, replacements and source-session boundaries before implementing the variant. A reasonable research choice is to mark a zero-width band as ineligible for candidates and explain why. Do not silently widen it. If multiple candles are used to select the boundary, define that selection separately.

For a possible closed-bar confirmation variant, define a doji using a predeclared body-to-range threshold and a flat-side Heikin Ashi candle using a predeclared wick tolerance. Handle zero-range bars explicitly. These thresholds are proposed design parameters and have not been selected or evaluated. A Heikin Ashi shape is calculated from synthetic prices. Use actual standard-price data for zone boundaries and any modeled execution.

Keep footprint and intrabar entries outside this first implementation. A later version requires data that actually provides the relevant observations and a clear rule for timing and unavailable data.

##### 3. Separate evidence from presentation

First reconcile the existing Pine and research definitions on the same feed, session, timestamps and settings, including pivot availability, band replacement, break, retest, expiry, cancellation and minimum-tick handling. Compare candidates and skipped cases, not just totals. Any replay or code upload requires the user's authorization.

Then observe a first-time chart reader explain an inactive chart, a pending wait, a candidate and an ended wait without coaching. Ask what the preview can and cannot tell them. Record mistakes and assistance required. An interpretation that the study placed an order or guaranteed a loss limit is a critical problem to fix.

Only after the behavior is defined and verified should a separately authorized study compare the frozen baseline and one variant at a time. Record costs, data coverage, search history, untouched evaluation periods, trade count and drawdown. Include nontrades and matched comparison rules. A selected winning example is insufficient to establish an edge.

#### Evidence limits

All five transcripts were English automatic captions retrieved from the channel's Videos tab. The captions contain possible transcription errors and do not reveal all chart details. The source's reported profits, account terms and fills were not independently verified. The review did not run a strategy test, change a trading script, place an order or publish anything.


### Portable visual lesson source

Save the following as `qss_jooviers_zone_learning_demo.html` to open the offline lesson.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS zone boundaries and retest lesson</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101923;color:#e8eff7;font:16px/1.55 system-ui,sans-serif}main{max-width:950px;margin:auto;padding:28px 18px 45px}h1,h2{line-height:1.2}h1{font-size:clamp(1.9rem,5vw,3rem);margin:6px 0}h2{font-size:1.3rem;margin:0 0 10px}.tag{font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;color:#7cdbcb;font-weight:700}.muted{color:#b6c7d8}.card{background:#1a2836;border:1px solid #36495b;border-radius:14px;padding:18px;margin:16px 0}.controls{display:flex;flex-wrap:wrap;gap:12px}label{font-weight:650;display:block;flex:1;min-width:180px}select,button{font:inherit;color:#e8eff7;background:#101923;border:1px solid #5a7084;border-radius:8px;padding:9px 12px}select{display:block;width:100%;margin-top:5px}button{cursor:pointer}button:disabled{opacity:.45;cursor:default}button:focus-visible,select:focus-visible{outline:3px solid #ffcf78;outline-offset:2px}.steps{display:flex;gap:7px;flex-wrap:wrap;margin:12px 0}.steps button[aria-current=step]{border-color:#7cdbcb;color:#7cdbcb;background:#233d42}svg{width:100%;display:block;background:#101923;border-radius:10px}.legend{display:flex;flex-wrap:wrap;gap:12px;font-size:.9rem;color:#becddd;margin-top:9px}.chip{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:5px}.callout{border-left:4px solid #7cdbcb;padding:9px 14px;background:#223942;border-radius:5px}.small{font-size:.9rem}a{color:#a4ceff}
</style>
</head>
<body><main>
<div class="tag">QSS · chart learning</div>
<h1>From a zone to a retest</h1>
<p class="muted">Explore how two ways of drawing the same resistance pivot change the band. All prices are invented. This lesson does not generate signals or orders.</p>
<section class="card">
<h2>Choose the example</h2>
<div class="controls">
<label>Zone boundary<select id="method"><option value="atr">QSS baseline · pivot ± ATR</option><option value="wick">Illustrative wick-to-body</option></select></label>
<label>Source interval<select id="source"><option value="1 hour">1 hour</option><option value="4 hour" selected>4 hours</option><option value="daily">Daily</option></select></label>
<label>Later outcome<select id="outcome"><option value="retest">Retest and close above</option><option value="cancel">Close below the band</option><option value="expire">Wait expires</option></select></label>
</div>
</section>
<section class="card">
<div class="tag">Step through the example</div>
<div class="steps" id="steps">
<button data-step="0">1 · Possible pivot</button><button data-step="1">2 · Confirmed</button><button data-step="2">3 · Break</button><button data-step="3">4 · Later bar</button>
</div>
<div id="narration" class="callout" aria-live="polite"></div>
<p id="band" class="muted"></p>
</section>
<section class="card">
<h2 id="chartTitle">Source candles</h2>
<svg id="chart" viewBox="0 0 720 340" role="img" aria-labelledby="chartLabel chartDesc"><title id="chartLabel">Illustrative candlestick chart</title><desc id="chartDesc">The step explanation and price range describe the displayed candles and zone.</desc></svg>
<div class="legend"><span><i class="chip" style="background:#56c5ad"></i>Close above open</span><span><i class="chip" style="background:#ef827c"></i>Close below open</span><span><i class="chip" style="background:#b69bfa"></i>Zone range</span></div>
<p id="values" class="small muted"></p>
</section>
<section class="card">
<h2>What to notice</h2>
<ul>
<li>Three source bars to the right are required in this example. The pivot is not available when its own candle first appears.</li>
<li>The baseline uses a hypothetical source ATR of 4 and a half-width of 0.20 × ATR. The wick-to-body example uses the pivot candle's high and upper body edge. The tutorial's manual selection can involve several candles.</li>
<li>A break is a close across a stable band edge. A retest is a later candle that touches the frozen band and closes on the breakout side with a directional body. A close beyond the opposite edge cancels the wait.</li>
<li>The source interval label describes where the example pivot came from. The later break and retest use 5-minute standard-price candles. The label does not predict how strong the zone will be.</li>
<li>Jooviers also describes Heikin Ashi shapes and, in trade examples, footprint information. Those observations are outside this example. Synthetic chart prices cannot establish a real fill.</li>
</ul>
<p class="small muted">The QSS source and proposed wick-to-body variant are different definitions. The variant is untested. Read the <a href="https://www.youtube.com/watch?v=giarA_jcHDY">support and resistance tutorial</a> and the accompanying five-video review for context.</p>
</section>
</main>
<script>
const $=id=>document.getElementById(id);
const sourceBars=[
 [100.2,102,99.8,101.1],[101.1,103,100.6,102.2],[102.2,103.5,101.4,102.7],
 [100.8,104,100.2,101.2],[101.2,103.6,100.8,102.5],[102.5,103.2,101.5,102],[102,102.5,100.9,101.6]
];
let step=0;
const fmt=n=>n.toFixed(1);
function draw(bars,lo,hi,showZone,labels){
 const svg=$('chart'), ns='http://www.w3.org/2000/svg';
 const title=svg.querySelector('title').outerHTML,desc=svg.querySelector('desc').outerHTML;
 svg.innerHTML=title+desc;
 const min=98,max=107, left=54,right=690,top=18,bottom=282;
 const y=p=>bottom-(p-min)/(max-min)*(bottom-top);
 function add(tag,attrs,txt){const n=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(txt!==undefined)n.textContent=txt;svg.appendChild(n);return n;}
 for(let p=min;p<=max;p++){add('line',{x1:left,x2:right,y1:y(p),y2:y(p),stroke:'#304253','stroke-width':1});add('text',{x:43,y:y(p)+4,fill:'#aebfce','text-anchor':'end','font-size':12},p);}
 if(showZone){add('rect',{x:left,y:y(hi),width:right-left,height:y(lo)-y(hi),fill:'#a990ee','fill-opacity':.24,stroke:'#c4aaff','stroke-dasharray':'5 4'});}
 const space=(right-left)/Math.max(bars.length,4);
 bars.forEach(([o,h,l,c],i)=>{
  const x=left+space*(i+.5),color=c>=o?'#56c5ad':'#ef827c';
  add('line',{x1:x,x2:x,y1:y(h),y2:y(l),stroke:color,'stroke-width':2});
  add('rect',{x:x-Math.min(17,space*.23),y:Math.min(y(o),y(c)),width:Math.min(34,space*.46),height:Math.max(2,Math.abs(y(o)-y(c))),rx:2,fill:color});
  add('text',{x,y:307,fill:'#c2d0de','text-anchor':'middle','font-size':11},labels[i]??'');
 });
}
function render(){
 const wick=$('method').value==='wick',lo=wick?101.2:103.2,hi=wick?104:104.8;
 const out=$('outcome').value,src=$('source').value;
 document.querySelectorAll('[data-step]').forEach(b=>{if(Number(b.dataset.step)===step)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');});
 let title,description,bars,labels,zone=step>0;
 if(step===0){title=src+' source · possible pivot';bars=sourceBars.slice(0,4);labels=['−3','−2','−1','Pivot?'];description='A high of 104 is visible, but the three right-side source bars have not closed. No confirmed zone is available yet.';}
 if(step===1){title=src+' source · confirmed pivot';bars=sourceBars;labels=['−3','−2','−1','Pivot','+1','+2','+3'];description='The third right-side bar has closed. The pivot can now be confirmed. The zone is available to later chart bars.';}
 if(step===2){title='5-minute chart · break';bars=[[102.1,102.8,101.8,102.5],[103.6,105.6,103.4,105.3]];labels=['Prior close','Break close'];description='The prior close was below the upper edge and the break bar closes above it. A long retest wait can start. The break bar cannot also be its retest.';}
 if(step===3){
  title='5-minute chart · later outcome';
  if(out==='retest'){bars=[[103.6,105.6,103.4,105.3],[104.9,105.8,103.7,105.2]];labels=['Break','Later retest'];description='The later bar overlaps the frozen band and closes above its top and its own open. This is a retest candidate under the example rule.';}
  else if(out==='cancel'){bars=[[103.6,105.6,103.4,105.3],[104.6,104.7,100.5,100.9]];labels=['Break','Cancel close'];description='The later close is below the band bottom. The wait ends. This bar does not qualify as a long retest.';}
  else{bars=[[103.6,105.6,103.4,105.3],[106,106.8,105.2,106.3]];labels=['Break','Age 21'];description='The omitted intervening bars stayed above the band without a retest. At age 21 the example wait exceeds its 20-bar limit and expires.';}
 }
 $('chartTitle').textContent=title;$('narration').textContent=description;
 $('band').textContent=zone?'Frozen resistance band, then potential support · '+fmt(lo)+' to '+fmt(hi):'Zone unavailable until confirmation.';
 $('values').textContent=zone?(wick?'Wick-to-body uses 101.2 to 104.0 on the pivot candle.':'Baseline uses 104.0 ± (0.20 × 4.0), giving 103.2 to 104.8.'):'The candles are standard-price illustrations. A potential pivot can fail to confirm.';
 draw(bars,lo,hi,zone,labels);
}
document.querySelectorAll('[data-step]').forEach(b=>b.addEventListener('click',()=>{step=Number(b.dataset.step);render();}));
for(const id of ['method','source','outcome'])$(id).addEventListener('change',render);
render();
</script>
</body>
</html>
```

## QSS multi-timeframe zone guide draft · 2026-12-18

Created a separate Pine v6 indicator and guide based on the Jooviers review. It shows confirmed daily, 4-hour and 1-hour pivot zones, offers wick-to-body or pivot-ATR boundaries, and explains closed-bar rejection, break, retest, expiry and cancellation. Overlap priority is explicit. Frozen waits survive replacement of their source pivot. The study has preview levels and optional alert conditions and contains no order commands.

The initial unsaved TradingView compile and visual inspection showed a wide top-right panel and an unwieldy synthetic-chart symbol header. The initial revision paused on Heikin Ashi. The revised source uses a compact lower-right Guided panel, wraps text, uses the standard symbol in Detail view, and removes plot values from the price scale and status line. It compiled in a fresh unsaved editor and displayed on FX:SPX500, 5-minute regular candles. Colored bands, source labels, rejection markers and the last-closed-bar panel were visible. Existing chart drawings crossed the panel. The Detail view, a break-retest event and revised Heikin Ashi behavior were not observed. Chart session settings were not independently verified.

The revised Pine Git blob is `270d7330807f80e11fe8756c4f258172ab4ff469` and SHA-256 is `462a5fb9aafd431d39528a4903feca0a961180022e7ff1dc09de54c2bda7ceb2`. The initial source blob was `008c192ca1bd60c757e8b5c717ea0566e7e645e1`. The temporary charts were closed without saving. No scripts or layouts were saved or published in TradingView, no alerts were created, and no strategy runs, replays or orders were performed. Python event parity, profitability and beginner comprehension remain unverified. The original repository trading scripts remain unchanged. Save the portable sources below as separate local files if needed.

### README_qss_zone_multitimeframe_guide.md

```text
# QSS Zone Retest Guide — local research draft

## Purpose and status

The companion [Pine draft](qss_zone_multitimeframe_guide_draft.pine) turns the zone-retest foundation into a guided chart study. It displays confirmed source zones, separates rejection from break-and-retest, and explains the last closed five-minute bar. It contains no order commands and does not track positions.

The draft is inspired by the [Jooviers Gems zone tutorial](https://www.youtube.com/watch?v=giarA_jcHDY) and the [five-video review](README_jooviers_gems_five_video_review.md). It is an approximation of selected ideas. The original [zone module](https://github.com/jshields55/qss-indicators/blob/main/zone_retest_module.pine) remains unchanged. The revised draft compiled and was visually inspected on a temporary TradingView 5-minute SPX500 candle chart on 2026-12-18. Python event parity and beginner comprehension remain unverified. It has no measured performance.

The initial visual check exposed a wide panel and a synthetic-chart symbol display issue. The revised draft moves the default guide to the lower right, limits Guided view to six rows, wraps text and hides plot values from the price scale and status line. Detail view retains source and wait receipts. Existing chart drawings can still cross the panel, as observed on the temporary chart. The initial revision paused on Heikin Ashi. The revised revision was inspected on regular candles only. No replay, alerts, strategy runs, saves, publishing or orders were performed. The temporary chart was closed without saving.

The inspected Pine Git blob is `270d7330807f80e11fe8756c4f258172ab4ff469`, with SHA-256 `462a5fb9aafd431d39528a4903feca0a961180022e7ff1dc09de54c2bda7ceb2`.

## What a first-time reader sees

1. Use a standard-price 5-minute chart and select regular candlesticks in TradingView. The draft pauses candidates on nonstandard-price charts or other intervals. TradingView's standard-chart flag can also be true for other standard-price display styles.
2. Look for the colored bands. A D label means daily, 4h means four hours, and 1h means one hour. R means a resistance pivot and S means a support pivot. The colors identify the source interval. They do not indicate a probability of success.
3. Read **Last closed bar** and **What happened**. A candidate is an observation at a completed chart candle, not an order, fill or recommendation.
   ZR+ and ZR− mark long and short rejection candidates. RT+ and RT− mark long and short break-retest candidates.
4. Read **What to watch** and **Band**. A break starts a wait for a later touch and close on the breakout side. The yellow band is the highest-priority frozen wait. It can remain after the latest source pivot changes.
5. Read **Preview only** if a candidate occurred on that closed bar. The preview identifies the candidate's source band and uses the chart close, a recent swing stop with ATR padding, and a fixed target multiple. One R is a price distance. It does not guarantee a fill or maximum loss.
6. Switch from **Guided** to **Detail** for the watched band's pivot and confirmation times, all active waits, and the latest ended-wait receipt. Times use the symbol's exchange time zone. A receipt can describe an older wait.

The panel reports the last confirmed chart bar. It does not decide from the still-forming candle. Source intervals and chart intervals are different. A daily pivot can take three completed daily bars on its right to become known with the default settings.

## How source zones are formed

The default pivot requires three source bars to the left and three to the right. The source time is the opening time of the pivot candle. The confirmation time is the close of the source candle that completes the right-side requirement. The request offsets source results by one source bar and uses TradingView's higher-timeframe lookahead pattern. The zone becomes available on a subsequent chart bar when the completed source value is delivered. A session gap can delay delivery.

The draft offers two distinct boundary definitions.

- **Wick to body** uses the pivot candle's high and upper body edge for resistance. For support it uses the pivot candle's low and lower body edge. This single-candle rule approximates the tutorial's manual drawing. It does not identify a multi-candle cluster or judge the strength of a departure.
- **Pivot ± ATR** places a band around the pivot price using the source ATR from the pivot candle. The default half-width is 0.20 ATR. This matches the original module's band shape. The rest of this draft's multi-timeframe and selection rules differ from the original module.

The latest confirmed high and low are retained for each of the three source intervals. A band narrower than one minimum price tick is ineligible. In wick-to-body mode a candle with no wick on that side can therefore be ineligible. The draft does not silently widen it.

If bands overlap, the display and new-candidate rules prioritize daily, then 4-hour, then 1-hour. Within an interval, resistance precedes support when they overlap. The lower-priority band is suppressed in full. This is a display and selection convention, and has no proven relationship to future reactions. Existing frozen waits continue even if their original band is replaced or suppressed. Detail view lists all active waits.

The script uses a standard ticker for source requests. Verify the chart symbol, feed and session settings when interpreting the study. Source and chart sessions can differ. No additional volume, footprint, cross-market or Heikin Ashi confirmation is calculated.

## Rejection and break-retest rules

For a resistance band from 101.2 to 104.0, a rejection candidate needs a chart bar that overlaps the band, closes below 101.2, and closes below its open. The support version reverses these comparisons. A touch alone is insufficient.

A long break starts when the close crosses above the resistance band's upper edge from at or below it. A short break crosses below the support band's lower edge from at or above it. The first chart bar receiving a new pivot is excluded from new events. This avoids treating a change of band as a price break.

The break freezes the band and starts a separate wait. A later long retest must overlap the frozen band, close above its upper edge and close above its open. A short retest must overlap and close below the lower edge and below its open. The break bar cannot also be the retest.

A long wait cancels on a close strictly below the frozen lower edge. A short wait cancels on a close strictly above the upper edge. At the default limit, age 20 chart bars can still qualify. At age 21 the wait expires before a retest is considered. A waiting lane does not start a second break or rejection until its existing wait ends. Other source lanes can have independent waits.

Each lane is one source interval and one pivot side. If multiple events occur, candidates take display priority over breaks, then ended waits. Within an event class, higher source intervals take priority. The panel reports an event count when it selects among several. Opposite-direction candidates on the same bar produce a conflict with no selected candidate or alert. The study does not maintain a position or impose a one-trade-per-day rule.

When several same-direction candidates occur together, the marker and preview describe the selected candidate. The alert conditions indicate the direction of at least one candidate.

## A worked example

Assume a confirmed resistance pivot has a high of 104.0 and an upper body edge of 101.2. The illustrative wick-to-body band is 101.2–104.0. With a source ATR of 4 and a half-width of 0.20, the ATR band is 103.2–104.8. The same pivot produces different boundaries.

Suppose a later five-minute candle closes at 102.5, then the next candle closes at 105.3. If the band was already available and no other rule blocks it, either boundary definition can start a long wait. A subsequent candle with an open of 104.9, high of 105.8, low of 103.7 and close of 105.2 overlaps both bands and closes above its open. It can qualify as a retest under either definition.

A later close below the frozen lower edge cancels a long wait. If price never returns and the age exceeds the limit, the wait expires. The boundaries can produce different outcomes on other candles. All numbers are fictional and do not establish a profitable rule.

## What to review before considering release

1. The revised draft compiled in a fresh unsaved TradingView editor and displayed on FX:SPX500, 5-minute regular candles, using default Guided view and wick-to-body boundaries. Colored bands, source labels, rejection markers and the last-closed-bar panel were visible. A break-retest candidate and the Detail view were not observed. Chart session settings were not independently verified. Record the exact source revision, feed, session, settings and chart type for any further review.
2. Compare the source pivot time, confirmation time, band edges and each event with the same standard-price data. Include zero-width wicks, overlaps, a new pivot, a frozen older wait, an expired wait, a cancellation and simultaneous opposing candidates.
3. Ask a first-time reader to explain a missing zone, a touch without confirmation, a break, a later retest, an old ended wait and the difference between a preview and a broker fill. Record errors and help needed. No user study has been conducted.
4. If research testing is later authorized, compare the frozen original band rule and the wick-to-body variant using matched data and cost assumptions. Track skipped cases, multiple searches, untouched periods and drawdown. This draft has no strategy results.

TradingView explains [confirmed higher-timeframe requests](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/). The offset pattern addresses developing source bars. It does not validate the complete draft or its trading results.

## Alerts and limits

The script defines optional long and short candidate alert conditions. An alert must be created separately in TradingView. Hiding candidate markers does not disable those conditions. No alert was created. The script does not submit orders, simulate fills or provide footprint data.

The chart can contain fewer bands than the source history because only the latest pivot per side is kept and overlapping lower-priority bands are suppressed. Labels can overlap on a compressed chart. The original tutorial's discretionary level selection, Heikin Ashi confirmation and intrabar footprint decisions are outside this draft. The existing C2a FVG model remains separate.
```

### qss_zone_multitimeframe_guide_draft.pine

```pine
//@version=6
indicator("QSS Zone Retest Guide [Research Draft]", shorttitle="QSS Zone Guide", overlay=true, max_labels_count=12)

// Local research draft. No orders, position tracking, or performance claims.
// Standard-price zones from completed higher-timeframe candles only.

string boundary = input.string("Wick to body", "Zone boundaries", options=["Wick to body", "Pivot ± ATR"], tooltip="Wick to body is a proposed single-pivot approximation. Pivot ± ATR follows the original module's band shape.")
int leftBars = input.int(3, "Pivot bars on each left side", minval=1, maxval=20)
int rightBars = input.int(3, "Pivot confirmation bars on the right", minval=1, maxval=20)
int atrLength = input.int(14, "ATR length", minval=1, maxval=100)
float widthAtr = input.float(0.20, "ATR band half-width", minval=0.01, step=0.01)
int waitLimit = input.int(20, "Maximum 5-minute bars after break", minval=1, maxval=100)
int stopBars = input.int(5, "Preview stop lookback", minval=1, maxval=100)
float stopPad = input.float(0.10, "Preview stop padding in chart ATR", minval=0, step=0.05)
float targetR = input.float(2.0, "Preview target in R", minval=0.25, step=0.25)
string panelView = input.string("Guided", "Panel view", options=["Guided", "Detail"])
bool showMarkers = input.bool(true, "Show candidate markers", tooltip="Display only. Hiding markers does not turn off candidate alert conditions.")
bool showZoneLabels = input.bool(true, "Label source zones")

// A pivot becomes known only after rightBars source candles close.
// Each returned value is offset one source bar with lookahead_on.
f_levels() =>
    float ph = ta.pivothigh(high, leftBars, rightBars)
    float pl = ta.pivotlow(low, leftBars, rightBars)
    float a = ta.atr(atrLength)
    float rLoAtPivot = boundary == "Wick to body" ? math.max(open[rightBars], close[rightBars]) : ph - a[rightBars] * widthAtr
    float rHiAtPivot = boundary == "Wick to body" ? high[rightBars] : ph + a[rightBars] * widthAtr
    float sLoAtPivot = boundary == "Wick to body" ? low[rightBars] : pl - a[rightBars] * widthAtr
    float sHiAtPivot = boundary == "Wick to body" ? math.min(open[rightBars], close[rightBars]) : pl + a[rightBars] * widthAtr
    float rLo = ta.valuewhen(not na(ph), rLoAtPivot, 0)
    float rHi = ta.valuewhen(not na(ph), rHiAtPivot, 0)
    int rTime = ta.valuewhen(not na(ph), time[rightBars], 0)
    int rKnown = ta.valuewhen(not na(ph), time_close, 0)
    float sLo = ta.valuewhen(not na(pl), sLoAtPivot, 0)
    float sHi = ta.valuewhen(not na(pl), sHiAtPivot, 0)
    int sTime = ta.valuewhen(not na(pl), time[rightBars], 0)
    int sKnown = ta.valuewhen(not na(pl), time_close, 0)
    [rLo[1], rHi[1], rTime[1], rKnown[1], sLo[1], sHi[1], sTime[1], sKnown[1]]

string standardSymbol = ticker.standard(syminfo.tickerid)
[dRL, dRH, dRT, dRK, dSL, dSH, dST, dSK] = request.security(standardSymbol, "1D", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
[hRL, hRH, hRT, hRK, hSL, hSH, hST, hSK] = request.security(standardSymbol, "240", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
[mRL, mRH, mRT, mRK, mSL, mSH, mST, mSK] = request.security(standardSymbol, "60", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

// Regular-price, 5-minute charts are the review configuration.
// chart.is_standard also accepts some non-candlestick styles. Select candles.
bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5

// Fixed lane order gives daily priority over 4-hour over 1-hour.
// Within an interval resistance precedes support when bands overlap.
array<float> lows = array.from(dRL, dSL, hRL, hSL, mRL, mSL)
array<float> highs = array.from(dRH, dSH, hRH, hSH, mRH, mSH)
array<int> pivotTimes = array.from(dRT, dST, hRT, hST, mRT, mST)
array<int> knownTimes = array.from(dRK, dSK, hRK, hSK, mRK, mSK)
array<string> names = array.from("Daily resistance", "Daily support", "4h resistance", "4h support", "1h resistance", "1h support")
array<string> tags = array.from("D R", "D S", "4h R", "4h S", "1h R", "1h S")

var array<int> seenPivot = array.new_int(6, na)
var array<bool> waiting = array.new_bool(6, false)
var array<int> breakBar = array.new_int(6, na)
var array<float> frozenLo = array.new_float(6, na)
var array<float> frozenHi = array.new_float(6, na)
var array<int> frozenPivot = array.new_int(6, na)
var array<int> frozenKnown = array.new_int(6, na)

array<bool> visible = array.new_bool(6, false)
array<bool> fresh = array.new_bool(6, false)
for i = 0 to 5
    float lo = array.get(lows, i)
    float hi = array.get(highs, i)
    int pt = array.get(pivotTimes, i)
    int oldPt = array.get(seenPivot, i)
    array.set(fresh, i, not na(pt) and (na(oldPt) or pt != oldPt))
    bool eligible = usable and not na(pt) and not na(lo) and not na(hi) and hi - lo >= syminfo.mintick
    if eligible
        for j = 0 to 5
            if j < i and array.get(visible, j)
                if lo <= array.get(highs, j) and hi >= array.get(lows, j)
                    eligible := false
    array.set(visible, i, eligible)

f_price(float p) =>
    na(p) ? "—" : str.tostring(p, format.mintick)

f_time(int t) =>
    na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)

f_band(float lo, float hi) =>
    f_price(lo) + "–" + f_price(hi)

// Keep the guide readable without letting long sentences cover the chart.
f_wrap(string value, int limit) =>
    string result = ""
    array<string> paragraphs = str.split(value, "\n")
    for p = 0 to array.size(paragraphs) - 1
        if p > 0
            result += "\n"
        string line = ""
        array<string> words = str.split(array.get(paragraphs, p), " ")
        for w = 0 to array.size(words) - 1
            string word = array.get(words, w)
            if line != "" and str.length(line) + 1 + str.length(word) > limit
                result += line + "\n"
                line := word
            else
                line += (line == "" ? "" : " ") + word
        result += line
    result

float chartAtr = ta.atr(atrLength)
float swingLow = ta.lowest(low, stopBars)
float swingHigh = ta.highest(high, stopBars)

var string closedText = "Waiting for a closed 5-minute bar"
var string eventText = "No event recorded"
var string watchText = "Waiting for confirmed zones"
var string bandText = "No visible band"
var string originText = "No source receipt"
var string previewText = "No candidate on this closed bar"
var string endedText = "No wait has ended"
var string sourceNote = ""
var string allWaitText = "No active waits"
bool longCandidateNow = false
bool shortCandidateNow = false
int candidatePattern = 0

if barstate.isconfirmed and usable
    closedText := f_time(time_close) + " " + syminfo.timezone
    int chosenKind = 0
    int chosenScore = 0
    int chosenLane = -1
    int chosenDir = 0
    int chosenPattern = 0
    float chosenLo = na
    float chosenHi = na
    int chosenPivot = na
    int chosenKnown = na
    string chosenText = ""
    bool endedThisBar = false
    int eventCount = 0

    for i = 0 to 5
        bool resistance = i % 2 == 0
        bool wasWaiting = array.get(waiting, i)
        float lo = array.get(lows, i)
        float hi = array.get(highs, i)
        int pt = array.get(pivotTimes, i)
        int known = array.get(knownTimes, i)
        int kind = 0
        int direction = 0
        int pattern = 0
        string reason = ""
        float eventLo = lo
        float eventHi = hi
        int eventPivot = pt
        int eventKnown = known

        if wasWaiting
            float wLo = array.get(frozenLo, i)
            float wHi = array.get(frozenHi, i)
            int age = bar_index - array.get(breakBar, i)
            int side = resistance ? 1 : -1
            eventLo := wLo
            eventHi := wHi
            eventPivot := array.get(frozenPivot, i)
            eventKnown := array.get(frozenKnown, i)
            bool cancelled = side == 1 ? close < wLo : close > wHi
            bool touched = low <= wHi and high >= wLo
            bool confirmed = side == 1 ? close > wHi and close > open : close < wLo and close < open
            if age > waitLimit
                kind := 1
                reason := "Retest wait expired"
            else if cancelled
                kind := 1
                reason := "Retest wait cancelled beyond the band"
            else if age > 0 and touched and confirmed
                kind := 3
                pattern := 2
                direction := side
                reason := side == 1 ? "Long break-retest candidate" : "Short break-retest candidate"
            if kind > 0
                array.set(waiting, i, false)
                if not endedThisBar
                    endedText := array.get(names, i) + " · " + f_band(wLo, wHi) + " · age " + str.tostring(age) + " · " + reason + " · " + f_time(time_close)
                    endedThisBar := true
        else if array.get(visible, i) and not array.get(fresh, i)
            bool broke = resistance ? close > hi and close[1] <= hi : close < lo and close[1] >= lo
            bool touched = low <= hi and high >= lo
            bool rejected = resistance ? touched and close < lo and close < open : touched and close > hi and close > open
            if broke
                kind := 2
                direction := resistance ? 1 : -1
                reason := direction == 1 ? "Break above · waiting for a later retest" : "Break below · waiting for a later retest"
                array.set(waiting, i, true)
                array.set(breakBar, i, bar_index)
                array.set(frozenLo, i, lo)
                array.set(frozenHi, i, hi)
                array.set(frozenPivot, i, pt)
                array.set(frozenKnown, i, known)
            else if rejected
                kind := 3
                pattern := 1
                direction := resistance ? -1 : 1
                reason := direction == 1 ? "Long zone-rejection candidate" : "Short zone-rejection candidate"

        if kind > 0
            eventCount += 1
            if kind == 3
                longCandidateNow := longCandidateNow or direction == 1
                shortCandidateNow := shortCandidateNow or direction == -1
            // Candidates first, then breaks, then ended waits.
            // Within a class the higher source interval is displayed first.
            int score = kind * 10 + 6 - i
            if score > chosenScore
                chosenScore := score
                chosenKind := kind
                chosenLane := i
                chosenDir := direction
                chosenPattern := pattern
                chosenLo := eventLo
                chosenHi := eventHi
                chosenPivot := eventPivot
                chosenKnown := eventKnown
                chosenText := reason
        array.set(seenPivot, i, pt)

    bool conflict = longCandidateNow and shortCandidateNow
    previewText := "No candidate on this closed bar"
    if conflict
        eventText := "Both directions matched · no candidate selected"
        previewText := "No preview because directions conflict"
        longCandidateNow := false
        shortCandidateNow := false
    else if chosenLane >= 0
        eventText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\n" + chosenText
        if eventCount > 1
            eventText += " · " + str.tostring(eventCount) + " events on this bar"
        if chosenKind == 3
            candidatePattern := chosenPattern
            float stop = chosenDir == 1 ? swingLow - chartAtr * stopPad : swingHigh + chartAtr * stopPad
            float risk = chosenDir == 1 ? close - stop : stop - close
            if not na(risk) and risk > syminfo.mintick
                float target = close + chosenDir * risk * targetR
                previewText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\nClose " + f_price(close) + " · stop " + f_price(stop) + " · target " + f_price(target) + "\n1R = " + f_price(risk) + " in price"
            else
                previewText := "Pattern matched · preview distance unavailable"
    else
        eventText := "No qualifying event on the last closed bar"

    // Show the highest-priority active wait, even if a newer pivot replaced
    // its original band. The frozen wait remains independent of display bands.
    int active = -1
    for i = 0 to 5
        if active == -1 and array.get(waiting, i)
            active := i
    if active >= 0
        float wLo = array.get(frozenLo, active)
        float wHi = array.get(frozenHi, active)
        bool longWait = active % 2 == 0
        int age = bar_index - array.get(breakBar, active)
        watchText := (longWait ? "Wait for a later touch and close above " + f_price(wHi) : "Wait for a later touch and close below " + f_price(wLo))
        watchText += longWait ? " and above the candle open. Cancels below " + f_price(wLo) : " and below the candle open. Cancels above " + f_price(wHi)
        watchText += " · age " + str.tostring(age) + "/" + str.tostring(waitLimit) + " bars"
        bandText := "Frozen " + array.get(names, active) + " · " + f_band(wLo, wHi)
        originText := "Pivot " + f_time(array.get(frozenPivot, active)) + "\nConfirmed " + f_time(array.get(frozenKnown, active))
        if chosenLane < 0
            bool touchedWait = low <= wHi and high >= wLo
            bool closedOnSide = longWait ? close > wHi : close < wLo
            eventText := not touchedWait ? "No touch of the watched frozen band" : not closedOnSide ? "Touched the watched band · close has not returned to the breakout side" : "Touched the watched band · candle body has not confirmed the direction"
    else if chosenLane >= 0
        bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
        originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
        watchText := chosenKind == 3 ? "Review the candidate and its preview. No order was placed." : "Wait for a new confirmed reaction."
    else
        int nearest = -1
        float distance = na
        for i = 0 to 5
            if array.get(visible, i)
                float lo = array.get(lows, i)
                float hi = array.get(highs, i)
                float d = close < lo ? lo - close : close > hi ? close - hi : 0.0
                if na(distance) or d < distance
                    nearest := i
                    distance := d
        if nearest >= 0
            float lo = array.get(lows, nearest)
            float hi = array.get(highs, nearest)
            bandText := array.get(names, nearest) + " · " + f_band(lo, hi)
            originText := "Pivot " + f_time(array.get(pivotTimes, nearest)) + "\nConfirmed " + f_time(array.get(knownTimes, nearest))
            bool isR = nearest % 2 == 0
            watchText := isR ? "For rejection, touch and close below " + f_price(lo) + " and below the open. A close above " + f_price(hi) + " can start a retest wait." : "For rejection, touch and close above " + f_price(hi) + " and above the open. A close below " + f_price(lo) + " can start a retest wait."
            if array.get(fresh, nearest)
                watchText := "This band is newly available. Wait for a later closed bar."
                eventText := "New confirmed band · first chart bar is excluded from candidates"
            else if low > hi or high < lo
                eventText := "No touch of the nearest visible band"
            else if isR
                eventText := close >= lo ? "Touched the nearest band · no bearish close below it" : "Closed below the band · candle body was not bearish"
            else
                eventText := close <= hi ? "Touched the nearest band · no bullish close above it" : "Closed above the band · candle body was not bullish"
        else
            bandText := "No eligible confirmed band"
            originText := "A pivot needs enough source bars and a nonzero band."
            watchText := "Wait for a confirmed pivot with a usable band."
    int countVisible = 0
    int countWait = 0
    string waits = ""
    for i = 0 to 5
        countVisible += array.get(visible, i) and not array.get(fresh, i) ? 1 : 0
        if array.get(waiting, i)
            countWait += 1
            waits += (waits == "" ? "" : "\n") + array.get(names, i) + " · " + f_band(array.get(frozenLo, i), array.get(frozenHi, i)) + " · age " + str.tostring(bar_index - array.get(breakBar, i))
    sourceNote := str.tostring(countVisible) + " visible bands · " + str.tostring(countWait) + " active waits"
    allWaitText := countWait == 0 ? "No active waits" : waits

color dailyColor = color.rgb(151, 119, 222)
color fourColor = color.rgb(71, 151, 218)
color hourColor = color.rgb(46, 171, 148)
bool v0 = array.get(visible, 0) and not array.get(fresh, 0)
bool v1 = array.get(visible, 1) and not array.get(fresh, 1)
bool v2 = array.get(visible, 2) and not array.get(fresh, 2)
bool v3 = array.get(visible, 3) and not array.get(fresh, 3)
bool v4 = array.get(visible, 4) and not array.get(fresh, 4)
bool v5 = array.get(visible, 5) and not array.get(fresh, 5)
p0a = plot(v0 ? dRL : na, "Daily resistance lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p0b = plot(v0 ? dRH : na, "Daily resistance upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p1a = plot(v1 ? dSL : na, "Daily support lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p1b = plot(v1 ? dSH : na, "Daily support upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p2a = plot(v2 ? hRL : na, "4h resistance lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p2b = plot(v2 ? hRH : na, "4h resistance upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p3a = plot(v3 ? hSL : na, "4h support lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p3b = plot(v3 ? hSH : na, "4h support upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p4a = plot(v4 ? mRL : na, "1h resistance lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p4b = plot(v4 ? mRH : na, "1h resistance upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p5a = plot(v5 ? mSL : na, "1h support lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p5b = plot(v5 ? mSH : na, "1h support upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
fill(p0a, p0b, color=color.new(dailyColor, 86), fillgaps=false)
fill(p1a, p1b, color=color.new(dailyColor, 86), fillgaps=false)
fill(p2a, p2b, color=color.new(fourColor, 87), fillgaps=false)
fill(p3a, p3b, color=color.new(fourColor, 87), fillgaps=false)
fill(p4a, p4b, color=color.new(hourColor, 88), fillgaps=false)
fill(p5a, p5b, color=color.new(hourColor, 88), fillgaps=false)

int pendingLane = -1
for i = 0 to 5
    if usable and pendingLane == -1 and array.get(waiting, i)
        pendingLane := i

// Separate plots prevent a line connecting unrelated frozen bands when the
// highest-priority active wait changes source or direction.
w0a = plot(pendingLane == 0 ? array.get(frozenLo, 0) : na, "Daily resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w0b = plot(pendingLane == 0 ? array.get(frozenHi, 0) : na, "Daily resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w1a = plot(pendingLane == 1 ? array.get(frozenLo, 1) : na, "Daily support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w1b = plot(pendingLane == 1 ? array.get(frozenHi, 1) : na, "Daily support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w2a = plot(pendingLane == 2 ? array.get(frozenLo, 2) : na, "4h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w2b = plot(pendingLane == 2 ? array.get(frozenHi, 2) : na, "4h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w3a = plot(pendingLane == 3 ? array.get(frozenLo, 3) : na, "4h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w3b = plot(pendingLane == 3 ? array.get(frozenHi, 3) : na, "4h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w4a = plot(pendingLane == 4 ? array.get(frozenLo, 4) : na, "1h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w4b = plot(pendingLane == 4 ? array.get(frozenHi, 4) : na, "1h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w5a = plot(pendingLane == 5 ? array.get(frozenLo, 5) : na, "1h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w5b = plot(pendingLane == 5 ? array.get(frozenHi, 5) : na, "1h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
fill(w0a, w0b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w1a, w1b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w2a, w2b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w3a, w3b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w4a, w4b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w5a, w5b, color=color.new(color.yellow, 91), fillgaps=false)

plotshape(showMarkers and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text="ZR+")
plotshape(showMarkers and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text="ZR−")
plotshape(showMarkers and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny, text="RT+")
plotshape(showMarkers and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="RT−")
alertcondition(longCandidateNow and barstate.isconfirmed, "Zone long candidate", "QSS zone study: long candidate on {{ticker}}. No order placed.")
alertcondition(shortCandidateNow and barstate.isconfirmed, "Zone short candidate", "QSS zone study: short candidate on {{ticker}}. No order placed.")

var array<label> zoneLabels = array.new<label>(6, na)
var table panel = table.new(position.bottom_right, 2, panelView == "Detail" ? 10 : 6, border_width=1, border_color=color.new(color.gray, 60))
if barstate.islast
    for i = 0 to 5
        label prior = array.get(zoneLabels, i)
        if not na(prior)
            label.delete(prior)
        label newLabel = na
        if usable and showZoneLabels and array.get(visible, i) and not array.get(fresh, i)
            color c = i < 2 ? dailyColor : i < 4 ? fourColor : hourColor
            newLabel := label.new(bar_index + 2, (array.get(lows, i) + array.get(highs, i)) / 2, array.get(tags, i), xloc=xloc.bar_index, style=label.style_label_left, color=c, textcolor=color.white, size=size.tiny)
        array.set(zoneLabels, i, newLabel)
    color head = color.rgb(38, 51, 68)
    color body = color.rgb(20, 29, 40)
    string status = usable ? eventText : "Paused · use a standard 5-minute chart"
    table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=head, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 1, 0, panelView == "Detail" ? standardSymbol + " · " + boundary : "Study · no orders", bgcolor=head, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 1, "Last closed bar", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 1, usable ? f_wrap(closedText, 38) : "Standard 5-minute chart required", bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 2, "What happened", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 2, f_wrap(status, 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 3, "What to watch", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 3, f_wrap(usable ? watchText : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 4, "Band", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 4, f_wrap(usable ? bandText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 5, f_wrap(usable ? previewText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    if panelView == "Detail"
        table.cell(panel, 0, 6, "Source", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 6, f_wrap(usable ? originText + "\n" + sourceNote : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
        table.cell(panel, 0, 7, "Active waits", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 7, f_wrap(usable ? allWaitText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
        table.cell(panel, 0, 8, "Last ended wait", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 8, f_wrap(usable ? endedText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
        table.cell(panel, 0, 9, "Study only", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 9, "Candidates are not orders or fills.", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
```

## VWAP, intraday momentum and zone-guide learning labels · 2026-12-18

Reviewed three additional public English automatic-caption tracks through Firecrawl. SAHI’s VWAP retest tutorial uses a moving session reference and a later confirmation. Sharp Research’s daily VWAP demonstration uses end-of-day data and a shifted position series. Algovibes describes a separate futures reconstruction of a published SPY intraday momentum study. The paper’s time-of-day bands and its exit variants have different assumptions from the QSS pivot-zone guide. The creator’s results were not independently reproduced. The detailed review includes links, timing, claims, limitations and QSS implications.

A separate learning draft spells out Reject/Retest markers, expands zone tags and adds a chart key. Candidate rules and alert conditions were preserved by design. The prior compiled research draft remains available and unchanged. The new learning draft has not been compiled or rendered. A fictional seven-moment lesson covers a possible pivot, touch, rejection, break, retest, cancellation and expiry. No participant study, strategy run, replay or broker action was performed. No repository trading scripts were changed.

The learning Pine Git blob is `602710321fcba519fce276d433596d736ebbd7b4` and SHA-256 is `fb218ec082e8482f77203170b35226da61aa2e8c634cb729cd6d354cbd9cadf4`. The wider goal remains open pending actual beginner observation and separate model evidence. Recreate the portable files below as named.

### README_qss_vwap_and_momentum_review.md

```text
# QSS research review — VWAP, momentum bands and beginner labels

## Main finding

Three additional video transcripts show why a beginner needs to know **what a line represents, when it became available, and which event has actually happened**. The same word “retest” can refer to different objects. A session VWAP is a moving volume-weighted reference. The QSS zone guide uses confirmed higher-timeframe pivot bands. A published intraday momentum model uses time-of-day bands calculated from previous sessions. Their rules and evidence do not transfer automatically.

The separate [learning draft](qss_zone_multitimeframe_learning_draft.pine) changes the zone guide’s labels and adds a chart key. It preserves the existing candidate logic by design. The [practice lesson](qss_zone_guide_reading_practice.html) uses fictional prices to explain seven states. The previously compiled [research draft](qss_zone_multitimeframe_guide_draft.pine) remains unchanged. The learning draft has not been compiled or rendered in TradingView. No performance or novice-comprehension result was measured.

## What was reviewed

The three public English auto-generated caption tracks were retrieved through Firecrawl on 2026-12-18. The review uses the spoken captions and their timestamps. The chart visuals and underlying trade files were not independently inspected. Automatic captions can mishear words. No video or audio files were downloaded.

### SAHI — VWAP Strategy for Intraday: Wait for the Retest, Not the Cross

[Video](https://www.youtube.com/watch?v=uYDKBlxysjY), published 2026-11-27. Presenter CA Suraj Bakliwal. Approximately 5 minutes 54 seconds.

| Time | What the presenter describes | What QSS can learn |
| --- | --- | --- |
| 0:59–1:46 | VWAP is a volume-weighted reference. Wait for a cross, return and rejection instead of acting on the first cross. | Separate reference, break, later touch and confirmation in the explanation. A cross alone has no candidate label. |
| 2:20–3:10 | A short example waits for the low of recent candles to break. The presenter describes a stop above recent candles, a 1.5R target and later stop adjustments. | Entry confirmation and management are distinct decisions. A target and stop need explicit assumptions. “Cost-to-cost” cannot guarantee a flat net result. |
| 3:17–3:33 | Repeated crosses around a flat VWAP are described as a reason to stand aside. | Explain why the current condition is inconclusive. A numerical definition of “flat” or “repeated” would be a new hypothesis. |
| 3:48–4:47 | The presenter compares Nifty spot and option charts and describes a put example. | A second instrument introduces its own data, timing and costs. This is outside the current QSS zone study. |
| 5:02–5:28 | The presenter suggests high volume or a key level as additional context. | Treat extra filters as separate hypotheses. More conditions can reduce frequency and do not automatically improve net results. |

This is a discretionary tutorial with selected examples. The captions do not establish a reproducible full trade ledger, exact definitions for every threshold, independent performance or a profitable model. QSS’s current zone guide has no VWAP condition. Its break-retest rule uses a frozen pivot band and a directional close on a later 5-minute candle. It also permits same-bar rejection of an already available band. Those definitions differ from the tutorial’s moving VWAP and additional recent-candle break.

### Sharp Research — VWAP Full Backtest

[Video](https://www.youtube.com/watch?v=VpJUPSDJI2Q), published 2026-03-09. Presenter Nathan. Approximately 27 minutes 25 seconds.

The demonstration uses daily end-of-day data, including a vendor-supplied daily VWAP. Around 15:00–18:30 the presenter describes a simplistic price-versus-VWAP rule and shifts the position series by one day to avoid using the end-of-day value before it is known. The spoken description of long and short directions is inconsistent. The exact executable rule would need the published code and data to resolve it. Around 23:28–24:35 the presenter reports a poor year-to-date example and calls the simple idea unconvincing. The suggested standard-deviation extension is a future idea in the transcript.

The useful teaching point is the data timestamp. A full-day VWAP is available after that day’s trading. An intraday session VWAP changes while the session is open. The daily demonstration cannot establish the outcome of the SAHI intraday retest. The reported chart results were not reproduced, and the transcript alone does not establish costs or a complete independent ledger.

### Algovibes — The Only Day Trading Strategy I Couldn’t Break

[Video](https://www.youtube.com/watch?v=rnk-u1Wcn2A), published 2026-11-14. Approximately 10 minutes 24 seconds. The presenter discusses a published intraday momentum model and a separate futures reconstruction.

| Time | What the presenter reports | Evidence limit |
| --- | --- | --- |
| 0:00–2:45 | A historical SPY paper motivates time-of-day bands. The presenter describes checking every 30 minutes, gap adjustment, a band/VWAP exit and session-end flattening. | The underlying instrument and execution differ from QSS. The presenter’s simplified spoken description is not a full specification. |
| 2:45–5:45 | A 2020–2026 futures reconstruction reportedly performs weakly on S&P futures and positively on Nasdaq. It uses one tick of slippage per side in the stated base case. | Creator-reported results. The Nasdaq selection followed inspection of more than one market. The full code and fills were not independently verified. |
| 6:00–8:10 | The presenter describes randomized directions, parameter changes, larger slippage, a separately coded reconstruction and removing the best ten days. | The claimed second implementation is not an independent audit available here. The randomization design and all search choices need inspection before interpreting significance. |
| 8:35–9:45 | Other markets reportedly lost money. Removing the best days materially reduced results. The presenter describes a long period below the prior equity high. | The results illustrate possible concentration and drawdown risk. They do not establish the same behavior for QSS or future markets. |

The [paper](https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf) identifies its first version as May 2024 and the retrieved revision as September 2025. It uses 1-minute SPY data for May 2007–April 2024. Its band uses the average absolute move from the open at the same time of day over the prior 14 days. The upper and lower starting points account for the prior close and current open. Decisions occur at half-hour intervals. Its base opposite-band exit, tighter current-band plus VWAP exit, and dynamic-sizing variant are separate configurations. The abstract’s 1,985% result must not be assigned to every variant. The base table reports 178% total return and the fixed-size current-band plus VWAP table reports 380% for the historical simulation. Fees and slippage are modeled. These are research results, not verified live returns.

The paper’s 2025 revision falls inside the creator’s 2020–2026 evaluation span. Calling every result after the original 2024 release untouched out-of-sample would require the exact version, rule freeze and search history. The creator’s futures claims and reported 1,564 Nasdaq trades remain unverified here. A long drawdown and dependence on a few large days can matter even when an average is positive.

## Reference comparison

| Feature | Session VWAP | QSS zone guide | Published momentum band |
| --- | --- | --- | --- |
| Reference | Volume-weighted average since an anchor | Latest confirmed pivot high/low band for each source interval | Expected absolute move at the same time of day over prior sessions |
| Changes | Updates as volume and price arrive | Changes when a new confirmed pivot replaces the old one | Depends on time of day and prior-session moves |
| Timing to explain | Anchor and available volume | Pivot confirmation time, first eligible chart bar, later break and retest | Time-of-day history, session open and scheduled decision time |
| QSS status | Research idea only | Separate compiled research baseline and uncompiled learning-label draft | Research comparison only |

TradingView’s [VWAP documentation](https://www.tradingview.com/support/solutions/43000502018-volume-weighted-average-price-vwap/) explains the anchor and default typical-price source. Its [volume-data note](https://www.tradingview.com/support/solutions/43000481397-the-volume-indicator-on-my-chart-looks-odd-or-displays-zero-or-n-a-values/) says some symbols lack trade volume and may have tick volume or no volume. A CFD feed’s VWAP and a centralized traded-volume VWAP can differ. The QSS C2a FVG model uses its own relative-volume rule and remains separate. No VWAP filter has been added to either model.

## Concrete design change

The prior zone guide’s source tags were `D R`, `4h R`, and similar codes. Candidate marks were `ZR+`, `ZR−`, `RT+` and `RT−`. A first-time reader had to learn the abbreviations before interpreting the chart. The learning draft spells the tags as `D res`, `4h sup`, and so on, and spells candidate labels as `Reject ↑`, `Reject ↓`, `Retest ↑`, and `Retest ↓`. The panel includes a key for source interval, support/resistance and candidate direction. Marker text uses the chart foreground color. Shape and wording accompany color.

This follows the [W3C explanation of use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) as a design principle. It does not establish WCAG conformance. Longer labels can overlap in dense charts, and the extra key takes space. The existing marker visibility setting remains available. TradingView documents [chart foreground color](https://www.tradingview.com/pine-script-docs/concepts/chart-information/) and [plot shapes](https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes/). The new source needs its own authorized TradingView compile and visual review.

The guide’s candidate rules, alerts, wait expiry, overlap priority, preview calculations and source timing were left unchanged by design. The [research draft](qss_zone_multitimeframe_guide_draft.pine) compiled and was viewed on one 5-minute SPX500 regular-candle chart. The new learning draft has not inherited that verification. The previous chart review did not observe a break-retest event or Detail view. No new strategy runs or replay checks were performed.

## Priority for the wider QSS product

| Gap | What exists | Next useful evidence |
| --- | --- | --- |
| Reading a chart without help | The zone panel, a separate C2a panel and practice material exist. | Observe a first-time reader identifying the price axis, source interval, last closed candle and no-setup state. Record misunderstandings and revise the wording. |
| Knowing why a reference exists | The zone draft records pivot and confirmation times. C2a uses a separate higher-timeframe FVG and relative-volume rule. | Make each panel identify its own reference and time basis. Show missing or unusable volume explicitly. The feed’s volume type still needs independent confirmation. |
| Distinguishing observation from execution | The zone study shows candidate previews. C2a has a separate execution reference. | Keep candidate, planned price, modeled fill and actual broker fill distinct. A chart study cannot establish an actual fill. Reconcile the frozen C2a contract against matched data when authorized. |
| Evaluating a claimed edge | Published studies and creator examples show different instruments, settings and assumptions. | Preserve exact revisions, costs, market selection, trial history, untouched periods and drawdown. Review outcomes and failures before claiming a model works. |
| Knowing when to stand aside | Zone waits can cancel or expire and conflicting candidates can be suppressed. | Observe whether beginners understand each state and can explain why no candidate appears. Avoid adding urgency or rewarding more trades. |

The new labels address one narrow reading problem. They do not establish the wider product’s readiness. A usable final indicator needs evidence from real first-time readers, chart review and separately authorized model evaluation.

## How to use the practice lesson

Start with the price and time axes, then read one candle’s open, high, low and close. In the lesson, choose an observation before revealing the explanation. The examples cover a possible pivot, a touch without confirmation, a rejection, a break, a later retest, a cancellation and expiry. All values are fictional. The lesson gives no trade recommendation and does not connect to a broker.

For the chart guide, read **Last closed bar**, **What happened**, **What to watch**, **Band** and **Preview only** in that order. The panel reports the last closed bar. It does not update its decision to reflect a still-forming candle or the candle under the cursor. A marker is a candidate, and a preview is an illustrative price calculation. Neither confirms an order, fill, or realized outcome.

## Next evidence needed

1. Review the new labels on a small chart and a dense chart in an authorized unsaved TradingView session. Check overlap, light/dark backgrounds, the chart key, and the Detail view. Record the exact source revision and chart settings. The earlier approval covered the previous draft only.
2. Observe first-time readers using the lesson and the actual chart. Ask them to explain a possible pivot, a touch, a break, a later retest and a cancelled wait. Record whether they need help and whether they mistake a marker for an order. No participant study has been performed.
3. Keep model evaluation separate. If authorized later, compare a frozen zone rule against matched baselines with costs, unchanged data and an untouched period. Document all variations. No evidence here establishes profitability of the guide or C2a.
4. Consider a VWAP context display only as a separately specified proposal. Define the session anchor, volume availability, feed, direction and timing. A filter requires its own evaluation before inclusion in a strategy.

The [Investor.gov day-trading risk overview](https://www.investor.gov/additional-resources/spotlight/formerdirectorlorischock-directors-take/thinking-day-trading-know-risks) explains that rapid trading and leverage can produce substantial losses. This review is educational and provides no recommendation to trade.
```

### qss_zone_multitimeframe_learning_draft.pine

```pine
//@version=6
indicator("QSS Zone Retest Guide [Learning Draft]", shorttitle="QSS ZG Learn", overlay=true, max_labels_count=12)

// Local research draft. No orders, position tracking, or performance claims.
// Standard-price zones from completed higher-timeframe candles only.

string boundary = input.string("Wick to body", "Zone boundaries", options=["Wick to body", "Pivot ± ATR"], tooltip="Wick to body is a proposed single-pivot approximation. Pivot ± ATR follows the original module's band shape.")
int leftBars = input.int(3, "Pivot bars on each left side", minval=1, maxval=20)
int rightBars = input.int(3, "Pivot confirmation bars on the right", minval=1, maxval=20)
int atrLength = input.int(14, "ATR length", minval=1, maxval=100)
float widthAtr = input.float(0.20, "ATR band half-width", minval=0.01, step=0.01)
int waitLimit = input.int(20, "Maximum 5-minute bars after break", minval=1, maxval=100)
int stopBars = input.int(5, "Preview stop lookback", minval=1, maxval=100)
float stopPad = input.float(0.10, "Preview stop padding in chart ATR", minval=0, step=0.05)
float targetR = input.float(2.0, "Preview target in R", minval=0.25, step=0.25)
string panelView = input.string("Guided", "Panel view", options=["Guided", "Detail"])
bool showMarkers = input.bool(true, "Show candidate markers", tooltip="Display only. Hiding markers does not turn off candidate alert conditions.")
bool showZoneLabels = input.bool(true, "Label source zones")

// A pivot becomes known only after rightBars source candles close.
// Each returned value is offset one source bar with lookahead_on.
f_levels() =>
    float ph = ta.pivothigh(high, leftBars, rightBars)
    float pl = ta.pivotlow(low, leftBars, rightBars)
    float a = ta.atr(atrLength)
    float rLoAtPivot = boundary == "Wick to body" ? math.max(open[rightBars], close[rightBars]) : ph - a[rightBars] * widthAtr
    float rHiAtPivot = boundary == "Wick to body" ? high[rightBars] : ph + a[rightBars] * widthAtr
    float sLoAtPivot = boundary == "Wick to body" ? low[rightBars] : pl - a[rightBars] * widthAtr
    float sHiAtPivot = boundary == "Wick to body" ? math.min(open[rightBars], close[rightBars]) : pl + a[rightBars] * widthAtr
    float rLo = ta.valuewhen(not na(ph), rLoAtPivot, 0)
    float rHi = ta.valuewhen(not na(ph), rHiAtPivot, 0)
    int rTime = ta.valuewhen(not na(ph), time[rightBars], 0)
    int rKnown = ta.valuewhen(not na(ph), time_close, 0)
    float sLo = ta.valuewhen(not na(pl), sLoAtPivot, 0)
    float sHi = ta.valuewhen(not na(pl), sHiAtPivot, 0)
    int sTime = ta.valuewhen(not na(pl), time[rightBars], 0)
    int sKnown = ta.valuewhen(not na(pl), time_close, 0)
    [rLo[1], rHi[1], rTime[1], rKnown[1], sLo[1], sHi[1], sTime[1], sKnown[1]]

string standardSymbol = ticker.standard(syminfo.tickerid)
[dRL, dRH, dRT, dRK, dSL, dSH, dST, dSK] = request.security(standardSymbol, "1D", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
[hRL, hRH, hRT, hRK, hSL, hSH, hST, hSK] = request.security(standardSymbol, "240", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
[mRL, mRH, mRT, mRK, mSL, mSH, mST, mSK] = request.security(standardSymbol, "60", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

// Regular-price, 5-minute charts are the review configuration.
// chart.is_standard also accepts some non-candlestick styles. Select candles.
bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5

// Fixed lane order gives daily priority over 4-hour over 1-hour.
// Within an interval resistance precedes support when bands overlap.
array<float> lows = array.from(dRL, dSL, hRL, hSL, mRL, mSL)
array<float> highs = array.from(dRH, dSH, hRH, hSH, mRH, mSH)
array<int> pivotTimes = array.from(dRT, dST, hRT, hST, mRT, mST)
array<int> knownTimes = array.from(dRK, dSK, hRK, hSK, mRK, mSK)
array<string> names = array.from("Daily resistance", "Daily support", "4h resistance", "4h support", "1h resistance", "1h support")
array<string> tags = array.from("D res", "D sup", "4h res", "4h sup", "1h res", "1h sup")

var array<int> seenPivot = array.new_int(6, na)
var array<bool> waiting = array.new_bool(6, false)
var array<int> breakBar = array.new_int(6, na)
var array<float> frozenLo = array.new_float(6, na)
var array<float> frozenHi = array.new_float(6, na)
var array<int> frozenPivot = array.new_int(6, na)
var array<int> frozenKnown = array.new_int(6, na)

array<bool> visible = array.new_bool(6, false)
array<bool> fresh = array.new_bool(6, false)
for i = 0 to 5
    float lo = array.get(lows, i)
    float hi = array.get(highs, i)
    int pt = array.get(pivotTimes, i)
    int oldPt = array.get(seenPivot, i)
    array.set(fresh, i, not na(pt) and (na(oldPt) or pt != oldPt))
    bool eligible = usable and not na(pt) and not na(lo) and not na(hi) and hi - lo >= syminfo.mintick
    if eligible
        for j = 0 to 5
            if j < i and array.get(visible, j)
                if lo <= array.get(highs, j) and hi >= array.get(lows, j)
                    eligible := false
    array.set(visible, i, eligible)

f_price(float p) =>
    na(p) ? "—" : str.tostring(p, format.mintick)

f_time(int t) =>
    na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)

f_band(float lo, float hi) =>
    f_price(lo) + "–" + f_price(hi)

// Keep the guide readable without letting long sentences cover the chart.
f_wrap(string value, int limit) =>
    string result = ""
    array<string> paragraphs = str.split(value, "\n")
    for p = 0 to array.size(paragraphs) - 1
        if p > 0
            result += "\n"
        string line = ""
        array<string> words = str.split(array.get(paragraphs, p), " ")
        for w = 0 to array.size(words) - 1
            string word = array.get(words, w)
            if line != "" and str.length(line) + 1 + str.length(word) > limit
                result += line + "\n"
                line := word
            else
                line += (line == "" ? "" : " ") + word
        result += line
    result

float chartAtr = ta.atr(atrLength)
float swingLow = ta.lowest(low, stopBars)
float swingHigh = ta.highest(high, stopBars)

var string closedText = "Waiting for a closed 5-minute bar"
var string eventText = "No event recorded"
var string watchText = "Waiting for confirmed zones"
var string bandText = "No visible band"
var string originText = "No source receipt"
var string previewText = "No candidate on this closed bar"
var string endedText = "No wait has ended"
var string sourceNote = ""
var string allWaitText = "No active waits"
bool longCandidateNow = false
bool shortCandidateNow = false
int candidatePattern = 0

if barstate.isconfirmed and usable
    closedText := f_time(time_close) + " " + syminfo.timezone
    int chosenKind = 0
    int chosenScore = 0
    int chosenLane = -1
    int chosenDir = 0
    int chosenPattern = 0
    float chosenLo = na
    float chosenHi = na
    int chosenPivot = na
    int chosenKnown = na
    string chosenText = ""
    bool endedThisBar = false
    int eventCount = 0

    for i = 0 to 5
        bool resistance = i % 2 == 0
        bool wasWaiting = array.get(waiting, i)
        float lo = array.get(lows, i)
        float hi = array.get(highs, i)
        int pt = array.get(pivotTimes, i)
        int known = array.get(knownTimes, i)
        int kind = 0
        int direction = 0
        int pattern = 0
        string reason = ""
        float eventLo = lo
        float eventHi = hi
        int eventPivot = pt
        int eventKnown = known

        if wasWaiting
            float wLo = array.get(frozenLo, i)
            float wHi = array.get(frozenHi, i)
            int age = bar_index - array.get(breakBar, i)
            int side = resistance ? 1 : -1
            eventLo := wLo
            eventHi := wHi
            eventPivot := array.get(frozenPivot, i)
            eventKnown := array.get(frozenKnown, i)
            bool cancelled = side == 1 ? close < wLo : close > wHi
            bool touched = low <= wHi and high >= wLo
            bool confirmed = side == 1 ? close > wHi and close > open : close < wLo and close < open
            if age > waitLimit
                kind := 1
                reason := "Retest wait expired"
            else if cancelled
                kind := 1
                reason := "Retest wait cancelled beyond the band"
            else if age > 0 and touched and confirmed
                kind := 3
                pattern := 2
                direction := side
                reason := side == 1 ? "Long break-retest candidate" : "Short break-retest candidate"
            if kind > 0
                array.set(waiting, i, false)
                if not endedThisBar
                    endedText := array.get(names, i) + " · " + f_band(wLo, wHi) + " · age " + str.tostring(age) + " · " + reason + " · " + f_time(time_close)
                    endedThisBar := true
        else if array.get(visible, i) and not array.get(fresh, i)
            bool broke = resistance ? close > hi and close[1] <= hi : close < lo and close[1] >= lo
            bool touched = low <= hi and high >= lo
            bool rejected = resistance ? touched and close < lo and close < open : touched and close > hi and close > open
            if broke
                kind := 2
                direction := resistance ? 1 : -1
                reason := direction == 1 ? "Break above · waiting for a later retest" : "Break below · waiting for a later retest"
                array.set(waiting, i, true)
                array.set(breakBar, i, bar_index)
                array.set(frozenLo, i, lo)
                array.set(frozenHi, i, hi)
                array.set(frozenPivot, i, pt)
                array.set(frozenKnown, i, known)
            else if rejected
                kind := 3
                pattern := 1
                direction := resistance ? -1 : 1
                reason := direction == 1 ? "Long zone-rejection candidate" : "Short zone-rejection candidate"

        if kind > 0
            eventCount += 1
            if kind == 3
                longCandidateNow := longCandidateNow or direction == 1
                shortCandidateNow := shortCandidateNow or direction == -1
            // Candidates first, then breaks, then ended waits.
            // Within a class the higher source interval is displayed first.
            int score = kind * 10 + 6 - i
            if score > chosenScore
                chosenScore := score
                chosenKind := kind
                chosenLane := i
                chosenDir := direction
                chosenPattern := pattern
                chosenLo := eventLo
                chosenHi := eventHi
                chosenPivot := eventPivot
                chosenKnown := eventKnown
                chosenText := reason
        array.set(seenPivot, i, pt)

    bool conflict = longCandidateNow and shortCandidateNow
    previewText := "No candidate on this closed bar"
    if conflict
        eventText := "Both directions matched · no candidate selected"
        previewText := "No preview because directions conflict"
        longCandidateNow := false
        shortCandidateNow := false
    else if chosenLane >= 0
        eventText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\n" + chosenText
        if eventCount > 1
            eventText += " · " + str.tostring(eventCount) + " events on this bar"
        if chosenKind == 3
            candidatePattern := chosenPattern
            float stop = chosenDir == 1 ? swingLow - chartAtr * stopPad : swingHigh + chartAtr * stopPad
            float risk = chosenDir == 1 ? close - stop : stop - close
            if not na(risk) and risk > syminfo.mintick
                float target = close + chosenDir * risk * targetR
                previewText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\nClose " + f_price(close) + " · stop " + f_price(stop) + " · target " + f_price(target) + "\n1R = " + f_price(risk) + " in price"
            else
                previewText := "Pattern matched · preview distance unavailable"
    else
        eventText := "No qualifying event on the last closed bar"

    // Show the highest-priority active wait, even if a newer pivot replaced
    // its original band. The frozen wait remains independent of display bands.
    int active = -1
    for i = 0 to 5
        if active == -1 and array.get(waiting, i)
            active := i
    if active >= 0
        float wLo = array.get(frozenLo, active)
        float wHi = array.get(frozenHi, active)
        bool longWait = active % 2 == 0
        int age = bar_index - array.get(breakBar, active)
        watchText := (longWait ? "Wait for a later touch and close above " + f_price(wHi) : "Wait for a later touch and close below " + f_price(wLo))
        watchText += longWait ? " and above the candle open. Cancels below " + f_price(wLo) : " and below the candle open. Cancels above " + f_price(wHi)
        watchText += " · age " + str.tostring(age) + "/" + str.tostring(waitLimit) + " bars"
        bandText := "Frozen " + array.get(names, active) + " · " + f_band(wLo, wHi)
        originText := "Pivot " + f_time(array.get(frozenPivot, active)) + "\nConfirmed " + f_time(array.get(frozenKnown, active))
        if chosenLane < 0
            bool touchedWait = low <= wHi and high >= wLo
            bool closedOnSide = longWait ? close > wHi : close < wLo
            eventText := not touchedWait ? "No touch of the watched frozen band" : not closedOnSide ? "Touched the watched band · close has not returned to the breakout side" : "Touched the watched band · candle body has not confirmed the direction"
    else if chosenLane >= 0
        bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
        originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
        watchText := chosenKind == 3 ? "Review the candidate and its preview. No order was placed." : "Wait for a new confirmed reaction."
    else
        int nearest = -1
        float distance = na
        for i = 0 to 5
            if array.get(visible, i)
                float lo = array.get(lows, i)
                float hi = array.get(highs, i)
                float d = close < lo ? lo - close : close > hi ? close - hi : 0.0
                if na(distance) or d < distance
                    nearest := i
                    distance := d
        if nearest >= 0
            float lo = array.get(lows, nearest)
            float hi = array.get(highs, nearest)
            bandText := array.get(names, nearest) + " · " + f_band(lo, hi)
            originText := "Pivot " + f_time(array.get(pivotTimes, nearest)) + "\nConfirmed " + f_time(array.get(knownTimes, nearest))
            bool isR = nearest % 2 == 0
            watchText := isR ? "For rejection, touch and close below " + f_price(lo) + " and below the open. A close above " + f_price(hi) + " can start a retest wait." : "For rejection, touch and close above " + f_price(hi) + " and above the open. A close below " + f_price(lo) + " can start a retest wait."
            if array.get(fresh, nearest)
                watchText := "This band is newly available. Wait for a later closed bar."
                eventText := "New confirmed band · first chart bar is excluded from candidates"
            else if low > hi or high < lo
                eventText := "No touch of the nearest visible band"
            else if isR
                eventText := close >= lo ? "Touched the nearest band · no bearish close below it" : "Closed below the band · candle body was not bearish"
            else
                eventText := close <= hi ? "Touched the nearest band · no bullish close above it" : "Closed above the band · candle body was not bullish"
        else
            bandText := "No eligible confirmed band"
            originText := "A pivot needs enough source bars and a nonzero band."
            watchText := "Wait for a confirmed pivot with a usable band."
    int countVisible = 0
    int countWait = 0
    string waits = ""
    for i = 0 to 5
        countVisible += array.get(visible, i) and not array.get(fresh, i) ? 1 : 0
        if array.get(waiting, i)
            countWait += 1
            waits += (waits == "" ? "" : "\n") + array.get(names, i) + " · " + f_band(array.get(frozenLo, i), array.get(frozenHi, i)) + " · age " + str.tostring(bar_index - array.get(breakBar, i))
    sourceNote := str.tostring(countVisible) + " visible bands · " + str.tostring(countWait) + " active waits"
    allWaitText := countWait == 0 ? "No active waits" : waits

color dailyColor = color.rgb(151, 119, 222)
color fourColor = color.rgb(71, 151, 218)
color hourColor = color.rgb(46, 171, 148)
bool v0 = array.get(visible, 0) and not array.get(fresh, 0)
bool v1 = array.get(visible, 1) and not array.get(fresh, 1)
bool v2 = array.get(visible, 2) and not array.get(fresh, 2)
bool v3 = array.get(visible, 3) and not array.get(fresh, 3)
bool v4 = array.get(visible, 4) and not array.get(fresh, 4)
bool v5 = array.get(visible, 5) and not array.get(fresh, 5)
p0a = plot(v0 ? dRL : na, "Daily resistance lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p0b = plot(v0 ? dRH : na, "Daily resistance upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p1a = plot(v1 ? dSL : na, "Daily support lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p1b = plot(v1 ? dSH : na, "Daily support upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p2a = plot(v2 ? hRL : na, "4h resistance lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p2b = plot(v2 ? hRH : na, "4h resistance upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p3a = plot(v3 ? hSL : na, "4h support lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p3b = plot(v3 ? hSH : na, "4h support upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p4a = plot(v4 ? mRL : na, "1h resistance lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p4b = plot(v4 ? mRH : na, "1h resistance upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p5a = plot(v5 ? mSL : na, "1h support lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p5b = plot(v5 ? mSH : na, "1h support upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
fill(p0a, p0b, color=color.new(dailyColor, 86), fillgaps=false)
fill(p1a, p1b, color=color.new(dailyColor, 86), fillgaps=false)
fill(p2a, p2b, color=color.new(fourColor, 87), fillgaps=false)
fill(p3a, p3b, color=color.new(fourColor, 87), fillgaps=false)
fill(p4a, p4b, color=color.new(hourColor, 88), fillgaps=false)
fill(p5a, p5b, color=color.new(hourColor, 88), fillgaps=false)

int pendingLane = -1
for i = 0 to 5
    if usable and pendingLane == -1 and array.get(waiting, i)
        pendingLane := i

// Separate plots prevent a line connecting unrelated frozen bands when the
// highest-priority active wait changes source or direction.
w0a = plot(pendingLane == 0 ? array.get(frozenLo, 0) : na, "Daily resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w0b = plot(pendingLane == 0 ? array.get(frozenHi, 0) : na, "Daily resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w1a = plot(pendingLane == 1 ? array.get(frozenLo, 1) : na, "Daily support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w1b = plot(pendingLane == 1 ? array.get(frozenHi, 1) : na, "Daily support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w2a = plot(pendingLane == 2 ? array.get(frozenLo, 2) : na, "4h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w2b = plot(pendingLane == 2 ? array.get(frozenHi, 2) : na, "4h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w3a = plot(pendingLane == 3 ? array.get(frozenLo, 3) : na, "4h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w3b = plot(pendingLane == 3 ? array.get(frozenHi, 3) : na, "4h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w4a = plot(pendingLane == 4 ? array.get(frozenLo, 4) : na, "1h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w4b = plot(pendingLane == 4 ? array.get(frozenHi, 4) : na, "1h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w5a = plot(pendingLane == 5 ? array.get(frozenLo, 5) : na, "1h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w5b = plot(pendingLane == 5 ? array.get(frozenHi, 5) : na, "1h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
fill(w0a, w0b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w1a, w1b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w2a, w2b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w3a, w3b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w4a, w4b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w5a, w5b, color=color.new(color.yellow, 91), fillgaps=false)

plotshape(showMarkers and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text="Reject ↑", textcolor=chart.fg_color)
plotshape(showMarkers and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text="Reject ↓", textcolor=chart.fg_color)
plotshape(showMarkers and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny, text="Retest ↑", textcolor=chart.fg_color)
plotshape(showMarkers and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="Retest ↓", textcolor=chart.fg_color)
alertcondition(longCandidateNow and barstate.isconfirmed, "Zone long candidate", "QSS zone study: long candidate on {{ticker}}. No order placed.")
alertcondition(shortCandidateNow and barstate.isconfirmed, "Zone short candidate", "QSS zone study: short candidate on {{ticker}}. No order placed.")

var array<label> zoneLabels = array.new<label>(6, na)
var table panel = table.new(position.bottom_right, 2, panelView == "Detail" ? 11 : 7, border_width=1, border_color=color.new(color.gray, 60))
if barstate.islast
    for i = 0 to 5
        label prior = array.get(zoneLabels, i)
        if not na(prior)
            label.delete(prior)
        label newLabel = na
        if usable and showZoneLabels and array.get(visible, i) and not array.get(fresh, i)
            color c = i < 2 ? dailyColor : i < 4 ? fourColor : hourColor
            newLabel := label.new(bar_index + 2, (array.get(lows, i) + array.get(highs, i)) / 2, array.get(tags, i), xloc=xloc.bar_index, style=label.style_label_left, color=c, textcolor=color.white, size=size.tiny)
        array.set(zoneLabels, i, newLabel)
    color head = color.rgb(38, 51, 68)
    color body = color.rgb(20, 29, 40)
    string status = usable ? eventText : "Paused · use a standard 5-minute chart"
    table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=head, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 1, 0, panelView == "Detail" ? standardSymbol + " · " + boundary : "Study · no orders", bgcolor=head, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 1, "Last closed bar", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 1, usable ? f_wrap(closedText, 38) : "Standard 5-minute chart required", bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 2, "What happened", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 2, f_wrap(status, 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 3, "What to watch", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 3, f_wrap(usable ? watchText : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 4, "Band", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 4, f_wrap(usable ? bandText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 5, f_wrap(usable ? previewText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
    table.cell(panel, 0, 6, "Chart key", bgcolor=head, text_color=color.white)
    table.cell(panel, 1, 6, "D / 4h / 1h = source interval\nres = resistance · sup = support\n↑ / ↓ = candidate direction", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
    if panelView == "Detail"
        table.cell(panel, 0, 7, "Source", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 7, f_wrap(usable ? originText + "\n" + sourceNote : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
        table.cell(panel, 0, 8, "Active waits", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 8, f_wrap(usable ? allWaitText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
        table.cell(panel, 0, 9, "Last ended wait", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 9, f_wrap(usable ? endedText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
        table.cell(panel, 0, 10, "Study only", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 10, "Candidates are not orders or fills.", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
```

### qss_zone_guide_reading_practice.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS Zone Guide reading practice</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101923;color:#eef4fa;font:16px/1.55 system-ui,sans-serif}main{max-width:900px;margin:auto;padding:26px 16px 48px}h1,h2{line-height:1.2}h1{font-size:clamp(2rem,5vw,3rem);margin:.2em 0}h2{font-size:1.35rem;margin:0 0 10px}.tag{color:#8de0d0;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;font-weight:700}.muted{color:#c0d0df}.card{background:#1a2836;border:1px solid #405568;border-radius:14px;padding:18px;margin:16px 0}.steps{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0}button,select{font:inherit;color:#eef4fa;background:#101923;border:1px solid #657b90;border-radius:8px;padding:8px 12px}button{cursor:pointer}button[aria-current=step]{border-color:#8de0d0;color:#8de0d0;background:#233d42}button:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #ffcf78;outline-offset:3px}button:disabled{opacity:.5;cursor:default}select{display:block;width:100%;margin:7px 0 12px}svg{display:block;width:100%;background:#101923;border-radius:9px}.callout{border-left:4px solid #8de0d0;background:#223942;padding:12px 14px;border-radius:5px;margin-top:12px}.legend{display:flex;gap:12px;flex-wrap:wrap;color:#c0d0df;font-size:.9rem;margin:10px 0}.swatch{display:inline-block;width:12px;height:12px;margin-right:5px;border:1px solid #fff}table{border-collapse:collapse;width:100%;font-size:.9rem}th,td{text-align:left;padding:6px;border-bottom:1px solid #405568}a{color:#a8d0ff}summary{cursor:pointer}.small{font-size:.9rem}
</style>
</head>
<body><main>
<div class="tag">QSS · chart practice</div>
<h1>Read a zone guide</h1>
<p class="muted">Walk through seven fictional chart moments. Read the candle and choose what the guide can know before opening the explanation. This lesson sends no orders and gives no trade recommendations.</p>
<section class="card">
<h2>Start with the chart</h2>
<p>The vertical axis shows price. The horizontal axis shows time. A candle’s body connects its open and close. Its thin line reaches the high and low. The line can show that price touched a level, but it cannot reveal every move within the candle.</p>
<p class="muted small">A source interval such as 1h tells you where a zone came from. The guide’s later decisions use closed 5-minute candles.</p>
</section>
<section class="card">
<div class="tag">Practice moments</div>
<div id="steps" class="steps" aria-label="Choose a practice moment"></div>
<h2 id="sceneTitle"></h2>
<p id="context" class="muted"></p>
<svg id="chart" viewBox="0 0 680 310" role="img" aria-labelledby="chartTitle chartDescription"><title id="chartTitle">Fictional candle chart</title><desc id="chartDescription"></desc></svg>
<div class="legend"><span><i class="swatch" style="background:#56c5ad"></i>Close above open</span><span><i class="swatch" style="background:#ef827c"></i>Close below open</span><span><i class="swatch" style="background:#b69bfa"></i>Confirmed example band</span></div>
<details><summary>Read candle prices as a table</summary><table><thead><tr><th scope="col">Candle</th><th scope="col">Open</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Close</th></tr></thead><tbody id="prices"></tbody></table></details>
</section>
<section class="card">
<h2>What does the guide know?</h2>
<label for="choice">Choose an observation</label>
<select id="choice"><option value="">Select an observation</option></select>
<button id="reveal" disabled>Show explanation</button>
<div id="feedback" class="callout" aria-live="polite" hidden></div>
<div class="steps"><button id="previous">Previous moment</button><button id="next">Next moment</button></div>
</section>
<section class="card">
<h2>Read the actual panel</h2>
<p>Read <strong>Last closed bar</strong>, <strong>What happened</strong>, <strong>What to watch</strong>, <strong>Band</strong> and <strong>Preview only</strong> in that order. The panel describes the latest completed bar. Moving the chart cursor does not change its decision.</p>
<p class="muted">The examples assume no competing zones or other active waits. The guide can suppress overlapping bands and can display a conflict. An upward or downward candidate is an observation under the draft’s rules. A preview is a planned price calculation. A real fill can differ or never occur.</p>
</section>
</main>
<script>
const scenes=[
 {name:'Possible pivot',context:'A possible 1-hour resistance pivot has formed. Its three right-side source candles have not closed.',labels:['−3','−2','−1','Pivot?'],bars:[[100.2,102,99.8,101.1],[101.1,103,100.6,102.2],[102.2,103.5,101.4,102.7],[100.8,104,100.2,101.2]],band:false,choices:['A confirmed band is available','The pivot is still unconfirmed','A retest candidate occurred'],answer:1,why:'The high alone does not confirm the pivot. With the default three right-side source bars, the guide must wait for those bars to close. The first chart bar receiving a new pivot is excluded from new events.'},
 {name:'Touch only',context:'A confirmed 1-hour resistance band runs from 101.2 to 104.0. There is no active wait.',labels:['Prior','Closed'],bars:[[101.7,102.9,101.5,102.5],[102.5,103.8,102.0,102.8]],band:true,choices:['A short rejection candidate','A long break has started','The band was touched without a rejection'],answer:2,why:'The last candle overlaps the band, but its close is still inside. A resistance rejection needs a close below 101.2 and below the candle open. Touching alone is insufficient.'},
 {name:'Rejection',context:'The same confirmed resistance band is available. The last candle is closed and no wait is active.',labels:['Prior','Closed'],bars:[[101.7,102.9,101.5,102.5],[102.5,103.8,100.7,100.9]],band:true,choices:['A short rejection candidate','A long retest candidate','A new band is still forming'],answer:0,why:'The candle overlaps the band and closes at 100.9, below 101.2 and below its 102.5 open. The draft marks a short rejection candidate. A candidate is not a fill.'},
 {name:'Break',context:'The confirmed resistance band is stable. The previous close was 102.5 and the next candle closes above the band.',labels:['Prior','Break'],bars:[[102.1,102.8,101.8,102.5],[103.6,105.6,103.4,105.3]],band:true,choices:['A long retest has already happened','A long retest wait can begin','The band was never crossed'],answer:1,why:'The close crosses above 104.0 from at or below it. The guide freezes the band and starts a wait. The break candle cannot also be the later retest.'},
 {name:'Later retest',context:'A prior break started a long wait on the frozen 101.2–104.0 band. This later candle is within the wait limit.',labels:['Break','Later'],bars:[[103.6,105.6,103.4,105.3],[104.9,105.8,103.7,105.2]],band:true,choices:['The wait must cancel','Only the original break is known','A long retest candidate'],answer:2,why:'The later low reaches 103.7 inside the band. The close at 105.2 is above 104.0 and above the 104.9 open. These conditions match the draft’s long retest rule.'},
 {name:'Cancellation',context:'A long wait exists after the break. The later closed candle falls below the frozen band.',labels:['Break','Later'],bars:[[103.6,105.6,103.4,105.3],[104.6,104.7,100.5,100.9]],band:true,choices:['The long wait cancels','A long retest candidate','The wait remains active'],answer:0,why:'The close at 100.9 is below the lower edge of 101.2. The long wait cancels. The guide does not count this candle as a long retest.'},
 {name:'Expiry',context:'The default wait limit is 20 chart bars. The omitted bars did not touch the band. The latest bar is age 21.',labels:['Break','Age 21'],bars:[[103.6,105.6,103.4,105.3],[106,106.8,105.2,106.3]],band:true,choices:['The old wait remains active','The wait expires','A long retest candidate'],answer:1,why:'Age 20 can still qualify. At age 21 the wait expires before checking for a retest. No candidate is created from this expired wait.'}
];
const $=id=>document.getElementById(id),ns='http://www.w3.org/2000/svg';let current=0;
function draw(scene){
 const svg=$('chart');while(svg.children.length>2)svg.lastChild.remove();
 const y=p=>265-(p-99)/8*238;
 function add(tag,attrs,text){const node=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))node.setAttribute(k,v);if(text!==undefined)node.textContent=text;svg.appendChild(node);}
 for(let p=99;p<=107;p++){add('line',{x1:54,x2:657,y1:y(p),y2:y(p),stroke:'#344656'});add('text',{x:45,y:y(p)+4,fill:'#c0d0df','text-anchor':'end','font-size':12},p);}
 if(scene.band){add('rect',{x:54,y:y(104),width:603,height:y(101.2)-y(104),fill:'#b69bfa','fill-opacity':.25,stroke:'#c8b7ff','stroke-dasharray':'5 4'});add('text',{x:650,y:y(104)-5,fill:'#dfd3ff','text-anchor':'end','font-size':12},'Band 101.2–104.0');}
 const spacing=600/Math.max(scene.bars.length,3);
 scene.bars.forEach(([o,h,l,c],i)=>{const x=55+spacing*(i+.5),color=c>=o?'#56c5ad':'#ef827c';add('line',{x1:x,x2:x,y1:y(h),y2:y(l),stroke:color,'stroke-width':2});add('rect',{x:x-15,y:Math.min(y(o),y(c)),width:30,height:Math.max(2,Math.abs(y(o)-y(c))),fill:color,rx:2});add('text',{x,y:290,fill:'#c0d0df','text-anchor':'middle','font-size':13},scene.labels[i]);});
 $('chartDescription').textContent=scene.band?'Fictional candles with a confirmed band from 101.2 to 104.0. Candle prices are available in the table.':'Fictional source candles. The possible pivot has no confirmed band. Candle prices are available in the table.';
}
function render(){
 const s=scenes[current];$('sceneTitle').textContent=(current+1)+' · '+s.name;$('context').textContent=s.context;
 document.querySelectorAll('#steps button').forEach((b,i)=>{if(i===current)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');});
 $('prices').replaceChildren();s.bars.forEach((bar,i)=>{const row=document.createElement('tr');[s.labels[i],...bar.map(n=>n.toFixed(1))].forEach(v=>{const cell=document.createElement('td');cell.textContent=v;row.appendChild(cell);});$('prices').appendChild(row);});
 $('choice').replaceChildren(new Option('Select an observation',''));s.choices.forEach((v,i)=>$('choice').add(new Option(v,String(i))));
 $('feedback').hidden=true;$('feedback').textContent='';$('reveal').disabled=true;$('previous').disabled=current===0;$('next').disabled=current===scenes.length-1;draw(s);
}
scenes.forEach((s,i)=>{const b=document.createElement('button');b.textContent=(i+1)+' · '+s.name;b.addEventListener('click',()=>{current=i;render();});$('steps').appendChild(b);});
$('choice').addEventListener('change',()=>{$('reveal').disabled=$('choice').value==='';$('feedback').hidden=true;});
$('reveal').addEventListener('click',()=>{const s=scenes[current];$('feedback').textContent=($('choice').value===String(s.answer)?'That matches the rule. ':'The rule points to “'+s.choices[s.answer]+'”. ')+s.why;$('feedback').hidden=false;});
$('previous').addEventListener('click',()=>{if(current>0){current--;render();}});$('next').addEventListener('click',()=>{if(current<scenes.length-1){current++;render();}});render();
</script>
</body>
</html>
```

## QSS C2a source receipt and FVG tutorial review · 2026-12-18

Reviewed public automatic captions for JonyTrading's FVG indicator tutorial and TradeSmart's FVG strategy tutorial. The former explains source intervals and historical fill displays. The latter separates trigger, reset, stop, target and costs. The creators' examples and claimed returns were not independently verified. The detailed report maps the lessons to QSS.

A local C2a display draft distinguishes the latest completed source close, the source of an active setup and the last modeled event. It shows the latest and preceding relative-volume ratios, the selected ratio, the configured average length and the gate result. Guided and Detail views explain model state and estimated risk. Signal rules are intended to remain unchanged. The original trading files remain untouched. The exact C2a draft is uncompiled and unrendered, and no parity or performance tests were run.

The C2a Pine blob is `f14b1862a259c05d0df9d7f3eb367dbafaf02e50` and SHA-256 is `3a74ba97124d48fad673755bbfa0d5bb8223d890479451327ceed4b35a4a2036`. The fictional practice lesson covers older events, latest volume, missing data and an active waiting setup.

The user authorized the separate zone-learning draft for an unsaved chart inspection. TradingView opened the saved QSS layout with automatic saving enabled. No draft was pasted or chart changed. Permission to temporarily disable automatic saving and restore it after inspection is pending.

### qss_fvg_source_receipt_draft.pine

```pine
//@version=6
indicator("QSS FVG C2a [Source Receipt Draft]", shorttitle="C2a Guide", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)

// ==========================================
// --- A. INPUTS
// ==========================================

// Core Signal (C2a research defaults: 1h FVG + RVOL >= 1.5; standard OHLC calculations)
grp_sig = "1. Signal Engine (C2a defaults)"
signal_tf       = input.timeframe("60", "Signal Timeframe (C2a default=1h)", group=grp_sig, tooltip="The larger chart interval used to find the setup. The C2a default is 1 hour; use a 5-minute chart for its intended entry tracking.")
fvg_min_atr     = input.float(0.30, "Min FVG Gap (Signal ATR)", minval=0.05, step=0.05, group=grp_sig, tooltip="A gap must be at least this fraction of the signal-timeframe ATR. FVG means the three-candle price-gap pattern used by this script.")
atr_len         = input.int(14, "ATR Length (RMA)", minval=1, group=grp_sig, tooltip="Bars used to estimate recent price movement. Changing it changes gap and stop calculations.")
use_rvol        = input.bool(true, "Require Volume Spike (RVOL >= Threshold)?", group=grp_sig, tooltip="When on, a setup needs enough volume compared with its recent average. Some feeds provide tick volume or no usable volume.")
vol_len         = input.int(20, "Volume SMA Length", minval=1, group=grp_sig, tooltip="Number of signal-timeframe bars used for the volume average. The C2a default is 20.")
rvol_thresh     = input.float(1.50, "RVOL Threshold", minval=1.0, step=0.1, group=grp_sig, tooltip="Minimum volume-to-average multiple. 1.5 means volume must be at least one and a half times its recent average.")
rvol_lookback2  = input.bool(true, "Use max(RVOL[0], RVOL[1]) (C2a Spec)?", group=grp_sig, tooltip="When on, the current or immediately previous signal bar can satisfy the volume condition. This is part of the researched C2a default.")
fail_closed_vol = input.bool(true, "Fail-Closed When Volume Unavailable?", group=grp_sig, tooltip="When on, the script will not arm new setups if the feed has no usable volume data.")

// Entry & Trade Management
grp_trade = "2. 5m Execution, Stop & Targets"
entry_mode      = input.string("Passive Limit (Recommended)", "Entry Trigger Mode", options=["Passive Limit (Recommended)", "5m Reclaim Confirm"], group=grp_trade, tooltip="Passive Limit waits for price to touch or cross the entry level. Reclaim Confirm waits for a touch, a close back to the trade side, then a qualifying next-bar open.")
entry_depth_pct = input.float(0.0, "Limit Depth % Inside FVG (0=Front Edge)", minval=0.0, maxval=80.0, step=5.0, group=grp_trade, tooltip="Moves the planned entry farther inside the marked gap. Zero uses its front edge. Changing this creates a custom setup.")
reclaim_band    = input.float(0.25, "Reclaim Max Open Dist (Signal ATR)", minval=0.05, step=0.05, group=grp_trade, tooltip="Maximum distance from the entry level for the next chart bar's open in Reclaim Confirm mode.")
mit_bars        = input.int(16, "Max Signal-TF Bars Waiting For Fill", minval=1, maxval=100, group=grp_trade, tooltip="How many signal-timeframe bars a pending setup may wait. With the default 1-hour signal timeframe, 16 bars is up to 16 hours, not 16 five-minute bars.")
sl_buffer_atr   = input.float(0.20, "Structural SL Buffer (Signal ATR)", minval=0.0, step=0.05, group=grp_trade, tooltip="Extra distance beyond the setup's structural stop anchor, measured in signal-timeframe ATR. Changes the planned stop.")
min_risk_atr    = input.float(0.50, "Min Stop Distance (Signal ATR)", minval=0.1, step=0.05, group=grp_trade, tooltip="Minimum entry-to-stop distance. If the structural stop would be closer, the model moves the stop farther away to meet this minimum. This changes stop, target, and size estimates.")
max_risk_atr    = input.float(2.50, "Max Stop Distance (Signal ATR)", minval=0.5, step=0.1, group=grp_trade, tooltip="Maximum entry-to-stop distance. If the structural stop would be farther, the model caps the distance, which can place the stop closer than the structural anchor. This changes stop, target, and size estimates.")
tp1_rr          = input.float(1.50, "TP1 Reference R-Multiple (Visual)", minval=0.5, step=0.25, group=grp_trade, tooltip="TP1 is a visual reference only. R is the distance from modeled entry to stop; this indicator tracks TP2 as its main target.")
tp2_rr          = input.float(2.50, "TP2 Primary Target R-Multiple (C2a=2.5)", minval=0.5, step=0.25, group=grp_trade, tooltip="Main target measured in multiples of the modeled entry-to-stop distance. The C2a default is 2.5R; it is not a win probability or return guarantee.")
overlap_mode    = input.string("Ignore While Active", "New Signal While Setup Active", options=["Ignore While Active", "Replace Pending"], group=grp_trade, tooltip="When another setup appears while one is pending, either ignore it or cancel and replace the pending setup. It does not replace an open modeled trade.")
keep_history    = input.bool(true, "Keep Historical Golden Zones on Chart?", group=grp_trade, tooltip="Display only: keep or remove completed setup drawings. This does not change signal, fill, stop, or target calculations.")

// Example risk-sizing inputs. Verify all contract settings with the broker.
grp_risk = "3. Risk Sizing (Example Account)"
acct_size       = input.float(10000.0, "Account Size (USD)", minval=100.0, step=500.0, group=grp_risk, tooltip="Example account value in USD. The script converts symbol-currency point value to USD with TradingView's daily currency rate when available. Verify the broker contract details.")
risk_pct        = input.float(0.50, "Risk Per Trade (%)", minval=0.05, maxval=5.0, step=0.05, group=grp_risk, tooltip="Sets the intended risk budget for the size estimate. It does not cap actual loss; gaps, costs, and broker rules can change the result.")
contract_mult   = input.float(1.0, "Contract/Lot Multiplier Override", minval=0.0001, step=0.1, group=grp_risk, tooltip="Broker-specific multiplier for the contract/lot unit relative to TradingView's point value. Currency conversion to USD is automatic where available; do not use this input as an FX rate. Verify it with the broker.")
min_lot         = input.float(0.01, "Broker Min Lot / Unit", minval=0.0001, step=0.01, group=grp_risk, tooltip="Smallest size your broker accepts for this exact symbol. Verify before using the estimate.")
lot_step        = input.float(0.01, "Broker Lot / Unit Step", minval=0.0001, step=0.01, group=grp_risk, tooltip="Increment your broker accepts when changing size. Verify this symbol's contract specification.")

// Visual UX (Preserved Golden Zone + TP1/TP2 Style)
grp_ux = "4. Golden Zone & Dashboard UX"
golden_color_long  = input.color(color.new(color.green, 85), "Golden Zone Long", group=grp_ux, tooltip="Changes the long setup zone's chart color only. It does not change the model.")
golden_color_short = input.color(color.new(color.red, 85), "Golden Zone Short", group=grp_ux, tooltip="Changes the short setup zone's chart color only. It does not change the model.")
line_extend_bars   = input.int(12, "TP/SL Line Extend Bars", minval=0, maxval=60, group=grp_ux, tooltip="How far the stop/target drawings extend to the right. Display only; it does not extend an order or change its validity.")
show_tp1_line      = input.bool(true, "Show TP1 Reference Line (Dotted)", group=grp_ux, tooltip="Shows or hides the TP1 reference drawing. In this indicator TP1 is visual only; the model's main exit is TP2.")
show_dashboard     = input.bool(true, "Show Dashboard?", group=grp_ux, tooltip="Show or hide the explanation and risk-estimate panel. This does not change signals or calculations.")
dashboard_view     = input.string("Guided", "Dashboard View", options=["Guided", "Detail"], group=grp_ux, tooltip="Guided explains the latest closed source and model state. Detail adds calculation and evidence notes.")

// ==========================================
// --- B. STANDARD OHLC & HTF C2a ENGINE
// ==========================================
// Strips Heikin Ashi / non-standard modifiers so FVGs, RVOL, fills, SL & TP use true OHLC prices.

string std_sym = ticker.standard(syminfo.tickerid)

[std_o, std_h, std_l, std_c] = request.security(std_sym, timeframe.period, [open, high, low, close])

f_htf_fvg(float _min_atr, int _atr_n, int _vol_n, float _rv_thr, bool _rv2, bool _use_rv, bool _fc_vol, float _sl_buf) =>
    float _eps = math.max(nz(close, 1.0) * 1e-7, 1e-9)
    float _atr = math.max(ta.rma(ta.tr(true), _atr_n), _eps)
    float _avg_v = ta.sma(volume, _vol_n)
    bool _v_ok = not na(volume) and volume > 0 and not na(_avg_v) and _avg_v > 0
    float _rv_now = _v_ok ? (volume / _avg_v) : 0.0
    float _rv_prev = nz(_rv_now[1], 0.0)
    float _rv_eff = _rv2 ? math.max(_rv_now, _rv_prev) : _rv_now
    bool _v_gate = not _use_rv ? true : (_v_ok ? (_rv_eff >= _rv_thr) : (not _fc_vol))
    float _bgap = bar_index >= 2 ? (low - high[2]) : 0.0
    float _sgap = bar_index >= 2 ? (low[2] - high) : 0.0
    bool _bull = bar_index >= 2 and (_bgap >= _min_atr * _atr) and (close[1] > open[1]) and _v_gate
    bool _bear = bar_index >= 2 and (_sgap >= _min_atr * _atr) and (close[1] < open[1]) and _v_gate
    float _zt = _bull ? low : (_bear ? low[2] : na)
    float _zb = _bull ? high[2] : (_bear ? high : na)
    float _anc = _bull ? (low[1] - _sl_buf * _atr) : (_bear ? (high[1] + _sl_buf * _atr) : na)
    // Return only completed signal-timeframe values; paired with lookahead_on below.
    float _bull_gap_atr = math.max(_bgap, 0.0) / _atr
    float _bear_gap_atr = math.max(_sgap, 0.0) / _atr
    bool _bull_middle_dir = close[1] > open[1]
    bool _bear_middle_dir = close[1] < open[1]
    [time[1], _bull[1], _bear[1], _zt[1], _zb[1], _anc[1], _atr[1], _rv_eff[1], _v_ok[1], close[1], _bull_gap_atr[1], _bear_gap_atr[1], _bull_middle_dir[1], _bear_middle_dir[1], _rv_now[1], _rv_prev[1], _v_ok[2], time_close[1]]

[htf_t, htf_bull, htf_bear, htf_zt, htf_zb, htf_anc, htf_atr, htf_rvol, htf_vol_ok, htf_close, htf_bull_gap_atr, htf_bear_gap_atr, htf_bull_middle_dir, htf_bear_middle_dir, htf_rv_now, htf_rv_prev, htf_prev_vol_ok, htf_close_time] = request.security(std_sym, signal_tf, f_htf_fvg(fvg_min_atr, atr_len, vol_len, rvol_thresh, rvol_lookback2, use_rvol, fail_closed_vol, sl_buffer_atr), lookahead=barmerge.lookahead_on)

if timeframe.in_seconds(timeframe.period) >= timeframe.in_seconds(signal_tf)
    runtime.error("Chart timeframe must be lower than the signal timeframe. Default: 5m chart with 1h signal.")

bool is_new_htf = ta.change(htf_t) != 0
bool raw_sig_bull = barstate.isconfirmed and is_new_htf and htf_bull
bool raw_sig_bear = barstate.isconfirmed and is_new_htf and htf_bear

int sig_sec = timeframe.in_seconds(signal_tf)
int cht_sec = math.max(1, timeframe.in_seconds(timeframe.period))
int tf_ratio = math.max(1, int(math.round(sig_sec / cht_sec)))
int box_bars_fwd = math.min(450, mit_bars * tf_ratio)

// ==========================================
// --- C. STATE MACHINE (IDLE -> PENDING -> OPEN)
// ==========================================

var int state = 0                 // 0=IDLE, 1=PENDING, 2=OPEN
var int active_side = 0
var int armed_bar = na
var int htf_bars_waiting = 0
var bool reclaim_armed = false
var float sig_atr = na
var float fvg_top = na
var float fvg_bot = na
var float struct_sl_anchor = na
var float limit_px = na
var float inv_sl_px = na
var float inv_tp_px = na
var float fill_px = na
var float sl_px = na
var float tp1_px = na
var float tp2_px = na
var float trade_risk_pts = na
var float trade_risk_atr = na
var string last_event = "NONE"
var int last_event_time = na
var int setup_source_close_time = na
var int hist_armed = 0
var int hist_filled = 0
var int hist_wins = 0
var int hist_losses = 0

var box golden_box = na
var box entry_box = na
var line sl_line = na
var line tp1_line = na
var line tp2_line = na
var label sl_lbl = na
var label tp1_lbl = na
var label tp2_lbl = na

f_clear_drawings() =>
    if not na(golden_box)
        box.delete(golden_box)
    if not na(entry_box)
        box.delete(entry_box)
    if not na(sl_line)
        line.delete(sl_line)
    if not na(tp1_line)
        line.delete(tp1_line)
    if not na(tp2_line)
        line.delete(tp2_line)
    if not na(sl_lbl)
        label.delete(sl_lbl)
    if not na(tp1_lbl)
        label.delete(tp1_lbl)
    if not na(tp2_lbl)
        label.delete(tp2_lbl)

f_close_drawings(bool _keep_boxes, int _end_bar) =>
    if not _keep_boxes
        f_clear_drawings()
    else
        if not na(golden_box)
            box.set_right(golden_box, _end_bar)
        if not na(entry_box)
            box.set_right(entry_box, _end_bar)
        if not na(sl_line)
            line.set_x2(sl_line, _end_bar)
        if not na(tp1_line)
            line.set_x2(tp1_line, _end_bar)
        if not na(tp2_line)
            line.set_x2(tp2_line, _end_bar)
        if not na(sl_lbl)
            label.delete(sl_lbl)
        if not na(tp1_lbl)
            label.delete(tp1_lbl)
        if not na(tp2_lbl)
            label.delete(tp2_lbl)

f_draw_setup(int _side, float _ztop, float _zbot, float _lim, float _sl, float _tp1, float _tp2, int _start_bar, int _end_box_bar) =>
    float _risk = math.abs(_lim - _sl)
    float _inner_h = math.max((_ztop - _zbot) * 0.25, _risk * 0.15)
    float _in_top = math.min(_ztop, _lim + _inner_h * 0.5)
    float _in_bot = math.max(_zbot, _lim - _inner_h * 0.5)
    int _line_end = _end_box_bar + line_extend_bars
    color _bg = _side == 1 ? golden_color_long : golden_color_short
    color _bd = _side == 1 ? color.new(color.green, 35) : color.new(color.red, 35)
    color _in_bd = _side == 1 ? color.new(color.lime, 0) : color.new(color.maroon, 0)
    color _in_bg = _side == 1 ? color.new(color.lime, 88) : color.new(color.maroon, 88)
    box _gbox = box.new(_start_bar, _ztop, _end_box_bar, _zbot, border_color=_bd, bgcolor=_bg)
    box _ebox = box.new(_start_bar, _in_top, _end_box_bar, _in_bot, border_color=_in_bd, bgcolor=_in_bg)
    line _sll = line.new(_start_bar, _sl, _line_end, _sl, color=color.red, width=2)
    line _t1l = show_tp1_line ? line.new(_start_bar, _tp1, _line_end, _tp1, color=color.orange, width=1, style=line.style_dotted) : line(na)
    line _t2l = line.new(_start_bar, _tp2, _line_end, _tp2, color=color.teal, width=2)
    label _slb = label.new(_line_end, _sl, "SL", style=label.style_label_left, color=color.red, textcolor=color.white, size=size.tiny)
    label _t1b = show_tp1_line ? label.new(_line_end, _tp1, "TP1 (Ref)", style=label.style_label_left, color=color.orange, textcolor=color.white, size=size.tiny) : label(na)
    label _t2b = label.new(_line_end, _tp2, "TP2 (" + str.tostring(tp2_rr, "#.##") + "R)", style=label.style_label_left, color=color.teal, textcolor=color.white, size=size.tiny)
    [_gbox, _ebox, _sll, _t1l, _t2l, _slb, _t1b, _t2b]

bool ev_arm_long = false
bool ev_arm_short = false
bool ev_fill_long = false
bool ev_fill_short = false
bool ev_win_tp2 = false
bool ev_loss_sl = false
bool ev_expired = false
bool trade_closed_this_bar = false

if barstate.isconfirmed
    // 1. Pending state on standard OHLC
    if state == 1 and bar_index > armed_bar
        if is_new_htf
            htf_bars_waiting += 1

        bool filled_now = false
        bool invalidated_now = false
        float px_fill = na

        if entry_mode == "Passive Limit (Recommended)"
            if active_side == 1
                if std_o <= inv_sl_px or std_o >= inv_tp_px
                    invalidated_now := true
                else if std_o <= limit_px
                    filled_now := true
                    px_fill := std_o
                else if std_l <= limit_px
                    filled_now := true
                    px_fill := limit_px
                else if std_l <= inv_sl_px or std_h >= inv_tp_px
                    invalidated_now := true
            else
                if std_o >= inv_sl_px or std_o <= inv_tp_px
                    invalidated_now := true
                else if std_o >= limit_px
                    filled_now := true
                    px_fill := std_o
                else if std_h >= limit_px
                    filled_now := true
                    px_fill := limit_px
                else if std_h >= inv_sl_px or std_l <= inv_tp_px
                    invalidated_now := true
        else
            // 5m Reclaim Confirm (GPT Spec A):
            // Previous bar closed after reclaiming edge -> enter at this bar's standard open if inside band
            if reclaim_armed
                bool in_band = active_side == 1 ? (std_o >= limit_px and std_o <= limit_px + reclaim_band * sig_atr) : (std_o <= limit_px and std_o >= limit_px - reclaim_band * sig_atr)
                bool sl_broken = active_side == 1 ? (std_o <= struct_sl_anchor) : (std_o >= struct_sl_anchor)
                if in_band and not sl_broken
                    filled_now := true
                    px_fill := std_o
                else
                    invalidated_now := true
            else
                // Check if parent SL or TP broken before first touch, or first touch fails reclaim
                bool pre_inv = active_side == 1 ? (std_l <= struct_sl_anchor or std_h >= inv_tp_px) : (std_h >= struct_sl_anchor or std_l <= inv_tp_px)
                bool touched = active_side == 1 ? (std_l <= limit_px) : (std_h >= limit_px)
                if pre_inv
                    invalidated_now := true
                else if touched
                    bool reclaimed = active_side == 1 ? (std_c > limit_px) : (std_c < limit_px)
                    if reclaimed
                        reclaim_armed := true
                    else
                        invalidated_now := true

        if invalidated_now
            f_close_drawings(keep_history, bar_index)
            ev_expired := true
            last_event := "INVALIDATED"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            reclaim_armed := false
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na
        else if filled_now
            float raw_d = active_side == 1 ? (px_fill - struct_sl_anchor) : (struct_sl_anchor - px_fill)
            float clamped_d = math.max(min_risk_atr * sig_atr, math.min(max_risk_atr * sig_atr, raw_d))
            float live_sl = px_fill - active_side * clamped_d
            float live_tp1 = px_fill + active_side * clamped_d * tp1_rr
            float live_tp2 = px_fill + active_side * clamped_d * tp2_rr

            bool same_bar_sl = active_side == 1 ? (std_l <= live_sl) : (std_h >= live_sl)
            hist_filled += 1
            if same_bar_sl
                f_close_drawings(keep_history, bar_index)
                hist_losses += 1
                ev_loss_sl := true
                trade_closed_this_bar := true
                last_event := active_side == 1 ? "FILL+SL LONG" : "FILL+SL SHORT"
                last_event_time := time_close
                state := 0
                active_side := 0
                armed_bar := na
                htf_bars_waiting := 0
                reclaim_armed := false
                limit_px := na
                inv_sl_px := na
                inv_tp_px := na
                fill_px := na
                sl_px := na
                tp1_px := na
                tp2_px := na
                trade_risk_pts := na
                trade_risk_atr := na
            else
                state := 2
                reclaim_armed := false
                fill_px := px_fill
                sl_px := live_sl
                tp1_px := live_tp1
                tp2_px := live_tp2
                trade_risk_pts := clamped_d
                trade_risk_atr := clamped_d / sig_atr
                if active_side == 1
                    ev_fill_long := true
                    last_event := "OPEN LONG"
                    last_event_time := time_close
                else
                    ev_fill_short := true
                    last_event := "OPEN SHORT"
                    last_event_time := time_close
                int x_end = math.max(bar_index + line_extend_bars, armed_bar + box_bars_fwd)
                if not na(sl_line)
                    line.set_xy1(sl_line, armed_bar, sl_px)
                    line.set_xy2(sl_line, x_end, sl_px)
                if not na(sl_lbl)
                    label.set_xy(sl_lbl, x_end, sl_px)
                if not na(tp1_line)
                    line.set_xy1(tp1_line, armed_bar, tp1_px)
                    line.set_xy2(tp1_line, x_end, tp1_px)
                if not na(tp1_lbl)
                    label.set_xy(tp1_lbl, x_end, tp1_px)
                if not na(tp2_line)
                    line.set_xy1(tp2_line, armed_bar, tp2_px)
                    line.set_xy2(tp2_line, x_end, tp2_px)
                if not na(tp2_lbl)
                    label.set_xy(tp2_lbl, x_end, tp2_px)
        else if htf_bars_waiting >= mit_bars and not reclaim_armed
            f_close_drawings(keep_history, bar_index)
            ev_expired := true
            last_event := "EXPIRED"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            reclaim_armed := false
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na

    // 2. Open trade state on standard OHLC
    else if state == 2
        int live_end = bar_index + line_extend_bars
        if not na(sl_line)
            line.set_x2(sl_line, live_end)
        if not na(sl_lbl)
            label.set_x(sl_lbl, live_end)
        if not na(tp1_line)
            line.set_x2(tp1_line, live_end)
        if not na(tp1_lbl)
            label.set_x(tp1_lbl, live_end)
        if not na(tp2_line)
            line.set_x2(tp2_line, live_end)
        if not na(tp2_lbl)
            label.set_x(tp2_lbl, live_end)

        bool sl_hit = active_side == 1 ? (std_l <= sl_px) : (std_h >= sl_px)
        bool tp2_hit = active_side == 1 ? (std_h >= tp2_px) : (std_l <= tp2_px)

        if sl_hit
            f_close_drawings(keep_history, bar_index)
            hist_losses += 1
            ev_loss_sl := true
            trade_closed_this_bar := true
            last_event := active_side == 1 ? "SL LONG" : "SL SHORT"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na
        else if tp2_hit
            f_close_drawings(keep_history, bar_index)
            hist_wins += 1
            ev_win_tp2 := true
            trade_closed_this_bar := true
            last_event := active_side == 1 ? "TP2 LONG" : "TP2 SHORT"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na

    // 3. Arm new 1h C2a setup on standard OHLC
    bool can_arm = (not trade_closed_this_bar) and ((state == 0) or (state == 1 and overlap_mode == "Replace Pending"))
    if can_arm and (raw_sig_bull or raw_sig_bear)
        if state == 1
            f_close_drawings(keep_history, bar_index)

        int new_side = raw_sig_bull ? 1 : -1
        float zt = htf_zt
        float zb = htf_zb
        float anchor = htf_anc
        float s_atr = htf_atr
        float s_close = htf_close

        float gap_h = math.max(zt - zb, 1e-9)
        float frac = entry_depth_pct / 100.0
        float raw_lim = new_side == 1 ? (zt - frac * gap_h) : (zb + frac * gap_h)
        float eff_lim = new_side == 1 ? math.min(raw_lim, s_close) : math.max(raw_lim, s_close)

        float raw_risk = new_side == 1 ? (eff_lim - anchor) : (anchor - eff_lim)
        float eff_risk = math.max(min_risk_atr * s_atr, math.min(max_risk_atr * s_atr, raw_risk))
        float eff_sl = eff_lim - new_side * eff_risk
        float eff_tp1 = eff_lim + new_side * eff_risk * tp1_rr
        float eff_tp2 = eff_lim + new_side * eff_risk * tp2_rr

        float r_ref = new_side == 1 ? math.max(0.60 * s_atr, math.min(2.80 * s_atr, s_close - anchor)) : math.max(0.60 * s_atr, math.min(2.80 * s_atr, anchor - s_close))
        float eff_inv_sl = new_side == 1 ? zb : zt
        float eff_inv_tp = s_close + new_side * 2.50 * r_ref

        state := 1
        setup_source_close_time := htf_close_time
        hist_armed += 1
        active_side := new_side
        armed_bar := bar_index
        htf_bars_waiting := 0
        reclaim_armed := false
        sig_atr := s_atr
        fvg_top := zt
        fvg_bot := zb
        struct_sl_anchor := anchor
        limit_px := eff_lim
        inv_sl_px := eff_inv_sl
        inv_tp_px := eff_inv_tp
        fill_px := na
        sl_px := eff_sl
        tp1_px := eff_tp1
        tp2_px := eff_tp2
        trade_risk_pts := eff_risk
        trade_risk_atr := eff_risk / s_atr

        [gb, eb, sll, t1l, t2l, slb, t1b, t2b] = f_draw_setup(new_side, zt, zb, eff_lim, eff_sl, eff_tp1, eff_tp2, bar_index, bar_index + box_bars_fwd)
        golden_box := gb
        entry_box := eb
        sl_line := sll
        tp1_line := t1l
        tp2_line := t2l
        sl_lbl := slb
        tp1_lbl := t1b
        tp2_lbl := t2b

        if new_side == 1
            ev_arm_long := true
            last_event := "ARM LONG"
            last_event_time := time_close
        else
            ev_arm_short := true
            last_event := "ARM SHORT"
            last_event_time := time_close

// ==========================================
// --- D. PLOTS & POSITION SIZING CALC
// ==========================================

plotshape(ev_arm_long, title="Arm Long FVG", style=shape.triangleup, location=location.belowbar, color=color.new(color.green, 0), size=size.small, text="FVG L")
plotshape(ev_arm_short, title="Arm Short FVG", style=shape.triangledown, location=location.abovebar, color=color.new(color.red, 0), size=size.small, text="FVG S")
plotshape(ev_fill_long, title="Filled Long", style=shape.circle, location=location.belowbar, color=color.lime, size=size.tiny)
plotshape(ev_fill_short, title="Filled Short", style=shape.circle, location=location.abovebar, color=color.fuchsia, size=size.tiny)

risk_budget_usd = acct_size * (risk_pct / 100.0)
quote_to_usd_rate = syminfo.currency == "USD" ? 1.0 : request.currency_rate(syminfo.currency, currency.USD, true)
loss_per_unit = not na(trade_risk_pts) and not na(quote_to_usd_rate) ? (trade_risk_pts * syminfo.pointvalue * contract_mult * quote_to_usd_rate) : na
raw_units = (not na(loss_per_unit) and loss_per_unit > 0) ? (risk_budget_usd / loss_per_unit) : na
rounded_units = not na(raw_units) ? (math.floor(raw_units / lot_step) * lot_step) : na
estimated_cash_risk = not na(rounded_units) and not na(loss_per_unit) ? rounded_units * loss_per_unit : na
size_str = na(rounded_units) ? "Unavailable" : (rounded_units < min_lot ? "Below broker minimum" : str.tostring(rounded_units, "#.##") + " units (estimate)")
cash_risk_str = na(estimated_cash_risk) ? "—" : (rounded_units < min_lot ? "Below minimum; check broker rules" : "$" + str.tostring(estimated_cash_risk, "#.##") + " before costs")

f_timeframe_label(string _tf) =>
    int tf_sec = timeframe.in_seconds(_tf)
    string tf_label = _tf
    if not na(tf_sec)
        if tf_sec >= 86400 and tf_sec % 86400 == 0
            tf_label := str.tostring(int(tf_sec / 86400)) + "d"
        else if tf_sec >= 3600 and tf_sec % 3600 == 0
            tf_label := str.tostring(int(tf_sec / 3600)) + "h"
        else if tf_sec >= 60 and tf_sec % 60 == 0
            tf_label := str.tostring(int(tf_sec / 60)) + "m"
    tf_label

// ==========================================
// --- E. SOURCE RECEIPT DASHBOARD
// ==========================================

// Display-only helpers. The source values come from the completed signal bar.
f_receipt_stamp(int stamp) =>
    na(stamp) ? "Unavailable" : str.format_time(stamp, "yyyy-MM-dd HH:mm", syminfo.timezone)

f_receipt_wrap(string value, int limit) =>
    string result = ""
    array<string> paragraphs = str.split(value, "\n")
    for p = 0 to array.size(paragraphs) - 1
        if p > 0
            result += "\n"
        string line = ""
        array<string> words = str.split(array.get(paragraphs, p), " ")
        for w = 0 to array.size(words) - 1
            string word = array.get(words, w)
            if line != "" and str.length(line) + 1 + str.length(word) > limit
                result += line + "\n"
                line := word
            else
                line += (line == "" ? "" : " ") + word
        result += line
    result

f_receipt_event(string event_code) =>
    switch event_code
        "ARM LONG" => "Long setup armed"
        "ARM SHORT" => "Short setup armed"
        "OPEN LONG" => "Long modeled fill"
        "OPEN SHORT" => "Short modeled fill"
        "FILL+SL LONG" => "Long modeled fill and stop on one bar"
        "FILL+SL SHORT" => "Short modeled fill and stop on one bar"
        "SL LONG" => "Long model stop"
        "SL SHORT" => "Short model stop"
        "TP2 LONG" => "Long model main target"
        "TP2 SHORT" => "Short model main target"
        "EXPIRED" => "Setup expired before fill"
        "INVALIDATED" => "Setup invalidated before fill"
        => "No recorded event"

f_receipt_row(table panel, int row, string label_text, string value_text) =>
    table.cell(panel, 0, row, label_text, bgcolor=color.rgb(38, 51, 68), text_color=color.white, text_size=size.small, text_halign=text.align_left)
    table.cell(panel, 1, row, f_receipt_wrap(value_text, 38), bgcolor=color.rgb(20, 29, 40), text_color=color.white, text_size=size.small, text_halign=text.align_left)

var table receipt_panel = table.new(position.bottom_right, 2, dashboard_view == "Detail" ? 14 : 7, border_width=1, border_color=color.new(color.gray, 60))
if barstate.islast and show_dashboard
    bool example_rules = (
        signal_tf == "60" and fvg_min_atr == 0.30 and atr_len == 14 and
        use_rvol and vol_len == 20 and rvol_thresh == 1.50 and rvol_lookback2 and fail_closed_vol and
        entry_mode == "Passive Limit (Recommended)" and entry_depth_pct == 0.0 and reclaim_band == 0.25 and mit_bars == 16 and
        sl_buffer_atr == 0.20 and min_risk_atr == 0.50 and max_risk_atr == 2.50 and
        tp1_rr == 1.50 and tp2_rr == 2.50 and overlap_mode == "Ignore While Active"
    )
    string chart_note = not chart.is_standard ? "Nonstandard chart; timing may differ" : timeframe.period == "5" ? "5m interval; confirm candle style" : "Outside the 5m example"
    string profile_note = example_rules ? "Example model settings" : "Custom model settings"
    string chart_text = f_timeframe_label(timeframe.period) + " chart / " + f_timeframe_label(signal_tf) + " source\n" + chart_note + " · " + profile_note
    string state_text = state == 0 ? "No active setup" : state == 1 ? (active_side == 1 ? "Long setup waiting" : "Short setup waiting") : (active_side == 1 ? "Long modeled fill active" : "Short modeled fill active")
    string next_text = "Wait for a new completed source candle."
    if state == 1
        if entry_mode == "Passive Limit (Recommended)"
            next_text := "Wait for the entry level. The setup can cancel before a modeled fill."
        else if reclaim_armed
            next_text := "The next chart bar must open in the allowed band."
        else
            next_text := "Wait for a touch and a close back to the trade side."
        next_text += " " + str.tostring(math.max(0, mit_bars - htf_bars_waiting)) + " source bars left."
    else if state == 2
        next_text := "The model tracks the stop or main target. No broker order is placed."
    string source_text = "Latest source close " + f_receipt_stamp(htf_close_time) + " " + syminfo.timezone
    if state != 0
        source_text += "\nSetup source close " + f_receipt_stamp(setup_source_close_time)
    string now_vol = htf_vol_ok ? str.tostring(htf_rv_now, "#.##") + "×" : "unavailable"
    string prev_vol = htf_prev_vol_ok ? str.tostring(htf_rv_prev, "#.##") + "×" : "unavailable"
    string vol_result = not use_rvol ? "Filter off" : not htf_vol_ok ? (fail_closed_vol ? "Unavailable; blocks setup" : "Unavailable; allowed by setting") : htf_rvol >= rvol_thresh ? "Pass" : "Below threshold"
    string volume_text = "Latest " + now_vol
    if rvol_lookback2
        volume_text += " · previous " + prev_vol
    volume_text += "\n" + vol_result + (use_rvol ? " · needs " + str.tostring(rvol_thresh, "#.##") + "×" : "")
    string selected_ratio = not use_rvol ? "Filter disabled" : not htf_vol_ok ? "No current ratio" : rvol_lookback2 and htf_prev_vol_ok and htf_rv_prev > htf_rv_now ? "Previous ratio selected" : "Latest ratio selected"
    volume_text += "\n" + selected_ratio + " · " + str.tostring(vol_len) + "-bar average"
    string checks_text = "Source history unavailable"
    if not na(htf_bull_gap_atr) and not na(htf_bear_gap_atr)
        string up_gap = htf_bull_gap_atr <= 0 ? "no gap" : htf_bull_gap_atr >= fvg_min_atr ? "pass" : "below min"
        string down_gap = htf_bear_gap_atr <= 0 ? "no gap" : htf_bear_gap_atr >= fvg_min_atr ? "pass" : "below min"
        checks_text := "Up gap " + str.tostring(htf_bull_gap_atr, "#.##") + " ATR · " + up_gap + " · middle up " + (htf_bull_middle_dir ? "yes" : "no")
        checks_text += "\nDown gap " + str.tostring(htf_bear_gap_atr, "#.##") + " ATR · " + down_gap + " · middle down " + (htf_bear_middle_dir ? "yes" : "no")
        checks_text += "\nMinimum gap " + str.tostring(fvg_min_atr, "#.##") + " ATR"
    string plan_text = state == 0 ? "No active plan" : (state == 1 ? "Planned entry " + str.tostring(limit_px, format.mintick) : "Modeled fill " + str.tostring(fill_px, format.mintick))
    if state != 0
        plan_text += "\nStop " + str.tostring(sl_px, format.mintick) + " · main target " + str.tostring(tp2_px, format.mintick)
    string risk_text = "No active size estimate"
    if state != 0
        risk_text := "$" + str.tostring(risk_budget_usd, "#.##") + " intended budget\n"
        risk_text += na(rounded_units) ? "Size unavailable; check currency and contract inputs" : rounded_units < min_lot ? "Below configured broker minimum" : size_str + "\nEstimated stop loss " + cash_risk_str
        risk_text += "\nVerify broker units and costs."
    string event_text = f_receipt_event(last_event)
    if not na(last_event_time)
        event_text += "\n" + f_receipt_stamp(last_event_time) + " " + syminfo.timezone
    f_receipt_row(receipt_panel, 0, "QSS C2a", std_sym)
    f_receipt_row(receipt_panel, 1, "Chart / source", chart_text)
    f_receipt_row(receipt_panel, 2, "Model state", state_text + "\n" + next_text)
    f_receipt_row(receipt_panel, 3, "Source close", source_text)
    f_receipt_row(receipt_panel, 4, "Volume", volume_text)
    if dashboard_view == "Detail"
        f_receipt_row(receipt_panel, 5, "Latest checks", checks_text)
        f_receipt_row(receipt_panel, 6, "Plan only", plan_text)
        f_receipt_row(receipt_panel, 7, "Risk estimate", risk_text)
        f_receipt_row(receipt_panel, 8, "Last event", event_text)
        f_receipt_row(receipt_panel, 9, "Volume basis", "Each ratio uses its own " + str.tostring(vol_len) + "-bar average, including that source bar. A missing current volume can block setup even when the previous ratio is available.")
        f_receipt_row(receipt_panel, 10, "Other levels", state == 0 ? "No active plan" : "Reference target " + str.tostring(tp1_px, format.mintick) + "\nStop distance " + str.tostring(trade_risk_atr, "#.##") + " source ATR")
        f_receipt_row(receipt_panel, 11, "Before fill", state == 1 ? "Invalidation edge " + str.tostring(inv_sl_px, format.mintick) + " · extension " + str.tostring(inv_tp_px, format.mintick) : "No pending setup")
        f_receipt_row(receipt_panel, 12, "Price basis", "Standard OHLC used for model prices. A modeled fill is an inference from bars. Real execution can differ or never occur.")
        f_receipt_row(receipt_panel, 13, "Evidence", "Historical simulation. Pine/Python parity and live results remain unverified. Alerts are messages.")
    else
        f_receipt_row(receipt_panel, 5, state == 0 ? "Latest checks" : "Plan / risk", state == 0 ? checks_text : plan_text + "\n" + risk_text)
        f_receipt_row(receipt_panel, 6, "Last event", event_text)

// ==========================================
// --- F. BAR-CONFIRMED ALERTS
// ==========================================

alertcondition(ev_arm_long, title="C2a Model Setup Armed Long", message="QSS FVG C2a MODEL SETUP ARMED LONG on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_arm_short, title="C2a Model Setup Armed Short", message="QSS FVG C2a MODEL SETUP ARMED SHORT on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_fill_long or ev_fill_short, title="C2a Modeled Fill (Not Broker)", message="QSS FVG C2a MODELED FILL (NOT BROKER) on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_win_tp2, title="C2a Model Main Target Detected", message="QSS FVG C2a MODEL MAIN TARGET DETECTED on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_loss_sl, title="C2a Model Stop Detected", message="QSS FVG C2a MODEL STOP DETECTED on {{exchange}}:{{ticker}} ({{interval}})")

if ev_arm_long
    alert("QSS FVG MODEL SETUP ARMED LONG | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)

if ev_arm_short
    alert("QSS FVG MODEL SETUP ARMED SHORT | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)

if ev_fill_long
    alert("QSS FVG MODELED FILL LONG (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick), alert.freq_once_per_bar_close)

if ev_fill_short
    alert("QSS FVG MODELED FILL SHORT (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick), alert.freq_once_per_bar_close)

if ev_win_tp2 or ev_loss_sl or ev_expired
    alert("QSS FVG MODEL EVENT: " + last_event + " | " + syminfo.tickerid + " | not a broker event", alert.freq_once_per_bar_close)
```

### README_qss_c2a_source_receipt.md

```markdown
# QSS C2a source receipt draft

## Purpose and status

This is a separate Pine v6 indicator draft for explaining the existing C2a model. It is based on the repository's `qss_fvg.pine` at blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`. The original file and strategy remain untouched. The draft is `qss_fvg_source_receipt_draft.pine`. It is a display proposal and has not been compiled or viewed in TradingView. No performance or event-equivalence test was run for it.

The immediate gap was the dashboard's ability to put an old model outcome beside the newest checks without identifying their different times. The existing volume label also hid which of two source candles supplied the passing ratio. This draft separates those facts so a first-time reader can understand what the model actually knows.

## Read the panel

1. **Chart / source** identifies the chart interval, requested source interval and example or custom model settings. The example uses a 5-minute chart and a 1-hour source. Confirm that the chart uses regular candles. A standard chart setting alone does not identify every visual style.
2. **Model state** says no active setup, waiting for a possible fill, or a modeled fill being tracked. The next line describes the next event the model is waiting for. A modeled fill is inferred from price bars and does not establish a broker fill.
3. **Source close** gives the latest completed source candle's close time in the symbol's exchange time zone. While a setup is active, it also shows the source close that created that setup. The latest source may change while the setup remains active.
4. **Volume** shows the latest ratio, the preceding ratio when the two-bar option is on, the threshold and whether the gate passed. It names the selected ratio and configured average length. A disabled filter and unavailable data are shown separately.
5. **Latest checks** shows upward and downward gap sizes in source ATR units and whether the middle candle has the required direction. The Guided view shows these checks when there is no active plan. Detail view always shows them.
6. **Plan / risk** displays the current modeled entry or fill, stop, main target and estimated risk when a setup exists. The Detail view also explains the reference target, pending invalidation levels and price basis. The example account and broker units require verification.
7. **Last event** names the most recent model event and its chart-bar close time. It remains visible until the next event. Its timestamp can be much older than the latest source close.

Guided has seven rows and Detail has fourteen. A large table can obscure a small chart. The display has not been checked at different screen sizes or with chart drawings present.

The companion `qss_c2a_source_receipt_practice.html` provides four fictional panel moments with questions and explanations. Open it locally in a browser. It is independent of TradingView and does not use market data.

## What the numbers mean

For each completed source candle, the script divides its volume by the simple average of the configured number of source candles, including that candle. With the default length of 20, the preceding ratio uses the preceding candle's own 20-bar average. The default volume check takes the larger of the latest and preceding ratios. The current source volume and average must be usable for the default gate to pass. If volume is unavailable, the fail-closed option determines whether a new setup is blocked. When the volume filter is disabled, the gate is bypassed.

For example, a latest ratio of 1.10× and a previous ratio of 1.70× pass a 1.50× threshold with the default two-bar option. The panel identifies the previous ratio as selected. If the latest volume is unavailable and fail-closed is on, the setup is blocked even if the preceding ratio was high. If the two-bar option is off, only the latest ratio is used. Ratios are rounded for display, so a value close to the threshold can appear equal while the underlying value falls short.

Suppose the last modeled stop was recorded at 10:05 exchange time and the latest source close is 14:00. The stop belongs to the 10:05 chart-bar event. The volume and gap checks describe the source candle that closed at 14:00. Neither establishes that a new setup exists. While a setup is waiting, its source close is separately shown.

## What was changed

The existing higher-timeframe request now also returns the latest and preceding volume ratios, the preceding validity flag and the completed source close time. The values are offset to completed source candles within the requested timeframe. The existing signal conditions and modeled state transitions are intended to remain unchanged. A timestamp is recorded alongside each existing model event and the source close is retained when a setup is armed. The previous dashboard is replaced with the Guided and Detail views.

The source still contains the original alert conditions and alert messages. No alert was created, no order was placed, and no strategy was run. The draft is an indicator and has no broker order commands. Its model can infer fills from bar ranges, and within-bar price order can be ambiguous. Stop estimates exclude costs and can be exceeded by gaps or slippage. The contract multiplier, minimum size, increment, currency conversion and price assumptions need broker-specific verification.

## Research behind the design

The following reviews used public automatic captions. The visual chart examples and creator results were not independently verified. Times are approximate video positions.

### JonyTrading, Fair Value Gap indicator tutorial

[Aprende a usar el INDICADOR Fair Value Gap como un PRO en tu Trading](https://www.youtube.com/watch?v=AKfGwV5-LR8), published October 24, 2025, is in Spanish. Around 5:00–7:20 the presenter describes the source interval, static and dynamic displays, unfilled levels and a dashboard reporting historical counts and fill percentages. Around 10:45–15:00 the presenter gives example settings for scalping, intraday and swing use, including a source interval larger than the chart interval. These are suggested starting settings.

The useful idea for QSS is to label the source interval and explain whether a displayed object is current, historical or still active. The video also warns that a historical fill percentage does not guarantee that the next gap fills in time. The presenter mentions an estimated 70% revisit rate without a reproducible sample in the captions. We did not adopt that claim as evidence. A gap between candle ranges does not establish that orders were unfilled or that institutions caused the move.

### TradeSmart, Fair Value Gap strategy tutorial

[SMC – Fair Value Gap Strategy Script](https://www.youtube.com/watch?v=G-Bg1YV9UnY), published October 22, 2023, describes a different setup. Around 6:30–8:10 the presenter explains a direction-candle entry, an ADX-versus-average condition, an ATR-based stop, a target at the far edge of the gap and a minimum reward-to-risk check measured at the midpoint. Around 12:00–21:50 the presenter distinguishes immediate entry from waiting for the first opposite-direction candle, a reset rule and adjustable target coverage. Around 23:30–28:00 the presenter reports selected crypto and forex results, including forex examples without fees.

This supplies a useful teaching structure for QSS. Define the trigger, the waiting limit, the stop, the target and the cost assumptions separately. The tutorial's strategy differs from C2a's higher-timeframe gap and relative-volume setup. Its selected results and premium-script behavior were not independently reproduced. The forex examples omit fees, and the captions include transcription errors in some numbers. No performance claim from the video is a basis for changing C2a.

## Documentation references

- [TradingView higher-timeframe requests](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) describes using a historical offset with lookahead for confirmed higher-timeframe values.
- [TradingView time](https://www.tradingview.com/pine-script-docs/concepts/time/) explains timestamps and exchange time zones.
- [TradingView tables](https://www.tradingview.com/pine-script-docs/visuals/tables/) explains table positioning and how table contents differ from values at the chart cursor.

## Work still needed

Compile this exact draft in an unsaved TradingView editor only after authorization for sending it there. Inspect Guided and Detail on a temporary 5-minute regular-candle chart, including unavailable volume and a waiting setup if those cases are visible. A single chart inspection cannot establish parity or profitability.

Later, with separate authorization, compare timestamped Pine and Python events using identical inputs and data, including same-bar stop ambiguity, expiry, gaps and costs. Observe first-time readers using the panel to distinguish a source close, a pending setup and a modeled fill. Record where they hesitate. The research is educational and does not establish that any strategy is profitable.
```

### qss_c2a_source_receipt_practice.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS C2a source receipt practice</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101923;color:#eef4fa;font:16px/1.55 system-ui,sans-serif}main{max-width:790px;margin:auto;padding:26px 16px 50px}h1,h2{line-height:1.2}h1{font-size:clamp(2rem,5vw,3rem);margin:.2em 0}h2{font-size:1.35rem;margin:0 0 10px}.tag{color:#8de0d0;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;font-weight:700}.muted{color:#c0d0df}.card{background:#1a2836;border:1px solid #405568;border-radius:14px;padding:18px;margin:16px 0}.steps{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0}button,select{font:inherit;color:#eef4fa;background:#101923;border:1px solid #657b90;border-radius:8px;padding:8px 12px}button{cursor:pointer}button[aria-current=step]{border-color:#8de0d0;color:#8de0d0;background:#233d42}button:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #ffcf78;outline-offset:3px}button:disabled{opacity:.5;cursor:default}select{display:block;width:100%;margin:7px 0 12px}.panel{border:1px solid #657b90;border-radius:8px;overflow:hidden}.row{display:grid;grid-template-columns:minmax(95px,1fr) 3fr;border-bottom:1px solid #405568}.row:last-child{border:0}.row strong,.row span{padding:9px;white-space:pre-line;overflow-wrap:anywhere}.row strong{background:#26384a}.row span{background:#14202d}.callout{border-left:4px solid #8de0d0;background:#223942;padding:12px 14px;border-radius:5px;margin-top:12px}.small{font-size:.9rem}
</style>
</head>
<body><main>
<div class="tag">QSS · fictional chart practice</div>
<h1>Read a source receipt</h1>
<p class="muted">Practice separating the latest source candle, an active setup and the last model event. These examples use invented values and send no orders.</p>
<section class="card">
<h2>Two clocks and a volume check</h2>
<p>A 5-minute chart shows short candles. The example model examines completed 1-hour source candles. A source close can be newer than the last event. An active setup keeps the source time that created it.</p>
<p class="muted small">Relative volume compares a source candle's volume with its own 20-candle average. With the example two-bar rule, either the latest or preceding ratio can meet 1.50×. The latest volume must still be usable when the missing-volume guard is on.</p>
</section>
<section class="card">
<div class="tag">Choose a moment</div>
<div id="steps" class="steps" aria-label="Practice moments"></div>
<h2 id="title"></h2>
<p id="context" class="muted"></p>
<div id="panel" class="panel" aria-label="Fictional source receipt"></div>
</section>
<section class="card">
<h2>What does the panel establish?</h2>
<label for="choice">Choose an observation</label>
<select id="choice"><option value="">Select an observation</option></select>
<button id="reveal" disabled>Show explanation</button>
<div id="feedback" class="callout" aria-live="polite" hidden></div>
<div class="steps"><button id="previous">Previous</button><button id="next">Next</button></div>
</section>
<section class="card">
<h2>Read the actual indicator</h2>
<p>Read the model state first, then compare the source and event timestamps. Check which volume ratio was selected. A passing volume check alone does not create a setup. Other pattern and state conditions also apply.</p>
<p class="muted small">A modeled fill is inferred from price bars. Actual execution, costs and risk can differ. The indicator does not place broker orders.</p>
</section>
</main>
<script>
const scenes=[
 {name:'Older event',context:'The panel has a recent source candle and an older modeled stop.',state:'No active setup',source:'Latest source close 14:00',volume:'Latest 1.10× · previous 1.70×\nPass · previous selected',event:'Long model stop · 10:05',choices:['The stop happened at 14:00','The stop was recorded at 10:05','A new setup is confirmed'],answer:1,why:'The event timestamp belongs to the modeled stop. The source and volume checks describe a later candle. Passing volume does not establish a new setup.'},
 {name:'Latest volume',context:'The latest source candle has the higher ratio.',state:'No active setup',source:'Latest source close 15:00',volume:'Latest 1.80× · previous 1.20×\nPass · latest selected',event:'Setup expired · 12:15',choices:['The latest ratio passes the volume check','The previous ratio passes','A broker order was filled'],answer:0,why:'The latest ratio exceeds 1.50×. The model still needs its gap, middle-candle and state conditions before it can arm a setup.'},
 {name:'Missing data',context:'The latest volume is unavailable. The example guard blocks new setups when current volume is unavailable.',state:'No active setup',source:'Latest source close 16:00',volume:'Latest unavailable · previous 1.75×\nUnavailable · blocks setup',event:'Setup expired · 12:15',choices:['The prior ratio overrides the guard','The model must enter','The volume guard blocks a new setup'],answer:2,why:'The default gate requires usable current volume. A high preceding ratio alone cannot override that requirement. The result can differ if the user changes the guard setting.'},
 {name:'Waiting setup',context:'A setup armed from the 13:00 source close is still waiting while the latest source candle has advanced.',state:'Long setup waiting',source:'Latest source close 14:00\nSetup source close 13:00',volume:'Latest 1.20× · previous 1.15×\nBelow threshold',event:'Long setup armed · 13:05',choices:['The waiting setup came from the 13:00 source','The latest volume cancels the old setup automatically','A broker fill is confirmed'],answer:0,why:'The setup retains its original source close. The current volume reading describes a later source candle. Waiting, cancellation and modeled fill follow the existing state rules.'}
];
const $=id=>document.getElementById(id);let current=0;
function render(){
 const s=scenes[current];$('title').textContent=(current+1)+' · '+s.name;$('context').textContent=s.context;
 $('panel').replaceChildren();
 for(const [label,value] of [['Model state',s.state],['Source close',s.source],['Volume',s.volume],['Last event',s.event]]){
  const row=document.createElement('div');row.className='row';const a=document.createElement('strong'),b=document.createElement('span');a.textContent=label;b.textContent=value;row.append(a,b);$('panel').appendChild(row);
 }
 document.querySelectorAll('#steps button').forEach((b,i)=>i===current?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current'));
 $('choice').replaceChildren(new Option('Select an observation',''));s.choices.forEach((v,i)=>$('choice').add(new Option(v,String(i))));
 $('feedback').hidden=true;$('reveal').disabled=true;$('previous').disabled=current===0;$('next').disabled=current===scenes.length-1;
}
scenes.forEach((s,i)=>{const b=document.createElement('button');b.textContent=(i+1)+' · '+s.name;b.addEventListener('click',()=>{current=i;render();});$('steps').appendChild(b);});
$('choice').addEventListener('change',()=>{$('reveal').disabled=$('choice').value==='';$('feedback').hidden=true;});
$('reveal').addEventListener('click',()=>{const s=scenes[current];$('feedback').textContent=($('choice').value===String(s.answer)?'That matches the example. ':'The example points to “'+s.choices[s.answer]+'”. ')+s.why;$('feedback').hidden=false;});
$('previous').addEventListener('click',()=>{if(current>0){current--;render();}});$('next').addEventListener('click',()=>{if(current<scenes.length-1){current++;render();}});render();
</script>
</body>
</html>
```

## Zone-learning chart inspection status correction · 2026-12-18

The approved zone-learning source was pasted into a newly created untitled TradingView editor. No Save, Publish or Add to chart action was taken. The saved QSS layout remained unchanged. The editor's own session state may be restored automatically. TradingView documents that [Add to chart creates a temporary draft](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/) and that [layout autosave can affect saved layouts](https://www.tradingview.com/blog/en/chart-layout-autosave-can-be-disabled-now-7338/). The saved QSS layout had autosave enabled. A new permission request covers the temporary draft and temporarily turning off and restoring autosave. Chart rendering and compilation remain unverified until that action is authorized.

## Guided source decisions and zone focus · 2026-12-18

The preferred zone-retest track and the existing C2a indicator remain separate. Two local display candidates address specific beginner ambiguities. They do not replace repository trading scripts.

- Zone Focus keeps the selected event, band, source receipt and preview together while listing other active waits in Detail. The chart key explains source labels and the yellow highest-priority wait. Target SHA-256 `cc4841bc34d45c8cb33b1919be0666a221963170e3cfecb172f42441d22666d1`, blob `5bcf9dbc2926b2d9f6dd4904d6fc08cbfdb5f848`.
- C2a Guided Decision records the latest completed source review, including a blocked volume condition, unsuitable middle candle or an existing model state that prevented arming. It separates that source result from the last chart event. Target SHA-256 `92b6c369ed3da6c4d03624a137daa90473559f8e128f758f1620dec02e7df54a`, blob `a0a816b54a0eb2ace743dfd5e52121f01efceca3`.

The changes are intended as display-only. On 2026-12-18, with the user's approval, both exact revisions were pasted into fresh unsaved TradingView editors and added to the 5-minute FX:SPX500 chart. Both appeared on the chart with no visible compile error. The saved QSS layout used Heikin Ashi. Zone Focus displayed its paused message and instruction to select regular candles. Its active bands, candidate selection and Detail view remain unverified. C2a Guided displayed the nonstandard-chart warning, a long setup waiting from the 11:00 source close, a latest 14:00 source close and a source result that no gap met the required size. The volume row showed 1.27× latest and 1.76× previous against 1.50× required. Existing panels overlapped the new display. Their visibility was temporarily changed to inspect C2a, then restored. Both temporary chart instances were removed and autosave was restored. No script was saved to the library or published. No strategy was added or manually run, and no alerts, replays or broker orders were created. Event parity, performance, Detail display and novice comprehension remain unverified.

Public English auto-caption passages from Michael Whitman and Mind Math Money informed the zone legend and explanations. They describe approximate zones, break/retest, volume and chart intervals. Visuals and profitability were not independently verified. The detailed review and examples are in the notes below.

### Reconstruct the two Pine candidates

The base files already appear in earlier sections of this handoff. Copy each base to its target filename, then apply its corresponding unified patch to the target copy. Preserve line endings and verify the target SHA-256 above. The patches were generated from the local files and have not been applied in a verification run.

- `qss_fvg_source_receipt_draft.pine` (SHA-256 `3a74ba97124d48fad673755bbfa0d5bb8223d890479451327ceed4b35a4a2036`) → `qss_fvg_guided_decision_draft.pine` with `qss_fvg_guided_decision.patch`.
- `qss_zone_multitimeframe_learning_draft.pine` (SHA-256 `fb218ec082e8482f77203170b35226da61aa2e8c634cb729cd6d354cbd9cadf4`) → `qss_zone_focused_receipt_draft.pine` with `qss_zone_focused_receipt.patch`.

### qss_fvg_guided_decision.patch

```diff
--- qss_fvg_source_receipt_draft.pine
+++ qss_fvg_guided_decision_draft.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS FVG C2a [Source Receipt Draft]", shorttitle="C2a Guide", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
+indicator("QSS FVG C2a [Guided Decision Draft]", shorttitle="C2a Guide", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)
 
 // ==========================================
 // --- A. INPUTS
@@ -487,6 +487,29 @@
             last_event := "ARM SHORT"
             last_event_time := time_close
 
+// Display-only record of the most recent source review. The state machine
+// above remains the authority for whether a setup was actually armed.
+var string source_decision = "No completed source candle reviewed yet"
+var int source_decision_time = na
+if barstate.isconfirmed and is_new_htf
+    source_decision_time := htf_close_time
+    if ev_arm_long or ev_arm_short
+        source_decision := "Setup armed. The model now waits for its entry conditions."
+    else if raw_sig_bull or raw_sig_bear
+        source_decision := trade_closed_this_bar ? "Pattern matched. The model closed on this chart bar, so no new setup armed." : "Pattern matched. An existing setup or modeled fill prevented a new setup."
+    else if na(htf_atr) or na(htf_close_time) or na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
+        source_decision := "More source history is needed to read the pattern."
+    else if use_rvol and not htf_vol_ok and fail_closed_vol
+        source_decision := "Volume is unavailable. The volume rule blocks new setups."
+    else if use_rvol and htf_vol_ok and htf_rvol < rvol_thresh
+        source_decision := "Volume was below the required level. No new setup armed."
+    else if htf_bull_gap_atr >= fvg_min_atr and not htf_bull_middle_dir
+        source_decision := "An upward gap was large enough. The middle candle did not close above its open."
+    else if htf_bear_gap_atr >= fvg_min_atr and not htf_bear_middle_dir
+        source_decision := "A downward gap was large enough. The middle candle did not close below its open."
+    else
+        source_decision := "No gap met the required size on this source candle."
+
 // ==========================================
 // --- D. PLOTS & POSITION SIZING CALC
 // ==========================================
@@ -563,7 +586,7 @@
     table.cell(panel, 0, row, label_text, bgcolor=color.rgb(38, 51, 68), text_color=color.white, text_size=size.small, text_halign=text.align_left)
     table.cell(panel, 1, row, f_receipt_wrap(value_text, 38), bgcolor=color.rgb(20, 29, 40), text_color=color.white, text_size=size.small, text_halign=text.align_left)
 
-var table receipt_panel = table.new(position.bottom_right, 2, dashboard_view == "Detail" ? 14 : 7, border_width=1, border_color=color.new(color.gray, 60))
+var table receipt_panel = table.new(position.bottom_right, 2, dashboard_view == "Detail" ? 15 : 8, border_width=1, border_color=color.new(color.gray, 60))
 if barstate.islast and show_dashboard
     bool example_rules = (
         signal_tf == "60" and fvg_min_atr == 0.30 and atr_len == 14 and
@@ -617,24 +640,28 @@
     string event_text = f_receipt_event(last_event)
     if not na(last_event_time)
         event_text += "\n" + f_receipt_stamp(last_event_time) + " " + syminfo.timezone
+    string decision_text = source_decision
+    if not na(source_decision_time)
+        decision_text += "\nSource closed " + f_receipt_stamp(source_decision_time) + " " + syminfo.timezone
     f_receipt_row(receipt_panel, 0, "QSS C2a", std_sym)
     f_receipt_row(receipt_panel, 1, "Chart / source", chart_text)
     f_receipt_row(receipt_panel, 2, "Model state", state_text + "\n" + next_text)
     f_receipt_row(receipt_panel, 3, "Source close", source_text)
     f_receipt_row(receipt_panel, 4, "Volume", volume_text)
+    f_receipt_row(receipt_panel, 5, "Source result", decision_text)
     if dashboard_view == "Detail"
-        f_receipt_row(receipt_panel, 5, "Latest checks", checks_text)
-        f_receipt_row(receipt_panel, 6, "Plan only", plan_text)
-        f_receipt_row(receipt_panel, 7, "Risk estimate", risk_text)
-        f_receipt_row(receipt_panel, 8, "Last event", event_text)
-        f_receipt_row(receipt_panel, 9, "Volume basis", "Each ratio uses its own " + str.tostring(vol_len) + "-bar average, including that source bar. A missing current volume can block setup even when the previous ratio is available.")
-        f_receipt_row(receipt_panel, 10, "Other levels", state == 0 ? "No active plan" : "Reference target " + str.tostring(tp1_px, format.mintick) + "\nStop distance " + str.tostring(trade_risk_atr, "#.##") + " source ATR")
-        f_receipt_row(receipt_panel, 11, "Before fill", state == 1 ? "Invalidation edge " + str.tostring(inv_sl_px, format.mintick) + " · extension " + str.tostring(inv_tp_px, format.mintick) : "No pending setup")
-        f_receipt_row(receipt_panel, 12, "Price basis", "Standard OHLC used for model prices. A modeled fill is an inference from bars. Real execution can differ or never occur.")
-        f_receipt_row(receipt_panel, 13, "Evidence", "Historical simulation. Pine/Python parity and live results remain unverified. Alerts are messages.")
+        f_receipt_row(receipt_panel, 6, "Latest checks", checks_text)
+        f_receipt_row(receipt_panel, 7, "Plan only", plan_text)
+        f_receipt_row(receipt_panel, 8, "Risk estimate", risk_text)
+        f_receipt_row(receipt_panel, 9, "Last event", event_text)
+        f_receipt_row(receipt_panel, 10, "Volume basis", "Each ratio uses its own " + str.tostring(vol_len) + "-bar average, including that source bar. A missing current volume can block setup even when the previous ratio is available.")
+        f_receipt_row(receipt_panel, 11, "Other levels", state == 0 ? "No active plan" : "Reference target " + str.tostring(tp1_px, format.mintick) + "\nStop distance " + str.tostring(trade_risk_atr, "#.##") + " source ATR")
+        f_receipt_row(receipt_panel, 12, "Before fill", state == 1 ? "Invalidation edge " + str.tostring(inv_sl_px, format.mintick) + " · extension " + str.tostring(inv_tp_px, format.mintick) : "No pending setup")
+        f_receipt_row(receipt_panel, 13, "Price basis", "Standard OHLC used for model prices. A modeled fill is an inference from bars. Real execution can differ or never occur.")
+        f_receipt_row(receipt_panel, 14, "Evidence", "Historical simulation. Pine/Python parity and live results remain unverified. Alerts are messages.")
     else
-        f_receipt_row(receipt_panel, 5, state == 0 ? "Latest checks" : "Plan / risk", state == 0 ? checks_text : plan_text + "\n" + risk_text)
-        f_receipt_row(receipt_panel, 6, "Last event", event_text)
+        f_receipt_row(receipt_panel, 6, state == 0 ? "Chart key" : "Plan / risk", state == 0 ? "A gap separates the outer candles of a three-candle pattern. Volume compares the source candle with its recent average." : plan_text + "\n" + risk_text)
+        f_receipt_row(receipt_panel, 7, "Last event", event_text)
 
 // ==========================================
 // --- F. BAR-CONFIRMED ALERTS
```

### qss_zone_focused_receipt.patch

```diff
--- qss_zone_multitimeframe_learning_draft.pine
+++ qss_zone_focused_receipt_draft.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS Zone Retest Guide [Learning Draft]", shorttitle="QSS ZG Learn", overlay=true, max_labels_count=12)
+indicator("QSS Zone Retest Guide [Focused Receipt Draft]", shorttitle="Zone Focus", overlay=true, max_labels_count=12)
 
 // Local research draft. No orders, position tracking, or performance claims.
 // Standard-price zones from completed higher-timeframe candles only.
@@ -302,6 +302,22 @@
             bandText := "No eligible confirmed band"
             originText := "A pivot needs enough source bars and a nonzero band."
             watchText := "Wait for a confirmed pivot with a usable band."
+    // Keep the explanation, band, source receipt and preview on the same
+    // selected event when another lane also has an active wait.
+    if conflict
+        bandText := "Multiple bands · no candidate selected"
+        originText := "No single source band selected"
+        watchText := "Both directions matched. Wait for a later closed bar."
+    else if chosenLane >= 0
+        bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
+        originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
+        if chosenKind == 3
+            watchText := "Review this candidate and its preview. No order was placed."
+        else if chosenKind == 2
+            watchText := chosenDir == 1 ? "Wait for a later touch and close above " + f_price(chosenHi) + " and above the candle open. Cancels below " + f_price(chosenLo) : "Wait for a later touch and close below " + f_price(chosenLo) + " and below the candle open. Cancels above " + f_price(chosenHi)
+        else
+            watchText := "This wait ended. A new break is needed before another retest."
+
     int countVisible = 0
     int countWait = 0
     string waits = ""
@@ -310,6 +326,10 @@
         if array.get(waiting, i)
             countWait += 1
             waits += (waits == "" ? "" : "\n") + array.get(names, i) + " · " + f_band(array.get(frozenLo, i), array.get(frozenHi, i)) + " · age " + str.tostring(bar_index - array.get(breakBar, i))
+    if chosenLane >= 0 and countWait > 0
+        int otherWaits = not conflict and chosenKind == 2 ? countWait - 1 : countWait
+        if otherWaits > 0
+            watchText += " · " + str.tostring(otherWaits) + " additional wait(s) listed in Detail."
     sourceNote := str.tostring(countVisible) + " visible bands · " + str.tostring(countWait) + " active waits"
     allWaitText := countWait == 0 ? "No active waits" : waits
 
@@ -389,8 +409,16 @@
     color head = color.rgb(38, 51, 68)
     color body = color.rgb(20, 29, 40)
     string status = usable ? eventText : "Paused · use a standard 5-minute chart"
+    bool exampleInputs = boundary == "Wick to body" and leftBars == 3 and rightBars == 3 and atrLength == 14 and widthAtr == 0.20 and waitLimit == 20 and stopBars == 5 and stopPad == 0.10 and targetR == 2.0
+    string headerNote = usable ? "Study · no orders\n" + (exampleInputs ? "Example inputs" : "Custom inputs") + " · confirm candles" : "Paused · select 5m candles"
+    if usable and not showMarkers
+        headerNote += "\nCandidate markers hidden"
+    if usable and not showZoneLabels
+        headerNote += "\nSource labels hidden"
+    if panelView == "Detail"
+        headerNote := standardSymbol + " · " + boundary + "\n" + headerNote
     table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=head, text_color=color.white, text_halign=text.align_left)
-    table.cell(panel, 1, 0, panelView == "Detail" ? standardSymbol + " · " + boundary : "Study · no orders", bgcolor=head, text_color=color.white, text_halign=text.align_left)
+    table.cell(panel, 1, 0, headerNote, bgcolor=head, text_color=color.white, text_halign=text.align_left)
     table.cell(panel, 0, 1, "Last closed bar", bgcolor=head, text_color=color.white)
     table.cell(panel, 1, 1, usable ? f_wrap(closedText, 38) : "Standard 5-minute chart required", bgcolor=body, text_color=color.white, text_halign=text.align_left)
     table.cell(panel, 0, 2, "What happened", bgcolor=head, text_color=color.white)
@@ -402,7 +430,7 @@
     table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
     table.cell(panel, 1, 5, f_wrap(usable ? previewText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
     table.cell(panel, 0, 6, "Chart key", bgcolor=head, text_color=color.white)
-    table.cell(panel, 1, 6, "D / 4h / 1h = source interval\nres = resistance · sup = support\n↑ / ↓ = candidate direction", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
+    table.cell(panel, 1, 6, "D = daily (purple) · 4h = blue\n1h = teal · source interval\nres = resistance · sup = support\nYellow = highest-priority wait\nBand = event, wait or nearest zone\n↑ / ↓ = candidate direction", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
     if panelView == "Detail"
         table.cell(panel, 0, 7, "Source", bgcolor=head, text_color=color.white)
         table.cell(panel, 1, 7, f_wrap(usable ? originText + "\n" + sourceNote : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
```

### README_qss_guided_decision.md

```markdown
# QSS C2a guided decision draft

## Recommended local candidate

`qss_fvg_guided_decision_draft.pine` builds on the separate source-receipt draft. It gives a plain-language result for the latest source candle the model reviewed. The original repository indicator and strategy remain unchanged. This is a display proposal. The exact draft was added successfully to a temporary TradingView chart on 2026-12-18. Event equivalence and performance remain unverified.

The earlier source-receipt panel separated the latest source close, active setup source close and last modeled event. It still required a beginner to infer why a new setup did not appear. The new **Source result** row explains the first applicable reason. It can remain visible while later chart candles arrive. Its timestamp identifies the source candle it describes.

## Read the screen

1. **Chart / source** shows the chart interval and source interval. The example uses a 5-minute chart and a 1-hour source. Check the chart's candle style. Standard-price calculations do not make every chart style visually identical.
2. **Model state** describes whether the model has no active setup, is waiting for its entry conditions, or is tracking a modeled fill. A modeled fill is an inference from chart bars. The indicator places no broker order.
3. **Source close** separates the most recent completed source candle from the source candle that created the active setup. These times use the symbol's exchange time zone.
4. **Volume** shows the latest ratio and, when enabled, the preceding ratio. The default uses the higher ratio. Each ratio uses its own configured average, including that candle. Missing current volume can block setup creation even when the previous ratio was high.
5. **Source result** describes what happened when the latest source was reviewed on a confirmed chart bar. It may say a setup armed, a matching pattern was prevented by model state, volume blocked a setup, a middle candle pointed the wrong way, or no gap reached the minimum. More history may be needed. The first applicable explanation can coexist with other failed conditions.
6. **Chart key** explains the three-candle gap and volume comparison when idle. When a plan is active, Guided shows its modeled levels and risk estimate. Detail adds the individual gap checks, size assumptions and pending invalidation levels.
7. **Last event** records the most recent model event and chart-bar close time. It can be older than the source result. The panel describes the latest chart state and does not follow the cursor over historical bars.

Guided uses eight rows and Detail uses fifteen. The table can obscure chart data on small screens. A desktop chart inspection showed the Guided panel. Its size and wording still need observation with first-time readers and inspection across screen sizes.

The companion [fictional walkthrough](qss_guided_decision_walkthrough.html) illustrates six source outcomes with candle drawings and questions. In the panel, a candle's open and close are the ends of its body. Its high and low are the ends of the thin line. The source movement measure is the average true range, or ATR, calculated over the configured period. A gap of 0.80 with an ATR of 2.00 is 0.40 ATR. A modeled 1R is the distance between the planned entry and stop.

## Example with invented prices

Suppose a 1-hour candle closes at 14:00. The first of the three candles has a high of 100.00. The third has a low of 100.80. Their separation is 0.80. With a source ATR of 2.00, the gap is 0.40 ATR, above the example minimum of 0.30 ATR. The middle candle opens at 100.10 and closes at 101.20, so its direction is upward. The latest volume ratio is 1.10 and the preceding ratio is 1.70. With the default two-bar volume rule, usable current volume and a 1.50 threshold, volume passes.

On an uninterrupted 5-minute chart, the first chart bar after that source boundary can close at 14:05. If the model is idle and the other conditions permit, it can arm at that confirmed chart close. The source result still names 14:00. A setup waiting for entry is a modeled state, and no broker order was placed.

If the current volume is unavailable and the fail-closed setting is on, the same high previous ratio cannot pass the gate. If a qualifying pattern arrives while an existing setup is being ignored under the overlap setting, the source result explains that state restriction. A model close on the same chart bar also prevents arming on that bar. These examples describe the code's intended behavior and are not measured trading results.

## Implementation and limits

The new source-result record is written after the existing state machine, only on a confirmed chart bar with a new completed source. The code first checks whether the model actually armed. It then checks for a matching raw pattern that could not arm, unavailable history, a blocking volume condition, a gap with an unsuitable middle candle, and finally an insufficient gap. The record retains its source close time. No new order commands were added. Existing alert conditions and messages remain in the indicator. No alerts were created.

The existing signal, entry, stop, target and state transitions were carried forward by design. Exact equivalence has not been demonstrated. The source still uses the original model's assumptions about bar ranges, same-bar ordering and size estimates. A stop can be exceeded through gaps or slippage. The account amount, point value, currency conversion and broker units require independent verification.

## Research basis

- [W3C cognitive accessibility feedback pattern](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p10-status-feedback/) recommends making process status clear. The source-result row applies that design idea to a chart. The guidance does not certify this Pine table as accessible.
- [W3C step-by-step instructions](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p07-step-instructions/) supports giving instructions at the start of a process. The Guided view names the current state and next condition.
- [TradingView repainting documentation](https://www.tradingview.com/pine-script-docs/concepts/repainting/) describes the historical offset and lookahead approach for confirmed higher-timeframe values. [Bar states](https://www.tradingview.com/pine-script-docs/concepts/bar-states/) explains the chart's confirmation flag and notes that it does not work inside `request.security()`.
- The [earlier FVG tutorial review](README_qss_c2a_source_receipt.md) distinguishes the creators' teaching examples from independently demonstrated results.

## Verification still needed

On 2026-12-18, the exact draft was added to a temporary 5-minute FX:SPX500 chart in TradingView. The editor showed the indicator on the chart with no visible compile error. The chart used Heikin Ashi and the panel warned that timing may differ. With the original overlapping indicator and strategy temporarily hidden, Guided showed a long setup waiting from the 11:00 source close, a latest source close at 14:00, and a source result of no gap meeting the required size. The volume row showed 1.27× latest and 1.76× previous against a 1.50× requirement. These are observations from one display, not performance results. The original panels overlapped the draft before their visibility was temporarily changed. The draft was removed, original visibility and autosave were restored, and no script was saved to the library or published. Detail was not inspected. TradingView documents that [Add to chart creates a temporary draft](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/).

With separate authorization, compare the baseline and draft on identical data and settings for each event, including a source match while busy, missing volume, expiration and same-bar exits. Review the display with first-time readers and ask them to identify the source time, the reason for waiting and whether an actual order exists. Record confusion and revise the design. No participant study or parity run has been performed.
```

### README_qss_zone_focused_receipt.md

```markdown
# QSS zone guide focused receipt

## Status

`qss_zone_focused_receipt_draft.pine` is a local display revision of the separate multi-timeframe zone learning draft. It keeps the user's zone-retest foundation separate from C2a. The original repository strategy and all earlier drafts remain unchanged.

The exact focused revision was added successfully to a temporary TradingView chart on 2026-12-18. Its active candle display and event behavior have not been verified against the earlier draft or the Python research implementation. It has no order commands. Existing candidate alert conditions remain in the source. No alerts were created.

## The problem

The learning draft chooses an event across source bands. It also keeps independent waits for earlier breaks. When an event occurred while another wait was active, the panel could show the event in **What happened** and the other wait's band in **Band**. The preview still belonged to the selected event. A beginner could reasonably read the two prices as one setup.

The focused draft keeps the selected event, its band, pivot receipt, next condition and preview together. It continues to list active waits in Detail. The yellow band on the chart represents the highest-priority active wait, which can differ from the selected event. The chart key explains that distinction.

The header distinguishes example inputs from custom inputs and flags hidden candidate markers or source labels. Confirm regular candlesticks manually. A standard chart can also be a line or bar chart. Matching these inputs does not verify the feed, session, performance or broker execution.

Open the [focused practice lesson](qss_zone_focus_practice.html) for three fictional chart moments. It shows a rejection beside another active wait, a retest of the waiting band and a cancellation.

## Read the panel

1. **Last closed bar** gives the close time of the last chart candle used for a decision. The intended chart is a regular-candle 5-minute chart. Times use the symbol's exchange time zone.
2. **What happened** names the selected event or explains that no qualifying event occurred. When both directions match, it reports a conflict and selects no candidate.
3. **What to watch** describes the selected event's next condition. A break starts a wait for a later touch and close. A candidate has a preview. An ended wait needs a new break before another retest.
4. **Band** names the selected event's source and price range. If no event was selected, the panel can show the highest-priority active wait or the nearest visible band. During a direction conflict, it names no single band.
5. **Preview only** gives a hypothetical close, stop and target for the selected candidate when a usable distance is available. One R is the distance from the preview close to the stop. A candidate and its preview do not establish a broker order or fill.
6. **Detail** adds the selected pivot and confirmation times, the count of visible bands, all active waits and the last ended wait. The last ended wait can be older than the current event.

## Fictional example

A 4-hour support band at 104.00–105.00 previously broke downward. Its short retest wait is still active. A separate 1-hour resistance band spans 101.20–102.00. A later closed 5-minute candle opens at 102.50, reaches 103.80, falls to 100.70 and closes at 100.90.

The candle overlaps the 1-hour resistance band and closes below both the band and its open. That can be a short rejection candidate. The candle has not touched the 4-hour band, and its close has not cancelled that wait above 105.00. The earlier panel could describe the rejection while displaying the 4-hour waiting band. The focused panel displays 101.20–102.00 beside the rejection and preview. The yellow band can still show the 4-hour wait. Detail lists that wait separately.

This example assumes both source bands are confirmed, visible and eligible and no opposing candidate occurs. It illustrates display selection. It provides no evidence of profitability.

## What stays the same

The draft retains the previous pivot confirmation, overlap priority, break, retest, rejection, cancellation, expiry, candidate conflict and preview calculations. The added logic changes the displayed focus after those decisions. Exact event equivalence remains unverified.

Source bands are based on confirmed daily, 4-hour and 1-hour pivots. The default wick-to-body band is a single-pivot approximation. It does not identify discretionary clusters or use footprint data. The highest-priority source wins overlapping bands. A frozen wait can persist after a newer pivot replaces its visible source band. The chart can show one yellow wait while Detail lists several.

## Next evidence

On 2026-12-18, the exact revision was added to the temporary 5-minute FX:SPX500 chart with autosave off. The editor showed the indicator on the chart with no visible compile error. The existing chart used Heikin Ashi, so the guide displayed its paused message and regular-candle instruction. The active bands, candidate selection, and Detail view were not observed. The draft was removed and autosave restored. No script was saved to the library or published. TradingView documents that adding a script creates a temporary draft.

A future authorized inspection on a temporary regular-candle 5-minute chart should cover Guided and Detail. Look for a candidate while another wait remains active, a direction conflict, an expired wait and a new break. Record which cases were actually visible. With separate authorization, compare event times and band edges against the prior revision and research implementation. First-time readers should be able to identify the event band, the yellow waiting band, the next condition and the difference between a candidate and a fill. No such study or comparison has been performed for this revision.

## Beginner tutorial review

Two public English auto-caption passages informed the chart key. The review covers the relevant passages. The chart visuals and creator performance were not independently examined.

- [Michael Whitman, TradingView for Beginners: Every Tool You Need](https://www.youtube.com/watch?v=NEgq_RsJDaM), published May 22, 2023, describes drawing support and resistance as areas around 1:01:10–1:03:00. He also recommends keeping rectangle opacity low enough to see candles beneath it. The focused draft retains translucent bands and adds source labels.
- [Mind Math Money, The ULTIMATE TradingView Tutorial](https://www.youtube.com/watch?v=duxYgnPPJsI), published January 13, 2024, describes a broken level later acting as support and explains why zones are approximate around 27:40–29:35. Around 33:10–35:55 the presenter explains volume bars and chart intervals. Around 38:50–39:50 the presenter introduces a candlestick-pattern indicator and the need to adjust its settings.

These passages support teaching the meaning of a band, the source interval and the separate confirmation step. They do not establish that the QSS pivot rules reproduce the presenters' discretionary drawings or generate profitable signals. The focused draft uses interval text alongside colors so the key remains interpretable when colors are hard to distinguish.

## References

- [Earlier zone guide and source definitions](README_qss_zone_multitimeframe_guide.md)
- [Zone reading practice](qss_zone_guide_reading_practice.html)
- [W3C status feedback guidance](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p10-status-feedback/)
- [TradingView table documentation](https://www.tradingview.com/pine-script-docs/visuals/tables/)
- [TradingView temporary drafts](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/)
```

### qss_guided_decision_walkthrough.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS guided decision practice</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101923;color:#eef4fa;font:16px/1.55 system-ui,sans-serif}main{max-width:900px;margin:auto;padding:26px 16px 50px}h1,h2{line-height:1.2}h1{font-size:clamp(2rem,5vw,3rem);margin:.2em 0}h2{font-size:1.35rem;margin:0 0 10px}.tag{color:#8de0d0;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;font-weight:700}.muted{color:#c0d0df}.card{background:#1a2836;border:1px solid #405568;border-radius:14px;padding:18px;margin:16px 0}.steps{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0}button,select{font:inherit;color:#eef4fa;background:#101923;border:1px solid #657b90;border-radius:8px;padding:8px 12px}button{cursor:pointer}button[aria-current=step]{border-color:#8de0d0;color:#8de0d0;background:#233d42}button:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #ffcf78;outline-offset:3px}button:disabled{opacity:.5;cursor:default}select{display:block;width:100%;margin:7px 0 12px}svg{display:block;width:100%;background:#101923;border-radius:9px}.row{display:grid;grid-template-columns:minmax(100px,1fr) 3fr;border-bottom:1px solid #405568}.row:last-child{border:0}.row strong,.row span{padding:9px;white-space:pre-line;overflow-wrap:anywhere}.row strong{background:#26384a}.row span{background:#14202d}.callout{border-left:4px solid #8de0d0;background:#223942;padding:12px 14px;border-radius:5px;margin-top:12px}table{border-collapse:collapse;width:100%;font-size:.9rem}th,td{text-align:left;padding:6px;border-bottom:1px solid #405568}summary{cursor:pointer}.small{font-size:.9rem}
</style>
</head>
<body><main>
<div class="tag">QSS · fictional practice</div>
<h1>Why did the model wait?</h1>
<p class="muted">Read six fictional scenarios, each with three source candles. Decide what the guided panel can explain. This lesson sends no orders.</p>
<section class="card">
<h2>Start with three candles</h2>
<p>Time moves from left to right. The body joins a candle's opening and closing prices. The thin line reaches its high and low. An upward gap exists when the third candle's low is above the first candle's high.</p>
<p class="muted small">For these examples the source is 1 hour, the chart is 5 minutes, the average movement measure is 2.00 price units, and the minimum gap is 0.30 of that measure. The volume threshold is 1.50 times the average.</p>
</section>
<section class="card">
<div class="tag">Practice moments</div>
<div id="steps" class="steps" aria-label="Choose a practice moment"></div>
<h2 id="title"></h2>
<p id="context" class="muted"></p>
<svg id="chart" viewBox="0 0 650 290" role="img" aria-labelledby="chartTitle chartDesc"><title id="chartTitle">Three fictional source candles</title><desc id="chartDesc"></desc></svg>
<p id="gapText" class="small"></p>
<details><summary>Read exact candle prices</summary><table><thead><tr><th scope="col">Candle</th><th scope="col">Open</th><th scope="col">High</th><th scope="col">Low</th><th scope="col">Close</th></tr></thead><tbody id="prices"></tbody></table></details>
</section>
<section class="card">
<h2>Read the panel</h2>
<div id="panel"></div>
<p class="muted small">The source result refers to the completed 1-hour candle. The model state describes what is currently being tracked. A setup can remain active after a later source candle fails.</p>
</section>
<section class="card">
<h2>Choose the explanation</h2>
<label for="choice">Which statement matches this example?</label>
<select id="choice"><option value="">Select an observation</option></select>
<button id="reveal" disabled>Show explanation</button>
<div id="feedback" class="callout" aria-live="polite" hidden></div>
<div class="steps"><button id="previous">Previous</button><button id="next">Next</button></div>
</section>
<p class="muted small">The examples simplify the model to an upward pattern. A real chart can have different sessions and data. A modeled setup or fill is not a broker order.</p>
</main>
<script>
const base=[[99.6,100,99.4,99.8],[100.1,101.4,99.9,101.2],[101.2,101.5,100.8,101.1]];
const scenes=[
 {name:'Setup armed',context:'The model was idle when the source was reviewed.',latest:'1.10×',previous:'1.70×',state:'Long setup waiting',result:'Setup armed',choices:['The previous volume ratio passed and the pattern qualified','A broker order was filled','The latest ratio alone passed'],answer:0,why:'The gap is 0.80 ÷ 2.00 = 0.40, above the 0.30 minimum. The middle candle closed above its open. The previous ratio of 1.70× meets the 1.50× threshold. An idle model can arm a waiting setup.'},
 {name:'Small gap',context:'The third candle has a higher low than the first candle’s high, but the separation is smaller.',third:[101.2,101.5,100.3,101.1],latest:'1.80×',previous:'1.20×',state:'No active setup',result:'No gap met the required size',choices:['The gap is large enough','The gap is 0.30 ÷ 2.00 = 0.15, below the minimum','Volume blocked the setup'],answer:1,why:'The 0.30 price-unit separation is only 0.15 of the example movement measure. Volume passes, but the gap is below 0.30 of that measure.'},
 {name:'Middle candle',context:'The middle candle closes below its opening price.',middle:[101.2,101.4,99.9,100.1],latest:'1.80×',previous:'1.20×',state:'No active setup',result:'Middle candle did not close above its open',choices:['The upward gap alone is enough','The volume ratio failed','The middle candle points down'],answer:2,why:'The gap and volume qualify in this example. The middle candle closed at 100.10 after opening at 101.20. The upward pattern also requires the middle candle to close above its open.'},
 {name:'Low volume',context:'The price pattern is the same as in the first example.',latest:'1.20×',previous:'1.30×',state:'No active setup',result:'Volume below required level',choices:['Both ratios are below 1.50×','The previous ratio passes','The model already filled'],answer:0,why:'The higher ratio is 1.30×. With the example threshold at 1.50×, the volume rule blocks a new setup.'},
 {name:'Missing volume',context:'The latest source candle has no usable volume and the missing-volume guard is on.',latest:'Unavailable',previous:'1.70×',state:'No active setup',result:'Volume unavailable',choices:['The previous ratio overrides the guard','The guard blocks a new setup','The price gap has disappeared'],answer:1,why:'The previous ratio is high, but the default rule also requires usable current volume. The guard blocks a new setup. The price gap can still exist.'},
 {name:'Already waiting',context:'An earlier setup is still pending and the overlap setting ignores new patterns while it waits.',latest:'1.10×',previous:'1.70×',state:'Long setup waiting from an earlier source',result:'Pattern matched; existing setup prevented a new setup',choices:['The new pattern replaces the old setup','A new broker order was placed','The existing wait continues under this setting'],answer:2,why:'The source pattern qualifies, but the example overlap setting keeps the existing pending setup. Compare the active setup’s source time with the latest source close.'}
];
const $=id=>document.getElementById(id),ns='http://www.w3.org/2000/svg';let current=0;
function draw(bars){
 const svg=$('chart');while(svg.children.length>2)svg.lastChild.remove();
 const y=p=>254-(p-99.2)/2.6*225;
 function add(tag,attrs,text){const n=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;svg.appendChild(n);}
 for(const p of [99.5,100,100.5,101,101.5]){add('line',{x1:55,x2:630,y1:y(p),y2:y(p),stroke:'#344656'});add('text',{x:47,y:y(p)+4,fill:'#c0d0df','text-anchor':'end','font-size':12},p.toFixed(1));}
 const low=bars[2][2],high=bars[0][1];
 if(low>high){add('rect',{x:55,y:y(low),width:575,height:y(high)-y(low),fill:'#b69bfa','fill-opacity':.23});}
 bars.forEach(([o,h,l,c],i)=>{const x=150+i*200,col=c>=o?'#56c5ad':'#ef827c';add('line',{x1:x,x2:x,y1:y(h),y2:y(l),stroke:col,'stroke-width':3});add('rect',{x:x-18,y:Math.min(y(o),y(c)),width:36,height:Math.max(2,Math.abs(y(o)-y(c))),fill:col,rx:2});add('text',{x,y:278,fill:'#c0d0df','text-anchor':'middle','font-size':14},'Candle '+(i+1));});
 $('chartDesc').textContent='Three fictional candles. The shaded band shows the separation between the first high and third low. Exact prices are in the table.';
}
function render(){
 const s=scenes[current],bars=[base[0],s.middle||base[1],s.third||base[2]],gap=bars[2][2]-bars[0][1];
 $('title').textContent=(current+1)+' · '+s.name;$('context').textContent=s.context;draw(bars);
 $('gapText').textContent='Gap '+gap.toFixed(2)+' price units ÷ 2.00 = '+(gap/2).toFixed(2)+' · minimum 0.30';
 $('prices').replaceChildren();bars.forEach((bar,i)=>{const tr=document.createElement('tr');['Candle '+(i+1),...bar.map(v=>v.toFixed(2))].forEach(v=>{const td=document.createElement('td');td.textContent=v;tr.appendChild(td);});$('prices').appendChild(tr);});
 $('panel').replaceChildren();
 for(const [label,value] of [['Source close','14:00'],['Model state',s.state],['Volume','Latest '+s.latest+' · previous '+s.previous],['Source result',s.result+'\nSource closed 14:00']]){
  const row=document.createElement('div');row.className='row';const a=document.createElement('strong'),b=document.createElement('span');a.textContent=label;b.textContent=value;row.append(a,b);$('panel').appendChild(row);
 }
 document.querySelectorAll('#steps button').forEach((b,i)=>i===current?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current'));
 $('choice').replaceChildren(new Option('Select an observation',''));s.choices.forEach((v,i)=>$('choice').add(new Option(v,String(i))));
 $('feedback').hidden=true;$('reveal').disabled=true;$('previous').disabled=current===0;$('next').disabled=current===scenes.length-1;
}
scenes.forEach((s,i)=>{const b=document.createElement('button');b.textContent=(i+1)+' · '+s.name;b.addEventListener('click',()=>{current=i;render();});$('steps').appendChild(b);});
$('choice').addEventListener('change',()=>{$('reveal').disabled=$('choice').value==='';$('feedback').hidden=true;});
$('reveal').addEventListener('click',()=>{const s=scenes[current];$('feedback').textContent=($('choice').value===String(s.answer)?'That matches the example. ':'The example points to “'+s.choices[s.answer]+'”. ')+s.why;$('feedback').hidden=false;});
$('previous').addEventListener('click',()=>{if(current>0){current--;render();}});
$('next').addEventListener('click',()=>{if(current<scenes.length-1){current++;render();}});
render();
</script>
</body>
</html>
```

### qss_zone_focus_practice.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS zone focus practice</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101923;color:#eef4fa;font:16px/1.55 system-ui,sans-serif}main{max-width:850px;margin:auto;padding:26px 16px 48px}h1,h2{line-height:1.2}h1{font-size:clamp(2rem,5vw,3rem);margin:.2em 0}h2{font-size:1.3rem;margin:0 0 10px}.tag{color:#8de0d0;font-size:.8rem;letter-spacing:.08em;text-transform:uppercase;font-weight:700}.muted{color:#c0d0df}.card{background:#1a2836;border:1px solid #405568;border-radius:14px;padding:18px;margin:16px 0}.steps{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0}button,select{font:inherit;color:#eef4fa;background:#101923;border:1px solid #657b90;border-radius:8px;padding:8px 12px}button{cursor:pointer}button[aria-current=step]{border-color:#8de0d0;color:#8de0d0;background:#233d42}button:focus-visible,select:focus-visible{outline:3px solid #ffcf78;outline-offset:3px}button:disabled{opacity:.5;cursor:default}select{display:block;width:100%;margin:7px 0 12px}svg{display:block;width:100%;background:#101923;border-radius:9px}.legend{display:flex;gap:16px;flex-wrap:wrap;color:#c0d0df;font-size:.9rem;margin:10px 0}.swatch{display:inline-block;width:13px;height:13px;margin-right:5px;border:1px solid white}.row{display:grid;grid-template-columns:minmax(95px,1fr) 3fr;border-bottom:1px solid #405568}.row:last-child{border:0}.row strong,.row span{padding:9px;overflow-wrap:anywhere}.row strong{background:#26384a}.row span{background:#14202d;white-space:pre-line}.callout{border-left:4px solid #8de0d0;background:#223942;padding:12px 14px;border-radius:5px;margin-top:12px}.small{font-size:.9rem}
</style>
</head>
<body><main>
<div class="tag">QSS · fictional chart practice</div>
<h1>Which band does the panel mean?</h1>
<p class="muted">A chart can contain a waiting band and a different band with a new event. Practice matching the explanation to the correct band.</p>
<section class="card">
<h2>Set the scene</h2>
<p>A 4-hour support band at 104.00–105.00 broke downward earlier. The model is waiting for a later retest. A separate 1-hour resistance band sits at 101.20–102.00. Each example starts from this situation. The preceding close is above 102.00, and no other band produces an event.</p>
<div class="steps" id="steps" aria-label="Choose a fictional moment"></div>
<h2 id="title"></h2>
<svg id="chart" viewBox="0 0 620 300" role="img" aria-labelledby="chartTitle chartDesc"><title id="chartTitle">Fictional chart candle and bands</title><desc id="chartDesc"></desc></svg>
<div class="legend"><span><i class="swatch" style="background:#e6c65c"></i>4h frozen wait</span><span><i class="swatch" style="background:#2eab94"></i>1h resistance</span></div>
<p id="prices" class="muted small"></p>
</section>
<section class="card">
<h2>Read the focused panel</h2>
<div id="panel"></div>
<p class="muted small">The yellow chart band can remain visible when a different band produces a candidate. Detail lists active waits. A candidate is a rule match, and a preview is a hypothetical price calculation.</p>
</section>
<section class="card">
<h2>Choose the matching band</h2>
<label for="choice">Which band belongs to the event in “What happened”?</label>
<select id="choice"><option value="">Choose a band</option><option value="0">1h resistance, 101.20–102.00</option><option value="1">4h frozen wait, 104.00–105.00</option><option value="2">No single band is selected</option></select>
<button id="reveal" disabled>Show explanation</button>
<div id="feedback" class="callout" aria-live="polite" hidden></div>
</section>
<p class="muted small">These invented examples illustrate the draft's display rules. They do not establish a profitable strategy. The study does not place orders.</p>
</main>
<script>
const scenes=[
 {name:'Rejection beside a wait',bar:[102.5,103.8,100.7,100.9],event:'1h resistance · short rejection candidate',band:'1h resistance · 101.20–102.00',watch:'Review this candidate and its preview. No order was placed.',preview:'Hypothetical levels for the 1h candidate, if distance is usable',answer:0,why:'The candle touched the 1h band and closed below it and below its open. The 4h wait remains active because the high did not reach 104.00. The focused band and preview belong to the 1h candidate.'},
 {name:'Retest of the wait',bar:[104.3,104.7,103.2,103.6],event:'4h support · short break-retest candidate',band:'4h support · 104.00–105.00',watch:'Review this candidate and its preview. No order was placed.',preview:'Hypothetical levels for the 4h candidate, if distance is usable',answer:1,why:'The candle overlaps the frozen band and closes below its lower edge and below the open. This ends the wait with a short retest candidate.'},
 {name:'Wait cancelled',bar:[104.4,105.4,104.2,105.2],event:'4h support · retest wait cancelled beyond the band',band:'4h support · 104.00–105.00',watch:'This wait ended. A new break is needed before another retest.',preview:'No candidate on this closed bar',answer:1,why:'The close is above 105.00, so the short wait cancels. The band identifies the ended wait. A cancellation has no candidate preview.'}
];
const $=id=>document.getElementById(id),ns='http://www.w3.org/2000/svg';let current=0;
function draw(bar){
 const svg=$('chart');while(svg.children.length>2)svg.lastChild.remove();
 const y=p=>261-(p-100.4)/5.5*235;
 function add(tag,attrs,text){const n=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;svg.appendChild(n);}
 for(const p of [101,102,103,104,105]){add('line',{x1:57,x2:605,y1:y(p),y2:y(p),stroke:'#344656'});add('text',{x:49,y:y(p)+4,fill:'#c0d0df','text-anchor':'end','font-size':13},p.toFixed(1));}
 for(const [lo,hi,col] of [[104,105,'#e6c65c'],[101.2,102,'#2eab94']]){add('rect',{x:57,y:y(hi),width:548,height:y(lo)-y(hi),fill:col,'fill-opacity':.23,stroke:col,'stroke-dasharray':'5 4'});}
 const [o,h,l,c]=bar,col=c>=o?'#56c5ad':'#ef827c';
 add('line',{x1:320,x2:320,y1:y(h),y2:y(l),stroke:col,'stroke-width':3});
 add('rect',{x:299,y:Math.min(y(o),y(c)),width:42,height:Math.max(2,Math.abs(y(o)-y(c))),fill:col,rx:2});
 add('text',{x:320,y:286,fill:'#c0d0df','text-anchor':'middle','font-size':14},'Last closed 5m candle');
 $('chartDesc').textContent='A candle shown against a yellow 4-hour frozen band and teal 1-hour resistance band. Exact prices follow the chart.';
}
function render(){
 const s=scenes[current];$('title').textContent=(current+1)+' · '+s.name;draw(s.bar);
 $('prices').textContent=['Open','High','Low','Close'].map((v,i)=>v+' '+s.bar[i].toFixed(2)).join(' · ');
 $('panel').replaceChildren();
 for(const [label,value] of [['What happened',s.event],['Band',s.band],['What to watch',s.watch],['Preview only',s.preview]]){
  const row=document.createElement('div');row.className='row';const a=document.createElement('strong'),b=document.createElement('span');a.textContent=label;b.textContent=value;row.append(a,b);$('panel').appendChild(row);
 }
 document.querySelectorAll('#steps button').forEach((b,i)=>i===current?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current'));
 $('choice').value='';$('reveal').disabled=true;$('feedback').hidden=true;
}
scenes.forEach((s,i)=>{const b=document.createElement('button');b.textContent=(i+1)+' · '+s.name;b.addEventListener('click',()=>{current=i;render();});$('steps').appendChild(b);});
$('choice').addEventListener('change',()=>{$('reveal').disabled=$('choice').value==='';$('feedback').hidden=true;});
$('reveal').addEventListener('click',()=>{const s=scenes[current];$('feedback').textContent=($('choice').value===String(s.answer)?'That matches the example. ':'Look at the band named in What happened. ')+s.why;$('feedback').hidden=false;});
render();
</script>
</body>
</html>
```

## Regular-candle visual follow-up · 2026-12-18

The exact Zone Focus and C2a Guided Decision drafts were inspected on temporary 5-minute FX:SPX500 regular candles. Both appeared with no visible compile errors. Zone Focus showed the selected 4-hour resistance band, source timestamps, four visible bands and zero active waits. Repeated rejection labels overlapped and distant bands occupied much of the price range. Existing drawings were present, so the contribution of each chart object to scaling was not isolated.

C2a Guided showed an 11:00 setup source close, a 14:00 latest source close, a long setup waiting, and no qualifying gap on the latest source. The latest volume ratio was 1.27× and the previous ratio was 1.76×, selected against the 1.50× threshold. The plan displayed illustrative levels and size. An older FVG marker and the current wait describe different moments. One desktop view does not establish parity, performance or novice comprehension.

The temporary tabs were closed without saving, the original Heikin Ashi layout was restored, and autosave was returned to on. No script was saved to the library or published. No alerts, orders, replay or new strategy runs were initiated.

A new local Zone Readable proposal filters drawn bands by distance and defaults to symbols without repeated words. The decision engine remains intended to use all eligible bands. The new draft has not been compiled or inspected in TradingView. Its code and documentation follow as a patch and notes. The patch applies to the exact Zone Focus blob identified below. Only HANDOFF and PROGRESS are being updated in the repository. Trading scripts remain unchanged.

Base blob `5bcf9dbc2926b2d9f6dd4904d6fc08cbfdb5f848`. Target blob `76f78faeebc1f8ae06e3402be5a723bc8cd622d5`. Target SHA-256 `c84348081dc1bbcb5c6732cb8b5e7aa306a84e21ac011961ba5810535fb6ea63`.

### Patch from Zone Focus to Zone Readable

```diff
--- qss_zone_focused_receipt_draft.pine
+++ qss_zone_readable_chart_draft.pine
@@ -1,5 +1,5 @@
 //@version=6
-indicator("QSS Zone Retest Guide [Focused Receipt Draft]", shorttitle="Zone Focus", overlay=true, max_labels_count=12)
+indicator("QSS Zone Retest Guide [Readable Chart Draft]", shorttitle="Zone View", overlay=true, max_labels_count=12)
 
 // Local research draft. No orders, position tracking, or performance claims.
 // Standard-price zones from completed higher-timeframe candles only.
@@ -16,6 +16,9 @@
 string panelView = input.string("Guided", "Panel view", options=["Guided", "Detail"])
 bool showMarkers = input.bool(true, "Show candidate markers", tooltip="Display only. Hiding markers does not turn off candidate alert conditions.")
 bool showZoneLabels = input.bool(true, "Label source zones")
+bool showAllBands = input.bool(false, "Show all eligible bands", tooltip="Display only. Nearby mode hides bands farther than the selected chart ATR distance.")
+float bandDistanceAtr = input.float(6.0, "Nearby band distance in chart ATR", minval=0.5, step=0.5, tooltip="Distance from the last closed price to the nearest band edge. Applies to source bands and the yellow waiting band.")
+bool showMarkerWords = input.bool(false, "Add words to candidate markers", tooltip="Display only. Triangles show rejection and circles show retest. The panel explains the selected event.")
 
 // A pivot becomes known only after rightBars source candles close.
 // Each returned value is offset one source bar with lookahead_on.
@@ -87,6 +90,12 @@
 
 f_band(float lo, float hi) =>
     f_price(lo) + "–" + f_price(hi)
+
+// Display filter only. The decision engine continues to use all eligible bands.
+f_near(float lo, float hi, float price, float atr) =>
+    bool valid = not na(lo) and not na(hi)
+    float gap = valid ? math.max(math.max(lo - price, price - hi), 0.0) : na
+    valid and (showAllBands or (not na(price) and not na(atr) and atr > 0 and gap <= atr * bandDistanceAtr))
 
 // Keep the guide readable without letting long sentences cover the chart.
 f_wrap(string value, int limit) =>
@@ -108,24 +117,31 @@
     result
 
 float chartAtr = ta.atr(atrLength)
+// Keep the display filter steady while the current candle is open.
+float displayPrice = barstate.isconfirmed ? close : close[1]
+float displayAtr = barstate.isconfirmed ? chartAtr : chartAtr[1]
 float swingLow = ta.lowest(low, stopBars)
 float swingHigh = ta.highest(high, stopBars)
 
 var string closedText = "Waiting for a closed 5-minute bar"
 var string eventText = "No event recorded"
 var string watchText = "Waiting for confirmed zones"
-var string bandText = "No visible band"
+var string bandText = "No eligible band"
 var string originText = "No source receipt"
 var string previewText = "No candidate on this closed bar"
 var string endedText = "No wait has ended"
 var string sourceNote = ""
 var string allWaitText = "No active waits"
+var float focusLo = na
+var float focusHi = na
 bool longCandidateNow = false
 bool shortCandidateNow = false
 int candidatePattern = 0
 
 if barstate.isconfirmed and usable
     closedText := f_time(time_close) + " " + syminfo.timezone
+    focusLo := na
+    focusHi := na
     int chosenKind = 0
     int chosenScore = 0
     int chosenLane = -1
@@ -261,6 +277,8 @@
         watchText := (longWait ? "Wait for a later touch and close above " + f_price(wHi) : "Wait for a later touch and close below " + f_price(wLo))
         watchText += longWait ? " and above the candle open. Cancels below " + f_price(wLo) : " and below the candle open. Cancels above " + f_price(wHi)
         watchText += " · age " + str.tostring(age) + "/" + str.tostring(waitLimit) + " bars"
+        focusLo := wLo
+        focusHi := wHi
         bandText := "Frozen " + array.get(names, active) + " · " + f_band(wLo, wHi)
         originText := "Pivot " + f_time(array.get(frozenPivot, active)) + "\nConfirmed " + f_time(array.get(frozenKnown, active))
         if chosenLane < 0
@@ -285,6 +303,8 @@
         if nearest >= 0
             float lo = array.get(lows, nearest)
             float hi = array.get(highs, nearest)
+            focusLo := lo
+            focusHi := hi
             bandText := array.get(names, nearest) + " · " + f_band(lo, hi)
             originText := "Pivot " + f_time(array.get(pivotTimes, nearest)) + "\nConfirmed " + f_time(array.get(knownTimes, nearest))
             bool isR = nearest % 2 == 0
@@ -293,7 +313,7 @@
                 watchText := "This band is newly available. Wait for a later closed bar."
                 eventText := "New confirmed band · first chart bar is excluded from candidates"
             else if low > hi or high < lo
-                eventText := "No touch of the nearest visible band"
+                eventText := "No touch of the nearest eligible band"
             else if isR
                 eventText := close >= lo ? "Touched the nearest band · no bearish close below it" : "Closed below the band · candle body was not bearish"
             else
@@ -305,10 +325,14 @@
     // Keep the explanation, band, source receipt and preview on the same
     // selected event when another lane also has an active wait.
     if conflict
+        focusLo := na
+        focusHi := na
         bandText := "Multiple bands · no candidate selected"
         originText := "No single source band selected"
         watchText := "Both directions matched. Wait for a later closed bar."
     else if chosenLane >= 0
+        focusLo := chosenLo
+        focusHi := chosenHi
         bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
         originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
         if chosenKind == 3
@@ -330,18 +354,18 @@
         int otherWaits = not conflict and chosenKind == 2 ? countWait - 1 : countWait
         if otherWaits > 0
             watchText += " · " + str.tostring(otherWaits) + " additional wait(s) listed in Detail."
-    sourceNote := str.tostring(countVisible) + " visible bands · " + str.tostring(countWait) + " active waits"
+    sourceNote := str.tostring(countVisible) + " eligible bands · " + str.tostring(countWait) + " active waits"
     allWaitText := countWait == 0 ? "No active waits" : waits
 
 color dailyColor = color.rgb(151, 119, 222)
 color fourColor = color.rgb(71, 151, 218)
 color hourColor = color.rgb(46, 171, 148)
-bool v0 = array.get(visible, 0) and not array.get(fresh, 0)
-bool v1 = array.get(visible, 1) and not array.get(fresh, 1)
-bool v2 = array.get(visible, 2) and not array.get(fresh, 2)
-bool v3 = array.get(visible, 3) and not array.get(fresh, 3)
-bool v4 = array.get(visible, 4) and not array.get(fresh, 4)
-bool v5 = array.get(visible, 5) and not array.get(fresh, 5)
+bool v0 = array.get(visible, 0) and not array.get(fresh, 0) and f_near(array.get(lows, 0), array.get(highs, 0), displayPrice, displayAtr)
+bool v1 = array.get(visible, 1) and not array.get(fresh, 1) and f_near(array.get(lows, 1), array.get(highs, 1), displayPrice, displayAtr)
+bool v2 = array.get(visible, 2) and not array.get(fresh, 2) and f_near(array.get(lows, 2), array.get(highs, 2), displayPrice, displayAtr)
+bool v3 = array.get(visible, 3) and not array.get(fresh, 3) and f_near(array.get(lows, 3), array.get(highs, 3), displayPrice, displayAtr)
+bool v4 = array.get(visible, 4) and not array.get(fresh, 4) and f_near(array.get(lows, 4), array.get(highs, 4), displayPrice, displayAtr)
+bool v5 = array.get(visible, 5) and not array.get(fresh, 5) and f_near(array.get(lows, 5), array.get(highs, 5), displayPrice, displayAtr)
 p0a = plot(v0 ? dRL : na, "Daily resistance lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
 p0b = plot(v0 ? dRH : na, "Daily resistance upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
 p1a = plot(v1 ? dSL : na, "Daily support lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
@@ -368,18 +392,18 @@
 
 // Separate plots prevent a line connecting unrelated frozen bands when the
 // highest-priority active wait changes source or direction.
-w0a = plot(pendingLane == 0 ? array.get(frozenLo, 0) : na, "Daily resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w0b = plot(pendingLane == 0 ? array.get(frozenHi, 0) : na, "Daily resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w1a = plot(pendingLane == 1 ? array.get(frozenLo, 1) : na, "Daily support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w1b = plot(pendingLane == 1 ? array.get(frozenHi, 1) : na, "Daily support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w2a = plot(pendingLane == 2 ? array.get(frozenLo, 2) : na, "4h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w2b = plot(pendingLane == 2 ? array.get(frozenHi, 2) : na, "4h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w3a = plot(pendingLane == 3 ? array.get(frozenLo, 3) : na, "4h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w3b = plot(pendingLane == 3 ? array.get(frozenHi, 3) : na, "4h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w4a = plot(pendingLane == 4 ? array.get(frozenLo, 4) : na, "1h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w4b = plot(pendingLane == 4 ? array.get(frozenHi, 4) : na, "1h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w5a = plot(pendingLane == 5 ? array.get(frozenLo, 5) : na, "1h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
-w5b = plot(pendingLane == 5 ? array.get(frozenHi, 5) : na, "1h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w0a = plot(pendingLane == 0 and f_near(array.get(frozenLo, 0), array.get(frozenHi, 0), displayPrice, displayAtr) ? array.get(frozenLo, 0) : na, "Daily resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w0b = plot(pendingLane == 0 and f_near(array.get(frozenLo, 0), array.get(frozenHi, 0), displayPrice, displayAtr) ? array.get(frozenHi, 0) : na, "Daily resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w1a = plot(pendingLane == 1 and f_near(array.get(frozenLo, 1), array.get(frozenHi, 1), displayPrice, displayAtr) ? array.get(frozenLo, 1) : na, "Daily support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w1b = plot(pendingLane == 1 and f_near(array.get(frozenLo, 1), array.get(frozenHi, 1), displayPrice, displayAtr) ? array.get(frozenHi, 1) : na, "Daily support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w2a = plot(pendingLane == 2 and f_near(array.get(frozenLo, 2), array.get(frozenHi, 2), displayPrice, displayAtr) ? array.get(frozenLo, 2) : na, "4h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w2b = plot(pendingLane == 2 and f_near(array.get(frozenLo, 2), array.get(frozenHi, 2), displayPrice, displayAtr) ? array.get(frozenHi, 2) : na, "4h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w3a = plot(pendingLane == 3 and f_near(array.get(frozenLo, 3), array.get(frozenHi, 3), displayPrice, displayAtr) ? array.get(frozenLo, 3) : na, "4h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w3b = plot(pendingLane == 3 and f_near(array.get(frozenLo, 3), array.get(frozenHi, 3), displayPrice, displayAtr) ? array.get(frozenHi, 3) : na, "4h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w4a = plot(pendingLane == 4 and f_near(array.get(frozenLo, 4), array.get(frozenHi, 4), displayPrice, displayAtr) ? array.get(frozenLo, 4) : na, "1h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w4b = plot(pendingLane == 4 and f_near(array.get(frozenLo, 4), array.get(frozenHi, 4), displayPrice, displayAtr) ? array.get(frozenHi, 4) : na, "1h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w5a = plot(pendingLane == 5 and f_near(array.get(frozenLo, 5), array.get(frozenHi, 5), displayPrice, displayAtr) ? array.get(frozenLo, 5) : na, "1h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+w5b = plot(pendingLane == 5 and f_near(array.get(frozenLo, 5), array.get(frozenHi, 5), displayPrice, displayAtr) ? array.get(frozenHi, 5) : na, "1h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
 fill(w0a, w0b, color=color.new(color.yellow, 91), fillgaps=false)
 fill(w1a, w1b, color=color.new(color.yellow, 91), fillgaps=false)
 fill(w2a, w2b, color=color.new(color.yellow, 91), fillgaps=false)
@@ -387,10 +411,14 @@
 fill(w4a, w4b, color=color.new(color.yellow, 91), fillgaps=false)
 fill(w5a, w5b, color=color.new(color.yellow, 91), fillgaps=false)
 
-plotshape(showMarkers and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text="Reject ↑", textcolor=chart.fg_color)
-plotshape(showMarkers and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text="Reject ↓", textcolor=chart.fg_color)
-plotshape(showMarkers and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny, text="Retest ↑", textcolor=chart.fg_color)
-plotshape(showMarkers and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="Retest ↓", textcolor=chart.fg_color)
+plotshape(showMarkers and not showMarkerWords and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny)
+plotshape(showMarkers and not showMarkerWords and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny)
+plotshape(showMarkers and not showMarkerWords and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny)
+plotshape(showMarkers and not showMarkerWords and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny)
+plotshape(showMarkers and showMarkerWords and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate with words", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text="Reject ↑", textcolor=chart.fg_color)
+plotshape(showMarkers and showMarkerWords and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate with words", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text="Reject ↓", textcolor=chart.fg_color)
+plotshape(showMarkers and showMarkerWords and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate with words", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny, text="Retest ↑", textcolor=chart.fg_color)
+plotshape(showMarkers and showMarkerWords and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate with words", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="Retest ↓", textcolor=chart.fg_color)
 alertcondition(longCandidateNow and barstate.isconfirmed, "Zone long candidate", "QSS zone study: long candidate on {{ticker}}. No order placed.")
 alertcondition(shortCandidateNow and barstate.isconfirmed, "Zone short candidate", "QSS zone study: short candidate on {{ticker}}. No order placed.")
 
@@ -402,7 +430,7 @@
         if not na(prior)
             label.delete(prior)
         label newLabel = na
-        if usable and showZoneLabels and array.get(visible, i) and not array.get(fresh, i)
+        if usable and showZoneLabels and array.get(visible, i) and not array.get(fresh, i) and f_near(array.get(lows, i), array.get(highs, i), displayPrice, displayAtr)
             color c = i < 2 ? dailyColor : i < 4 ? fourColor : hourColor
             newLabel := label.new(bar_index + 2, (array.get(lows, i) + array.get(highs, i)) / 2, array.get(tags, i), xloc=xloc.bar_index, style=label.style_label_left, color=c, textcolor=color.white, size=size.tiny)
         array.set(zoneLabels, i, newLabel)
@@ -426,11 +454,13 @@
     table.cell(panel, 0, 3, "What to watch", bgcolor=head, text_color=color.white)
     table.cell(panel, 1, 3, f_wrap(usable ? watchText : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
     table.cell(panel, 0, 4, "Band", bgcolor=head, text_color=color.white)
-    table.cell(panel, 1, 4, f_wrap(usable ? bandText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+    bool focusHidden = usable and not na(focusLo) and not na(focusHi) and not f_near(focusLo, focusHi, displayPrice, displayAtr)
+    string bandDisplayText = bandText + (focusHidden ? "\nOutside chart band display range" : "")
+    table.cell(panel, 1, 4, f_wrap(usable ? bandDisplayText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
     table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
     table.cell(panel, 1, 5, f_wrap(usable ? previewText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
     table.cell(panel, 0, 6, "Chart key", bgcolor=head, text_color=color.white)
-    table.cell(panel, 1, 6, "D = daily (purple) · 4h = blue\n1h = teal · source interval\nres = resistance · sup = support\nYellow = highest-priority wait\nBand = event, wait or nearest zone\n↑ / ↓ = candidate direction", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
+    table.cell(panel, 1, 6, "D purple · 4h blue · 1h teal\nres = resistance · sup = support\nYellow = highest-priority wait\nTriangle = rejection · circle = retest\nBelow/above bar = long/short\n" + (showAllBands ? "All eligible bands enabled" : "Nearby bands only"), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
     if panelView == "Detail"
         table.cell(panel, 0, 7, "Source", bgcolor=head, text_color=color.white)
         table.cell(panel, 1, 7, f_wrap(usable ? originText + "\n" + sourceNote : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
```

### Readable Chart notes

```markdown
# QSS Zone Readable Chart draft

## Status and purpose

`qss_zone_readable_chart_draft.pine` is a separate local display proposal derived from the focused-receipt zone guide. It aims to keep candles readable on a five-minute chart and explain the symbols to a first-time reader. It does not add orders, position management or a claim of trading performance. The original repository scripts and the previously inspected drafts remain unchanged.

The new revision has not been sent to TradingView, compiled there or visually inspected. The exact earlier Zone Focus and C2a Guided Decision drafts were inspected on a temporary regular-candle chart on 2026-12-18. Those observations are described below. No strategy was added or manually run for these checks. No alerts or orders were created, and neither draft was saved to the script library or published. The temporary tabs were closed without saving and autosave was restored to on.

## What the chart inspection showed

The temporary chart was FX:SPX500 on regular five-minute candles. The original saved QSS view used Heikin Ashi and was left as it was after the temporary views were closed. The temporary view retained existing drawings.

### Zone Focus

The guide appeared on the chart without a visible compiler error. Guided showed a four-hour resistance band at 7181.52–7209.45 and reported no touch of the nearest visible band on the last closed bar. It described the rejection and break conditions. Detail showed a pivot time of 2026-12-17 14:00 and confirmation at 2026-12-18 06:00, in the displayed exchange time zone. It reported four visible bands, zero active waits and an earlier ended wait. The panel's last closed chart bar was 2026-12-18 14:15 America/New_York.

Repeated rejection words overlapped near several candles. Distant bands occupied a large vertical span and the chart also contained existing horizontal drawings. Both the script plots and other chart objects can affect scaling, so the observation does not isolate how much each contributed. The Detail panel used considerable chart space on this desktop display.

### C2a Guided Decision

The indicator appeared without a visible compiler error. The Guided panel showed a long setup waiting, an 11:00 setup source close and a latest source close at 14:00 America/New_York. The latest volume ratio was 1.27× and the previous ratio was 1.76×, with the previous ratio selected against a 1.50× requirement. The latest source result said no gap met the required size on that source candle. The existing wait and the latest source result described different moments.

The plan row showed illustrative entry 7203.81, stop 7173.20, main target 7280.35 and an estimated 1.63 units with a $50 example budget. These figures were displayed by the indicator and do not establish a real order, actual fill, verified broker sizing or outcome. The chart's older FVG marker and the current waiting state could be mistaken for the same event. A clearer first-use explanation of the setup time and current source time remains useful.

This inspection did not establish event equivalence, signal accuracy, profitability or how a first-time user would interpret the panels. It observed one symbol and one desktop view.

## Changes in the new local zone draft

### Nearby bands

The default `Show all eligible bands` setting is off. A plotted source band or highest-priority yellow waiting band is shown only when its nearest edge is within `Nearby band distance in chart ATR` of the last closed price. The proposed default is 6 chart ATR. ATR is the average true range over the configured chart period. The distance is zero when price is inside the band. The filter uses the last closed chart candle during an open candle to avoid changing the distance decision with every tick.

For example, with a last closed price of 100, chart ATR of 2 and a 6 ATR setting, the distance limit is 12. A band at 108–110 is within the limit. A band at 115–117 is outside it. These invented prices demonstrate the display rule alone.

The underlying zone eligibility, overlap priority, rejection, break, retest, cancellation, expiry, candidate and preview calculations remain in the source. A band outside the display range can still matter to the decision logic. When the panel's selected band is outside the display range, the Band row says so and retains its prices. Detail counts eligible bands, which can exceed the number drawn. The yellow band represents the highest-priority active wait and can also be hidden by the distance filter. Detail lists active waits.

Turning on all eligible bands bypasses the distance filter. Overlap suppression and the first-bar exclusion still apply. The filter does not guarantee that price autoscaling will look ideal. Historical plots, other indicators, drawings and chart scale settings can also influence the view. TradingView describes its chart-only scaling option in its [visuals guidance](https://www.tradingview.com/pine-script-docs/faq/programming/). Changing that chart preference was outside this inspection and was not done.

### Candidate symbols

The proposed default draws small shapes without repeated words. A triangle denotes a rejection candidate. A circle denotes a break-and-retest candidate. A marker below a bar denotes long direction and one above denotes short direction. The chart key describes these meanings. Color remains a secondary cue. The optional `Add words to candidate markers` setting restores words beside the symbols. `Show candidate markers` can hide the markers, while the existing candidate alert conditions remain in the source.

TradingView's [text and shapes documentation](https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes/) describes how plot shapes and their fixed text are displayed. The proposal uses separate plot calls for the word and symbol variants. Its compilation and actual appearance still need inspection.

### What the panel means

The panel still keeps a selected event, band, source receipt and preview together. When there is no selected event, it can show a waiting band or the nearest eligible band. The displayed band can differ from the yellow highest-priority wait. A candidate is a study observation on a closed candle. Its preview is hypothetical and does not place an order. The script is intended for standard five-minute candles. Select regular candles explicitly because the standard-chart check can also accept other standard chart styles.

## Review and next evidence

1. Review the source and settings before using the new draft. The 6 ATR display threshold is a design choice and has no measured optimum.
2. With authorization for the new source, compile it in a fresh unsaved TradingView editor and inspect a temporary five-minute regular-candle chart. Keep autosave off during inspection and restore its original setting afterward.
3. Compare nearby and all-band views on the same chart. Note whether candles are readable and whether an out-of-range Band row is understandable. Check the yellow wait, marker shapes and word option when those cases are visible.
4. With separate authorization for any behavioral comparison, compare the same confirmed event times, directions, band prices and alert conditions against the focused draft on identical data. Include a new pivot, overlapping bands, a break, a later retest, cancellation, expiry and conflicting candidates. No parity or performance comparison has been run for this new draft.
5. Ask first-time readers to identify the selected band, explain why a wait is active, find a hidden band in the panel and distinguish a candidate from an order. Record misunderstandings before deciding whether to change the design.

## Source references

The base is `qss_zone_focused_receipt_draft.pine`, Git blob `5bcf9dbc2926b2d9f6dd4904d6fc08cbfdb5f848`. The new draft is Git blob `76f78faeebc1f8ae06e3402be5a723bc8cd622d5` and SHA-256 `c84348081dc1bbcb5c6732cb8b5e7aa306a84e21ac011961ba5810535fb6ea63`.

See the [focused receipt notes](README_qss_zone_focused_receipt.md) and [C2a guided notes](README_qss_guided_decision.md) for the earlier design and its limitations. The [TradingView plots guide](https://www.tradingview.com/pine-script-docs/visuals/plots/) explains plot scaling and hidden plots. These references support the display design discussion and do not validate trading results.
```

## Public model comparison · 2026-12-18

Reviewed the public descriptions of Bagang Pivot Zones, RSI Support & Resistance Breakouts with Orderblocks, and LuxAlgo Market Structure Breakers. These offer design ideas for opposing zones, visit history and retirement. Their descriptions do not establish profitability. The focused review also covers TradingView execution assumptions and research on backtest overfitting. The complete local note follows.

```markdown
# QSS public model comparison

## Scope

This focused review compares public descriptions of three indicator designs with the QSS zone guide and C2a. It also reviews independent research on backtest selection and TradingView's execution documentation. The public descriptions are useful for design ideas. They do not establish that any of these models is profitable. No third-party code was incorporated or executed, and no new backtest was run.

## Public examples

### Bagang Pivot Zones

The [TradingView publication](https://www.tradingview.com/script/ZoSp9YBT-Bagang-Pivot-Zones-Supply-Demand-Support-Resistance/) describes zones based on reversal and momentum price action. The author suggests using opposing zones as possible targets and explicitly notes that chart scaling can change after adding the indicator.

QSS already identifies confirmed pivot bands and previews a fixed reward multiple. The useful design question is whether an opposing confirmed zone should be shown as context alongside the fixed-multiple preview. Choosing that zone requires a rule for competing levels and a timestamp showing when each became known. The author's chart-only scale suggestion is a user preference that affects the chart. It was not changed during the QSS inspection.

### RSI Support & Resistance Breakouts with Orderblocks

The [TradingView publication](https://www.tradingview.com/script/Mz1GF2YH-RSI-Support-Resistance-Breakouts-with-Orderblocks/) describes internal and external zones within a range, a dynamic RSI calculation, and separate extension settings. The author also discusses how repeated visits can make an internal zone less relevant.

This suggests a possible zone-history display with the number of completed visits and a clear retirement reason. A visit needs a precise definition, including when a second visit begins. A count alone is not evidence that a level is strong or weak. QSS currently uses a limited set of recent confirmed pivots and overlap priority, so an expanded lifecycle would require separate research.

### Market Structure Breakers

[LuxAlgo's description](https://www.luxalgo.com/library/indicator/market-structure-breakers/) explains extending a broken swing level to observe a possible return from the other side. It describes configurable maximum breaks and maximum duration. The publication describes a Vela indicator and notes that some LuxAlgo tools also work on TradingView.

QSS already keeps a frozen band after a break and expires or cancels the wait. Its panel can state which band remains frozen and why. A future study could compare a break-count retirement rule with the existing expiry rule. The public description does not establish an advantage for that rule or equivalence with QSS.

## Evidence and design decisions

The [TradingView broker emulator guide](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/) describes commission, slippage, limit-fill assumptions and standard-price fills on Heikin Ashi charts. The QSS indicators show modeled or hypothetical prices. Those prices do not establish actual executions. A future authorized strategy comparison needs explicit costs and fill assumptions, including gaps.

[Bailey and colleagues](https://sdm.lbl.gov/oapapers/ssrn-id2507040-bailey.pdf) illustrate how a model selected from many variants can perform poorly on a separate sample, including with simulated random walks. Record every tried variant, choose evaluation rules in advance, and reserve genuinely untouched data. Repeatedly consulting the holdout can contaminate it.

The existing QSS project reports C2a and zone experiments in its handoff and research files. Keep their precise datasets, cost assumptions and limitations attached to any reported figures. The visual review on one chart cannot validate those results. No creator's marketing statement or chart example establishes a profitable model.

## Priorities

1. Finish the first-use display. A reader should identify the selected band, source time, next condition, and whether a marker is a candidate or a modeled state.
2. Keep the C2a setup source and latest source visually distinct. An older waiting setup can coexist with a latest source that has no qualifying gap.
3. Inspect the local Zone View proposal before relying on its distance filter or symbol key. Check that hidden bands remain explained in the panel.
4. Consider a zone-history or opposing-zone study only after defining its rules. Keep each experiment separate from the current C2a model and record the assumptions.
5. Obtain separate authorization before behavioral comparisons or performance testing. Use matching data and costs, and report uncertainty and failed variants.

The [Zone View notes](README_qss_zone_readable_chart.md) and [C2a guided notes](README_qss_guided_decision.md) explain the current display proposals and the limited chart inspection.
```

## C2a First Session draft and learning guide · 2026-12-18

A separate local C2a First Session proposal explains the model state, latest source check, active setup source, next condition, plan and chart marks in a seven-row default panel. The existing Guided and Detail views remain available. Historical-zone drawings default off and event marks have a display toggle. The source signal, requests, state transitions and sizing formulas were carried forward by design. Event equivalence remains unverified.

The accompanying standalone guide teaches candle reading, chart preparation, panel interpretation and troubleshooting. It distinguishes a recorded earlier Guided observation from fictional examples. Its JavaScript syntax and local links were checked statically. Browser visual inspection of the local guide was blocked by the browser URL policy, so its appearance and interactions remain unverified.

The new Pine draft has not been compiled or inspected in TradingView. No trading tests, replay, alerts, strategy runs or orders were initiated. Existing repository trading files remain unchanged. The earlier Zone View proposal still requires its own authorized chart inspection. A separate TradingView check of this new C2a revision would create a temporary draft and should preserve the layout and restore autosave. First-time reader comprehension, event parity and performance remain unverified.

The complete portable files follow. The Pine source is Git blob 373f79956d1e293ff99164aaed051db1a132d8a7 and SHA-256 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e. Its base is the Guided Decision draft, Git blob a0a816b54a0eb2ace743dfd5e52121f01efceca3. The files below are embedded for cross-chat handoff. They have not been added as separate repository scripts.

### qss_fvg_first_session_draft.pine

```pine
//@version=6
indicator("QSS FVG C2a [First Session Draft]", shorttitle="C2a First", overlay=true, max_lines_count=500, max_boxes_count=500, max_labels_count=500)

// ==========================================
// --- A. INPUTS
// ==========================================

// Core Signal (C2a research defaults: 1h FVG + RVOL >= 1.5; standard OHLC calculations)
grp_sig = "1. Signal Engine (C2a defaults)"
signal_tf       = input.timeframe("60", "Signal Timeframe (C2a default=1h)", group=grp_sig, tooltip="The larger chart interval used to find the setup. The C2a default is 1 hour; use a 5-minute chart for its intended entry tracking.")
fvg_min_atr     = input.float(0.30, "Min FVG Gap (Signal ATR)", minval=0.05, step=0.05, group=grp_sig, tooltip="A gap must be at least this fraction of the signal-timeframe ATR. FVG means the three-candle price-gap pattern used by this script.")
atr_len         = input.int(14, "ATR Length (RMA)", minval=1, group=grp_sig, tooltip="Bars used to estimate recent price movement. Changing it changes gap and stop calculations.")
use_rvol        = input.bool(true, "Require Volume Spike (RVOL >= Threshold)?", group=grp_sig, tooltip="When on, a setup needs enough volume compared with its recent average. Some feeds provide tick volume or no usable volume.")
vol_len         = input.int(20, "Volume SMA Length", minval=1, group=grp_sig, tooltip="Number of signal-timeframe bars used for the volume average. The C2a default is 20.")
rvol_thresh     = input.float(1.50, "RVOL Threshold", minval=1.0, step=0.1, group=grp_sig, tooltip="Minimum volume-to-average multiple. 1.5 means volume must be at least one and a half times its recent average.")
rvol_lookback2  = input.bool(true, "Use max(RVOL[0], RVOL[1]) (C2a Spec)?", group=grp_sig, tooltip="When on, the current or immediately previous signal bar can satisfy the volume condition. This is part of the researched C2a default.")
fail_closed_vol = input.bool(true, "Fail-Closed When Volume Unavailable?", group=grp_sig, tooltip="When on, the script will not arm new setups if the feed has no usable volume data.")

// Entry & Trade Management
grp_trade = "2. 5m Execution, Stop & Targets"
entry_mode      = input.string("Passive Limit (Recommended)", "Entry Trigger Mode", options=["Passive Limit (Recommended)", "5m Reclaim Confirm"], group=grp_trade, tooltip="Passive Limit waits for price to touch or cross the entry level. Reclaim Confirm waits for a touch, a close back to the trade side, then a qualifying next-bar open.")
entry_depth_pct = input.float(0.0, "Limit Depth % Inside FVG (0=Front Edge)", minval=0.0, maxval=80.0, step=5.0, group=grp_trade, tooltip="Moves the planned entry farther inside the marked gap. Zero uses its front edge. Changing this creates a custom setup.")
reclaim_band    = input.float(0.25, "Reclaim Max Open Dist (Signal ATR)", minval=0.05, step=0.05, group=grp_trade, tooltip="Maximum distance from the entry level for the next chart bar's open in Reclaim Confirm mode.")
mit_bars        = input.int(16, "Max Signal-TF Bars Waiting For Fill", minval=1, maxval=100, group=grp_trade, tooltip="How many signal-timeframe bars a pending setup may wait. With the default 1-hour signal timeframe, 16 bars is up to 16 hours, not 16 five-minute bars.")
sl_buffer_atr   = input.float(0.20, "Structural SL Buffer (Signal ATR)", minval=0.0, step=0.05, group=grp_trade, tooltip="Extra distance beyond the setup's structural stop anchor, measured in signal-timeframe ATR. Changes the planned stop.")
min_risk_atr    = input.float(0.50, "Min Stop Distance (Signal ATR)", minval=0.1, step=0.05, group=grp_trade, tooltip="Minimum entry-to-stop distance. If the structural stop would be closer, the model moves the stop farther away to meet this minimum. This changes stop, target, and size estimates.")
max_risk_atr    = input.float(2.50, "Max Stop Distance (Signal ATR)", minval=0.5, step=0.1, group=grp_trade, tooltip="Maximum entry-to-stop distance. If the structural stop would be farther, the model caps the distance, which can place the stop closer than the structural anchor. This changes stop, target, and size estimates.")
tp1_rr          = input.float(1.50, "TP1 Reference R-Multiple (Visual)", minval=0.5, step=0.25, group=grp_trade, tooltip="TP1 is a visual reference only. R is the distance from modeled entry to stop; this indicator tracks TP2 as its main target.")
tp2_rr          = input.float(2.50, "TP2 Primary Target R-Multiple (C2a=2.5)", minval=0.5, step=0.25, group=grp_trade, tooltip="Main target measured in multiples of the modeled entry-to-stop distance. The C2a default is 2.5R; it is not a win probability or return guarantee.")
overlap_mode    = input.string("Ignore While Active", "New Signal While Setup Active", options=["Ignore While Active", "Replace Pending"], group=grp_trade, tooltip="When another setup appears while one is pending, either ignore it or cancel and replace the pending setup. It does not replace an open modeled trade.")
keep_history    = input.bool(false, "Keep Historical Golden Zones on Chart?", group=grp_trade, tooltip="Display only: keep or remove completed setup drawings. This does not change signal, fill, stop, or target calculations.")

// Example risk-sizing inputs. Verify all contract settings with the broker.
grp_risk = "3. Risk Sizing (Example Account)"
acct_size       = input.float(10000.0, "Account Size (USD)", minval=100.0, step=500.0, group=grp_risk, tooltip="Example account value in USD. The script converts symbol-currency point value to USD with TradingView's daily currency rate when available. Verify the broker contract details.")
risk_pct        = input.float(0.50, "Risk Per Trade (%)", minval=0.05, maxval=5.0, step=0.05, group=grp_risk, tooltip="Sets the intended risk budget for the size estimate. It does not cap actual loss; gaps, costs, and broker rules can change the result.")
contract_mult   = input.float(1.0, "Contract/Lot Multiplier Override", minval=0.0001, step=0.1, group=grp_risk, tooltip="Broker-specific multiplier for the contract/lot unit relative to TradingView's point value. Currency conversion to USD is automatic where available; do not use this input as an FX rate. Verify it with the broker.")
min_lot         = input.float(0.01, "Broker Min Lot / Unit", minval=0.0001, step=0.01, group=grp_risk, tooltip="Smallest size your broker accepts for this exact symbol. Verify before using the estimate.")
lot_step        = input.float(0.01, "Broker Lot / Unit Step", minval=0.0001, step=0.01, group=grp_risk, tooltip="Increment your broker accepts when changing size. Verify this symbol's contract specification.")

// Visual UX (Preserved Golden Zone + TP1/TP2 Style)
grp_ux = "4. Golden Zone & Dashboard UX"
golden_color_long  = input.color(color.new(color.green, 85), "Golden Zone Long", group=grp_ux, tooltip="Changes the long setup zone's chart color only. It does not change the model.")
golden_color_short = input.color(color.new(color.red, 85), "Golden Zone Short", group=grp_ux, tooltip="Changes the short setup zone's chart color only. It does not change the model.")
line_extend_bars   = input.int(12, "TP/SL Line Extend Bars", minval=0, maxval=60, group=grp_ux, tooltip="How far the stop/target drawings extend to the right. Display only; it does not extend an order or change its validity.")
show_tp1_line      = input.bool(true, "Show TP1 Reference Line (Dotted)", group=grp_ux, tooltip="Shows or hides the TP1 reference drawing. In this indicator TP1 is visual only; the model's main exit is TP2.")
show_dashboard     = input.bool(true, "Show Dashboard?", group=grp_ux, tooltip="Show or hide the explanation and risk-estimate panel. This does not change signals or calculations.")
show_event_marks   = input.bool(true, "Show model event markers", group=grp_ux, tooltip="Display only. Hiding markers leaves model events and alert conditions unchanged.")
dashboard_view     = input.string("First use", "Dashboard View", options=["First use", "Guided", "Detail"], group=grp_ux, tooltip="First use explains the current state and chart marks. Guided and Detail show additional model information.")

// ==========================================
// --- B. STANDARD OHLC & HTF C2a ENGINE
// ==========================================
// Strips Heikin Ashi / non-standard modifiers so FVGs, RVOL, fills, SL & TP use true OHLC prices.

string std_sym = ticker.standard(syminfo.tickerid)

[std_o, std_h, std_l, std_c] = request.security(std_sym, timeframe.period, [open, high, low, close])

f_htf_fvg(float _min_atr, int _atr_n, int _vol_n, float _rv_thr, bool _rv2, bool _use_rv, bool _fc_vol, float _sl_buf) =>
    float _eps = math.max(nz(close, 1.0) * 1e-7, 1e-9)
    float _atr = math.max(ta.rma(ta.tr(true), _atr_n), _eps)
    float _avg_v = ta.sma(volume, _vol_n)
    bool _v_ok = not na(volume) and volume > 0 and not na(_avg_v) and _avg_v > 0
    float _rv_now = _v_ok ? (volume / _avg_v) : 0.0
    float _rv_prev = nz(_rv_now[1], 0.0)
    float _rv_eff = _rv2 ? math.max(_rv_now, _rv_prev) : _rv_now
    bool _v_gate = not _use_rv ? true : (_v_ok ? (_rv_eff >= _rv_thr) : (not _fc_vol))
    float _bgap = bar_index >= 2 ? (low - high[2]) : 0.0
    float _sgap = bar_index >= 2 ? (low[2] - high) : 0.0
    bool _bull = bar_index >= 2 and (_bgap >= _min_atr * _atr) and (close[1] > open[1]) and _v_gate
    bool _bear = bar_index >= 2 and (_sgap >= _min_atr * _atr) and (close[1] < open[1]) and _v_gate
    float _zt = _bull ? low : (_bear ? low[2] : na)
    float _zb = _bull ? high[2] : (_bear ? high : na)
    float _anc = _bull ? (low[1] - _sl_buf * _atr) : (_bear ? (high[1] + _sl_buf * _atr) : na)
    // Return only completed signal-timeframe values; paired with lookahead_on below.
    float _bull_gap_atr = math.max(_bgap, 0.0) / _atr
    float _bear_gap_atr = math.max(_sgap, 0.0) / _atr
    bool _bull_middle_dir = close[1] > open[1]
    bool _bear_middle_dir = close[1] < open[1]
    [time[1], _bull[1], _bear[1], _zt[1], _zb[1], _anc[1], _atr[1], _rv_eff[1], _v_ok[1], close[1], _bull_gap_atr[1], _bear_gap_atr[1], _bull_middle_dir[1], _bear_middle_dir[1], _rv_now[1], _rv_prev[1], _v_ok[2], time_close[1]]

[htf_t, htf_bull, htf_bear, htf_zt, htf_zb, htf_anc, htf_atr, htf_rvol, htf_vol_ok, htf_close, htf_bull_gap_atr, htf_bear_gap_atr, htf_bull_middle_dir, htf_bear_middle_dir, htf_rv_now, htf_rv_prev, htf_prev_vol_ok, htf_close_time] = request.security(std_sym, signal_tf, f_htf_fvg(fvg_min_atr, atr_len, vol_len, rvol_thresh, rvol_lookback2, use_rvol, fail_closed_vol, sl_buffer_atr), lookahead=barmerge.lookahead_on)

if timeframe.in_seconds(timeframe.period) >= timeframe.in_seconds(signal_tf)
    runtime.error("Chart timeframe must be lower than the signal timeframe. Default: 5m chart with 1h signal.")

bool is_new_htf = ta.change(htf_t) != 0
bool raw_sig_bull = barstate.isconfirmed and is_new_htf and htf_bull
bool raw_sig_bear = barstate.isconfirmed and is_new_htf and htf_bear

int sig_sec = timeframe.in_seconds(signal_tf)
int cht_sec = math.max(1, timeframe.in_seconds(timeframe.period))
int tf_ratio = math.max(1, int(math.round(sig_sec / cht_sec)))
int box_bars_fwd = math.min(450, mit_bars * tf_ratio)

// ==========================================
// --- C. STATE MACHINE (IDLE -> PENDING -> OPEN)
// ==========================================

var int state = 0                 // 0=IDLE, 1=PENDING, 2=OPEN
var int active_side = 0
var int armed_bar = na
var int htf_bars_waiting = 0
var bool reclaim_armed = false
var float sig_atr = na
var float fvg_top = na
var float fvg_bot = na
var float struct_sl_anchor = na
var float limit_px = na
var float inv_sl_px = na
var float inv_tp_px = na
var float fill_px = na
var float sl_px = na
var float tp1_px = na
var float tp2_px = na
var float trade_risk_pts = na
var float trade_risk_atr = na
var string last_event = "NONE"
var int last_event_time = na
var int setup_source_close_time = na
var int hist_armed = 0
var int hist_filled = 0
var int hist_wins = 0
var int hist_losses = 0

var box golden_box = na
var box entry_box = na
var line sl_line = na
var line tp1_line = na
var line tp2_line = na
var label sl_lbl = na
var label tp1_lbl = na
var label tp2_lbl = na

f_clear_drawings() =>
    if not na(golden_box)
        box.delete(golden_box)
    if not na(entry_box)
        box.delete(entry_box)
    if not na(sl_line)
        line.delete(sl_line)
    if not na(tp1_line)
        line.delete(tp1_line)
    if not na(tp2_line)
        line.delete(tp2_line)
    if not na(sl_lbl)
        label.delete(sl_lbl)
    if not na(tp1_lbl)
        label.delete(tp1_lbl)
    if not na(tp2_lbl)
        label.delete(tp2_lbl)

f_close_drawings(bool _keep_boxes, int _end_bar) =>
    if not _keep_boxes
        f_clear_drawings()
    else
        if not na(golden_box)
            box.set_right(golden_box, _end_bar)
        if not na(entry_box)
            box.set_right(entry_box, _end_bar)
        if not na(sl_line)
            line.set_x2(sl_line, _end_bar)
        if not na(tp1_line)
            line.set_x2(tp1_line, _end_bar)
        if not na(tp2_line)
            line.set_x2(tp2_line, _end_bar)
        if not na(sl_lbl)
            label.delete(sl_lbl)
        if not na(tp1_lbl)
            label.delete(tp1_lbl)
        if not na(tp2_lbl)
            label.delete(tp2_lbl)

f_draw_setup(int _side, float _ztop, float _zbot, float _lim, float _sl, float _tp1, float _tp2, int _start_bar, int _end_box_bar) =>
    float _risk = math.abs(_lim - _sl)
    float _inner_h = math.max((_ztop - _zbot) * 0.25, _risk * 0.15)
    float _in_top = math.min(_ztop, _lim + _inner_h * 0.5)
    float _in_bot = math.max(_zbot, _lim - _inner_h * 0.5)
    int _line_end = _end_box_bar + line_extend_bars
    color _bg = _side == 1 ? golden_color_long : golden_color_short
    color _bd = _side == 1 ? color.new(color.green, 35) : color.new(color.red, 35)
    color _in_bd = _side == 1 ? color.new(color.lime, 0) : color.new(color.maroon, 0)
    color _in_bg = _side == 1 ? color.new(color.lime, 88) : color.new(color.maroon, 88)
    box _gbox = box.new(_start_bar, _ztop, _end_box_bar, _zbot, border_color=_bd, bgcolor=_bg)
    box _ebox = box.new(_start_bar, _in_top, _end_box_bar, _in_bot, border_color=_in_bd, bgcolor=_in_bg)
    line _sll = line.new(_start_bar, _sl, _line_end, _sl, color=color.red, width=2)
    line _t1l = show_tp1_line ? line.new(_start_bar, _tp1, _line_end, _tp1, color=color.orange, width=1, style=line.style_dotted) : line(na)
    line _t2l = line.new(_start_bar, _tp2, _line_end, _tp2, color=color.teal, width=2)
    label _slb = label.new(_line_end, _sl, "SL", style=label.style_label_left, color=color.red, textcolor=color.white, size=size.tiny)
    label _t1b = show_tp1_line ? label.new(_line_end, _tp1, "TP1 (Ref)", style=label.style_label_left, color=color.orange, textcolor=color.white, size=size.tiny) : label(na)
    label _t2b = label.new(_line_end, _tp2, "TP2 (" + str.tostring(tp2_rr, "#.##") + "R)", style=label.style_label_left, color=color.teal, textcolor=color.white, size=size.tiny)
    [_gbox, _ebox, _sll, _t1l, _t2l, _slb, _t1b, _t2b]

bool ev_arm_long = false
bool ev_arm_short = false
bool ev_fill_long = false
bool ev_fill_short = false
bool ev_win_tp2 = false
bool ev_loss_sl = false
bool ev_expired = false
bool trade_closed_this_bar = false

if barstate.isconfirmed
    // 1. Pending state on standard OHLC
    if state == 1 and bar_index > armed_bar
        if is_new_htf
            htf_bars_waiting += 1

        bool filled_now = false
        bool invalidated_now = false
        float px_fill = na

        if entry_mode == "Passive Limit (Recommended)"
            if active_side == 1
                if std_o <= inv_sl_px or std_o >= inv_tp_px
                    invalidated_now := true
                else if std_o <= limit_px
                    filled_now := true
                    px_fill := std_o
                else if std_l <= limit_px
                    filled_now := true
                    px_fill := limit_px
                else if std_l <= inv_sl_px or std_h >= inv_tp_px
                    invalidated_now := true
            else
                if std_o >= inv_sl_px or std_o <= inv_tp_px
                    invalidated_now := true
                else if std_o >= limit_px
                    filled_now := true
                    px_fill := std_o
                else if std_h >= limit_px
                    filled_now := true
                    px_fill := limit_px
                else if std_h >= inv_sl_px or std_l <= inv_tp_px
                    invalidated_now := true
        else
            // 5m Reclaim Confirm (GPT Spec A):
            // Previous bar closed after reclaiming edge -> enter at this bar's standard open if inside band
            if reclaim_armed
                bool in_band = active_side == 1 ? (std_o >= limit_px and std_o <= limit_px + reclaim_band * sig_atr) : (std_o <= limit_px and std_o >= limit_px - reclaim_band * sig_atr)
                bool sl_broken = active_side == 1 ? (std_o <= struct_sl_anchor) : (std_o >= struct_sl_anchor)
                if in_band and not sl_broken
                    filled_now := true
                    px_fill := std_o
                else
                    invalidated_now := true
            else
                // Check if parent SL or TP broken before first touch, or first touch fails reclaim
                bool pre_inv = active_side == 1 ? (std_l <= struct_sl_anchor or std_h >= inv_tp_px) : (std_h >= struct_sl_anchor or std_l <= inv_tp_px)
                bool touched = active_side == 1 ? (std_l <= limit_px) : (std_h >= limit_px)
                if pre_inv
                    invalidated_now := true
                else if touched
                    bool reclaimed = active_side == 1 ? (std_c > limit_px) : (std_c < limit_px)
                    if reclaimed
                        reclaim_armed := true
                    else
                        invalidated_now := true

        if invalidated_now
            f_close_drawings(keep_history, bar_index)
            ev_expired := true
            last_event := "INVALIDATED"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            reclaim_armed := false
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na
        else if filled_now
            float raw_d = active_side == 1 ? (px_fill - struct_sl_anchor) : (struct_sl_anchor - px_fill)
            float clamped_d = math.max(min_risk_atr * sig_atr, math.min(max_risk_atr * sig_atr, raw_d))
            float live_sl = px_fill - active_side * clamped_d
            float live_tp1 = px_fill + active_side * clamped_d * tp1_rr
            float live_tp2 = px_fill + active_side * clamped_d * tp2_rr

            bool same_bar_sl = active_side == 1 ? (std_l <= live_sl) : (std_h >= live_sl)
            hist_filled += 1
            if same_bar_sl
                f_close_drawings(keep_history, bar_index)
                hist_losses += 1
                ev_loss_sl := true
                trade_closed_this_bar := true
                last_event := active_side == 1 ? "FILL+SL LONG" : "FILL+SL SHORT"
                last_event_time := time_close
                state := 0
                active_side := 0
                armed_bar := na
                htf_bars_waiting := 0
                reclaim_armed := false
                limit_px := na
                inv_sl_px := na
                inv_tp_px := na
                fill_px := na
                sl_px := na
                tp1_px := na
                tp2_px := na
                trade_risk_pts := na
                trade_risk_atr := na
            else
                state := 2
                reclaim_armed := false
                fill_px := px_fill
                sl_px := live_sl
                tp1_px := live_tp1
                tp2_px := live_tp2
                trade_risk_pts := clamped_d
                trade_risk_atr := clamped_d / sig_atr
                if active_side == 1
                    ev_fill_long := true
                    last_event := "OPEN LONG"
                    last_event_time := time_close
                else
                    ev_fill_short := true
                    last_event := "OPEN SHORT"
                    last_event_time := time_close
                int x_end = math.max(bar_index + line_extend_bars, armed_bar + box_bars_fwd)
                if not na(sl_line)
                    line.set_xy1(sl_line, armed_bar, sl_px)
                    line.set_xy2(sl_line, x_end, sl_px)
                if not na(sl_lbl)
                    label.set_xy(sl_lbl, x_end, sl_px)
                if not na(tp1_line)
                    line.set_xy1(tp1_line, armed_bar, tp1_px)
                    line.set_xy2(tp1_line, x_end, tp1_px)
                if not na(tp1_lbl)
                    label.set_xy(tp1_lbl, x_end, tp1_px)
                if not na(tp2_line)
                    line.set_xy1(tp2_line, armed_bar, tp2_px)
                    line.set_xy2(tp2_line, x_end, tp2_px)
                if not na(tp2_lbl)
                    label.set_xy(tp2_lbl, x_end, tp2_px)
        else if htf_bars_waiting >= mit_bars and not reclaim_armed
            f_close_drawings(keep_history, bar_index)
            ev_expired := true
            last_event := "EXPIRED"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            reclaim_armed := false
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na

    // 2. Open trade state on standard OHLC
    else if state == 2
        int live_end = bar_index + line_extend_bars
        if not na(sl_line)
            line.set_x2(sl_line, live_end)
        if not na(sl_lbl)
            label.set_x(sl_lbl, live_end)
        if not na(tp1_line)
            line.set_x2(tp1_line, live_end)
        if not na(tp1_lbl)
            label.set_x(tp1_lbl, live_end)
        if not na(tp2_line)
            line.set_x2(tp2_line, live_end)
        if not na(tp2_lbl)
            label.set_x(tp2_lbl, live_end)

        bool sl_hit = active_side == 1 ? (std_l <= sl_px) : (std_h >= sl_px)
        bool tp2_hit = active_side == 1 ? (std_h >= tp2_px) : (std_l <= tp2_px)

        if sl_hit
            f_close_drawings(keep_history, bar_index)
            hist_losses += 1
            ev_loss_sl := true
            trade_closed_this_bar := true
            last_event := active_side == 1 ? "SL LONG" : "SL SHORT"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na
        else if tp2_hit
            f_close_drawings(keep_history, bar_index)
            hist_wins += 1
            ev_win_tp2 := true
            trade_closed_this_bar := true
            last_event := active_side == 1 ? "TP2 LONG" : "TP2 SHORT"
            last_event_time := time_close
            state := 0
            active_side := 0
            armed_bar := na
            htf_bars_waiting := 0
            limit_px := na
            inv_sl_px := na
            inv_tp_px := na
            fill_px := na
            sl_px := na
            tp1_px := na
            tp2_px := na
            trade_risk_pts := na
            trade_risk_atr := na

    // 3. Arm new 1h C2a setup on standard OHLC
    bool can_arm = (not trade_closed_this_bar) and ((state == 0) or (state == 1 and overlap_mode == "Replace Pending"))
    if can_arm and (raw_sig_bull or raw_sig_bear)
        if state == 1
            f_close_drawings(keep_history, bar_index)

        int new_side = raw_sig_bull ? 1 : -1
        float zt = htf_zt
        float zb = htf_zb
        float anchor = htf_anc
        float s_atr = htf_atr
        float s_close = htf_close

        float gap_h = math.max(zt - zb, 1e-9)
        float frac = entry_depth_pct / 100.0
        float raw_lim = new_side == 1 ? (zt - frac * gap_h) : (zb + frac * gap_h)
        float eff_lim = new_side == 1 ? math.min(raw_lim, s_close) : math.max(raw_lim, s_close)

        float raw_risk = new_side == 1 ? (eff_lim - anchor) : (anchor - eff_lim)
        float eff_risk = math.max(min_risk_atr * s_atr, math.min(max_risk_atr * s_atr, raw_risk))
        float eff_sl = eff_lim - new_side * eff_risk
        float eff_tp1 = eff_lim + new_side * eff_risk * tp1_rr
        float eff_tp2 = eff_lim + new_side * eff_risk * tp2_rr

        float r_ref = new_side == 1 ? math.max(0.60 * s_atr, math.min(2.80 * s_atr, s_close - anchor)) : math.max(0.60 * s_atr, math.min(2.80 * s_atr, anchor - s_close))
        float eff_inv_sl = new_side == 1 ? zb : zt
        float eff_inv_tp = s_close + new_side * 2.50 * r_ref

        state := 1
        setup_source_close_time := htf_close_time
        hist_armed += 1
        active_side := new_side
        armed_bar := bar_index
        htf_bars_waiting := 0
        reclaim_armed := false
        sig_atr := s_atr
        fvg_top := zt
        fvg_bot := zb
        struct_sl_anchor := anchor
        limit_px := eff_lim
        inv_sl_px := eff_inv_sl
        inv_tp_px := eff_inv_tp
        fill_px := na
        sl_px := eff_sl
        tp1_px := eff_tp1
        tp2_px := eff_tp2
        trade_risk_pts := eff_risk
        trade_risk_atr := eff_risk / s_atr

        [gb, eb, sll, t1l, t2l, slb, t1b, t2b] = f_draw_setup(new_side, zt, zb, eff_lim, eff_sl, eff_tp1, eff_tp2, bar_index, bar_index + box_bars_fwd)
        golden_box := gb
        entry_box := eb
        sl_line := sll
        tp1_line := t1l
        tp2_line := t2l
        sl_lbl := slb
        tp1_lbl := t1b
        tp2_lbl := t2b

        if new_side == 1
            ev_arm_long := true
            last_event := "ARM LONG"
            last_event_time := time_close
        else
            ev_arm_short := true
            last_event := "ARM SHORT"
            last_event_time := time_close

// Display-only record of the most recent source review. The state machine
// above remains the authority for whether a setup was actually armed.
var string source_decision = "No completed source candle reviewed yet"
var int source_decision_time = na
if barstate.isconfirmed and is_new_htf
    source_decision_time := htf_close_time
    if ev_arm_long or ev_arm_short
        source_decision := "Setup armed. The model now waits for its entry conditions."
    else if raw_sig_bull or raw_sig_bear
        source_decision := trade_closed_this_bar ? "Pattern matched. The model closed on this chart bar, so no new setup armed." : "Pattern matched. An existing setup or modeled fill prevented a new setup."
    else if na(htf_atr) or na(htf_close_time) or na(htf_bull_gap_atr) or na(htf_bear_gap_atr)
        source_decision := "More source history is needed to read the pattern."
    else if use_rvol and not htf_vol_ok and fail_closed_vol
        source_decision := "Volume is unavailable. The volume rule blocks new setups."
    else if use_rvol and htf_vol_ok and htf_rvol < rvol_thresh
        source_decision := "Volume was below the required level. No new setup armed."
    else if htf_bull_gap_atr >= fvg_min_atr and not htf_bull_middle_dir
        source_decision := "An upward gap was large enough. The middle candle did not close above its open."
    else if htf_bear_gap_atr >= fvg_min_atr and not htf_bear_middle_dir
        source_decision := "A downward gap was large enough. The middle candle did not close below its open."
    else
        source_decision := "No gap met the required size on this source candle."

// ==========================================
// --- D. PLOTS & POSITION SIZING CALC
// ==========================================

plotshape(show_event_marks and ev_arm_long, title="Arm Long FVG", style=shape.triangleup, location=location.belowbar, color=color.new(color.green, 0), size=size.small, text="ARM L")
plotshape(show_event_marks and ev_arm_short, title="Arm Short FVG", style=shape.triangledown, location=location.abovebar, color=color.new(color.red, 0), size=size.small, text="ARM S")
plotshape(show_event_marks and ev_fill_long, title="Filled Long", style=shape.circle, location=location.belowbar, color=color.lime, size=size.tiny)
plotshape(show_event_marks and ev_fill_short, title="Filled Short", style=shape.circle, location=location.abovebar, color=color.fuchsia, size=size.tiny)

risk_budget_usd = acct_size * (risk_pct / 100.0)
quote_to_usd_rate = syminfo.currency == "USD" ? 1.0 : request.currency_rate(syminfo.currency, currency.USD, true)
loss_per_unit = not na(trade_risk_pts) and not na(quote_to_usd_rate) ? (trade_risk_pts * syminfo.pointvalue * contract_mult * quote_to_usd_rate) : na
raw_units = (not na(loss_per_unit) and loss_per_unit > 0) ? (risk_budget_usd / loss_per_unit) : na
rounded_units = not na(raw_units) ? (math.floor(raw_units / lot_step) * lot_step) : na
estimated_cash_risk = not na(rounded_units) and not na(loss_per_unit) ? rounded_units * loss_per_unit : na
size_str = na(rounded_units) ? "Unavailable" : (rounded_units < min_lot ? "Below broker minimum" : str.tostring(rounded_units, "#.##") + " units (estimate)")
cash_risk_str = na(estimated_cash_risk) ? "—" : (rounded_units < min_lot ? "Below minimum; check broker rules" : "$" + str.tostring(estimated_cash_risk, "#.##") + " before costs")

f_timeframe_label(string _tf) =>
    int tf_sec = timeframe.in_seconds(_tf)
    string tf_label = _tf
    if not na(tf_sec)
        if tf_sec >= 86400 and tf_sec % 86400 == 0
            tf_label := str.tostring(int(tf_sec / 86400)) + "d"
        else if tf_sec >= 3600 and tf_sec % 3600 == 0
            tf_label := str.tostring(int(tf_sec / 3600)) + "h"
        else if tf_sec >= 60 and tf_sec % 60 == 0
            tf_label := str.tostring(int(tf_sec / 60)) + "m"
    tf_label

// ==========================================
// --- E. SOURCE RECEIPT DASHBOARD
// ==========================================

// Display-only helpers. The source values come from the completed signal bar.
f_receipt_stamp(int stamp) =>
    na(stamp) ? "Unavailable" : str.format_time(stamp, "yyyy-MM-dd HH:mm", syminfo.timezone)

f_receipt_wrap(string value, int limit) =>
    string result = ""
    array<string> paragraphs = str.split(value, "\n")
    for p = 0 to array.size(paragraphs) - 1
        if p > 0
            result += "\n"
        string line = ""
        array<string> words = str.split(array.get(paragraphs, p), " ")
        for w = 0 to array.size(words) - 1
            string word = array.get(words, w)
            if line != "" and str.length(line) + 1 + str.length(word) > limit
                result += line + "\n"
                line := word
            else
                line += (line == "" ? "" : " ") + word
        result += line
    result

f_receipt_event(string event_code) =>
    switch event_code
        "ARM LONG" => "Long setup armed"
        "ARM SHORT" => "Short setup armed"
        "OPEN LONG" => "Long modeled fill"
        "OPEN SHORT" => "Short modeled fill"
        "FILL+SL LONG" => "Long modeled fill and stop on one bar"
        "FILL+SL SHORT" => "Short modeled fill and stop on one bar"
        "SL LONG" => "Long model stop"
        "SL SHORT" => "Short model stop"
        "TP2 LONG" => "Long model main target"
        "TP2 SHORT" => "Short model main target"
        "EXPIRED" => "Setup expired before fill"
        "INVALIDATED" => "Setup invalidated before fill"
        => "No recorded event"

f_receipt_row(table panel, int row, string label_text, string value_text) =>
    table.cell(panel, 0, row, label_text, bgcolor=color.rgb(38, 51, 68), text_color=color.white, text_size=size.small, text_halign=text.align_left)
    table.cell(panel, 1, row, f_receipt_wrap(value_text, 38), bgcolor=color.rgb(20, 29, 40), text_color=color.white, text_size=size.small, text_halign=text.align_left)

var table receipt_panel = table.new(position.bottom_right, 2, dashboard_view == "Detail" ? 15 : dashboard_view == "First use" ? 7 : 8, border_width=1, border_color=color.new(color.gray, 60))
if barstate.islast and show_dashboard
    bool example_rules = (
        signal_tf == "60" and fvg_min_atr == 0.30 and atr_len == 14 and
        use_rvol and vol_len == 20 and rvol_thresh == 1.50 and rvol_lookback2 and fail_closed_vol and
        entry_mode == "Passive Limit (Recommended)" and entry_depth_pct == 0.0 and reclaim_band == 0.25 and mit_bars == 16 and
        sl_buffer_atr == 0.20 and min_risk_atr == 0.50 and max_risk_atr == 2.50 and
        tp1_rr == 1.50 and tp2_rr == 2.50 and overlap_mode == "Ignore While Active"
    )
    string chart_note = not chart.is_standard ? "Nonstandard chart; model still runs. Select regular 5m candles" : timeframe.period == "5" ? "5m interval; confirm candle style" : "Outside the 5m example"
    string profile_note = example_rules ? "Example model settings" : "Custom model settings"
    string chart_text = f_timeframe_label(timeframe.period) + " chart / " + f_timeframe_label(signal_tf) + " source\n" + chart_note + " · " + profile_note
    string state_text = state == 0 ? "No active setup" : state == 1 ? (active_side == 1 ? "Long setup waiting" : "Short setup waiting") : (active_side == 1 ? "Long modeled fill active" : "Short modeled fill active")
    string next_text = "Wait for a new completed source candle."
    if state == 1
        if entry_mode == "Passive Limit (Recommended)"
            next_text := "Wait for the entry level. The setup can cancel before a modeled fill."
        else if reclaim_armed
            next_text := "The next chart bar must open in the allowed band."
        else
            next_text := "Wait for a touch and a close back to the trade side."
        next_text += " " + str.tostring(math.max(0, mit_bars - htf_bars_waiting)) + " source bars left."
    else if state == 2
        next_text := "The model tracks the stop or main target. No broker order is placed."
    string source_text = "Latest source close " + f_receipt_stamp(htf_close_time) + " " + syminfo.timezone
    if state != 0
        source_text += "\nSetup source close " + f_receipt_stamp(setup_source_close_time)
    string now_vol = htf_vol_ok ? str.tostring(htf_rv_now, "#.##") + "×" : "unavailable"
    string prev_vol = htf_prev_vol_ok ? str.tostring(htf_rv_prev, "#.##") + "×" : "unavailable"
    string vol_result = not use_rvol ? "Filter off" : not htf_vol_ok ? (fail_closed_vol ? "Unavailable; blocks setup" : "Unavailable; allowed by setting") : htf_rvol >= rvol_thresh ? "Pass" : "Below threshold"
    string volume_text = "Latest " + now_vol
    if rvol_lookback2
        volume_text += " · previous " + prev_vol
    volume_text += "\n" + vol_result + (use_rvol ? " · needs " + str.tostring(rvol_thresh, "#.##") + "×" : "")
    string selected_ratio = not use_rvol ? "Filter disabled" : not htf_vol_ok ? "No current ratio" : rvol_lookback2 and htf_prev_vol_ok and htf_rv_prev > htf_rv_now ? "Previous ratio selected" : "Latest ratio selected"
    volume_text += "\n" + selected_ratio + " · " + str.tostring(vol_len) + "-bar average"
    string checks_text = "Source history unavailable"
    if not na(htf_bull_gap_atr) and not na(htf_bear_gap_atr)
        string up_gap = htf_bull_gap_atr <= 0 ? "no gap" : htf_bull_gap_atr >= fvg_min_atr ? "pass" : "below min"
        string down_gap = htf_bear_gap_atr <= 0 ? "no gap" : htf_bear_gap_atr >= fvg_min_atr ? "pass" : "below min"
        checks_text := "Up gap " + str.tostring(htf_bull_gap_atr, "#.##") + " ATR · " + up_gap + " · middle up " + (htf_bull_middle_dir ? "yes" : "no")
        checks_text += "\nDown gap " + str.tostring(htf_bear_gap_atr, "#.##") + " ATR · " + down_gap + " · middle down " + (htf_bear_middle_dir ? "yes" : "no")
        checks_text += "\nMinimum gap " + str.tostring(fvg_min_atr, "#.##") + " ATR"
    string plan_text = state == 0 ? "No active plan" : (state == 1 ? "Planned entry " + str.tostring(limit_px, format.mintick) : "Modeled fill " + str.tostring(fill_px, format.mintick))
    if state != 0
        plan_text += "\nStop " + str.tostring(sl_px, format.mintick) + " · main target " + str.tostring(tp2_px, format.mintick)
    string risk_text = "No active size estimate"
    if state != 0
        risk_text := "$" + str.tostring(risk_budget_usd, "#.##") + " intended budget\n"
        risk_text += na(rounded_units) ? "Size unavailable; check currency and contract inputs" : rounded_units < min_lot ? "Below configured broker minimum" : size_str + "\nEstimated stop loss " + cash_risk_str
        risk_text += "\nVerify broker units and costs."
    string event_text = f_receipt_event(last_event)
    if not na(last_event_time)
        event_text += "\n" + f_receipt_stamp(last_event_time) + " " + syminfo.timezone
    string decision_text = source_decision
    if not na(source_decision_time)
        decision_text += "\nSource closed " + f_receipt_stamp(source_decision_time) + " " + syminfo.timezone
    if dashboard_view == "First use"
        string first_header = std_sym + " · study only\n" + chart_text
        string first_next = next_text
        if state == 1 and entry_mode == "Passive Limit (Recommended)"
            first_next := "The model waits for price to reach its entry. It can expire or cancel before a modeled fill. " + str.tostring(math.max(0, mit_bars - htf_bars_waiting)) + " source bars left."
        else if state == 2
            first_next := "The model watches its stop and main target. Check your broker separately for any actual position."
        else if state == 0
            first_next := "Wait for a completed source candle. A new setup needs the gap, middle-candle direction and enabled volume check."
        string first_check = decision_text + "\n" + (not use_rvol ? "Volume filter off" : "Volume " + now_vol + (rvol_lookback2 ? " · previous " + prev_vol : "") + " · " + vol_result + " (needs " + str.tostring(rvol_thresh, "#.##") + "×)")
        string first_plan = state == 0 ? "No active plan. A setup can appear later." : plan_text + "\n" + risk_text
        string marks_text = show_event_marks ? "Triangle = setup armed. Circle = modeled fill. Below = long, above = short. Marks can be historical." : "Event markers are hidden. The model and alert conditions still operate."
        f_receipt_row(receipt_panel, 0, "QSS C2a · first use", first_header)
        f_receipt_row(receipt_panel, 1, "Now", state_text)
        f_receipt_row(receipt_panel, 2, "Source times", source_text)
        f_receipt_row(receipt_panel, 3, "Latest check", first_check)
        f_receipt_row(receipt_panel, 4, "What to watch", first_next)
        f_receipt_row(receipt_panel, 5, "Plan only", first_plan)
        f_receipt_row(receipt_panel, 6, "Chart marks", marks_text + "\nStudy only · no broker orders")
    else
        f_receipt_row(receipt_panel, 0, "QSS C2a", std_sym)
        f_receipt_row(receipt_panel, 1, "Chart / source", chart_text)
        f_receipt_row(receipt_panel, 2, "Model state", state_text + "\n" + next_text)
        f_receipt_row(receipt_panel, 3, "Source close", source_text)
        f_receipt_row(receipt_panel, 4, "Volume", volume_text)
        f_receipt_row(receipt_panel, 5, "Source result", decision_text)
        if dashboard_view == "Detail"
            f_receipt_row(receipt_panel, 6, "Latest checks", checks_text)
            f_receipt_row(receipt_panel, 7, "Plan only", plan_text)
            f_receipt_row(receipt_panel, 8, "Risk estimate", risk_text)
            f_receipt_row(receipt_panel, 9, "Last event", event_text)
            f_receipt_row(receipt_panel, 10, "Volume basis", "Each ratio uses its own " + str.tostring(vol_len) + "-bar average, including that source bar. A missing current volume can block setup even when the previous ratio is available.")
            f_receipt_row(receipt_panel, 11, "Other levels", state == 0 ? "No active plan" : "Reference target " + str.tostring(tp1_px, format.mintick) + "\nStop distance " + str.tostring(trade_risk_atr, "#.##") + " source ATR")
            f_receipt_row(receipt_panel, 12, "Before fill", state == 1 ? "Invalidation edge " + str.tostring(inv_sl_px, format.mintick) + " · extension " + str.tostring(inv_tp_px, format.mintick) : "No pending setup")
            f_receipt_row(receipt_panel, 13, "Price basis", "Standard OHLC used for model prices. A modeled fill is an inference from bars. Real execution can differ or never occur.")
            f_receipt_row(receipt_panel, 14, "Evidence", "Historical simulation. Pine/Python parity and live results remain unverified. Alerts are messages.")
        else
            f_receipt_row(receipt_panel, 6, state == 0 ? "Chart key" : "Plan / risk", state == 0 ? "A gap separates the outer candles of a three-candle pattern. Volume compares the source candle with its recent average." : plan_text + "\n" + risk_text)
            f_receipt_row(receipt_panel, 7, "Last event", event_text)
// ==========================================
// --- F. BAR-CONFIRMED ALERTS
// ==========================================

alertcondition(ev_arm_long, title="C2a Model Setup Armed Long", message="QSS FVG C2a MODEL SETUP ARMED LONG on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_arm_short, title="C2a Model Setup Armed Short", message="QSS FVG C2a MODEL SETUP ARMED SHORT on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_fill_long or ev_fill_short, title="C2a Modeled Fill (Not Broker)", message="QSS FVG C2a MODELED FILL (NOT BROKER) on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_win_tp2, title="C2a Model Main Target Detected", message="QSS FVG C2a MODEL MAIN TARGET DETECTED on {{exchange}}:{{ticker}} ({{interval}})")
alertcondition(ev_loss_sl, title="C2a Model Stop Detected", message="QSS FVG C2a MODEL STOP DETECTED on {{exchange}}:{{ticker}} ({{interval}})")

if ev_arm_long
    alert("QSS FVG MODEL SETUP ARMED LONG | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)

if ev_arm_short
    alert("QSS FVG MODEL SETUP ARMED SHORT | " + syminfo.tickerid + " " + timeframe.period + " (Sig " + signal_tf + ") | Limit " + str.tostring(limit_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick) + " | Size " + size_str, alert.freq_once_per_bar_close)

if ev_fill_long
    alert("QSS FVG MODELED FILL LONG (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick), alert.freq_once_per_bar_close)

if ev_fill_short
    alert("QSS FVG MODELED FILL SHORT (NOT BROKER ORDER) | " + syminfo.tickerid + " @ " + str.tostring(fill_px, format.mintick) + " | SL " + str.tostring(sl_px, format.mintick) + " | TP2 " + str.tostring(tp2_px, format.mintick), alert.freq_once_per_bar_close)

if ev_win_tp2 or ev_loss_sl or ev_expired
    alert("QSS FVG MODEL EVENT: " + last_event + " | " + syminfo.tickerid + " | not a broker event", alert.freq_once_per_bar_close)
```

### README_qss_first_session.md

```markdown
# QSS C2a First Session

## Purpose

`qss_fvg_first_session_draft.pine` is a local first-use indicator proposal built from the previously inspected C2a Guided Decision draft. The companion [First Session Guide](qss_first_session_guide.html) takes a new reader from a candle diagram through chart setup, example panel states and a chart-reading checklist. It works locally without a market connection.

The new Pine source has not been compiled or viewed in TradingView. The earlier Guided draft appeared without a visible compiler error during the approved regular-candle inspection. The new source, its display and its event equivalence remain unverified. No trading script in the repository was changed. No backtest, replay, alert, strategy or order was initiated for this work.

## Why this view exists

During the 2026-12-18 inspection of FX:SPX500 on regular 5-minute candles, the Guided panel showed a long setup waiting from an 11:00 source close. The latest source closed at 14:00 America/New_York and had no qualifying gap. The volume row showed 1.27× latest and 1.76× previous, with the previous ratio selected against a 1.50× threshold. A historical FVG marker and an active wait appeared together. The displayed entry, stop and target were model values. A beginner could reasonably confuse the latest source check, the older setup and the historical marker.

The new First use view places the current model state, both source times, the latest check, the next condition, the plan and a marker key in one sequence. It uses a short explanation when there is no active setup. The source check includes the available volume readings and threshold. The existing Guided and Detail views remain available for more information.

## Read the First use panel

1. **QSS C2a** identifies the standard-price symbol, chart interval, source interval and example or custom model settings. Select regular 5-minute candles for the example. A standard-chart flag cannot identify every chart style. On nonstandard charts the model can still run and the panel warns about this.
2. **Now** shows no active setup, a waiting setup, or a modeled fill being tracked. The indicator cannot confirm a real broker position.
3. **Source times** gives the latest completed source close and, while a setup is active, the source close that created that setup. Times use the symbol's exchange time zone.
4. **Latest check** gives the recorded source result and volume readings when enabled. The result can describe a later source than the active setup. A previous reading can satisfy the default two-bar volume rule when current volume is usable.
5. **What to watch** explains the next model condition. A pending setup can expire or be invalidated. A modeled fill is tracked toward its stop or main target. Reclaim mode has a different next-bar condition.
6. **Plan only** shows the modeled levels and an estimated risk when a plan exists. One R is the planned entry-to-stop price distance. Broker units, currency conversion, costs and actual execution require independent verification. A stop can execute beyond its planned price.
7. **Chart marks** explains that triangles mark armed setups and circles mark modeled fills, with long below and short above the bar. Marks can be historical. An immediate modeled fill and stop on the same bar is recorded in the event state and may lack a separate fill circle. The indicator places no broker orders.

The new `Show model event markers` input hides marker drawings without changing model events or alert conditions. The existing historical-zone display now defaults off to reduce completed drawings. It can be enabled for review. Existing alert conditions and alert calls remain in the source and can be used if a user separately creates an alert. No alert was created here.

## What remains unchanged by design

The source signal, higher-timeframe requests, state transitions, entry, stop, target and sizing formulas were carried forward. The source changes are confined to display inputs, marker text and visibility, historical drawing retention, the chart warning and panel presentation. Exact event equivalence has not been established. Changing a display setting does not validate model assumptions or broker execution.

The default C2a example uses a 1-hour source, a 0.30 ATR gap minimum and a 1.50 relative-volume threshold. It uses a 20-source-bar average, with the current or preceding ratio eligible under the default rule. The passive-limit example can wait up to 16 source bars. Its main target is 2.5 times the modeled entry-to-stop distance. These are model settings, not a claim of suitable risk or expected return.

## Guide behavior

The HTML guide contains four steps and a self-reported setup checklist. Its first chart is a fictional candle diagram. Its panel cases include the observed waiting state and fictional low volume, modeled fill, expiry and gap examples. Each question provides an explanation. The page does not inspect TradingView, store answers after reload, evaluate a strategy, connect to a broker or send data. The historical case describes the earlier Guided display. The new First use presentation is proposed.

## Review still needed

1. Review the source and the guide. The new Pine revision needs a separate authorized TradingView compile and visual inspection. Adding a script creates a temporary TradingView draft. Preserve the user's layout and restore any temporarily changed autosave setting.
2. Inspect First use, Guided and Detail on regular 5-minute candles. Review a waiting setup with a newer failed source, no setup, a modeled fill and an ended wait when those states are available. Record cases that cannot be observed.
3. With separate authorization, compare timestamped model events against the baseline on identical data. Include same-bar fills and stops, expiry, invalidation and missing volume. Performance, execution assumptions and Python parity require their own review.
4. Observe first-time readers using the guide and panel. Ask them to identify the source that created a wait, explain the latest check and distinguish a modeled fill from a broker execution. Record misunderstandings and revise accordingly.

## Source identity

The base is `qss_fvg_guided_decision_draft.pine`, Git blob `a0a816b54a0eb2ace743dfd5e52121f01efceca3`. The new draft is Git blob `373f79956d1e293ff99164aaed051db1a132d8a7` and SHA-256 `0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e`.

## References

- [W3C step-by-step instructions](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p07-step-instructions/) and [status feedback](https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p10-status-feedback/) informed the sequence and feedback. They do not certify this draft's accessibility.
- [TradingView script creation](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/) explains temporary drafts and separate saving.
- [Investor.gov stop-order bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15) explains why stop prices do not guarantee execution prices.
```

### qss_first_session_guide.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS First Session Guide</title>
<style>
:root{color-scheme:dark;--bg:#101722;--card:#192535;--line:#465b70;--text:#f0f5fa;--muted:#bdccd9;--accent:#9bd7ff;--gold:#ffd586;--up:#69d5b2;--down:#f29ca6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.55 system-ui,-apple-system,sans-serif}
main{max-width:950px;margin:auto;padding:24px 16px 48px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(2rem,5vw,3.1rem);line-height:1.1}h2{font-size:clamp(1.5rem,3vw,2rem);line-height:1.2}h3{font-size:1.15rem}
.eyebrow{color:var(--accent);font-weight:700;font-size:.8rem;letter-spacing:.09em;text-transform:uppercase}.muted,small{color:var(--muted)}a{color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:16px 0}.notice{border-left:4px solid var(--gold);background:#28271f;padding:12px 14px;border-radius:5px;margin:14px 0}
nav,.controls{display:flex;gap:8px;flex-wrap:wrap;align-items:center}button,select{font:inherit;border:1px solid #70859a;border-radius:8px;background:#25354a;color:var(--text);padding:9px 13px}
button{cursor:pointer}button[aria-current=step]{background:#24445a;border-color:var(--accent);color:var(--accent);font-weight:700}button:disabled{opacity:.45;cursor:default}
button:focus-visible,select:focus-visible,input:focus-visible,summary:focus-visible,a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.controls{justify-content:space-between;margin-top:18px}.primary{background:var(--accent);color:#101722;font-weight:700}
.grid{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(220px,1fr);gap:16px;align-items:start}
svg{width:100%;height:auto;display:block;background:#111c29;border:1px solid var(--line);border-radius:10px}.legend{display:flex;gap:12px;flex-wrap:wrap;font-size:.9rem;color:var(--muted);margin:10px 0}.swatch{display:inline-block;width:12px;height:12px;border-radius:2px;margin-right:5px}
dl{margin:0}.row{display:grid;grid-template-columns:minmax(90px,1fr) minmax(0,2.7fr);border-bottom:1px solid var(--line)}.row:last-child{border:0}.row dt,.row dd{margin:0;padding:9px;overflow-wrap:anywhere;white-space:pre-line}.row dt{background:#26384a;font-weight:650}.row dd{background:#14202e}
.check{display:flex;gap:10px;align-items:baseline;padding:10px 0;border-bottom:1px solid var(--line)}.check:last-child{border:0}.check input{width:18px;height:18px;flex:none}
fieldset{border:1px solid var(--line);border-radius:10px;padding:12px;margin:14px 0}legend{font-weight:700;padding:0 5px}.answer{display:block;padding:7px 0}.feedback{border-left:4px solid var(--accent);padding:10px 12px;background:#20374a;margin-top:12px}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{text-align:left;border-bottom:1px solid var(--line);padding:6px}details{margin-top:12px}summary{cursor:pointer;color:var(--accent);font-weight:650}
[hidden]{display:none!important}@media(max-width:680px){.grid{grid-template-columns:1fr}.card{padding:13px}.row{grid-template-columns:1fr 2.4fr}}
</style>
</head>
<body>
<main>
<header>
<p class="eyebrow">QSS learning guide</p>
<h1>Your first chart session</h1>
<p class="muted">Learn to read the chart, set up a study and explain what the C2a panel is showing.</p>
<p class="notice"><strong>Learning only.</strong> This page has no market connection and sends no orders or alerts. The proposed First use script is a local draft awaiting compilation. Trading involves risk.</p>
</header>
<nav id="nav" aria-label="Learning steps"></nav>
<p id="progress" class="muted" aria-live="polite"></p>

<section class="card" id="step0" aria-labelledby="title0">
<p class="eyebrow">Step 1</p>
<h2 id="title0" tabindex="-1">Read a candle</h2>
<p>Time moves left to right. Price moves up and down. A five-minute candle summarizes five minutes of prices.</p>
<div class="grid">
<div>
<svg viewBox="0 0 480 285" role="img" aria-labelledby="chart-title chart-desc">
<title id="chart-title">Five fictional price candles</title>
<desc id="chart-desc">Price rises and falls over five intervals. The highlighted third candle opens at 101, reaches 104, falls to 100, and closes at 103.</desc>
<g stroke="#35495b" stroke-width="1">
<path d="M46 32H462 M46 77H462 M46 122H462 M46 167H462 M46 212H462"/>
</g>
<g fill="#bdccd9" font-size="12" text-anchor="end">
<text x="39" y="36">104</text><text x="39" y="81">103</text><text x="39" y="126">102</text><text x="39" y="171">101</text><text x="39" y="216">100</text>
</g>
<rect x="207" y="17" width="55" height="211" rx="6" fill="#9bd7ff" fill-opacity=".1" stroke="#9bd7ff" stroke-dasharray="4 3"/>
<g stroke="#69d5b2" stroke-width="3" fill="#69d5b2">
<path d="M88 122V212"/><rect x="76" y="167" width="24" height="28" rx="2"/>
<path d="M235 32V212"/><rect x="223" y="77" width="24" height="90" rx="2"/>
<path d="M382 32V122"/><rect x="370" y="65" width="24" height="40" rx="2"/>
</g>
<g stroke="#f29ca6" stroke-width="3" fill="#f29ca6">
<path d="M161 77V167"/><rect x="149" y="105" width="24" height="37" rx="2"/>
<path d="M309 32V167"/><rect x="297" y="77" width="24" height="65" rx="2"/>
</g>
<g fill="#bdccd9" font-size="12" text-anchor="middle">
<text x="88" y="250">1</text><text x="161" y="250">2</text><text x="235" y="250">3</text><text x="309" y="250">4</text><text x="382" y="250">5</text>
<text x="250" y="274">Time →</text>
</g>
</svg>
<div class="legend"><span><i class="swatch" style="background:var(--up)"></i>Close above open</span><span><i class="swatch" style="background:var(--down)"></i>Close below open</span></div>
</div>
<div>
<h3>Highlighted candle 3</h3>
<dl>
<div class="row"><dt>Open</dt><dd>101 · first price</dd></div>
<div class="row"><dt>High</dt><dd>104 · highest price</dd></div>
<div class="row"><dt>Low</dt><dd>100 · lowest price</dd></div>
<div class="row"><dt>Close</dt><dd>103 · last price</dd></div>
</dl>
<p class="muted"><small>The thick body spans open to close. The thin wick reaches the high and low. A candle alone cannot tell you the order of every move inside the interval.</small></p>
</div>
</div>
<fieldset>
<legend>Which price was the highest in candle 3?</legend>
<label class="answer"><input type="radio" name="candle" value="101"> 101</label>
<label class="answer"><input type="radio" name="candle" value="104"> 104</label>
<label class="answer"><input type="radio" name="candle" value="103"> 103</label>
<button id="check-candle">Check answer</button>
<p id="candle-feedback" class="feedback" role="status" hidden></p>
</fieldset>
<p class="muted"><small>All prices in this drawing are invented for learning.</small></p>
</section>

<section class="card" id="step1" aria-labelledby="title1" hidden>
<p class="eyebrow">Step 2</p>
<h2 id="title1" tabindex="-1">Prepare the study</h2>
<p>Use a separate chart view if you want to preserve an existing layout. These checks are self-reported and reset when you reload this page.</p>
<div id="setup-checks">
<label class="check"><input type="checkbox"> I selected a specific symbol and feed in TradingView.</label>
<label class="check"><input type="checkbox"> I selected regular Candles and the 5-minute interval.</label>
<label class="check"><input type="checkbox"> I checked the chart session and displayed time zone.</label>
<label class="check"><input type="checkbox"> I know the C2a example uses a 1-hour source and a 5-minute chart.</label>
<label class="check"><input type="checkbox"> I reviewed the draft and understand that adding it sends the source to TradingView as a temporary draft.</label>
</div>
<p id="setup-progress" class="muted" role="status">0 of 5 checks marked.</p>
<details>
<summary>How to add the local draft</summary>
<ol>
<li>Open <a href="qss_fvg_first_session_draft.pine">the First Session source</a> in a text editor. Copy the complete text.</li>
<li>In TradingView, open Pine Editor and create a new indicator.</li>
<li>Replace the template text with the copied source. Select Add to chart only if you choose to send this source to TradingView.</li>
<li>Look for the QSS C2a First use panel. Review any editor message. This draft has not yet been compiled in TradingView.</li>
<li>Use the panel to read the state. Avoid creating alerts or placing orders as part of this lesson.</li>
</ol>
<p class="muted">TradingView documents that Add to chart creates a temporary draft. Save and Publish are separate actions.</p>
</details>
<p class="notice"><strong>Check the chart style yourself.</strong> The draft can warn about nonstandard charts, and the model may still run. A standard-chart flag cannot confirm that you chose candlesticks.</p>
</section>

<section class="card" id="step2" aria-labelledby="title2" hidden>
<p class="eyebrow">Step 3</p>
<h2 id="title2" tabindex="-1">Read the panel</h2>
<p>Choose a moment. The panel below is a learning example, not a live chart. One case uses the recorded desktop observation from 2026-12-18. The other cases are fictional.</p>
<label for="case">Practice moment</label><br>
<select id="case">
<option value="observed">Earlier setup still waiting · observed</option>
<option value="low">Volume below threshold · fictional</option>
<option value="fill">Modeled fill · fictional</option>
<option value="expired">Wait expired · fictional</option>
<option value="gap">Price gaps beyond a stop · fictional</option>
</select>
<p id="case-note" class="muted"></p>
<dl id="panel"></dl>
<fieldset>
<legend id="case-question">What does the panel mean?</legend>
<div id="answers"></div>
<button id="check-case">Check explanation</button>
<p id="case-feedback" class="feedback" role="status" hidden></p>
</fieldset>
</section>

<section class="card" id="step3" aria-labelledby="title3" hidden>
<p class="eyebrow">Step 4</p>
<h2 id="title3" tabindex="-1">Read your own chart</h2>
<p>Use the panel as a study aid. Read one closed candle at a time. If no setup is active, record that state and stop there.</p>
<ol>
<li>Read <strong>Now</strong>. Is there no setup, a waiting setup, or a modeled fill?</li>
<li>Read <strong>Source times</strong>. When did the latest source close? If a setup exists, when did its source close?</li>
<li>Read <strong>Latest check</strong>. What did that source pass or fail? The current wait may come from an earlier source.</li>
<li>Read <strong>What to watch</strong> and <strong>Plan only</strong>. Entry, stop and target are model levels. A modeled fill is inferred from bars.</li>
<li>Read <strong>Chart marks</strong>. Triangles mark armed setups and circles mark modeled fills. Marks can refer to earlier candles.</li>
</ol>
<p class="notice"><strong>Risk reminder.</strong> A planned stop can execute at a different price and a limit may never fill. Costs, contract size and currency conversion require separate verification. The panel cannot confirm your broker position.</p>
<details>
<summary>The chart does not match the example</summary>
<p>Confirm the symbol and feed, regular candles, 5-minute interval, session, and the panel's example or custom settings label. If the editor shows an error, record the message and source revision. If the panel is absent, check Show Dashboard and the indicator's visibility.</p>
<p>Use Guided or Detail in the dashboard settings for more checks. A different feed or setting can produce different observations. These steps do not establish performance.</p>
</details>
<details>
<summary>Where the zone guide fits</summary>
<p>The zone guide studies support and resistance bands and their rejection or break-and-retest behavior. C2a studies a higher-timeframe three-candle gap and volume. They are separate models with separate candidates. The Zone View draft is available for review and remains uncompiled.</p>
</details>
<p class="muted">The <a href="qss_fvg_first_session_draft.pine">First Session source</a> and <a href="README_qss_first_session.md">design notes</a> accompany this guide.</p>
</section>
<div class="controls">
<button id="prev">Previous</button><span id="count" class="muted"></span><button class="primary" id="next">Next step</button>
</div>
<details class="card">
<summary>Sources and limits</summary>
<p>The step-by-step structure follows <a href="https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p07-step-instructions/">W3C's step guidance</a> and <a href="https://www.w3.org/WAI/WCAG2/supplemental/patterns/o4p10-status-feedback/">status feedback guidance</a>. The temporary draft workflow follows <a href="https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/">TradingView's script instructions</a>. Order risks are described in the <a href="https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-15">Investor.gov stop-order bulletin</a>.</p>
<p>This guide has not been evaluated with first-time traders. It does not verify model results or brokerage execution.</p>
</details>
</main>
<script>
const $=id=>document.getElementById(id);
const titles=['Read a candle','Prepare the study','Read the panel','Read your chart'];
let step=0;
function go(i,focus=true){
 step=Math.max(0,Math.min(titles.length-1,i));
 titles.forEach((t,j)=>{$('step'+j).hidden=j!==step;const b=$('nav').children[j];if(j===step)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');});
 $('progress').textContent='Step '+(step+1)+' of '+titles.length+' · '+titles[step];
 $('count').textContent=(step+1)+' / '+titles.length;
 $('prev').disabled=step===0;$('next').disabled=step===titles.length-1;
 if(focus)$('title'+step).focus();
}
titles.forEach((t,i)=>{const b=document.createElement('button');b.type='button';b.textContent=(i+1)+' · '+t;b.addEventListener('click',()=>go(i));$('nav').append(b);});
$('prev').addEventListener('click',()=>go(step-1));$('next').addEventListener('click',()=>go(step+1));
$('check-candle').addEventListener('click',()=>{
 const a=document.querySelector('input[name=candle]:checked');
 $('candle-feedback').textContent=!a?'Choose a price first.':a.value==='104'?'The high was 104. The candle reached that price during the interval.':'The high is 104, at the top of the wick. '+a.value+' is another price in the candle.';
 $('candle-feedback').hidden=false;
});
function checks(){const all=[...$('setup-checks').querySelectorAll('input')];$('setup-progress').textContent=all.filter(x=>x.checked).length+' of '+all.length+' checks marked.';}
$('setup-checks').addEventListener('change',checks);
const cases={
 observed:{note:'Recorded display on FX:SPX500, 5-minute regular candles, 2026-12-18. Times shown in America/New_York. This is a historical observation from the earlier Guided draft.',rows:[['Now','Long setup waiting'],['Source times','Latest source close 14:00\nSetup source close 11:00'],['Latest check','No gap met the required size on the latest source.\nVolume 1.27× latest, 1.76× previous. Previous selected against 1.50×.'],['What to watch','The model was waiting for its entry level.'],['Plan only','Entry 7203.81 · stop 7173.20 · main target 7280.35\nIllustrative model levels.'],['Chart marks','An earlier FVG marker appeared on the chart.']],q:'Which source created the waiting setup?',a:['The 14:00 source','The 11:00 source','A broker order'],correct:1,why:'The setup source closed at 11:00. The 14:00 source had no qualifying gap. A waiting setup can continue while a later source fails.'},
 low:{note:'Fictional example with an idle model and the default volume rule.',rows:[['Now','No active setup'],['Source times','Latest source close 14:00'],['Latest check','Price pattern qualifies. Volume 1.10× latest, 1.20× previous. Required 1.50×.'],['What to watch','Wait for another completed source.'],['Plan only','No active plan.'],['Chart marks','No new setup marker.']],q:'Why did this example have no setup?',a:['Both volume readings were below the threshold','The model filled a position','The previous volume passed'],correct:0,why:'The higher reading is 1.20×, below 1.50×. A qualifying price pattern alone is insufficient with this volume rule.'},
 fill:{note:'Fictional model example. The entry, stop and target are illustrative prices.',rows:[['Now','Long modeled fill active'],['Source times','Setup source close 11:00\nLatest source close 12:00'],['Latest check','The latest source did not arm a new setup.'],['What to watch','The model tracks the stop or main target.'],['Plan only','Planned entry 100 · modeled fill 100 · stop 98 · target 105\nPlanned distance 2 = 1R.'],['Chart marks','A circle below a bar marks a modeled long fill.']],q:'What does the circle establish?',a:['The broker confirmed a fill','The model inferred a fill from price bars','The target was reached'],correct:1,why:'The circle represents a modeled fill. A broker record is needed to establish an actual execution.'},
 expired:{note:'Fictional example after a pending setup reached its waiting limit.',rows:[['Now','No active setup'],['Source times','Latest source close 16:00'],['Latest check','No new setup armed.'],['What to watch','Wait for a new completed source.'],['Plan only','No active plan.'],['Chart marks','A historical triangle may still show the earlier setup.']],q:'Does the old triangle mean a setup is still waiting?',a:['Yes, until the next target','No, the earlier wait expired','Yes, a broker order remains open'],correct:1,why:'The model expired the earlier wait. Historical markers can remain visible after a setup ends.'},
 gap:{note:'Fictional risk example. Actual execution depends on the market and broker.',rows:[['Now','A modeled long position had a planned stop at 98.'],['Source times','Earlier setup source close 11:00'],['Latest check','A later price bar opens at 95, below the planned stop.'],['What to watch','Review the assumed fill price and actual execution separately.'],['Plan only','Entry 100 · planned stop 98 · gap open 95\nThe planned distance was 2. The gap to 95 is 5.'],['Chart marks','A marker cannot establish the broker execution price.']],q:'Is the planned stop a guaranteed loss limit?',a:['Yes, the stop fixes the loss','No, a gap can result in a different execution price'],correct:1,why:'A stop price does not guarantee the execution price. Gaps and costs can increase the actual loss.'}
};
function renderCase(){
 const c=cases[$('case').value];$('case-note').textContent=c.note;$('panel').replaceChildren();
 c.rows.forEach(([k,v])=>{const div=document.createElement('div');div.className='row';const dt=document.createElement('dt'),dd=document.createElement('dd');dt.textContent=k;dd.textContent=v;div.append(dt,dd);$('panel').append(div);});
 $('case-question').textContent=c.q;$('answers').replaceChildren();
 c.a.forEach((v,i)=>{const label=document.createElement('label');label.className='answer';const input=document.createElement('input');input.type='radio';input.name='case-answer';input.value=i;label.append(input,document.createTextNode(' '+v));$('answers').append(label);});
 $('case-feedback').hidden=true;
}
$('case').addEventListener('change',renderCase);
$('check-case').addEventListener('click',()=>{const a=document.querySelector('input[name=case-answer]:checked'),c=cases[$('case').value];$('case-feedback').textContent=!a?'Choose an answer first.':(Number(a.value)===c.correct?'That matches the example. ':'Review the source times and model state. ')+c.why;$('case-feedback').hidden=false;});
renderCase();go(0,false);
</script>
</body>
</html>
```

## Zone First Session and tutorial comparison · 2026-12-18

The next local zone proposal makes First use the default panel view. It separates the selected event, band, next check and hypothetical preview. Guided and Detail remain available. A fictional, step-by-step guide covers a break, later retest, rejection, cancellation and expiry. Its optional facilitator form records unassisted explanations and help needed without sending or retaining data.

Three additional public video transcripts were reviewed for zone sequencing, higher-timeframe display and strategy evaluation. The tutorial comparison records source links, approximate times, caption types and limits. Creator examples do not establish profitability. No third-party code was incorporated.

The decision block and plot/alert block were textually compared with Zone View and preserved. The new wording follows those decisions. The source is Git blob 7d90fbf900aa3dea6e576e20d77863761a318c43 and SHA-256 bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18. The guide's JavaScript syntax, unique IDs and local references passed static checks. The new Pine source remains uncompiled and uninspected in TradingView. The guide's visual interactions and novice comprehension remain unverified. No trading tests, replay, alerts, strategy runs or orders were initiated. Existing repository trading files remain unchanged.

The complete portable files follow for cross-chat use. Save each fenced block under its heading in a common folder. These are handoff copies, and the trading source has not been added as a separate repository script.

### qss_zone_first_session_draft.pine

```pine
//@version=6
indicator("QSS Zone Retest Guide [First Session Draft]", shorttitle="Zone First", overlay=true, max_labels_count=12)

// Local research draft. No orders, position tracking, or performance claims.
// Standard-price zones from completed higher-timeframe candles only.

string boundary = input.string("Wick to body", "Zone boundaries", options=["Wick to body", "Pivot ± ATR"], tooltip="Wick to body is a proposed single-pivot approximation. Pivot ± ATR follows the original module's band shape.")
int leftBars = input.int(3, "Pivot bars on each left side", minval=1, maxval=20)
int rightBars = input.int(3, "Pivot confirmation bars on the right", minval=1, maxval=20)
int atrLength = input.int(14, "ATR length", minval=1, maxval=100)
float widthAtr = input.float(0.20, "ATR band half-width", minval=0.01, step=0.01)
int waitLimit = input.int(20, "Maximum 5-minute bars after break", minval=1, maxval=100)
int stopBars = input.int(5, "Preview stop lookback", minval=1, maxval=100)
float stopPad = input.float(0.10, "Preview stop padding in chart ATR", minval=0, step=0.05)
float targetR = input.float(2.0, "Preview target in R", minval=0.25, step=0.25)
string panelView = input.string("First use", "Panel view", options=["First use", "Guided", "Detail"], tooltip="First use explains the current band and next condition. Guided and Detail retain the fuller receipt.")
bool showMarkers = input.bool(true, "Show candidate markers", tooltip="Display only. Hiding markers does not turn off candidate alert conditions.")
bool showZoneLabels = input.bool(true, "Label source zones")
bool showAllBands = input.bool(false, "Show all eligible bands", tooltip="Display only. Nearby mode hides bands farther than the selected chart ATR distance.")
float bandDistanceAtr = input.float(6.0, "Nearby band distance in chart ATR", minval=0.5, step=0.5, tooltip="Distance from the last closed price to the nearest band edge. Applies to source bands and the yellow waiting band.")
bool showMarkerWords = input.bool(false, "Add words to candidate markers", tooltip="Display only. Triangles show rejection and circles show retest. The panel explains the selected event.")

// A pivot becomes known only after rightBars source candles close.
// Each returned value is offset one source bar with lookahead_on.
f_levels() =>
    float ph = ta.pivothigh(high, leftBars, rightBars)
    float pl = ta.pivotlow(low, leftBars, rightBars)
    float a = ta.atr(atrLength)
    float rLoAtPivot = boundary == "Wick to body" ? math.max(open[rightBars], close[rightBars]) : ph - a[rightBars] * widthAtr
    float rHiAtPivot = boundary == "Wick to body" ? high[rightBars] : ph + a[rightBars] * widthAtr
    float sLoAtPivot = boundary == "Wick to body" ? low[rightBars] : pl - a[rightBars] * widthAtr
    float sHiAtPivot = boundary == "Wick to body" ? math.min(open[rightBars], close[rightBars]) : pl + a[rightBars] * widthAtr
    float rLo = ta.valuewhen(not na(ph), rLoAtPivot, 0)
    float rHi = ta.valuewhen(not na(ph), rHiAtPivot, 0)
    int rTime = ta.valuewhen(not na(ph), time[rightBars], 0)
    int rKnown = ta.valuewhen(not na(ph), time_close, 0)
    float sLo = ta.valuewhen(not na(pl), sLoAtPivot, 0)
    float sHi = ta.valuewhen(not na(pl), sHiAtPivot, 0)
    int sTime = ta.valuewhen(not na(pl), time[rightBars], 0)
    int sKnown = ta.valuewhen(not na(pl), time_close, 0)
    [rLo[1], rHi[1], rTime[1], rKnown[1], sLo[1], sHi[1], sTime[1], sKnown[1]]

string standardSymbol = ticker.standard(syminfo.tickerid)
[dRL, dRH, dRT, dRK, dSL, dSH, dST, dSK] = request.security(standardSymbol, "1D", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
[hRL, hRH, hRT, hRK, hSL, hSH, hST, hSK] = request.security(standardSymbol, "240", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
[mRL, mRH, mRT, mRK, mSL, mSH, mST, mSK] = request.security(standardSymbol, "60", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)

// Regular-price, 5-minute charts are the review configuration.
// chart.is_standard also accepts some non-candlestick styles. Select candles.
bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5

// Fixed lane order gives daily priority over 4-hour over 1-hour.
// Within an interval resistance precedes support when bands overlap.
array<float> lows = array.from(dRL, dSL, hRL, hSL, mRL, mSL)
array<float> highs = array.from(dRH, dSH, hRH, hSH, mRH, mSH)
array<int> pivotTimes = array.from(dRT, dST, hRT, hST, mRT, mST)
array<int> knownTimes = array.from(dRK, dSK, hRK, hSK, mRK, mSK)
array<string> names = array.from("Daily resistance", "Daily support", "4h resistance", "4h support", "1h resistance", "1h support")
array<string> tags = array.from("D res", "D sup", "4h res", "4h sup", "1h res", "1h sup")

var array<int> seenPivot = array.new_int(6, na)
var array<bool> waiting = array.new_bool(6, false)
var array<int> breakBar = array.new_int(6, na)
var array<float> frozenLo = array.new_float(6, na)
var array<float> frozenHi = array.new_float(6, na)
var array<int> frozenPivot = array.new_int(6, na)
var array<int> frozenKnown = array.new_int(6, na)

array<bool> visible = array.new_bool(6, false)
array<bool> fresh = array.new_bool(6, false)
for i = 0 to 5
    float lo = array.get(lows, i)
    float hi = array.get(highs, i)
    int pt = array.get(pivotTimes, i)
    int oldPt = array.get(seenPivot, i)
    array.set(fresh, i, not na(pt) and (na(oldPt) or pt != oldPt))
    bool eligible = usable and not na(pt) and not na(lo) and not na(hi) and hi - lo >= syminfo.mintick
    if eligible
        for j = 0 to 5
            if j < i and array.get(visible, j)
                if lo <= array.get(highs, j) and hi >= array.get(lows, j)
                    eligible := false
    array.set(visible, i, eligible)

f_price(float p) =>
    na(p) ? "—" : str.tostring(p, format.mintick)

f_time(int t) =>
    na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)

f_band(float lo, float hi) =>
    f_price(lo) + "–" + f_price(hi)

// Display filter only. The decision engine continues to use all eligible bands.
f_near(float lo, float hi, float price, float atr) =>
    bool valid = not na(lo) and not na(hi)
    float gap = valid ? math.max(math.max(lo - price, price - hi), 0.0) : na
    valid and (showAllBands or (not na(price) and not na(atr) and atr > 0 and gap <= atr * bandDistanceAtr))

// Keep the guide readable without letting long sentences cover the chart.
f_wrap(string value, int limit) =>
    string result = ""
    array<string> paragraphs = str.split(value, "\n")
    for p = 0 to array.size(paragraphs) - 1
        if p > 0
            result += "\n"
        string line = ""
        array<string> words = str.split(array.get(paragraphs, p), " ")
        for w = 0 to array.size(words) - 1
            string word = array.get(words, w)
            if line != "" and str.length(line) + 1 + str.length(word) > limit
                result += line + "\n"
                line := word
            else
                line += (line == "" ? "" : " ") + word
        result += line
    result

float chartAtr = ta.atr(atrLength)
// Keep the display filter steady while the current candle is open.
float displayPrice = barstate.isconfirmed ? close : close[1]
float displayAtr = barstate.isconfirmed ? chartAtr : chartAtr[1]
float swingLow = ta.lowest(low, stopBars)
float swingHigh = ta.highest(high, stopBars)

var string closedText = "Waiting for a closed 5-minute bar"
var string eventText = "No event recorded"
var string watchText = "Waiting for confirmed zones"
var string bandText = "No eligible band"
var string originText = "No source receipt"
var string previewText = "No candidate on this closed bar"
var string endedText = "No wait has ended"
var string sourceNote = ""
var string allWaitText = "No active waits"
var string firstNow = "Waiting for a closed 5-minute bar"
var string firstNext = "Select regular 5-minute candles and wait for a confirmed band."
var float focusLo = na
var float focusHi = na
bool longCandidateNow = false
bool shortCandidateNow = false
int candidatePattern = 0

if barstate.isconfirmed and usable
    closedText := f_time(time_close) + " " + syminfo.timezone
    focusLo := na
    focusHi := na
    int chosenKind = 0
    int chosenScore = 0
    int chosenLane = -1
    int chosenDir = 0
    int chosenPattern = 0
    float chosenLo = na
    float chosenHi = na
    int chosenPivot = na
    int chosenKnown = na
    string chosenText = ""
    bool endedThisBar = false
    int eventCount = 0

    for i = 0 to 5
        bool resistance = i % 2 == 0
        bool wasWaiting = array.get(waiting, i)
        float lo = array.get(lows, i)
        float hi = array.get(highs, i)
        int pt = array.get(pivotTimes, i)
        int known = array.get(knownTimes, i)
        int kind = 0
        int direction = 0
        int pattern = 0
        string reason = ""
        float eventLo = lo
        float eventHi = hi
        int eventPivot = pt
        int eventKnown = known

        if wasWaiting
            float wLo = array.get(frozenLo, i)
            float wHi = array.get(frozenHi, i)
            int age = bar_index - array.get(breakBar, i)
            int side = resistance ? 1 : -1
            eventLo := wLo
            eventHi := wHi
            eventPivot := array.get(frozenPivot, i)
            eventKnown := array.get(frozenKnown, i)
            bool cancelled = side == 1 ? close < wLo : close > wHi
            bool touched = low <= wHi and high >= wLo
            bool confirmed = side == 1 ? close > wHi and close > open : close < wLo and close < open
            if age > waitLimit
                kind := 1
                reason := "Retest wait expired"
            else if cancelled
                kind := 1
                reason := "Retest wait cancelled beyond the band"
            else if age > 0 and touched and confirmed
                kind := 3
                pattern := 2
                direction := side
                reason := side == 1 ? "Long break-retest candidate" : "Short break-retest candidate"
            if kind > 0
                array.set(waiting, i, false)
                if not endedThisBar
                    endedText := array.get(names, i) + " · " + f_band(wLo, wHi) + " · age " + str.tostring(age) + " · " + reason + " · " + f_time(time_close)
                    endedThisBar := true
        else if array.get(visible, i) and not array.get(fresh, i)
            bool broke = resistance ? close > hi and close[1] <= hi : close < lo and close[1] >= lo
            bool touched = low <= hi and high >= lo
            bool rejected = resistance ? touched and close < lo and close < open : touched and close > hi and close > open
            if broke
                kind := 2
                direction := resistance ? 1 : -1
                reason := direction == 1 ? "Break above · waiting for a later retest" : "Break below · waiting for a later retest"
                array.set(waiting, i, true)
                array.set(breakBar, i, bar_index)
                array.set(frozenLo, i, lo)
                array.set(frozenHi, i, hi)
                array.set(frozenPivot, i, pt)
                array.set(frozenKnown, i, known)
            else if rejected
                kind := 3
                pattern := 1
                direction := resistance ? -1 : 1
                reason := direction == 1 ? "Long zone-rejection candidate" : "Short zone-rejection candidate"

        if kind > 0
            eventCount += 1
            if kind == 3
                longCandidateNow := longCandidateNow or direction == 1
                shortCandidateNow := shortCandidateNow or direction == -1
            // Candidates first, then breaks, then ended waits.
            // Within a class the higher source interval is displayed first.
            int score = kind * 10 + 6 - i
            if score > chosenScore
                chosenScore := score
                chosenKind := kind
                chosenLane := i
                chosenDir := direction
                chosenPattern := pattern
                chosenLo := eventLo
                chosenHi := eventHi
                chosenPivot := eventPivot
                chosenKnown := eventKnown
                chosenText := reason
        array.set(seenPivot, i, pt)

    bool conflict = longCandidateNow and shortCandidateNow
    previewText := "No candidate on this closed bar"
    if conflict
        eventText := "Both directions matched · no candidate selected"
        previewText := "No preview because directions conflict"
        longCandidateNow := false
        shortCandidateNow := false
    else if chosenLane >= 0
        eventText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\n" + chosenText
        if eventCount > 1
            eventText += " · " + str.tostring(eventCount) + " events on this bar"
        if chosenKind == 3
            candidatePattern := chosenPattern
            float stop = chosenDir == 1 ? swingLow - chartAtr * stopPad : swingHigh + chartAtr * stopPad
            float risk = chosenDir == 1 ? close - stop : stop - close
            if not na(risk) and risk > syminfo.mintick
                float target = close + chosenDir * risk * targetR
                previewText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\nClose " + f_price(close) + " · stop " + f_price(stop) + " · target " + f_price(target) + "\n1R = " + f_price(risk) + " in price"
            else
                previewText := "Pattern matched · preview distance unavailable"
    else
        eventText := "No qualifying event on the last closed bar"

    // Show the highest-priority active wait, even if a newer pivot replaced
    // its original band. The frozen wait remains independent of display bands.
    int active = -1
    for i = 0 to 5
        if active == -1 and array.get(waiting, i)
            active := i
    if active >= 0
        float wLo = array.get(frozenLo, active)
        float wHi = array.get(frozenHi, active)
        bool longWait = active % 2 == 0
        int age = bar_index - array.get(breakBar, active)
        watchText := (longWait ? "Wait for a later touch and close above " + f_price(wHi) : "Wait for a later touch and close below " + f_price(wLo))
        watchText += longWait ? " and above the candle open. Cancels below " + f_price(wLo) : " and below the candle open. Cancels above " + f_price(wHi)
        watchText += " · age " + str.tostring(age) + "/" + str.tostring(waitLimit) + " bars"
        focusLo := wLo
        focusHi := wHi
        bandText := "Frozen " + array.get(names, active) + " · " + f_band(wLo, wHi)
        originText := "Pivot " + f_time(array.get(frozenPivot, active)) + "\nConfirmed " + f_time(array.get(frozenKnown, active))
        if chosenLane < 0
            bool touchedWait = low <= wHi and high >= wLo
            bool closedOnSide = longWait ? close > wHi : close < wLo
            eventText := not touchedWait ? "No touch of the watched frozen band" : not closedOnSide ? "Touched the watched band · close has not returned to the breakout side" : "Touched the watched band · candle body has not confirmed the direction"
    else if chosenLane >= 0
        bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
        originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
        watchText := chosenKind == 3 ? "Review the candidate and its preview. No order was placed." : "Wait for a new confirmed reaction."
    else
        int nearest = -1
        float distance = na
        for i = 0 to 5
            if array.get(visible, i)
                float lo = array.get(lows, i)
                float hi = array.get(highs, i)
                float d = close < lo ? lo - close : close > hi ? close - hi : 0.0
                if na(distance) or d < distance
                    nearest := i
                    distance := d
        if nearest >= 0
            float lo = array.get(lows, nearest)
            float hi = array.get(highs, nearest)
            focusLo := lo
            focusHi := hi
            bandText := array.get(names, nearest) + " · " + f_band(lo, hi)
            originText := "Pivot " + f_time(array.get(pivotTimes, nearest)) + "\nConfirmed " + f_time(array.get(knownTimes, nearest))
            bool isR = nearest % 2 == 0
            watchText := isR ? "For rejection, touch and close below " + f_price(lo) + " and below the open. A close above " + f_price(hi) + " can start a retest wait." : "For rejection, touch and close above " + f_price(hi) + " and above the open. A close below " + f_price(lo) + " can start a retest wait."
            if array.get(fresh, nearest)
                watchText := "This band is newly available. Wait for a later closed bar."
                eventText := "New confirmed band · first chart bar is excluded from candidates"
            else if low > hi or high < lo
                eventText := "No touch of the nearest eligible band"
            else if isR
                eventText := close >= lo ? "Touched the nearest band · no bearish close below it" : "Closed below the band · candle body was not bearish"
            else
                eventText := close <= hi ? "Touched the nearest band · no bullish close above it" : "Closed above the band · candle body was not bullish"
        else
            bandText := "No eligible confirmed band"
            originText := "A pivot needs enough source bars and a nonzero band."
            watchText := "Wait for a confirmed pivot with a usable band."
    // Keep the explanation, band, source receipt and preview on the same
    // selected event when another lane also has an active wait.
    if conflict
        focusLo := na
        focusHi := na
        bandText := "Multiple bands · no candidate selected"
        originText := "No single source band selected"
        watchText := "Both directions matched. Wait for a later closed bar."
    else if chosenLane >= 0
        focusLo := chosenLo
        focusHi := chosenHi
        bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
        originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
        if chosenKind == 3
            watchText := "Review this candidate and its preview. No order was placed."
        else if chosenKind == 2
            watchText := chosenDir == 1 ? "Wait for a later touch and close above " + f_price(chosenHi) + " and above the candle open. Cancels below " + f_price(chosenLo) : "Wait for a later touch and close below " + f_price(chosenLo) + " and below the candle open. Cancels above " + f_price(chosenHi)
        else
            watchText := "This wait ended. A new break is needed before another retest."

    int countVisible = 0
    int countWait = 0
    string waits = ""
    for i = 0 to 5
        countVisible += array.get(visible, i) and not array.get(fresh, i) ? 1 : 0
        if array.get(waiting, i)
            countWait += 1
            waits += (waits == "" ? "" : "\n") + array.get(names, i) + " · " + f_band(array.get(frozenLo, i), array.get(frozenHi, i)) + " · age " + str.tostring(bar_index - array.get(breakBar, i))
    if chosenLane >= 0 and countWait > 0
        int otherWaits = not conflict and chosenKind == 2 ? countWait - 1 : countWait
        if otherWaits > 0
            watchText += " · " + str.tostring(otherWaits) + " additional wait(s) listed in Detail."
    sourceNote := str.tostring(countVisible) + " eligible bands · " + str.tostring(countWait) + " active waits"
    allWaitText := countWait == 0 ? "No active waits" : waits

    // First-use wording follows the existing selected event and wait state.
    // It does not participate in candidate selection or alert conditions.
    if conflict
        firstNow := "Both directions matched. No candidate selected."
        firstNext := "Wait for another closed candle and read its result."
    else if chosenKind == 3
        firstNow := (chosenDir == 1 ? "Long" : "Short") + (chosenPattern == 1 ? " rejection candidate" : " retest candidate")
        firstNext := "The closed candle matched this rule. Review the band and hypothetical preview."
    else if chosenKind == 2
        firstNow := chosenDir == 1 ? "Close above the band · retest wait started" : "Close below the band · retest wait started"
        firstNext := watchText
    else if chosenKind == 1
        firstNow := chosenText
        firstNext := "This wait ended. A later retest needs a new break first."
    else if countWait > 0
        firstNow := "Waiting for a later retest"
        firstNext := watchText
    else
        firstNow := eventText
        firstNext := watchText

color dailyColor = color.rgb(151, 119, 222)
color fourColor = color.rgb(71, 151, 218)
color hourColor = color.rgb(46, 171, 148)
bool v0 = array.get(visible, 0) and not array.get(fresh, 0) and f_near(array.get(lows, 0), array.get(highs, 0), displayPrice, displayAtr)
bool v1 = array.get(visible, 1) and not array.get(fresh, 1) and f_near(array.get(lows, 1), array.get(highs, 1), displayPrice, displayAtr)
bool v2 = array.get(visible, 2) and not array.get(fresh, 2) and f_near(array.get(lows, 2), array.get(highs, 2), displayPrice, displayAtr)
bool v3 = array.get(visible, 3) and not array.get(fresh, 3) and f_near(array.get(lows, 3), array.get(highs, 3), displayPrice, displayAtr)
bool v4 = array.get(visible, 4) and not array.get(fresh, 4) and f_near(array.get(lows, 4), array.get(highs, 4), displayPrice, displayAtr)
bool v5 = array.get(visible, 5) and not array.get(fresh, 5) and f_near(array.get(lows, 5), array.get(highs, 5), displayPrice, displayAtr)
p0a = plot(v0 ? dRL : na, "Daily resistance lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p0b = plot(v0 ? dRH : na, "Daily resistance upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p1a = plot(v1 ? dSL : na, "Daily support lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p1b = plot(v1 ? dSH : na, "Daily support upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p2a = plot(v2 ? hRL : na, "4h resistance lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p2b = plot(v2 ? hRH : na, "4h resistance upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p3a = plot(v3 ? hSL : na, "4h support lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p3b = plot(v3 ? hSH : na, "4h support upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p4a = plot(v4 ? mRL : na, "1h resistance lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p4b = plot(v4 ? mRH : na, "1h resistance upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p5a = plot(v5 ? mSL : na, "1h support lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
p5b = plot(v5 ? mSH : na, "1h support upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
fill(p0a, p0b, color=color.new(dailyColor, 86), fillgaps=false)
fill(p1a, p1b, color=color.new(dailyColor, 86), fillgaps=false)
fill(p2a, p2b, color=color.new(fourColor, 87), fillgaps=false)
fill(p3a, p3b, color=color.new(fourColor, 87), fillgaps=false)
fill(p4a, p4b, color=color.new(hourColor, 88), fillgaps=false)
fill(p5a, p5b, color=color.new(hourColor, 88), fillgaps=false)

int pendingLane = -1
for i = 0 to 5
    if usable and pendingLane == -1 and array.get(waiting, i)
        pendingLane := i

// Separate plots prevent a line connecting unrelated frozen bands when the
// highest-priority active wait changes source or direction.
w0a = plot(pendingLane == 0 and f_near(array.get(frozenLo, 0), array.get(frozenHi, 0), displayPrice, displayAtr) ? array.get(frozenLo, 0) : na, "Daily resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w0b = plot(pendingLane == 0 and f_near(array.get(frozenLo, 0), array.get(frozenHi, 0), displayPrice, displayAtr) ? array.get(frozenHi, 0) : na, "Daily resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w1a = plot(pendingLane == 1 and f_near(array.get(frozenLo, 1), array.get(frozenHi, 1), displayPrice, displayAtr) ? array.get(frozenLo, 1) : na, "Daily support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w1b = plot(pendingLane == 1 and f_near(array.get(frozenLo, 1), array.get(frozenHi, 1), displayPrice, displayAtr) ? array.get(frozenHi, 1) : na, "Daily support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w2a = plot(pendingLane == 2 and f_near(array.get(frozenLo, 2), array.get(frozenHi, 2), displayPrice, displayAtr) ? array.get(frozenLo, 2) : na, "4h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w2b = plot(pendingLane == 2 and f_near(array.get(frozenLo, 2), array.get(frozenHi, 2), displayPrice, displayAtr) ? array.get(frozenHi, 2) : na, "4h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w3a = plot(pendingLane == 3 and f_near(array.get(frozenLo, 3), array.get(frozenHi, 3), displayPrice, displayAtr) ? array.get(frozenLo, 3) : na, "4h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w3b = plot(pendingLane == 3 and f_near(array.get(frozenLo, 3), array.get(frozenHi, 3), displayPrice, displayAtr) ? array.get(frozenHi, 3) : na, "4h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w4a = plot(pendingLane == 4 and f_near(array.get(frozenLo, 4), array.get(frozenHi, 4), displayPrice, displayAtr) ? array.get(frozenLo, 4) : na, "1h resistance wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w4b = plot(pendingLane == 4 and f_near(array.get(frozenLo, 4), array.get(frozenHi, 4), displayPrice, displayAtr) ? array.get(frozenHi, 4) : na, "1h resistance wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w5a = plot(pendingLane == 5 and f_near(array.get(frozenLo, 5), array.get(frozenHi, 5), displayPrice, displayAtr) ? array.get(frozenLo, 5) : na, "1h support wait lower", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
w5b = plot(pendingLane == 5 and f_near(array.get(frozenLo, 5), array.get(frozenHi, 5), displayPrice, displayAtr) ? array.get(frozenHi, 5) : na, "1h support wait upper", color=color.yellow, linewidth=2, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
fill(w0a, w0b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w1a, w1b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w2a, w2b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w3a, w3b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w4a, w4b, color=color.new(color.yellow, 91), fillgaps=false)
fill(w5a, w5b, color=color.new(color.yellow, 91), fillgaps=false)

plotshape(showMarkers and not showMarkerWords and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny)
plotshape(showMarkers and not showMarkerWords and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny)
plotshape(showMarkers and not showMarkerWords and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny)
plotshape(showMarkers and not showMarkerWords and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny)
plotshape(showMarkers and showMarkerWords and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate with words", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text="Reject ↑", textcolor=chart.fg_color)
plotshape(showMarkers and showMarkerWords and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate with words", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text="Reject ↓", textcolor=chart.fg_color)
plotshape(showMarkers and showMarkerWords and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate with words", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny, text="Retest ↑", textcolor=chart.fg_color)
plotshape(showMarkers and showMarkerWords and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate with words", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="Retest ↓", textcolor=chart.fg_color)
alertcondition(longCandidateNow and barstate.isconfirmed, "Zone long candidate", "QSS zone study: long candidate on {{ticker}}. No order placed.")
alertcondition(shortCandidateNow and barstate.isconfirmed, "Zone short candidate", "QSS zone study: short candidate on {{ticker}}. No order placed.")

var array<label> zoneLabels = array.new<label>(6, na)
var table panel = table.new(position.bottom_right, 2, panelView == "Detail" ? 11 : 7, border_width=1, border_color=color.new(color.gray, 60))
if barstate.islast
    for i = 0 to 5
        label prior = array.get(zoneLabels, i)
        if not na(prior)
            label.delete(prior)
        label newLabel = na
        if usable and showZoneLabels and array.get(visible, i) and not array.get(fresh, i) and f_near(array.get(lows, i), array.get(highs, i), displayPrice, displayAtr)
            color c = i < 2 ? dailyColor : i < 4 ? fourColor : hourColor
            newLabel := label.new(bar_index + 2, (array.get(lows, i) + array.get(highs, i)) / 2, array.get(tags, i), xloc=xloc.bar_index, style=label.style_label_left, color=c, textcolor=color.white, size=size.tiny)
        array.set(zoneLabels, i, newLabel)
    color head = color.rgb(38, 51, 68)
    color body = color.rgb(20, 29, 40)
    string status = usable ? eventText : "Paused · use a standard 5-minute chart"
    bool exampleInputs = boundary == "Wick to body" and leftBars == 3 and rightBars == 3 and atrLength == 14 and widthAtr == 0.20 and waitLimit == 20 and stopBars == 5 and stopPad == 0.10 and targetR == 2.0
    string headerNote = usable ? "Study · no orders\n" + (exampleInputs ? "Example inputs" : "Custom inputs") + " · confirm candles" : "Paused · select 5m candles"
    if usable and not showMarkers
        headerNote += "\nCandidate markers hidden"
    if usable and not showZoneLabels
        headerNote += "\nSource labels hidden"
    if panelView == "Detail"
        headerNote := standardSymbol + " · " + boundary + "\n" + headerNote
    bool focusHidden = usable and not na(focusLo) and not na(focusHi) and not f_near(focusLo, focusHi, displayPrice, displayAtr)
    if panelView == "First use"
        string firstBand = bandText + (focusHidden ? "\nOutside chart band display range" : "")
        string firstHeader = usable ? "Study only · " + (exampleInputs ? "example inputs" : "custom inputs") + "\nConfirm regular 5-minute candles" : "Paused · select regular 5-minute candles"
        table.cell(panel, 0, 0, "QSS Zone · first use", bgcolor=head, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 1, 0, f_wrap(firstHeader, 38), bgcolor=head, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 1, "Bar closed", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 1, f_wrap(usable ? closedText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 2, "Now", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 2, f_wrap(usable ? firstNow : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 3, "Which band", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 3, f_wrap(usable ? firstBand + "\n" + originText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 4, "Next check", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 4, f_wrap(usable ? firstNext : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 5, f_wrap(usable ? previewText + "\nNo order placed" : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 6, "Chart marks", bgcolor=head, text_color=color.white)
        string firstMarks = "Triangle = rejection; circle = retest. Below = long; above = short. Yellow = highest-priority wait."
        if not showMarkers
            firstMarks += " Candidate markers hidden."
        if not showZoneLabels
            firstMarks += " Source labels hidden."
        table.cell(panel, 1, 6, f_wrap(firstMarks + "\nMore in Guided or Detail", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
    else
        table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=head, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 1, 0, headerNote, bgcolor=head, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 1, "Last closed bar", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 1, usable ? f_wrap(closedText, 38) : "Standard 5-minute chart required", bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 2, "What happened", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 2, f_wrap(status, 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 3, "What to watch", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 3, f_wrap(usable ? watchText : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 4, "Band", bgcolor=head, text_color=color.white)
        string bandDisplayText = bandText + (focusHidden ? "\nOutside chart band display range" : "")
        table.cell(panel, 1, 4, f_wrap(usable ? bandDisplayText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 5, f_wrap(usable ? previewText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
        table.cell(panel, 0, 6, "Chart key", bgcolor=head, text_color=color.white)
        table.cell(panel, 1, 6, "D purple · 4h blue · 1h teal\nres = resistance · sup = support\nYellow = highest-priority wait\nTriangle = rejection · circle = retest\nBelow/above bar = long/short\n" + (showAllBands ? "All eligible bands enabled" : "Nearby bands only"), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
        if panelView == "Detail"
            table.cell(panel, 0, 7, "Source", bgcolor=head, text_color=color.white)
            table.cell(panel, 1, 7, f_wrap(usable ? originText + "\n" + sourceNote : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
            table.cell(panel, 0, 8, "Active waits", bgcolor=head, text_color=color.white)
            table.cell(panel, 1, 8, f_wrap(usable ? allWaitText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
            table.cell(panel, 0, 9, "Last ended wait", bgcolor=head, text_color=color.white)
            table.cell(panel, 1, 9, f_wrap(usable ? endedText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
            table.cell(panel, 0, 10, "Study only", bgcolor=head, text_color=color.white)
            table.cell(panel, 1, 10, "Candidates are not orders or fills.", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
```

### README_qss_zone_first_session.md

```markdown
# QSS Zone First Session

## What this is

`qss_zone_first_session_draft.pine` is a local display proposal derived from `qss_zone_readable_chart_draft.pine`. It adds a default First use panel to the existing Guided and Detail views. The companion `qss_zone_first_session_guide.html` teaches the same vocabulary using fictional, prewritten five-minute candles. The guide includes a facilitator form for recording how a first-time reader explains the study.

The exact new Pine source has not been compiled or viewed in TradingView. It has not been evaluated with novice participants. No trading test, replay, strategy run, alert or order was initiated. Existing repository trading files remain unchanged.

## Why this revision

The earlier regular-candle inspection found repeated labels and distant bands crowded the chart. The separate Zone View proposal reduces that clutter. A first-time reader still has to connect the event, its source band and the condition that comes next. The First use panel puts those items in a short reading sequence.

1. **Bar closed** identifies the last closed five-minute chart bar used by the study. Times use the symbol's exchange time zone.
2. **Now** names the selected candidate, break, ended wait or current waiting state. A direction conflict selects no candidate. A candidate is a rule match on a closed chart candle.
3. **Which band** gives the selected event's range and its pivot and confirmation times. When no event is selected, it can describe an active wait or the nearest eligible band. A selected band may be outside the chart's nearby display range. The panel identifies that case.
4. **Next check** explains the next condition. A break starts a wait. A retest needs a later candle to overlap the frozen band and close on the breakout side and beyond its own open in the same direction. A wait can cancel or expire.
5. **Preview only** shows a hypothetical close, stop and target when a candidate has a usable preview distance. One R is the price distance from the preview close to the planned stop. The preview is not a position or a broker order.
6. **Chart marks** identifies triangles as rejection candidates and circles as retest candidates. Below a bar indicates long and above indicates short. Yellow identifies the highest-priority active wait. The selected event can belong to another band.

The First use panel retains the study-only warning and prompts the reader to confirm regular five-minute candles. The standard-chart flag can also accept other standard chart styles. Confirm the style manually. The existing Guided and Detail views remain available in the panel setting. Detail lists active waits and the most recently ended wait.

## The model in plain language

The source requests completed daily, four-hour and one-hour pivot information. A pivot is identified only after the configured number of bars to its right have closed. The pivot's time and the time it became known are different. The default is three bars on either side. The default wick-to-body boundary uses the single pivot candle's wick and body. This is one mechanical approximation of a zone.

The script applies its existing overlap priority. It tracks a break and freezes that band's edges for a possible later retest. A break above resistance can start a long wait. A break below support can start a short wait. A later retest requires a range overlap and a directional close beyond the appropriate edge and candle open. The wait can cancel on a close beyond the opposite edge or expire after the configured age. Rejection is a separate same-bar rule. Multiple directions can conflict, in which case no candidate is selected.

Nearby mode uses the last closed price and chart ATR to hide distant drawings. It leaves the decision engine's eligible bands intact. A band can remain relevant even when it is not drawn. The proposed six-ATR display threshold has no demonstrated optimum. Chart scale, other indicators and existing drawings can also influence readability.

## Use the guide

Open the HTML file locally with the Pine source and this README in the same folder. Choose one of four examples. Move through the displayed closed candles and answer the question at each step. The retest path separates the break, a later candle with no touch, and a qualifying later touch. The other paths illustrate a rejection, cancellation and expiry. The expiry example uses a custom two-bar limit to keep the lesson short. The draft default is 20 bars.

The page contains hand-authored examples. It does not read market data or reproduce the full Pine engine. Its chart and panel are educational illustrations. The facilitator section records independent answers, help needed and incomplete tasks. It produces a local text summary for the observer to copy. The form resets on reload and sends nothing.

## Review plan

1. Review the exact source and settings. With separate authorization, add this revision to a fresh unsaved TradingView editor. Adding it creates a temporary draft. Preserve the layout and restore any changed autosave setting.
2. Inspect First use, Guided and Detail on regular five-minute candles. Check whether the panel fits the screen, whether hidden bands are explained, and whether the selected band remains clear when another wait exists. Record cases that are not visible.
3. Observe first-time readers identifying a candle, the band and confirmation time, a break, a later retest, a no-touch wait and an ended wait. Ask what the preview can establish. Record prompts and errors before offering help. Revise any wording that leads readers to infer an order or guaranteed outcome.
4. With separate authorization for behavioral comparisons, compare event times, directions, band edges and alert conditions on identical data and settings. Include conflicts, newly confirmed pivots, missing or zero-width bands, cancellation and expiry. No such comparison has been performed for this revision.
5. Evaluate performance and execution assumptions separately if authorized. A stop can execute beyond its planned price. Source-level similarity and a readable panel do not establish profitability or real fills.

## Implementation and source identity

The decision block and plot/alert block were compared as text against the Zone View base. They are unchanged apart from the added first-use wording block after the decision calculations. The new source has Git blob `7d90fbf900aa3dea6e576e20d77863761a318c43` and SHA-256 `bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18`. The base has Git blob `76f78faeebc1f8ae06e3402be5a723bc8cd622d5`. Text comparison does not establish runtime equivalence.

The guide's JavaScript syntax, unique IDs and local links were checked statically. Its visual appearance and interactions remain unverified. The Pine source still contains candidate alert conditions. No alert was created.

See [the tutorial comparison](README_qss_zone_tutorial_comparison.md) for the research behind the display priorities. TradingView documents [confirmed higher-timeframe requests](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) and [temporary script drafts](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/). These references do not establish the behavior or performance of this draft.
```

### qss_zone_first_session_guide.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS Zone First Session</title>
<style>
:root{color-scheme:dark;--bg:#101722;--card:#192637;--line:#506379;--ink:#f3f6fa;--muted:#c2d0dd;--accent:#9cdbff;--gold:#ffda8b;--up:#72d6b5;--down:#f49ba6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,sans-serif}main{max-width:980px;margin:auto;padding:24px 16px 48px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(2rem,5vw,3rem);line-height:1.15}h2{font-size:1.5rem;line-height:1.25}h3{font-size:1.12rem}.tag{font-size:.8rem;text-transform:uppercase;letter-spacing:.1em;color:var(--accent);font-weight:700}.muted,small{color:var(--muted)}a{color:var(--accent)}.card{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:16px 0;padding:18px}.note{border-left:4px solid var(--gold);background:#29271f;padding:12px 14px;margin:14px 0;border-radius:6px}
button,select{font:inherit;color:var(--ink);background:#25364b;border:1px solid #7890a6;border-radius:8px;padding:9px 13px}button{cursor:pointer}button:disabled{opacity:.5;cursor:default}button:focus-visible,select:focus-visible,input:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.controls{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:14px}.grid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(240px,1fr);gap:16px;align-items:start}svg{width:100%;height:auto;background:#101b29;border:1px solid var(--line);border-radius:9px}.key{display:flex;flex-wrap:wrap;gap:12px;color:var(--muted);font-size:.9rem}.sw{display:inline-block;width:12px;height:12px;border:1px solid white;margin-right:5px}dl{margin:0}.row{display:grid;grid-template-columns:minmax(85px,1fr) minmax(0,2.5fr);border-bottom:1px solid var(--line)}.row:last-child{border:0}dt,dd{margin:0;padding:8px;white-space:pre-line;overflow-wrap:anywhere}dt{background:#26384a;font-weight:650}dd{background:#14202e}fieldset{border:1px solid var(--line);border-radius:9px;padding:12px;margin:12px 0}legend{font-weight:650}label.answer{display:block;padding:6px 0}.feedback{margin-top:12px;background:#20374a;border-left:4px solid var(--accent);padding:10px 12px}details{margin-top:14px}summary{color:var(--accent);font-weight:650;cursor:pointer}[hidden]{display:none!important}@media(max-width:700px){.grid{grid-template-columns:1fr}.card{padding:13px}}
</style>
</head>
<body><main>
<header>
<p class="tag">QSS learning guide</p>
<h1>Your first zone session</h1>
<p>Learn to identify a band, a break and a later retest one closed candle at a time.</p>
<p class="note"><strong>Study only.</strong> All prices and candles here are fictional. This page has no market or broker connection. It cannot place orders or assess profitability.</p>
</header>
<section class="card">
<h2>Before you begin</h2>
<p>A band is a price range. Resistance is a range the model watches for a close below it or a break above it. Support uses the opposite directions. A confirmed higher-timeframe pivot becomes available only after its confirmation bars close.</p>
<p>For this exercise, a confirmed 4-hour resistance band at <strong>100.00–101.00</strong> is already eligible. No other band competes. Each candle represents five minutes. The examples show only the candles reached so far.</p>
<label for="path"><strong>Choose an example</strong></label><br>
<select id="path">
<option value="retest">Break, wait, then retest</option>
<option value="reject">Rejection without a break</option>
<option value="cancel">Wait ends by cancellation</option>
<option value="expire">Wait ends by expiry</option>
</select>
<p id="assumption" class="muted"></p>
</section>
<section class="card">
<p class="tag" id="step-label"></p>
<h2 id="stage" tabindex="-1"></h2>
<div class="grid">
<div>
<svg id="chart" viewBox="0 0 480 290" role="img" aria-labelledby="chart-title chart-desc"><title id="chart-title">Fictional closed candles and resistance band</title><desc id="chart-desc"></desc></svg>
<p class="key"><span><i class="sw" style="background:#469ad6"></i>4h source band</span><span><i class="sw" style="background:var(--gold)"></i>Frozen wait</span><span><i class="sw" style="background:var(--up)"></i>Close above open</span><span><i class="sw" style="background:var(--down)"></i>Close below open</span></p>
<p id="ohlc" class="muted"></p>
</div>
<div>
<h3>First use panel example</h3>
<dl id="panel"></dl>
</div>
</div>
<fieldset>
<legend id="question"></legend>
<div id="answers"></div>
<button id="check">Check explanation</button>
<p id="feedback" class="feedback" role="status" hidden></p>
</fieldset>
<div class="controls"><button id="prev">Previous candle</button><span id="count" class="muted" aria-live="polite"></span><button id="next">Next candle</button></div>
</section>
<section class="card">
<h2>Use the study on your chart</h2>
<ol>
<li>Choose the symbol and feed, regular candles, and a 5-minute interval. Check the chart session and time zone.</li>
<li>Review the <a href="qss_zone_first_session_draft.pine">Zone First Session source</a> in a text editor. In TradingView, adding it creates a temporary draft. Choose whether to do that yourself after reviewing the source.</li>
<li>Read Bar closed, Now, Which band, Next check and Preview only. A candidate is a rule match. Check a broker separately for any actual position.</li>
<li>Use Guided or Detail for fuller information. Detail lists active waits. Yellow marks the highest-priority wait, which can differ from the band selected in the panel.</li>
</ol>
<p class="note">The new source has not been compiled or visually checked in TradingView. A stop can execute beyond its planned price. This lesson does not establish an expected return.</p>
<details><summary>When the chart differs</summary>
<p>Check the symbol, feed, interval, candle style and settings. A standard-chart flag can also accept other standard styles. Nearby mode can hide a distant band while the panel still names it. Check the Band row and the display settings. The panel describes the latest closed bar and does not follow your cursor.</p>
</details>
<details><summary>Explore the separate C2a study</summary>
<p>C2a uses a higher-timeframe three-candle gap and a volume check. It has a separate <a href="qss_first_session_guide.html">first-session guide</a>. Its source and the zone source are independent proposals.</p>
</details>
<p><a href="README_qss_zone_first_session.md">Zone design notes and limitations</a></p>
</section>
<section class="card">
<details>
<summary>For a first-time reader’s facilitator</summary>
<p>Invite the reader to explain each task without coaching. Record whether they answered independently, needed help, or could not complete it. Use an anonymous session code and avoid personal or account information.</p>
<label for="session-code">Anonymous session code</label><br>
<input id="session-code" type="text" maxlength="32" placeholder="Optional code">
<div id="review-tasks"></div>
<label for="review-notes">Observed misunderstandings and exact prompts</label><br>
<textarea id="review-notes" rows="4" maxlength="2000" style="width:100%"></textarea>
<button id="make-review">Create review summary</button>
<label for="review-output">Copy this summary if you want to keep it</label>
<textarea id="review-output" rows="9" readonly style="width:100%"></textarea>
<p class="muted">This form stays in the page and resets on reload. Nothing is sent. A small formative review does not establish trading performance.</p>
</details>
</section>
</main>
<script>
const $=id=>document.getElementById(id), ns='http://www.w3.org/2000/svg';
const base=[98.9,99.8,98.5,99.6];
const br=[99.6,102.4,99.5,102.0],wait=[102.0,102.3,101.5,101.8];
const scene=(bar,now,next,active,q,answers,correct,why,band='4h resistance · 100.00–101.00')=>({bar,now,next,active,q,answers,correct,why,band});
const start=scene(base,'No qualifying event','Watch for a touch and bearish close below the band, or a close above it.',false,'What is already known?',['The band is confirmed','A retest has happened'],0,'The band was confirmed before these example candles. Price has not broken above it.');
const breakStep=scene(br,'Close above the band · wait started','Wait for a later touch and a close above 101.00 and above that candle’s open.',true,'Is the break candle its own retest?',['Yes','No, the retest must occur later'],1,'The close moved above 101.00 from below. The model starts a wait for a later candle.');
const waitStep=scene(wait,'Waiting for a later retest','The candle stayed above the band. A later touch and close are still needed.',true,'Did this candle touch the band?',['Yes','No'],1,'Its low was 101.50, above the band’s upper edge of 101.00.');
const paths={
 retest:[start,breakStep,waitStep,scene([101.8,102.2,100.6,101.9],'Long retest candidate','Review this rule match and the hypothetical preview. No order was placed.',false,'Which facts qualify the retest?',['The range touches the band and the close is above the band and open','A green candle alone'],0,'The low reached 100.60, and the close of 101.90 is above both 101.00 and the open of 101.80.')],
 reject:[start,scene([100.6,101.3,99.2,99.7],'Short rejection candidate','Review this rule match and the hypothetical preview. No order was placed.',false,'What happened at the band?',['A touch followed by a close below the band and open','A break above the band'],0,'The candle touched the band and closed at 99.70, below 100.00 and its open of 100.60.')],
 cancel:[start,breakStep,scene([102.0,102.2,99.1,99.5],'Wait cancelled','A new break is needed before another retest wait.',false,'Why did the wait end?',['The close fell below 100.00','The target was reached'],0,'The close of 99.50 is below the frozen band’s lower edge. The wait cancels.')],
 expire:[start,breakStep,waitStep,scene([101.8,102.4,101.4,102.1],'Waiting for a later retest','No touch yet. This example uses a two-bar wait limit.',true,'Has the wait exceeded two later bars?',['Yes','No'],1,'This is the second bar after the break. Expiry occurs when the age exceeds the limit.'),scene([102.1,102.5,101.2,102.2],'Retest wait expired','A new break is needed before another retest wait.',false,'Why did the wait end?',['The third later bar exceeds the two-bar example limit','The band was touched'],0,'The age is three bars. The example limit is two, so the wait expires. The draft default is 20 bars.')]
};
let step=0;
function draw(stages){
 const svg=$('chart');while(svg.children.length>2)svg.lastChild.remove();
 const y=p=>245-(p-98)*40;
 function add(tag,a,t){const n=document.createElementNS(ns,tag);Object.entries(a).forEach(([k,v])=>n.setAttribute(k,v));if(t!==undefined)n.textContent=t;svg.append(n);}
 for(let p=98;p<=103;p++){add('line',{x1:45,x2:465,y1:y(p),y2:y(p),stroke:'#34495c'});add('text',{x:38,y:y(p)+4,fill:'#c2d0dd','text-anchor':'end','font-size':13},String(p));}
 add('rect',{x:45,y:y(101),width:420,height:y(100)-y(101),fill:stages[step].active?'#ffda8b':'#469ad6','fill-opacity':.24,stroke:stages[step].active?'#ffda8b':'#469ad6','stroke-dasharray':'5 3'});
 for(let i=0;i<=step;i++){
  const [o,h,l,c]=stages[i].bar,x=83+i*80,col=c>=o?'#72d6b5':'#f49ba6';
  add('line',{x1:x,x2:x,y1:y(h),y2:y(l),stroke:col,'stroke-width':3});
  add('rect',{x:x-13,y:Math.min(y(o),y(c)),width:26,height:Math.max(2,Math.abs(y(o)-y(c))),fill:col,rx:2});
  add('text',{x,y:270,fill:'#c2d0dd','text-anchor':'middle','font-size':13},'Bar '+(i+1));
 }
 $('chart-desc').textContent='Closed fictional candles through bar '+(step+1)+'. The shaded range is 100 to 101. Exact prices follow the chart.';
}
function render(focus=false){
 const path=$('path').value,stages=paths[path],s=stages[step];
 $('assumption').textContent=path==='expire'?'This example uses a custom two-bar wait limit. The draft default is 20.':'The draft’s example wait limit is 20 bars. Each path is a separate illustration.';
 $('step-label').textContent='Closed candle '+(step+1)+' of '+stages.length;
 $('stage').textContent=s.now;draw(stages);
 $('ohlc').textContent='Current bar · '+['Open','High','Low','Close'].map((v,i)=>v+' '+s.bar[i].toFixed(2)).join(' · ');
 $('panel').replaceChildren();
 const preview=s.now.includes('candidate')?'Hypothetical close, stop and target if a usable distance exists. No order placed.':'No candidate preview on this bar.';
 for(const [k,v] of [['Now',s.now],['Which band',s.band+'\nPivot confirmed before this example'],['Next check',s.next],['Preview only',preview]]){
  const r=document.createElement('div'),a=document.createElement('dt'),b=document.createElement('dd');r.className='row';a.textContent=k;b.textContent=v;r.append(a,b);$('panel').append(r);
 }
 $('question').textContent=s.q;$('answers').replaceChildren();
 s.answers.forEach((v,i)=>{const label=document.createElement('label'),input=document.createElement('input');label.className='answer';input.type='radio';input.name='answer';input.value=i;label.append(input,document.createTextNode(' '+v));$('answers').append(label);});
 $('feedback').hidden=true;$('prev').disabled=step===0;$('next').disabled=step===stages.length-1;
 $('count').textContent=(step+1)+' / '+stages.length;if(focus)$('stage').focus();
}
$('path').addEventListener('change',()=>{step=0;render();});
$('prev').addEventListener('click',()=>{if(step>0){step--;render(true);}});
$('next').addEventListener('click',()=>{if(step<paths[$('path').value].length-1){step++;render(true);}});
$('check').addEventListener('click',()=>{const a=document.querySelector('input[name=answer]:checked'),s=paths[$('path').value][step];$('feedback').textContent=!a?'Choose an answer first.':(Number(a.value)===s.correct?'That matches the example. ':'Review the band and candle prices. ')+s.why;$('feedback').hidden=false;});
const reviewTasks=[
 'Identify the open, high, low and close of a displayed candle.',
 'Name the band and explain when its pivot became available.',
 'Explain why the break candle cannot be its own later retest.',
 'Identify why the waiting candle has no touch.',
 'Explain the cancellation or expiry example.',
 'Distinguish a candidate and hypothetical preview from a broker order.'
];
reviewTasks.forEach((task,i)=>{
 const fs=document.createElement('fieldset'),legend=document.createElement('legend'),sel=document.createElement('select');
 legend.textContent=task;sel.id='review-'+i;sel.setAttribute('aria-label',task);
 for(const value of ['Not observed','Independent','Needed help','Could not complete']){const option=document.createElement('option');option.textContent=value;sel.append(option);}
 fs.append(legend,sel);$('review-tasks').append(fs);
});
$('make-review').addEventListener('click',()=>{
 const lines=['QSS zone first-session review', 'Session: '+($('session-code').value||'Unlabeled')];
 reviewTasks.forEach((task,i)=>lines.push(task+' — '+$('review-'+i).value));
 lines.push('Notes: '+($('review-notes').value||'None recorded'));
 $('review-output').value=lines.join('\n');$('review-output').focus();$('review-output').select();
});
render();
</script>
</body></html>
```

### README_qss_zone_tutorial_comparison.md

```markdown
# QSS zone tutorial comparison

## Scope and evidence

This focused pass adds three public video transcripts to the earlier Jooviers Gems, AI Pathways, Michael Automates and other reviews. The aim is to find design and evaluation lessons for a first-time chart reader. The transcripts were retrieved on 2026-12-18 through the public YouTube caption provider. The first and third tracks were labeled manual English (United States). The backtester track was English auto-generated. Caption text can contain mistakes. The chart visuals, creator accounts and claimed results were not independently inspected.

These are examples, not an exhaustive survey of YouTube. None establishes that a model is profitable. The research did not run a strategy or incorporate third-party code.

## The Best Support and Resistance Trading Strategy

[Video and captions](https://www.youtube.com/watch?v=eeCEUA7wgkU)

Around 1:50–3:10 the presenter explains a level changing roles after a break and describes support and resistance as ranges. Around 3:06–4:00 the presenter separates finding an area, waiting for price to return and observing its reaction. Around 5:40–6:15 the presenter discusses volume as a possible clue when price breaks a level.

The useful design idea is the sequence. QSS can show the band, a completed break, a wait and a later retest in separate steps. A touch alone is insufficient under the current retest rule. A bar can also end the wait through cancellation or expiry. A novice should be able to name which event happened and which condition remains.

The presenter suggests that strong volume helps identify genuine breakouts. Volume alone cannot establish that a particular break will hold. Volume availability and meaning vary by instrument and feed. Adding a volume veto to the zone model would change the hypothesis and requires separate evaluation. The current zone proposal adds no such veto.

## How to Use TradingView’s Backtester

[Video and captions](https://www.youtube.com/watch?v=mrKMWI55OlI)

Around 2:08–4:25 the presenter discusses finer historical price detail and a case where entry and exit can occur within the same chart candle. Around 4:40–6:15 the discussion turns to commission, slippage and limit-fill assumptions. Around 5:45–6:25 the speakers clarify that a paper forward test still uses simulated execution. Near 7:50 the presenter suggests a minimum trade count.

The number of trades alone does not establish reliability. Results can depend on market conditions, correlated observations, selection among many variants and costs. TradingView documents that the emulator can use lower-timeframe data for historical detail and can fall back to assumptions where that data is unavailable. It also documents configurable slippage and commission. Record the precise settings and coverage before comparing results. A simulated fill cannot establish what a broker would have filled.

[TradingView strategy documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/) and [strategy properties](https://www.tradingview.com/support/solutions/43000628599-strategy-properties/) describe the platform assumptions. Any future evaluation needs explicit authorization and matching data, costs and event definitions.

## The Tradingview Indicator For Multi-Timeframe Scalping

[Video and captions](https://www.youtube.com/watch?v=cCtw_khom6c)

Around 1:30–3:30 the presenter configures a higher-timeframe candle display on a five-minute chart using a 30-minute source and a 20-candle range. Around 5:40–6:35 the presenter describes a moving-average condition, a range-filter signal and three directional higher-timeframe candles. Around 6:10–6:45 the presenter describes a stop and target sized to the latest five-minute candle's range.

The display makes the source interval visible. That is useful for QSS, where a four-hour band and a five-minute candle are different pieces of information. The QSS zone panel identifies the source interval and the pivot's confirmation time. A higher-timeframe candle can develop during a lower-timeframe candle, so the lesson must make clear which values are complete. The exact live behavior of the third-party indicator was not established by the transcript.

The presenter reports selected examples and includes a broker promotion. There is no independently verified net return, complete trade ledger or untouched evaluation period in this review. The three-indicator combination is a separate hypothesis. It has not been added to QSS.

[TradingView's higher-timeframe guidance](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) explains the timing implications of confirmed, offset requests. A source-code inspection alone cannot prove the behavior of the full indicator.

## What to change first

| Reader's question | Current proposed answer | Evidence still needed |
| --- | --- | --- |
| Which range is this? | The panel names the source interval, range and confirmation time. | Observe whether a new reader can find the same band when the chart hides a distant band. |
| Did price break or retest? | The panel separates a break, a later wait and a later qualifying touch. | Verify both directions and active-wait cases in the exact compiled revision. |
| Why is nothing happening? | The panel describes no touch, an unconfirmed close, cancellation or expiry. | Observe whether readers can explain a no-event case without prompting. |
| Did an order happen? | The preview is explicitly hypothetical and candidates are study events. | Ask the reader what evidence would establish a broker fill. |
| Does the model work? | Existing research is kept separate from the visual study. | A separately authorized, cost-aware evaluation on frozen rules and untouched data is needed. |

## Boundaries and next evidence

The new zone draft changes display wording and panel layout. A textual comparison preserved the prior decision and plot/alert blocks. Runtime equivalence and compilation remain unverified. The standalone lesson uses prewritten fictional examples and cannot inspect a live chart. Its facilitator form supports a small formative review of comprehension. It has not been used with participants.

Keep C2a as a separate study. Its higher-timeframe gap and volume logic differs from the zone-retest rule. Combining them changes the set of opportunities and requires a separately defined comparison. A future bot would also need independently specified order handling and operational controls before any use. No bot or broker integration was added here.

For a release decision, review the exact compiled source, chart readability on more than one screen, and first-time readers' unassisted explanations. Record missing cases and unresolved differences. A polished chart or a creator's selected winners cannot establish a profitable model.
```

## QSS Study Starter package · 2026-12-18

A local portable starter bundle brings the two First Session drafts, their guides and notes, selected research, and the execution contract into one folder. QSS_START_HERE.html starts with a fictional candle primer and directs readers to the Zone Retest lesson. C2a is a separate optional study. REVIEW_STATUS.md distinguishes the supplied historical training results from the unverified new revisions and lists the evidence still needed.

The 15-file ZIP was checked for archive integrity, exact file hashes and local HTML links. It is available locally as outputs/QSS_Study_Starter.zip. The ZIP itself was not added to the repository. The source files and guides were embedded in the preceding First Session handoff entries. TRADINGVIEW_AI_RESEARCH.md and EXECUTION_CONTRACT_DRAFT.md are existing repository documents. Save the following three blocks under their headings alongside the other files and compress the folder to reconstruct the starter package.

The new Pine revisions remain uncompiled and visually uninspected. The requested TradingView check is awaiting the user's response. No trading tests, replays, alerts, strategy runs or orders were initiated. Repository trading scripts remain unchanged.

### QSS_START_HERE.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>QSS Study Starter</title>
<style>
:root{color-scheme:dark;--bg:#101722;--card:#1b2839;--line:#53677b;--ink:#f4f7fa;--muted:#c4d2df;--accent:#9edcff;--gold:#ffdb89}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,sans-serif}main{max-width:920px;margin:auto;padding:24px 16px 50px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(2rem,5vw,3.2rem);line-height:1.12}h2{font-size:1.5rem;line-height:1.25}a{color:var(--accent)}a:focus-visible,summary:focus-visible{outline:3px solid var(--gold);outline-offset:3px}.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:16px 0}.note{border-left:4px solid var(--gold);background:#29271f;padding:12px 14px;border-radius:6px;margin:14px 0}.tag{font-size:.8rem;color:var(--accent);font-weight:700;text-transform:uppercase;letter-spacing:.08em}.muted,small{color:var(--muted)}.grid{display:grid;grid-template-columns:1.3fr 1fr;gap:16px;align-items:center}svg{width:100%;height:auto;background:#111c29;border-radius:9px;border:1px solid var(--line)}dl{margin:0}dt{font-weight:700}dd{margin:0 0 8px}summary{cursor:pointer;color:var(--accent);font-weight:650}li{margin-bottom:7px}code{overflow-wrap:anywhere}@media(max-width:680px){.grid{grid-template-columns:1fr}.card{padding:13px}}
</style>
</head>
<body><main>
<p class="tag">QSS study starter</p>
<h1>Start with the chart</h1>
<p class="muted">Extract the complete starter folder first, then open this page. Follow the Zone Retest path or explore the separate C2a study.</p>
<p class="note"><strong>Draft status.</strong> These exact Pine revisions still need TradingView compilation and visual review. The examples are fictional. No model here establishes a profitable trade or confirms a broker fill.</p>
<section class="card">
<p class="tag">Step 1 · Chart basics</p>
<h2>Read one five-minute candle</h2>
<p>Time moves across the chart and price moves vertically. A candle summarizes the first, highest, lowest and last prices in its interval.</p>
<div class="grid">
<svg viewBox="0 0 360 245" role="img" aria-labelledby="candle-title candle-desc">
<title id="candle-title">Fictional rising candle</title><desc id="candle-desc">The candle opens at 101, reaches 104, falls to 100 and closes at 103.</desc>
<g stroke="#3b5063"><path d="M46 30H330 M46 75H330 M46 120H330 M46 165H330 M46 210H330"/></g>
<g font-size="14" fill="#c4d2df" text-anchor="end"><text x="39" y="35">104</text><text x="39" y="80">103</text><text x="39" y="125">102</text><text x="39" y="170">101</text><text x="39" y="215">100</text></g>
<path d="M125 30V210" stroke="#72d6b5" stroke-width="4"/>
<rect x="105" y="75" width="40" height="90" rx="3" fill="#72d6b5"/>
<g stroke="#9edcff" stroke-width="1.5"><path d="M130 30H180 M145 75H180 M145 165H180 M130 210H180"/></g>
<g font-size="15" fill="#f4f7fa"><text x="188" y="35">High 104</text><text x="188" y="80">Close 103</text><text x="188" y="170">Open 101</text><text x="188" y="215">Low 100</text></g>
</svg>
<dl><dt>Body</dt><dd>Spans the open and close. This example closes above its open.</dd><dt>Wick</dt><dd>Reaches the high and low. It cannot tell you the order of all moves inside the candle.</dd></dl>
</div>
<details><summary>Quick check</summary><p>Which was highest? The high at 104. The close was 103.</p></details>
</section>
<section class="card">
<p class="tag">Step 2 · Zone Retest</p>
<h2>Follow a band through a break and later retest</h2>
<p>Open the <a href="qss_zone_first_session_guide.html">interactive Zone First Session guide</a>. Move one closed candle at a time. Try the rejection, cancellation and expiry examples too.</p>
<ol>
<li>Identify the price band and when its pivot became known.</li>
<li>Read the break, then the later wait and possible retest.</li>
<li>Explain the panel’s candidate and hypothetical preview. A candidate does not establish an order or fill.</li>
</ol>
<details><summary>Review the Pine draft</summary>
<p>Open <a href="qss_zone_first_session_draft.pine">Zone First Session source</a> in a text editor and read the <a href="README_qss_zone_first_session.md">design notes</a>. The guide uses prewritten examples. It cannot inspect your chart.</p>
</details>
</section>
<section class="card">
<p class="tag">Step 3 · Optional separate study</p>
<h2>Explore C2a</h2>
<p>C2a studies a higher-timeframe three-candle gap and volume. Its waiting state can refer to an older source than the latest check.</p>
<p>Open the <a href="qss_first_session_guide.html">C2a First Session guide</a>, then review the <a href="qss_fvg_first_session_draft.pine">C2a source</a> and <a href="README_qss_first_session.md">design notes</a>.</p>
</section>
<section class="card">
<p class="tag">When reviewing on TradingView</p>
<h2>Keep the study and your layout distinct</h2>
<ol>
<li>Check the symbol, feed, session and time zone. Select regular candles and a 5-minute chart for these examples.</li>
<li>Review the source before copying it. TradingView’s Add to chart action creates a temporary draft. Preserve your layout and check autosave before changing it.</li>
<li>Read the panel’s current state and source information. Record any mismatch or compiler message with the exact source revision.</li>
</ol>
<p>See <a href="https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/">TradingView’s script instructions</a> for the current editor workflow. Adding a script shares its source with TradingView.</p>
</section>
<section class="card">
<h2>For the project reviewer</h2>
<p>Read the <a href="REVIEW_STATUS.md">review status and evidence checklist</a>, then the <a href="README_qss_zone_tutorial_comparison.md">new tutorial comparison</a>. Broader research is in <a href="TRADINGVIEW_AI_RESEARCH.md">TradingView and AI research</a> and the <a href="README_jooviers_gems_five_video_review.md">Jooviers review</a>.</p>
<p class="muted">All included guides work locally. Research links open external pages when selected. The package contains indicators and documentation, with no broker connection.</p>
</section>
</main></body></html>
```

### REVIEW_STATUS.md

```markdown
# QSS study starter — review status

## Decision

The Zone First Session draft is the proposed starting point for the user's zone-retest foundation. C2a First Session is a separate optional study. Neither is a released, validated trading system. This bundle makes the exact files and their evidence easy to review.

The existing repository indicators and strategies remain unchanged. These two source revisions have not been compiled or displayed in TradingView. An earlier Zone Focus and C2a Guided revision appeared on a temporary regular-candle chart without visible compiler errors. That observation does not cover the included revisions.

## Evidence checklist

| Requirement | Evidence now | What remains |
| --- | --- | --- |
| First-time reader understands a candle | The start page supplies an annotated fictional candle and a quick check. | Observe an uncoached reader identify open, high, low, close and the limits of a wick. |
| Reader understands zone lifecycle | The zone guide has separate break, wait, retest, rejection, cancellation and expiry examples. The indicator proposes a First use panel. | Observe readers identify the band, source confirmation, next condition and why a wait ended. Record help needed and misunderstandings. |
| Readable chart | Nearby-band filtering and symbol-first markers are in the zone source. Earlier inspection found crowded labels and distant bands. | Compile the exact revision and inspect regular candles on more than one screen size. Check hidden bands, simultaneous waits and marker meanings. The six-ATR display setting has no measured optimum. |
| C2a state clarity | The panel distinguishes the latest source from the source of an active setup. The lesson includes a historical observation and fictional cases. | Compile and inspect this revision. Observe readers distinguish a waiting setup, a modeled fill and a broker record. |
| Rule and event fidelity | Zone decision and plot/alert blocks match the Zone View base as text. C2a changes were intended to preserve model logic. | With separate authorization, compare event times, directions and prices on identical data. Cover missing inputs, simultaneous events, cancellation and expiry. Text similarity cannot prove runtime parity. |
| Execution and risk | Previews show hypothetical levels. The execution contract records open questions. Earlier C2a source comparisons identified differences in bracket anchoring and same-bar handling. | Reconcile indicator, strategy and Python event ledgers under frozen assumptions, including gaps, cost, sizing, rejection and partial exits. Review reclaim mode separately. |
| Performance | Prior research describes historical experiments and their limits. Public tutorial claims do not establish the included drafts' performance. | Freeze rules, data, sessions and costs before authorized evaluation on untouched data. Report sample sizes, losses, drawdown, sensitivity, uncertainty and all tried variants. |
| Automation | The included indicators contain candidate alert conditions and no broker integration. | A future bot needs its own independently reviewed execution, monitoring, recovery and risk controls. No bot is included or enabled. |

## Earlier reported results

The user-supplied project summary described a 2024–2025 training comparison. It reported that none of 18 exact zone-draft variants was positive at the stated one-times or two-times cost assumptions. Its best ALL9 cell reported +0.014R gross and −0.181R net at two-times costs over 3,920 trades. An upgraded zone study reported +0.080R net at two-times costs for CORE5 over 360 trades, with three of five markets positive.

The same summary reported C2a at +0.165R net at two-times costs for CORE5 and 11.3 trades per month. These figures are historical reports from the supplied summary. The underlying ledgers and definitions were not independently reproduced here. They do not measure either First Session revision. The zone study is the proposed learning foundation because the user chose it. The prior report does not establish it as the stronger economic model.

## Review order

1. Read QSS_START_HERE.html and use the fictional guide. Record questions in the zone guide’s optional anonymous facilitator form.
2. Review the exact source and settings. Adding to a TradingView chart creates a temporary draft and shares the source with TradingView. Preserve the layout and restore any changed autosave setting.
3. Inspect the exact compiled revisions and record chart style, feed, interval, session, settings, screen size and observations. Record unobserved cases explicitly.
4. Plan any event comparison and performance evaluation separately. These can require additional authorization. The current work did not run a strategy, backtest, replay, alert or order.
5. Revise wording or behavior based on evidence. A readable panel alone does not establish comprehension, execution quality or net profitability.

## Source identity

- Zone source Git blob 7d90fbf900aa3dea6e576e20d77863761a318c43, SHA-256 bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18.
- C2a source Git blob 373f79956d1e293ff99164aaed051db1a132d8a7, SHA-256 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e.
- FILES.sha256 lists the included file hashes. Research reports describe their own dates and assumptions. Older reports may refer to other files in the project repository. Historical findings do not validate the included revisions.

## Reference documents

- README_qss_zone_first_session.md and README_qss_first_session.md explain the exact drafts.
- README_qss_zone_tutorial_comparison.md, README_jooviers_gems_five_video_review.md and TRADINGVIEW_AI_RESEARCH.md document selected tutorial reviews. Coverage is curated and creator returns are unverified.
- README_qss_novice_research.md and README_qss_public_model_comparison.md document other design evidence.
- EXECUTION_CONTRACT_DRAFT.md contains a proposed C2a comparison contract and outstanding conflicts. It remains a draft.

[TradingView’s script instructions](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/) explain temporary drafts and saving to a personal library.
```

### FILES.sha256

```text
9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
670d440aca30c414a05f2d6d583dab52c492f2b5e93cd3d0c5be4dcd5aa952f2  QSS_START_HERE.html
32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
dd9d5d87ecb45940282fd1a1aa2e480ccd41a89f6325496a9a93d3ca22b4cdaa  README_qss_zone_first_session.md
3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
5e1e554d897c89d93ba17e4fc43127306926b52066e38aa1cbde57f8b4cba9eb  REVIEW_STATUS.md
4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18  qss_zone_first_session_draft.pine
c93663ad2e58ddc3367a799c0fb4ec354615667fddd775065db760ab585fca68  qss_zone_first_session_guide.html
```
