# QSS Algo — Current Progress

Earlier embedded recovery payloads are preserved in the [pinned historical PROGRESS.md](https://github.com/jshields55/qss-indicators/blob/9f588168360521512f77654d59c36bb371d51820/PROGRESS.md). Before using an older recovery recipe, restore both historical documents into a separate folder and run that recipe there. Recent payloads remain below.

~~~sh
mkdir qss_history_9f58816
git show 9f588168360521512f77654d59c36bb371d51820:HANDOFF.md > qss_history_9f58816/HANDOFF.md
git show 9f588168360521512f77654d59c36bb371d51820:PROGRESS.md > qss_history_9f58816/PROGRESS.md
~~~


**Repo:** [jshields55/qss-indicators](https://github.com/jshields55/qss-indicators)  
**Local workspace noted in prior sessions:** `/Users/jayshields/qss-algo`  
**Updated:** 2026-12-19

> For chat-to-chat continuity, update this short file and [HANDOFF.md](HANDOFF.md) when meaningful work is committed. The full former progress log is preserved in [PROGRESS_ARCHIVE.md](PROGRESS_ARCHIVE.md). Curated research, caveats, and release gates are in [TRADINGVIEW_AI_RESEARCH.md](TRADINGVIEW_AI_RESEARCH.md).

## December 19 — Approve Contract v1 (1A + 2a + TV OHLC Path + Passive Limit Only)

- User approved freezing the v1 parity contract in [EXECUTION_CONTRACT_DRAFT.md](EXECUTION_CONTRACT_DRAFT.md): **1A** (entry fill takes precedence over same-bar invalidation; overlap flagged `"intrabar order assumed"`), **2a** (planned limit/stop/targets/`1R` fixed at arm time; actual fill-to-stop distance disclosed on modeled fills), **TV OHLC path** (`open -> nearer extreme -> farther extreme -> close`, exact ties flagged `"equal-distance tie"` and resolved conservatively SL-first), and **Passive Limit Only** (`5m Reclaim Confirm` excluded from v1 parity).
- Updated [qss_fvg.pine](qss_fvg.pine) (aligned 1A precedence, fixed 2a planned brackets, 3-segment TV OHLC fill/open path, `"Plan vs actual fill-to-SL"` risk disclosure, experimental reclaim badge), [qss_fvg_strategy.pine](qss_fvg_strategy.pine) (Contract v1 header tag, Plan vs Fill ATR risk disclosure, `ambig_note` overlap/tie reporting), and [m5_mtf_c2a_lab.py](m5_mtf_c2a_lab.py) (added `--contract {v1,legacy}`, default `v1` writing separate `m5_mtf_c2a_v1_results.csv` / `m5_mtf_c2a_v1_per_market_results.csv` without overwriting legacy CSVs).
- Passed 5 synthetic unit assertions for TV OHLC path, equal-distance ties, fill-bar exit order, and 2a gap-improved R calculation.
- Ran `m5_mtf_c2a_lab.py --contract v1` strictly on `2024–2025` **TRAIN ONLY** (`2026` untouched): `P1H_5m_passive_TP2.5` scored `ALL9 n=2,334` (`10.81/mo`, `68.2%` fill, `33.20%` WR, `+0.1352R` net `1x` / `+0.0876R` net `2x`, `7/9` mkts `>0`) and `CORE5 n=1,369` (`11.41/mo`, `67.7%` fill, `35.43%` WR, `+0.2196R` net `1x` / `+0.1757R` net `2x`, `5/5` mkts `>0`).
- TradingView compile, dashboard fit & replay note (`0b321d2`, Dec 19–20): user confirmed both scripts compiled with zero errors, the 12-row dashboard fits cleanly, and `1h` Bar Replay worked during trial-and-error (no formal 8-case written log recorded). Side-by-side `qss_fvg_strategy.pine` Strategy Tester comparison is **deferred/skipped** by user (running indicator only). Remaining practical checks are live alerts, broker sizing verification, and optional novice/forward testing (Gate 4–5).

## December 19 — v45 first-chart guide

V45 adds a short Now, Find and Watch guide with last-closed-candle prices and separate C2a source and plan lines. Both views rendered in a temporary TradingView check. The temporary study was removed and autosave restored. Eight v45 structural checks passed. No actual novice sessions or new performance tests were completed. The v44 study kit remains pinned to v44. See HANDOFF.md for the v45 review, pilot worksheet and recovery.

## December 19 — v44 candle guide and first-use study

V44 adds a last-closed-candle guide, a configurable C2a source timeframe and price drawing alignment options. The default remains 1h. TradingView compiled the draft and displayed both studies. The small dot was difficult to distinguish, and an existing indicator panel overlapped the QSS panel. Temporary chart objects were removed and autosave restored. Eight source tests, ten field-study tests and a simulated recorder check passed. No real beginner sessions or new performance results were collected. See HANDOFF.md for the review, v44 study kit recovery and next steps.

## December 19 — v43 first-use study and quick start

The v43 study kit adds live first-exposure balancing by chart experience, separates historical matches and near misses, and records coverage and missing trials. A first-chart guide explains the basics for new readers. Ten Python tests and a simulated recorder check passed from the extracted ZIP. No genuine reader sessions or new financial results were collected. See HANDOFF.md for the guide, recovery package and remaining work.

## December 19 — v43 near-miss review and practice

V43 adds selected historical near misses to the Zone and C2a learning views, with the failed rule and supporting prices. TradingView compiled and displayed both views on a temporary five-minute chart. The temporary study was removed and autosave restored. Eleven local source and example checks and six offline practice data checks passed. The practice page could not be visually checked because browser policy blocked local-file access. No new performance or uncoached-reader result was collected. See HANDOFF.md for recovery files and next steps.

## December 19 — broader model research and v42 review

The v42 draft adds optional historical Zone and C2a example review without changing the signal transitions. TradingView compiled and displayed both on a temporary five-minute chart; the draft was removed and autosave restored. Ten local source and display checks passed. The broader research compares documented models and published studies without treating their results as QSS profitability. A v42 field-study kit passed synthetic checks and can be packaged with the recovery files. No genuine reader screens, new performance evaluation or uncoached reader study were collected. See HANDOFF.md for the report, limits and recovery package.

## December 19 — beginner evidence and research access

Agent-reach is installed and requested alongside Exa. Its YouTube channel could not resolve YouTube and reported a temporary pause. Exa supplied public text excerpts. A 12-step fictional practice and an uncoached v41 field-study kit are ready. Local checks passed and Chrome displayed the practice and recorder setup. No genuine reader results or new performance tests were collected. The Pine draft is unchanged. See HANDOFF.md for the review, limits and recovery package.

## December 19 — Exa research and v41 risk lesson

Exa is the current research connector. Three tutorial transcripts and official documentation informed the review. V41 adds a price-distance and R explanation to the expanded view without changing signals. TradingView compiled it and showed the C2a risk row on a regular five-minute chart. Zone was idle. The temporary draft was removed and autosave restored. Four local tests passed. No strategy, replay or orders were run. Reader comprehension and profitability remain unverified. See HANDOFF.md for the review and recovery package.

## December 19 — C2a model lineage and holdout exposure

The local legacy 2026 holdout report includes an older 1h C2a result. The current v40 model checks five-minute state transitions, so the older result does not validate it. Treat 2026 as exposed for future selection. The two result CSVs are local snapshots outside the legacy source commit. A hash-pinned audit reconciled the legacy pooled and nine-market counts and rounded means. Five self-tests passed. No new price files, strategy runs or TradingView actions were used. HANDOFF.md contains the review and recovery package.

## December 19 — v40 chart clarity and reader study

V40 compiled in TradingView and both views displayed on a closed-market five-minute FXCM S&P 500 Index chart. The header was clear, the Zone label readable and the Last closed tag separate. C2a showed a waiting setup with no modeled fill. Temporary studies were removed and autosave restored. A v40 reader-study kit passed seven Python tests and simulated recorder checks. It contains no real captures or reader results. Smaller screens, live transitions, same-feed reconciliation and untouched cost-aware validation remain open. Recovery is in HANDOFF.md.

## December 19 — v38 learning edition

V38 reduces the Inputs screen from 59 controls to three and adds a six-lesson fictional walkthrough. V38 compiled and displayed in TradingView. V39 and v40 addressed the header and label overlap. The signal model sections remain unchanged. Real-reader testing, matching-feed reconciliation and untouched cost-aware evaluation remain open. Recovery is in HANDOFF.md.

## December 19 — v37 panel placement and first-use kit

V37 defaults the QSS panel to bottom left. On the inspected chart this separated it from the existing Zone Ref panel. It covered some lower-price lines, so the corner remains adjustable. Zone and C2a loaded in the temporary chart check. Autosave was restored and the temporary study removed. Four source tests, seven study tests and simulated recorder and ZIP checks passed. Real reader results, open modeled positions and matching-feed cost-aware validation remain open. See HANDOFF.md for recovery.

## December 19 — v36 source prices and first-use kit

V36 shows the three C2a source price ranges in compact Find when available. It keeps prices visible through chart-pane changes. Six source tests, seven study tests, simulated recorder checks and extracted ZIP checks passed. The temporary TradingView check showed C2a waiting and Zone idle. The existing Zone Ref panel overlapped the Zone panel. Autosave was restored. Genuine reader results, an open modeled position and matching-feed cost-aware validation remain open. See HANDOFF.md for the kit recovery recipe.

## December 19 — v34 first-use field study

Added a local field-study kit and research note for the current v34 draft. Seven Python tests and a Node simulated-document check passed with synthetic fixtures. The browser's file URL policy blocked a local visual check. No genuine screens or reader results have been collected. The next step is to obtain checked real screens and record fresh-reader answers without coaching. See HANDOFF.md for the recovery recipe and limits.

## December 19 — v34 C2a plan comparison

The v34 display records original C2a prices and compares them with the modeled fill-based levels. Eight local tests passed. In the pinned 2024–2025 training ledger, 199 of 1,965 resolved causal trades had different raw entry and target prices, and 21 had a different stop. These are model observations.

v33 and v34 compiled and displayed both views in temporary TradingView checks. v34 showed a waiting C2a setup and a waiting Zone state. The post-fill comparison remains unverified on a chart. The temporary studies were removed and autosave restored. See HANDOFF.md for recovery, the decision brief and next verification.

## December 19 — v33 Zone observation draft

Added a display-only explanation of the last closed candle against the selected Zone band. Nine local tests passed. A restricted model audit covered 132,484 selected idle or waiting states on 2024–2025 XAUUSD training data. TradingView compilation, real-reader testing and profitability remain unverified. See HANDOFF.md for recovery and limits.

## December 19 — v32 source conformance and design evidence

Seven source areas and 24 defaults match pinned v8. Restricted synthetic and 2024–2025 XAUUSD training results match the earlier baselines. Five local tests passed. This does not verify TradingView compilation, feed parity, fills or profitability. HANDOFF.md contains the design research, next checks and recoverable files.

## December 19 — first-chart walkthrough and v32 clarity

Added a six-case beginner walkthrough and a local v32 display revision that explains the previous-close crossing rule. Nine simulated walkthrough tests and five v32 source tests passed. v32 has not been compiled in TradingView. The walkthrough has no real-reader or real-browser validation. Corrected the v31 chart ID to FX:SPX500 with FXCM in the chart header. See HANDOFF.md for the research addendum, recovery and remaining checks.

## December 19 — v31 TradingView inspection completed

The exact v31 draft rendered both Zone and C2a on one regular five-minute chart. No compiler error was visible, although the console showed “Compiling...” without a separate success message. The temporary study was removed, original visibility and autosave restored, and the editor cleared. No scripts were saved or published, no alerts, replay, strategy runs or orders. The report in HANDOFF.md records the observations and limits. Genuine paired screens, reader results, matching-feed parity and untouched cost-aware evaluation remain outstanding.

## December 19 — paired beginner study kit

Prepared the v30/v31 paired-study tool and local recorder. The extracted kit passed 11 comparison tests, a complete CLI test using synthetic screens, and simulated recorder checks. The browser blocked opening the local file, so real rendering remains unverified. No genuine matched screens or participant results exist. v31 has not been compiled in TradingView. See HANDOFF.md for recovery and next actions.

## December 19 — quality research and compact v31 experiment

Reviewed seven additional caption tracks and published strategy rules. The report identifies beginner-state explanations, realistic testing and matched evidence as the priorities. Existing lab comparisons include a long-only random control close to the selected 4h swing result. These are retrospective results. No new backtest was run.

The local v31 display-only draft and fictional interactive preview passed source and simulated-control checks. v31 has not been compiled in TradingView. Fresh-reader testing and matching-feed and untouched cost-aware validation remain open. HANDOFF.md contains the recovery recipe and details.

## December 19 — v30 TradingView inspection

The approved exact v30 draft loaded with no visible compilation error. Zone and C2a both displayed their Wait states on a regular five-minute FX:SPX500 chart. The temporary study was removed, the editor reset and closed, and the original chart and autosave restored. No saves, publications, alerts, replay, strategy runs or orders occurred. The report and recovery recipe are in HANDOFF.md. One visual check does not establish beginner comprehension, historical parity or profitability.

## December 19 — v29 and v30 beginner comparison

Prepared an offline, between-reader study protocol and scoring tool for the exact drafts. It records first-trial results separately, tracks experience and excludes assisted, drifted, unclear or disputed trials from success. Eight tests passed using generated fixtures. There are no real reader results or new TradingView checks. The protocol and recoverable files are in HANDOFF.md.

## December 19 — strict C2a trace review

Added a local evidence review that flags missing directional cases, unreviewed time gaps, discontinuous states and stale file identities. A synthetic long-only sample passed the earlier broad-category check and was correctly incomplete under the new review. Nine new tests and seven existing tests passed. A limited review result does not establish chart parity or returns. The diagnostic and v30 candidate remain distinct. No new TradingView actions or Pine changes occurred. The guide, report and recoverable files are in HANDOFF.md.

## December 19 — broader research and v30 decision draft

Reviewed eight public caption tracks and independent research. The review identifies first-time comprehension, matching-feed event parity and untouched cost-aware evaluation as the main remaining gaps. The local v30 draft adds a Wait, Review or Pause prefix to the existing Now row without changing the signal engines. Seven source checks passed and reversing the edits reproduces v29. The draft is uncompiled in TradingView and has no real beginner test. The report and recoverable files are in HANDOFF.md. No orders, alerts, replay or strategy runs were initiated.

## December 19 — v29 TradingView check and recovery study

The approved exact v29 draft added to TradingView with no visible compilation error. Zone hidden-band recovery and C2a source-price guidance were inspected on temporary regular five-minute charts. The original chart, Zone Ref visibility and autosave were restored. No script was saved or published, and no alerts, replay, strategy runs or orders were initiated.

The local focused recovery study kit passed nine Python tests and simulated UI checks. Its files and recovery recipe are embedded in HANDOFF.md. No real beginner sessions or chart captures were collected. Comprehension, full historical equivalence and profitability remain unverified. Next, prepare stable screens and private answer keys for a voluntary first-reader study. Further TradingView activity requires authorization for the specific action. Matching-feed and untouched cost-aware evaluation remain open.

## December 19 — v29 display recovery candidate

Prepared a local display-only draft. Zone identifies the nearby filter and its setting, while C2a points to source prices in full evidence. Source rules remain frozen. The earlier nine-market Zone proxy was reproduced twice. Its 119,406 out-of-range selections included 3,202 selected-wait bars and 16 selected-candidate bars.

Seven source and scenario tests, four historical checks and nine earlier model tests passed from the extracted kit. The v29 draft has not been shared with or compiled in TradingView. Actual display, small-pane fit and beginner comprehension remain unverified. The next check requires approval for this exact draft. Matching-feed reconciliation and untouched cost-aware evaluation remain open.

## December 19 — first-chart course and quality review

Created a standalone 16-lesson course with historical local reconstructions, fictional risk examples, optional clues, feedback and local response export. The kit contains its pinned source, builder, tests, unchanged v28 Pine draft and field-study tools. Seven course tests, six v28 source tests, seven synthetic field-study tests and both simulated-document checks passed after extraction.

The browser blocked the local file URL, so rendering remains unverified. Guided scores do not establish independent learning or trading performance. No new Pine draft was shared with TradingView. Next, observe fresh readers on genuine v28 screens. Matching-feed event parity and untouched cost-aware evaluation remain open.

## December 19 — v28 chart identity and first-use study

The exact v28 draft compiled in TradingView. Both Start here headers showed the chart symbol, five-minute interval and source intervals on one regular SPX500 chart. C2a displayed a waiting setup. The existing Zone Ref panel overlapped the temporary QSS panel. The temporary draft was removed and autosave restored. Nothing was saved or published, and no alerts, replay, strategy runs or orders were created.

Six source tests, seven synthetic field-study tests and the mock-document interaction check passed. The recoverable kit and protocol are in HANDOFF.md. Small-pane fit, long symbols, paused states, actual novice comprehension, matching-feed event parity and untouched cost-aware performance remain unverified. Next, observe fresh readers using genuine v28 screens and record first responses and critical errors.

## December 19 — manual C2a trace worksheet

A local worksheet and comparator provide a way to record consecutive closed-candle Data Window values when chart export is unavailable. Seven synthetic Python tests and in-memory worksheet handler checks passed. The standalone prior-model test was skipped and browser rendering was not verified.

No new chart observations or Pine changes were made. Manual state comparison, separate source parity, untouched cost-aware evaluation and uncoached novice testing remain open. The kit is recoverable from HANDOFF.md.

## December 19 — teaching review and volume-clock experiment

Six new auto-captioned lessons and TradingView documentation informed the review. A frozen four-variant 2024–2025 bid-data comparison found no support for adding the same-UTC-hour volume gate. On common hours ALL9 rolling was −0.0623R per trade at 2× fixed costs across 1,731 resolved trades. Same-hour was −0.0958R across 1,160. The daily paired difference interval spans zero. CORE5 results also weakened. The study is exploratory and does not establish future returns.

The local original source and state matched the pinned models. A separate verifier checked all 132 summary rows, counts and the daily bootstrap. No Pine rules changed. The next priorities remain uncoached first-use testing, matching-feed TradingView event reconciliation and untouched cost-aware evaluation. Recovery is in HANDOFF.md.

## December 19 — v27 close-event candidate

The v27 adds a current-close explanation when C2a returns to idle after a model stop, target, expiration, invalidation or same-candle fill and stop. Five local source checks passed and the engines are unchanged. The existing causal ledger contained 820 expirations, 133 invalidations, 1,369 modeled stops and 596 targets. Sixteen stops were on the fill candle. Three inventory tests and an independent count passed. The exact v27 compiled in TradingView and the Zone idle and C2a waiting displays were inspected on a temporary five-minute chart. The new terminal messages did not appear in that snapshot. The original layout and autosave were restored. Reader comprehension, terminal-event display and live behavior remain unverified. Recovery is in HANDOFF.md.

## December 19 — v26 reader clarity candidate

The v26 adds a loss-can-exceed-budget warning to active C2a risk rows, including size withheld. It clarifies Zone rule matches and C2a waiting and modeled-open states. Five source checks passed with unchanged event engines and requests. TradingView compiled v26 and showed the Zone idle and C2a waiting displays, including the size-withheld warning. The original chart and autosave were restored. Other active branches and novice comprehension remain unverified. The v25 field study is a separate baseline. Recovery is in HANDOFF.md.

## December 19 — v25 first-use field study kit

Added a local facilitator worksheet and scoring protocol for actual v25 screens. It records first answers, assistance, skipped cases and chart drift. The worksheet checks a prepared reference pack and supports private exports. Independent reviewers score the answers.

Seven Python tests and a mock-document interaction check passed. Safari rendered the page and checked a synthetic pack. No novice sessions or trading results were collected. The Pine draft and signal rules remain unchanged. The protocol, worksheet and checks are recoverable from HANDOFF.md.

## December 19 — v25 chart setup review completed

The exact v25 compiled in TradingView. Five-minute Candles showed Zone and C2a guidance. The 15-minute, Heikin Ashi and invalid C2a source-interval checks showed their pause messages. C2a marks and setup drawings were absent in the inspected paused views. The original Zone Ref display, chart and autosave were restored. Nothing was saved or published, and no alerts, replay, strategies or orders were run.

The guide now asks readers to verify Candles manually. Signal rules remain unchanged. Live candles, small panes, both themes, novice comprehension, matching-feed parity and untouched cost-aware results remain unverified. The review, guide, drafts and checks are recoverable from HANDOFF.md.

## December 19 — VWAP execution review and risk practice

A frozen five-minute VWAP proxy on explored 2024–2025 CFD bid data was negative after 1× and 2× illustrative costs across NAS100, SPX500 and US30. A second implementation checked 5,916 daily rows and a separate calculation checked 18 paired intervals. This is an exploratory proxy and does not establish profitability or reproduce the published one-minute ETF model.

The offline risk and fill exercise covers fictional sizing, costs and gaps. Local checks passed. No novice study or broker execution was verified. Keep Zone and C2a unchanged. Prioritize fresh-reader testing, remaining chart states, matching-feed event checks and untouched cost-aware evaluation. The detailed report and recovery are in HANDOFF.md.

## December 19 — v24 TradingView display review completed

The exact v24 compiled on FX:SPX500 five-minute Candles. Zone idle hid the empty Example row and restored it when the setting was off. C2a waiting retained Example and Risk check. Full evidence and manual panel positioning worked. Top left overlapped the title and legend. Both headers still gave the general Candles instruction on Candles.

The original Zone Ref and autosave were restored and the temporary draft discarded. No save, publication, alerts, replay, strategy runs or orders. C2a idle, state transitions, paused views, small panes and live candles remain unverified. Next prioritize uncoached novice comprehension and targeted runtime checks. Matching-feed and untouched cost-aware evaluation remain separate. The full review and recovery are in HANDOFF.md.

## December 19 — v24 compact idle draft

The local v24 draft hides empty plan rows in idle Start here views, retaining the state, reference and next check. Active and full-evidence views retain the plan and risk information. The panel can be moved manually. Five local checks passed. At drafting, v24 was uncompiled. The subsequent approved check is recorded above. SHA-256 d958bd0228c6fc60f5ae97a360af411b7af3d32dee14feecd7c8f0737f6981e4.

The separate v22 guided practice passed a Safari functional walkthrough including hint, skip and summary. This supplies no novice-comprehension evidence. Next check v24 display transitions and overlap, then run the uncoached study with fresh readers. The full review and recovery recipe are in HANDOFF.md.

## December 19 — v23 TradingView display review completed

The exact v23 draft compiled and was added temporarily on a closed-market FX:SPX500 five-minute chart. Zone and C2a showed the Candles instruction on Line and the off-screen warning after scrolling left. The Zone lesson label appeared in view and was withheld off screen. The prompt is guidance and remains on Candles. The temporary draft was removed, original Zone and Candles restored, and autosave re-enabled. No script was saved or published and no alerts, replay, strategies or orders were run. A forming candle, performance, signal parity and novice comprehension remain unverified. See HANDOFF.md for the full review and recovery.

## December 19 — v23 visible candle draft

The local v23 draft adds a Candles prompt and a time-range warning when the last closed candle is outside the visible chart range. Four source and example checks passed. The subsequent TradingView compile and display review is recorded above. Scroll and zoom can trigger recalculation, and performance remains unmeasured. Engine rules remain unchanged. Recovery and test instructions are in HANDOFF.md.

## December 19 — v22 guided chart learning

Added an offline practice with four guided and four fresh fictional examples. It records hints and first choices, with a local download. Mock interaction and example checks passed. Real readers, browser accessibility and TradingView rendering remain unverified. The uncoached v20 comparison remains separate. No signal rules changed. The research and recovery instructions are in HANDOFF.md.

## December 19 — v20 first-use comparison and v21 model research

The offline first-use comparison now tests the candle pointer and wording against a matched baseline using eight reconstructed cases. The local study and scoring checks passed. No participants or live chart checks have been completed.

A frozen five-minute trend-breakout proxy on explored 2024–2025 CFD data returned +21.14R on NAS100, −4.14R on SPX500 and +1.49R on US30 at 2× assumed costs. The NAS100 fixed-stop exit returned +22.09R. Independent checks matched 6,452 deterministic trades and 100 randomized trials per market. Results remain exploratory and are concentrated in a small number of winners. No rule was added to Zone or C2a. The full study, protocol, results and recovery instructions are in HANDOFF.md.

## December 19 — v18 compiler check and v19 correction

TradingView returned CE10295 for the approved v18 draft. The last-closed-candle label could not be inspected. The temporary entry and editor draft were removed and layout autosave was restored. No scripts were saved or published and no alerts, replay, strategies or orders were run.

v19 moves the C2a panel and candle-label lifecycle into functions. Four local structural checks passed. The revised draft is uncompiled and awaits approval for its own temporary chart check. The recovery recipe and full details are in HANDOFF.md.

## December 19 — v18 last-closed-candle lesson

The local v18 draft adds a removable last-closed-candle pointer and body explanation to Start here. Full Start here shows all four prices. Five source tests and the offline lesson control test passed, and the kit rebuilt the Pine source exactly. The later v18 TradingView check returned CE10295. v17 remains the last chart-checked draft.

A separate frozen first/last-half-hour comparison on three US index CFD bid feeds found −2.68 bps per eligible session at assumed 2× costs across 1,419 instrument-sessions. The independent ledger check passed. The data are previously examined training data and the costs are illustrative. No momentum filter was added to Zone or C2a. The full report and recovery recipe are in HANDOFF.md.

## December 19 — v17 closed-price location

The compact guide now relates the last closed price to the selected Zone band or active C2a entry. Full C2a evidence adds the three source candle opens. Signal and risk calculations remain unchanged.

The exact v17 draft compiled and displayed on a regular five-minute FXCM:SPX500 chart. Zone showed an inside-band close and no current candidate. C2a showed a waiting setup with the last close above the planned entry. The temporary study was removed, the editor discarded, the original reference restored and autosave restored.

Six source checks, four preview checks and the practice feedback test passed. The kit also includes an uncoached first-use page, a separate facilitator guide and a scoring tool. Their synthetic tests passed and the kit rebuilt exactly. The targeted source review and recovery instructions are in HANDOFF.md. Fresh-reader comprehension, wider runtime parity and live performance remain unverified.

## December 19 — C2a source comparison

The local checker reconstructs the default hourly source detector and compares it with the existing five-minute trace. Complete five-minute OHLC groups are also checked against native hourly OHLC. The source kit and recovery instructions are in HANDOFF.md.

Seven new synthetic tests and six trace tests passed. A 2024–2025 local comparison matched 5,054 signals across 113,280 source changes on nine markets with zero differences. The report reproduced byte for byte. Both models used the same aggregated bid data.

Matching TradingView exports remain unavailable. Runtime agreement and profitability remain unverified. No new source was shared with TradingView. The v16 chart check remains separately pending.

## December 19 — v16 compact Start here

The local v16 draft proposes compact default panels for Zone and C2a, with full evidence available in settings. C2a keeps volume and risk information visible. The trading rules and risk arithmetic remain unchanged.

A targeted review of four tutorials and supporting research informed the design. Four Pine-source tests, three preview tests and the in-memory preview control test passed. The browser could not open the local preview because of its URL policy. TradingView compilation, small-pane fit and reader comprehension remain unverified. No orders or profitability tests were run.

The next step is a separately approved temporary v16 chart check, followed by observation of fresh readers. See HANDOFF.md for the recoverable source kit and research notes.

## December 19 — v15 risk readiness

A local C2a Start here draft now explains the configured USD budget and why size is withheld. When the existing model produces a size, the row shows modeled units, estimated stop plus costs and the cost assumption. Trading rules and risk arithmetic are unchanged.

Five local tests passed, including 400 deterministic sizing cases checked against a decimal reference. The expression harness is limited. v15 has not been compiled or inspected in TradingView. The next checks are a separately approved temporary compile and chart inspection, then fresh-reader testing. No real orders or profitability claims are involved. See HANDOFF.md for the recoverable source kit.

## December 19 — v14 first-use study

An offline study now presents eight historical Zone and C2a cases, two case orders, open responses and a local response download. A separate facilitator key and private scoring helper support independent reviews and adjudication. The guide and indicator rules remain unchanged.

The independent training-data check, deterministic rebuild, simulated form flows and synthetic scoring tests passed. Safari displayed the local study and completion flow. The visual check prompted a latest-candle marker and a note when a band extends beyond the chart view. No real participant results exist. Live chart navigation, small panes and missing volume on TradingView still need separate checks.

The local design comparison covers Supertrend, anchored VWAP, VWAP and TradingView strategy assumptions, with source links and limits. The next step is to observe fresh readers, record help and critical misunderstandings, and revise only where evidence warrants it. See HANDOFF.md for the recoverable study kit.

## December 19 — v14 volume evidence and chart check

The C2a Start here guide now displays the source and optional prior volume ratios, threshold and rule result. It retains the source evidence for an active setup. No signal or trade rules changed. Five local tests passed and the review kit rebuilt byte for byte.

The first TradingView compile found a Zone formatter defined after its first use. The corrected v14 compiled and displayed on the existing FXCM:SPX500 regular 5-minute chart. The C2a panel showed source 3.65×, prior 3.34× and a met 1.50× threshold for one waiting setup. The temporary study and draft were removed, the original Zone reference restored and autosave returned to on. No saves, publication, alerts, replay, strategy runs or orders were made.

Small-screen behavior, missing volume on a live chart and beginner comprehension remain unverified. The next step is a beginner reading test covering the source close, volume ratios and the difference between a passed check and a complete setup. See HANDOFF.md for the recoverable files.

## December 19 — v13 historical guided practice

A combined local walkthrough now pairs selected Zone and C2a examples with reconstructed v13 guide rows. It advances one closed candle at a time or to the next state change, includes a price table and offers explanations on request. The cases cover five Zone states and five C2a outcomes. These selected examples are teaching material and do not estimate performance.

All 453 displayed candles matched the 2024–2025 training file. The source timing and state checks passed. The two earlier lesson verifiers passed again. The extracted review kit rebuilt byte for byte and its control tests passed in a document simulation. No TradingView chart was opened for this work. Visual layout, v13 compilation and novice comprehension remain unverified. No Pine or model rules changed. See the handoff recovery section for the files.

## December 19 — chart context and ADX findings

TradingView's Volume Profiles 101 explains how visible-range volume changes with zoom. Its calculation guide identifies tick volume for forex and indices. The ADX tutorial separates strength from direction. CME's futures example shows why tick size and contract size are needed for cash risk. Source links and detail are in the local QSS_ADX_and_Chart_Context_Findings.md report.

On 2024–2025 training data, a single hourly ADX(14,14) gate required at least 25 and a rise from the previous completed hour. ALL9 fell from 1,965 to 784 resolved trades and net 2× moved from −0.0379R to −0.0501R. CORE5 fell from 1,127 to 446 and +0.0494R to +0.0419R. Both paired intervals span zero. Keep ADX and volume profile out of mandatory rules. The study is exploratory and uses fixed costs and UTC bins. Baseline and weighted totals matched. No 2026 prices were decoded.

## December 19 — v13 source prices

Recover the v12 source using the earlier v12 instructions and the v6 expression helper from the v12 bundle. Restore the v13 builder, tests and notes below, then run the builder against v12. The resulting v13 SHA-256 is `3f7a24cb49975fe78d4aa00231469acdd0fcd4efb5fd8f96df8b98565d47b241`. The extracted review kit passed its local rebuild and tests. TradingView and beginner testing remain unverified.

~~~python
import base64, hashlib, json, lzma
from pathlib import Path
s = Path("PROGRESS.md").read_text().rsplit("<!-- QSS-SOURCE-PRICES-V13 -->", 1)[1].split(chr(96)*8)[1].removeprefix("base85")
data = lzma.decompress(base64.b85decode("".join(s.splitlines())))
assert hashlib.sha256(data).hexdigest() == "ca7f8c0a8595e24aada3f8a2c458334677ac6c584390cf29c067ae67ddb0ee0c"
for name, text in json.loads(data).items():
    assert Path(name).name == name
    path = Path(name)
    if path.exists():
        assert path.read_text() == text
    else:
        with path.open("x") as out:
            out.write(text)
~~~

<!-- QSS-SOURCE-PRICES-V13 -->
````````base85
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;5K3q!d(D8h>9nCe+T5>V@b9peYX`o3mjN63ND~(Ji~J1MB71(_hF13@zbRp+U4|0R5`#3pL+{ftig{obzDV}4p>lojJI0(DXLnSVqdL{&5cj1e7pOn5<6Vneg@X+63jd-17T&_#gx5zCGbNB=MNn|QRyO`8MDCr{JS10p!=d4yJzQkO)0uu=>bOqX-T?NrWX6P{c{QH;GAFVjENsN6lSTIfx|mSJRt&%m*70VX#e9|!}!bUf05}Xf+x4AYPRo<YRM3bjzb%fUEikfUFZSc;AZ$_B+};8X*gOIp@vbLx<06R?1nE5o0Fl!DrljL%t?NWkQctH`2T_+INr;6uOIw5y2L7<MnAKvKc#fm@z#Ck(>j9+Y+6=;SGJ?{*jY$YN|-m?=|d#>h$&Q2fm#=-BV_4qOs&Bk^HbIA5uQ>>DHR>AaDX8<cyl#yJ)6IQBSn6>!8oYHTbwmDEucGaWaqMWoDv)e=TvqIE9rB?LcLl7ENZSbpFLf5?920cm}dtKlp3y2yF<>mUR~v%NUHd8y_o;OV`3wEcU#vHcCR*kWXz`f5yuxKD*!pxyfG9$S|xM!9gCsB(y(}%TcuEG!aso$z_X-R8rzFwO=A=GdPs3i=q%9U#vZ*ExOZYN?@XcgMCOAx^J)VxBsF{YXZ8C1Gk>gJc3-=&QRGD8?i8BQW8f7eI->U#fO9apOvn8}hrv+Dt!XxFs`POGB;Zyw17{pS)1uF{f%|WPoKnx!QP!TM<P1~tQS~rl2f%2bOB!aHntJ*n$_Io?2-Hi!fZcz(o?E?}=<6GGdXNYQ>DPvy+Fu#P4h02uV4NwplTct6FWO23WoenVSTWaAa2H!8U{l#8*=cYct^+$ITa5)RzVz&}YC_1uXlGX|P}EQL7h9knwx<;>2?n&40hMG~ILw`qHZu8Dl>G$341|+Z=54J(fpuP9gr-x-RO?A`Otc>_CDapF<>A2_QOfdlmuZkr9-6JzZ-guA
=7(uHvhla9?#?Z%7Cn5q;}S1oTP-5cIznum+zdk2n759w7q4Vx^%5a%4^!9`2`bH*7n#vvw!W)eK6#UFX5cT{7#hH)$@cLqQWFv(@B^_kF;|!^to<C<41()|Egj@8F~^U@3DC@gY;MefD|!<AIk>H4sNre^Lijv(?!8@A<yh0c&YPpyGo+F7EK7eo$C)*HMh{k{m1W=sQ1ID=RxuLR!u$O!tYZYDp7=2iE7}Vfthpdg*%cF5)*QI-^xq;Qg=`Lp`iN8|{$wB+PlUPcHVX(*meL3*;7H#s+5VdKnDECYpP!&sb0|bZdJaFRK!YP!LPxpn*}5`f7?5#ZFUHb4{GE^d%|M(Yt{{ydX68vhLf%M1S{OHdWzRdl1wy_Gyrc}5W%?C;@`18A1JNj0{Vd46aT!{DcY6VYH!5`V7w~^oX1TO#zbu|SpaerU9g};#kZ;3h`m~xe_F0oC@~3zb6#`M)87EW&i)$vExQ#epiY~mc7kxBXXSf$j32GtAIn#QdygAV!Pf-;_VOUgE5@dw8-d0m-RE9}wp4PG^LcP9JV|%73J9+C_!Y$tUyqqgF0HVVl1+FEX+-x{8^PP4a`d4b91)RQ(h^@F}xP!=K-;Fu_`lJO_oAJ+{8j?ndxb+OiOwHM#T4<L0O2XeWt(Fl2@3+W@9Eg_qa4&&9OZ_RVfpsSJoTt58`S)v17>4#IUs{?%Lk=tlv1STA9>7>Bq_-NaOts=^+ak9d76519MAFwo7?XouMs`nr*3l|L=pUgpzP^(Gde)eyH0Q&>>==b3CTX*ny5p$`2oWku|Je7p7|B2~Ve5~(0Xu!tUR^t>y#IkG%ACiPQBowqp!eV=BRF8$E`1PTsjF!8X#dk14X-A2Tx0WK4OM?)r5N`*^z>)rFzx=?!%<VO?iXlNwE?@|K<(iHyce{j+!rt4wRCOmXOgH7|C}Ij$jHtk*c743!!H;eLbV&jFa!Wk=-e&@6+;=yi?&)Z?R0Y)y?`93`pcscePVhD#^4c>;yl-h
Q@A`&W3_<x48AT)exCT=M3DQm({PAXe^;wppi<!A+x#$K-yWb0B5Q5m&c~>qwu<YS@2S@%qRU#fbDiY)14BxNo%H(W@FjRSE4|-DQ-8gJ=LnY=HeCN{bQ<Q@^>t@lH-h3<J;Sg-q+75DF+U22$d%-%6w986NKJO(u6ID}j4XZyswJjoXJ$`sCnu>Z(eNE;*9$&2fX&0g)y|}97%C|`t;sYY3lTO*6jd&2V3|5neC|MNE(b31{@oC_Ui7rf^oFmSLFoq~_yzc{8T&U!&zxFww>=U5>|?cCG)Q|2hiKRO;X^`4ccxusfvez1VTT*YEAbka;+JSgN5|X1aTz*cQzSEHfa{PaMMUw*xa`LEXUF~U#^;K5xmz&@%2k^|@wv=HzMp<IGK~%aZE)ZyPa2s-sJO$u;a$K`)&PHBkz|oV%Ki$yZcCV5c@8q7yVN-FPT2f1jB3}A3v&H|mX1uCXQbv<#fs3)@~iI3to|sNtb6jsmTt>L7y|!5Emzv~Ri96EIkT62|K&2E8?vO>mJG9lAe$Cp8?0Sk=YZ;5Bvke2M4_#K?(#{GOc&;I2TEu?0|OQVWS&@U^D&@(JHoTv!0lZ#27+j_i^dUA&H#J9LM-UsjMIsSNhxU2%9?r%32PmJfes^l*RPTj))G=VK&J_}_RmMoSu&>17X3jh8D#V|oQUh*ElQL!4OkkZNRfIdgO(-<;yf%US>|>u;rU{HKvE;p#pinBSkpaPc`2ul4w;UDC+ZQ$vWW2>AiuP^f&UGFTvi+xcJ;}m%3|<7suaoQX+jS|kh9UVNY-ltJk(aKRgpGHe+gNV38$|-n;s)AWD={ueI%OkLUNH4zi;+zuI#Ykiy#>hXbFUigM9Ab*<<~1$X$~d2Y*_axkiT)H7Zy#IuUZD%B1@ATxu}S{=XyPUwV8YqO}(6iL#<2U>7DSO-CW!jpU?C!8HXaiZO<$vw;UJ?#DCDCurMP<_^y+f59CbA#xFHWOPddG<zgm%!){~bn(yX@t=NEP-TSE
-z)PDkK{YYdcaO+`gJ}){HdQ`ruRMkM<G17eP{Lff)=1Hu+`zO9>S};GbO&EGEzq8rvU0d^tc*(Mwcv7v*0Mt^~ejNza3<R%~q?zBZti@jTk+ww=cJF>T4(iFpVygjQqo2IlEtaA8@#DRJ$|x=bSI?fmW~xmj{?{Hd{Yi?uu*z4xsTw@&(3@`pY`;En^KOMqvi4f*Ywgtr;YW+%is>2fI;Ll)<$5P+Tf!c#I_lp!MS?3>JD634R8g!D`y15Htam$K-W#QI>>#yY&I}HEY7*@qS)#LFl1k>Z)6vmO{=;s6_R$5d4))jcSu`M@%z^Z5O0O9^A8?T+$qm7t5>iq`5trYUs|cL{aHW4Hr>2?_uM$&I26gp-Wi7VH%WfJ#qn%6{Dv_3MTC$6^8MFxlPP-+mt$&Y8HGs`*;u}r@5-G`jp^q6Kq6#VgjEXz*G|R+#+YG4^BX+(c-BV@RU-3k7zu<g*ST3Z1{vJgOv_gQwyi0b*WS}iZM&94we5BH{<@UYZiQOK;RD*hhu611CVw0p6GR9Db7z{o|W2)>|Dgp1X}}&q&Lq9VfJF!&=qbx@A5|=Wg~9JB>O3jI4$+}fdf`i+OZywF-TML>1&BZpl?&abr1sRk11=q<!yQoKSS{|_d=2AW2r$qY>gyvt)7#<JY-H}!<p}fU2-*Z2q}X7^tbqbP>?#-{Ul1;$=SbMM^ealwC2#)F!V&`ZRFgkjY*lN==SJyB$b0CFY)>jOrO-&t|)Uv0wr37Fh!vB<75XTFt5uEn^tlB_N{qUcaVsWPD26OIgT@2;6V!>0m+J_0Gdv5nL_?ln!PZu+<vBGs0SdA-oGII<SVEVy;*?PvB&BmFq8#|t07C@3A$sfM~|Y%dO$h4p~Z^=?w3)M_A$no87O-(SZ_g=W2xu5{?cCd6;;vOiQ`>lQN<`lmO3&;>X`;oUo#IL)YyW1nFAC%fjKd;(R%12$70|$DHuX15Y?ioT6wmbEXsd4%O4HDdtd!~#{E~V#c?zJ93qqw
jaQaljjQ6okk_!3at(=r_saAex7r#7sTzq5uF0KbP(YDPpN01?_fSr(-w|54!Pn%-{MCo+UDdm}B&=td4HHghgu&c%_XQ*V@Q)m*%8H!fnFM^lEGMFzIo#u`k1ZEQ4CrH5lHoW%IUw9m-7*KBHYYC?e4AQBf8ZkPq>N%N$1b+<irD<qS;XXDceI*Kc+=G8E%%Ky!4*I<0Jgl!yY>Z<bsiCdFut5sbMimjvY|?}_E1J25Yx#wRZ*zG10gvi;x;9q)yOqeVBDHG&VFv|<EKE5fkt`3%=nJvmFsDs(ylt4IaHC~$@@{VVUT_Bp3Y;EGnwcZ{Lej+FJLPo8y0hW^-u2gO7~;V^CKEXy7ey^xCs>L(}NflEs6#QQihIVInKm_q5i^K=MT@z<$Nm8aZc?L<FOV^r3()Si6^~~#H9ZT#5r=VNPM&ETb!J*4{}41uY+X#E&<PBla(iIK{R@{o)oS@M{ZR<Ukuct-*;7{+!Q2OIU@<8S+M3*H>FKWB@JFuh2lV-39>Mv`;%%}Fr^o#y_-LCI_!emp7f<$)w0|)G;ytnusZ(2!|Z?#@~Ot=DMMG=%`6{LdKL=;fw$VJXmop}tg39yGjjIZI~%>x1#KP|wf0I$;*ELXyO2OJbk_xZKbfV7_6eF5Fz}bV6<3ze!0VQA@W*?}G8I!AKR9x!@A^C9ZGa%O$oLLQ&X;vCQv75Pv`GX*ukMm+@KaRz1|1L>;NZT-UU!9HW;)z9_@bRMQz1=Ktg?dV4i)~pBY~<wZROw^2mC9A7z|xLoO7E?FHWr-!dNY@<-%e1b}aP3tXn4q7Z^giaSNE6zE@=VYI-$Q!kYMLVY}nGNdNb$$oYIWHA?dHsa!)^L#u`c1meg|Ie&*DQx->|%ty3M3YUoI>nFpp;d5z1(bjDfA2Nr&o*L%U5D7Pp^hxVWDS#78UyOYG(X*z~sPtX_ri};j2x6OR4>5vr`;*?jQU|n{S4=;tJOpN=Fi1#TD9lG|5yb&{Gp4eo!6uoCye|PV
2*}5-<<p3+<X#?4{>=5w-uj15E&C*Bg&9bu4VvIkcGIw{;pUX~V>pu+b)OgT%z8tXIUh`&9ADMjcBk(YkeQp9)?dNj4qzJp*M=&eG)kw@9F~)Eewc?OrfFfNRl^(K@-ez%BvbmF2{Goz-*ki8@{jl^8_Kxlbtwx+4X%`qk-0u3p?F0~rJn0>0m6>30(ui>#ioVYBl`|TRI{x&_D|PFKwwIvH8vWyk+4_~L8&m2BH!4RmSIZ)z&9nx=)Bg<leBpjZ>5(s<Ko}^>gIYG-No&9%4jOOi?U6%Kv$?HQT7lHtA&~llM@8+)cv30ZCFLg2C&ib*f$0Qx4K*~1*vOi)eV-AM|3NI8oucVNs7|O3-tf>_1LzPclO21=#>D>@`zQ}#4|f$YgU453%aMZFo(N(&;S4cWVbo@r1@cI00G`1<7@x`q;toTvBYQl0ssI200dcD
````````
<!-- /QSS-SOURCE-PRICES-V13 -->

## December 19 — first-chart companion

The companion lesson contains three labeled synthetic diagrams, price tables and five self-checks. It uses text and shapes alongside color. Five local checks cover structure, text contrast, example arithmetic, reproducibility and the unchanged v12 source. Visual rendering remains unverified. Use the lesson only after recording an uncoached first attempt.

Recover `QSS_First_Chart_Lesson.html` from this document with Python 3.

~~~python
import base64, hashlib, lzma
from pathlib import Path
s = Path("PROGRESS.md").read_text().rsplit("<!-- QSS-FIRST-CHART-LESSON -->", 1)[1].split(chr(96)*8)[1].removeprefix("base85")
data = lzma.decompress(base64.b85decode("".join(s.splitlines())))
assert hashlib.sha256(data).hexdigest() == "dfcacda47a8297570b2a6ee7884d13fb9c2e6dc67f961c5ff19606379a83c041"
path = Path("QSS_First_Chart_Lesson.html")
if path.exists():
    assert path.read_bytes() == data
else:
    with path.open("xb") as out:
        out.write(data)
~~~

<!-- QSS-FIRST-CHART-LESSON -->
````````base85
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;4`BTUtItm2uTOgfByoo3j?$`NKEUJl+Gv8k<%`)vESByx1t^#ua7S(q<5Sv3-^vL2j1BBO!BkU#K%7p#wCBN?bP^sdc~oI2}`@R=_KR;AS4NgTc-cGw@3wNbRZN>JV+FL*Ko^&6$~bFGL{veG@~9ZWJY#d(Sjn~HF__G+Afd1b1_vQ|0JfYM=dqn%zSt-Np<WL7R!pd-zP3TurW8Z^srL#+u=3rOfEK{k9N5F1BwU-KBUncvz%m)e+b8E&YUT6>;E(qF99q^xaXm9QtR?YT)HClF1Z}{at|p>nn-QIYBS9<u<TtY^W}}R*JEMOhJW~Cgfh72{WeTGPQqz9$|pj7u6M9rihhSxCYDU~ZG2PC-IjP=O!jJ(JtH2;Nn$z+;1UnSVz~4B)+mmV(Z5|w6d-X&_HKHOPAuFUC{4qHF!h=1{l)OAzx4;S3r+VzNZF&VM6!w0re_$(JvA}?cPrdz^~ck!LIhEl3BX>LDr5HA$T$s9+acaYgCFzlT;KPFJ7J)i>!yB&t(@q{gJ<j=7?ba^@ZLEW?*uScN@9NW?V>I1BCfwqI^m-A3Oax=3^!Y4MDhD)qN#-`Vyp6sk@-d~VA1rXyPmkCQCb#aDyXqQBPWs;;VGhK63xmkX0vs)pJZ0qV-7rgDW(hF7u>yV;f`Q=E&oZH+AuAzeQ}Q|RCo7Wf)@IRwph>+qt}pB*GcrzzJ!S!^M3NttS?XVzY1Ry(Yu;a)2M{1S1lpR9v18a!IPTj5{<B%%7v0Ma)f*>N<Lu!Rq)2XDhk(9l_%S_@KIK^_{m!|0LPgGSDs?42+gppi~bXoEHtMvKcn#IR+~y0r#c#&wug=KLZHeekY9T>>a)GT(JPtH^v{HWbdV;Z=zZ4ynbUkZ(_1P9OIDUg?!o{zcY9Rz@A&=AaJic>A(cc&Uddd*d-p-}mD_*}kWb#}tz0-%;cx61Q%WEhi$<cuN5Rp57RN<x7*7AXqso+TaBmd)
0O(7Qs_9_ga#h{@cei>0%bjR8>7noUzXZ(hV0Vxzf@@chm$@f(C~$V7Bq#O`v<Q#4;byFDlJ#4qM{eM+w>m3H;(?(lx(Bv#PmPDSV#o8AFpw!ExbWbH(<GtVTs&(f{|KWjB-h8GB&QJjX*1%8L0LYmwj#t8rZ(@cu)1__A20xjAR5Z%Pug_NK}5h?7<ebw*tJMV;588U-R1jbkg%tJMQ!KIX{tB*Pt-_FU7)Y9zEkpx%%VO3bPMH>dhL%O!JAO&iO}Y+nmD#tf_}bvKefG~1}kSvBf4;%VV9x-id`AfjQcduW^(kC)T=_qBDW}3USZDB;*(gs2Ed`(@`luCVEC|-VOvioDOg(1;hbp0%1`S8jvkU8XUM4Y)m|;L#I+vegj^UhFg0;XZlOzxY`<&14-FHTA}2fj=OkJghY_|!T}Y=-b;IH;G!G#3<R5tHT@vFqFfhP!N#LG6zLFz-jI3QWgdK9Sr3J^qG%)6YT#6hI7m?&AUsz)C7wuRh*ZXwWhG-31x`PYTp7Tm7z?2YUr&tacF#0Phg-Fv2r(U}qtXNDOfD{q`Xf7XIeC*Gz$pGI`VkI7De8LIXx}6%d#<v)Oby%}L|GsgQoG^T5y>`K+rG=HC2Zj-Q3HY0Ca3i##PRNj>VJw$&vUcaGV}gcKl4%sM1UB08O5f~iB4r=c`GqWY_;HqAo{KMj07QY~H~wcD_t2OBi1e{NL))VxH{x06_4v>6RaGVHqrDS(w}_LFd|SiE=a2vUtHRsXYnI?pOPVltJev%&+OdMjkmu}mKCMH=M(g936k}O7f|s%J+)m90h@O=hvjXctD__ns&=a5+H@6@Ao&)L1r@2*Ixz%=CYp<Bx+J7Fz@LKQr>nRHEbFhWK{A5-%SUe1BjDO<q7;b#mObTD}zS0UDrf&M_u4h&AppGMG5Dn`dS@_>_YTQH><uJ@PrVQuHL)Fd*tBS?4umNR=a;Iia^En_p^HWF3!EFENi>i-Tt$~%()uGGQ3-Z)g6eQSvd@}BN
f0(a+*#Ga+jE(cgxp|~=v&zfwxWqioCYl?FV=mg3SS<G3&npgS0lrfxbp-PRX9};;+Is6TIh@3*R$ui+T#NWLnj~GX_RYwiNr)g_Qg?b!P_m9oy@C0JG@ovlcuCIr{@OP!dk$b_K`a-S>|RM$y$t|~_O8Hvv|T#y6%$3rCM{lq+&<1~i(?aD#ajeIl0($@9VR_DKn<|2f=cBV7-CeWly!<^lXe5ba@PO4EqrJhRniKx{}}~1rr{xBD#1yudJz<C;$h;D<EFQAKG|QuM1^bYzoqb3919jQA;rtUbGb9EHrj0XsrwdXD8^?RU0(K+q8^kK5~D^cT-{^K2_$7;@3~jeb@UH{j)m)DdVIt`X5D%GHppnKrvQ*FT+-Uh3I2IG`5<bl>RzZ&J;#*%)d%+{C5*MOAPUS5&ZDpbaA?pVS5<*uaw9qR`xRL{I2h7UD@|VNQ-dyfuv)C&-~_KloYGi<l-jL8F%p7=;qU%&^DD5~anxVl*sQ&*OEcG0hijN>dJhCU44H>xu)}%Xcu_qp?*BhzWv$zYT-qAgx%M)hQca^V+>e(9^D@;qfHfW3Z+9R)Gk%Zh0qj(70Q2{Q$fI<HG+Txh%z-&(95kKB3+a@{)U_-NbFZW>u^uac2iig4@1Y(g;fKPM{>32?6L!Fz^M^zh7cNyKFTvOujAR)}abc-?3_x3+t5v@CyVlYbM60Z{`p%laR1>9a=YD$3d~RJhQ?JhuY+oe($j%x8xBY`yrg@&$cRm8Ci5{4axR+%D+b5}_45WR+HQ97(Tp9T^bk(W5>eS?y*SWUm(d4j9EpY4TFCqi#tRa`~3isB&BS9j3ih(u0a<K&g;tuWHV#0#Z+DsBM@)O*Wn-}rEk)rV!yY^;1doGDi$odE&n4OqKQ6^BE-qBU7WAa1NHLt!Ub=9JfQJivS#sK#qXU1UUrvzZ#d7VCtkruz!e#Do7C>_{3U<ExhzgkO~ydCkQi0EEdjne(~(m|14NieFUqK*?`o__mHV+j?KVO-C3
W3JuMo!#W=KalT0vI0)nj8lZKK?Pd6{`^FjXe~2hT2G*gPKubd5xdS5ji$Ixl`OQO$$ONCXMGD=UKbxBC+^fRrz>w-iKv3wp#;TklZQLJ5Gp!fPg7W-3^3yYNU6enF)M!*YjyOnno^HdH76A4zfU~u_gJK~HF?L8vrAZF9N0?@X;XTF@~1+QyYdT}p1OaCb*yuX{cN?1t#Nh{wI1W*izi?IZ4n18UJEOFizyb}+KnL=!zT2`{F+%R5waTQ^j#QTPEaQ$?v5pShX@0b%AQ$?@);YQOyu{+78UR|ojee-uS59uO%{P8y<1|7%?_zLa2bo%6!#<X@GhhzI1*QFRW#5KXnUIRfMv4B{YlV5&{R_Y%<@-DXqnPcr^MfIAtt;E#afvc(hB%oRd(=ZvKhD^A}+UU!O}SamgiQ=L&tXizTy4t1zxQLxm3h-2iDyyoJ7s^g;(b#Q55~JjeJXaVt|*0%f?C40_PtGgk^#KRfl*W1UUY;;KMe$%Yf82t1sAkg5DBov^-dZgBGf;BL3yyLlqjcJ%r}p!Ibe-Z1)a5i}T>C!2pqUh(ff6{`?=^65ErR6|~T>vET@34b2}peIFri8!q=s&i=4cXG*EF=E4x@xA0VuhZW9#Dr<7hloJN~m2+rh1y|7Vux`=)0Ve7T9x9ZMPnv<=jt@B~d{4C1Dl=2f41t}OT|LUAw>PGTz>bmANs@x37v*(avI6o+^UsqQ4)boxE};!J){N*JdxylLNsrdGQBUo=3)dp&i=#VXAnP$VBZ|NVHQyt2VT@<*dN^1R#_Fq_)Dz{B)VM$12mm2upP$Ep$NO|=;q56`i>*rvzgjfl*V(R@|C^bu3Ah%R0~|%4K7j7mcgrM6gT*c`hCM@`ZCbyQ7n*#f>!Ra@4l|&(N)`TkiZA0|kgX%9A0Ob7q;>V=-)!Ml!;>ACH!-e`(~pc~I!RB)qj^kzb!#?J+mgVI5>T;`2ljirrl#xBnqU9jR4N=$84n&UmW5o*t$K}d=Yc>6bGyu^
TEf48@>GGh7@HQrJD3>E(>~MVPGHN-(p-V?g8FSsEEpg;2Bf{yZbuCD{_zXWBBa{q97v`n6Dqn?L}=r*QzQxNgKn~a=ls7<jA-}vewjP=r}|A)c)~3=Z0Wd#;83%Y_zBVUa?u=HOt{W_!5iuT_o4EZ>BC>mKYVXTiy)bGAa90?tULZRV~MUAkLV7w#sUucN~;E6rS0C0Zg^5h_xb;jDD9JEQrlp>(_Y9>Q3C@kPW#c;i=u7(Q3TKiibVOws2|~y5#-zl#*&+&C9u8IS$niOoJ9|p#V5FbnR=D@|F&C2pAp^V&+40fwctdzmC&Q~2{{dGzjm`QOqtlcwL9$k@OCbr<huLal&X3@aF-hz-cb^l?2t}RUJoZ=#ztB$oVBYWVCS0jfAq7^F#CSZ=m$2;9t&|d&nx-CzmhXCnuoR_2c4sP)K%oM+z89@eW2;3>-X{8v-<|>A7DiFk|?SjnsKMVwV7cQ-5$Qtk=+WHsj(rjDDq^fJ3QS76W(oOG0LmXHb{yOw$m!LcLVgKy0NWaBoDZ^*#>;xS`_88Js_J;nUd6n$g9B%DcG@jOR#eLWYV^b7o&XqGY%wIn&+Qo_jiRjyQv0wE@?*9m}xYiT&O!fKv48<gVc#7x)v5gf$Nv+3ns*X^-G07_-y1>Yk|9;r+~3JHg%j~Nfwt8_rE$S<pwos(gE}IZD8w95bN`)4g!BT(C{m4kLtWnbP>h9(YL&ZaH4*M`G$rvfKK&KV4}=X)7Lcg5~r=^97XsnIxt|ONhS?n_vZbK!t$$FqXD2lBSjHJ+28_gw|e00&6JlrOOC@~zzT0J_t^Z5M%e$l5*E(eDR~(EqbngB)|Veu5FyA$cXGQdF+fqDMS!u^{vL5}3b@U7ja-U58RL;5?`z1dYlRn0(;YD+-$SWwYPGm~&GENaoTq{PC!^sCj5)uukp56m#J_(I5@FI4gETKZ(pS}uQ!OScHV+IbRS1e7Dp)YKMq?qnA2=irGp7u9gfo!w$C-6SR&T-oIAMZK
$5A^pe9VMawV~^9;N|K7v2CmQC?JBZ0t~^GOZ{uL^Z}9XF&H8p`g*4nXZv<L6Nj?x7W7B|A5~zZ#E~rCt*fxeQwkmUZ!QT;C=zQLgx=Qg!CZGL-H%?0=pGr+1SHs4-g-!8M{Yhqn;#2h?t$-+L9J3m*o~9i_+I~%=Ik~YiPKA&?vX4ubgrN%*4gD!^hz&tFT@eout{%z$JD*}fOq=9@m0p8P4Ll9Lbf{g6ICpBD-jaPeBp-M$c>H9r=1CM=aciK2>F|C9IO8K8arYRR-6ySXTksg-DeR8swqq800H|Tq-OvC^g&SavBYQl0ssI200dcD
````````
<!-- /QSS-FIRST-CHART-LESSON -->

## December 19 — v12 Start here practice

The local v12 draft and its recovery instructions are in HANDOFF.md. It adds a proposed beginner view for both studies and source-range outlines for C2a. Local checks passed. TradingView compilation and rendering remain unverified. A synthetic practice page has 11 examples and passed simulated control checks. Browser policy prevented visual inspection.

Recover the self-contained practice page from the block below.

~~~python
import base64, hashlib, lzma, re
from pathlib import Path
m = re.search(r"<!-- QSS-PRACTICE-V12 -->\n`{8}base85\n([^\n]+(?:\n[^\n]+)*)\n`{8}\n<!-- /QSS-PRACTICE-V12 -->", Path("PROGRESS.md").read_text())
data = lzma.decompress(base64.b85decode("".join(m[1].splitlines())))
assert hashlib.sha256(data).hexdigest() == "ea1d90ec89167a3eb0f5336166b5d67f2dad6c80f7967d225e05d4d9cfa2d4af"
path = Path("QSS_Start_Here_v12_Practice.html")
if path.exists():
    assert path.read_bytes() == data
else:
    with path.open("xb") as out:
        out.write(data)
~~~

<!-- QSS-PRACTICE-V12 -->
````````base85
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;9J!e#$5m&2uTOgfByoo3j?$`NKEUJl+Gv8k<%`)vESByx1t^#ua7S(q<5Sv3-^vL2j1BBO!BkU#K%7p#wCBN?bP^sdc~oI2}`@R=_KR;AS4NgTc-cGw@3wNbRZN>JV+FL*Ko^&6$~bFGL{veG@~9ZWJY#d(SoHm6Y<w$hmi>kypn=hOOd4+Q&YCU>6oP0Wln(b_t*!>^ICI*Eg6{44*+e2<o#<^&q0~B1a|>yu6#ck`-^cJnVLXSu+Y}Sdv|sN`At>>Gp^_LnEBS*y5pOZ;90ZXatp#%TWe2xTiSJZGQzfuiDblM9p1(jmqc%b3|1=BC9r?~H85FY{=_Q8fTT6Uxxp(m{|<yb`tJC9_+^A0+8@JAl5N~Wyoo2Rn6s)tC94b;&6rK{k=e!H4PikY($_VG90M4bbU_GO1=SFW1uFoHf!vfxCqziXB>H=7)w*!kPUox?1y~cMN3N7`GXf45=|D#Erl8D@ydPLu-xB1%7<P~I&*Da-L(wX>60B*%e>}=5ihvIkYuH_2dT50{p1Yk7&-3O=Yz>%bVsYLi=|`a;7xxMHl0)u!CsvO`UIy9LAJssD4DabJ?`r}s>Z$q*K(O7V?45r0#Mhe0+Ux7Vx%V?O?ZVZ8($v!gK+rk~4|81v`rsw1Lm&{oMX9gu`&jw*bW;`RIX_;9l>Qz$o)$s6v467{=FGJTbIQ}NF;A>Y0YoD&dnTX0o1+iARKe;9-rBmHFLeLK(rC~_6FMi%*)@C01t2x1T}P!WE`v{Wg#Pc2gXU>dHMr2M`jQQ2Bso`I?Pz(t5>VP7^?&FPiq8S6bPF=OOT`=D?WZ{Qcrf3;tBbvbe{Xq2DrFsClqAKbOs!q5rG{TiaY|~UL$<O->z2OLZ^u~1^K?D+WjKrtk?xTyaq7=<UDBjlEt^t4<^ut%G~wB42bh+?f%|Y~prM8p^@y2*jd+4{d)PlX3&(f$%eBh|j!iBfENvY&00qJ1H$}|o
kz$5pAD#eU<{*-BFL;|7r{i#Fh)@Z1?<Eq%2nDt+{Pn8PfY93U|ExM~#8OHO0wv-S?!BAOX6lIH24XHg8d4(}tCFrqw$wd(s26i_{@28q`>03BYmgGvya6eE_uH3^q@SqHwcks)2|R2J(>g~nT)h|_!TVMW8>S_n_#F=8LPRa|s&UATv9+akZq3Y3`PrFq2Q_3&AXJiX@tx&^&4+vp<~%^iW<@Mi4(jd4*i0+r)~8Hown|v<n0ojE=Unf*0e$<zpMHg1RfcY^w94!%u2F6xA476N>(=3%K_mUudGKxDM}UfP6L3jGbSS!-j+?)-Nb&?8Qw0jhH8^X=ncDZ=B)>u|^?HBtEQQ}N(RFfP){^P<OyZY2MF95l&KK$;J7$0!>0-1gj$n<h1$r63uQB@XKY`_1;YhzIg?k63L2hY_GK0#cDv;UhluO-=DRrNjF4Lz(45;=h%Y(8#M3(sCAk&?6|G9l@*Qat-?aITcXqhls?VmL*S9$r6`~yo6&qqzjpnKvQ5k>kiinw_gtxI_>=%wNAzfxG0>d7vsJni_sF*za4=^yC1a!+Sulx&0}bmwW&%B$Eh3u2}&!jgF;4b`o*F3{p?U{;~XpB5Ws>s8o%Y07HV?)WZzeEBN4HF2ZgJg7W=-TTQ}g9@K4_T$0_4e4o~+pK8si9IGE;F`lhH2<~{jd=3U^MbrO1G0YEGVWyBQ7i#=;O>lRXj<Z)${^5DofP;Bt=xL9hf}G4acpEmSE(pZ4{BKD2(0HG+6I}E+%MwkT*hUOj->opwQ3i=&%LEe!S4UQI=a6`O{93O-C)}3@rbts@ilo9FfrfHUA;y(3jQ7sRlLRm{d}%-sd$uu(7#n?2t@)<XlwO?V#>6it3n#|P=$0ubyt^1CI1#55$~keeDT9_ye)ce)J0NJLq|kD+j)2Dc0)Ad|MpDy?qe;2FFu@5%nrJf{&88p2r;-Zrn-9>NDPN7FP$tFn8?P25(CP6_xLdOzaeTz($($4-a#kD*50C<Hb3o%
0IPo#R$sa=PS)c#M|k62eYc}qjJbk0E>$6fg|r%N0POWL&_4t#k5!lhq0N4)aR3z4n|?bawBsmC0F@pYXd%TNnJh1%E+s1tZ%_zg6o|WWY;({5ve|j@*F2oPi^>11mJG%f@kW0a7&8OAWm=~8L@2`_+dE<G3^9`L*k+GB15%Dh=|f5yC8{t`LTU=-^pdD2I`%#vS~GdM_90xwwuIM-l4~&v)}2rfAIY6a#<vO>G>Y-oY@X2$6e39=J+i7C?7SkDAccDV!Q(Nb`gR}EVH~%ZP2PY0-%*hmx$pJ_j-_7HgX6nKJ6k^mE+t9|6$L=-8-_}-`f{+ma4jGXG#QgPZ@coT8%z#DXO~`ED880b4^V=4oej^5M0b_`aoglD-TBw&+uBzNw*%)ZrUc00f4ufJtpf-ALObq5nMc%ZTal!6x3!^6)G3xRj#WscZKYmea=~j>sD*PA4o3_OR69WLsvaJNR?190h(KYC>3yNuQYxM*jWtt7xUGr5^JOQ%tT0%%uT=w_(@ICrsq>kmH->m)=`X`fPDF6|Pr7t@ek-g>j-r-;s_=>(tj6mx@_D|x4@~D^XULU4za|{1-ym~b&2X1_LTFXEjfh*fVJn@=is7d}G_8%sT>#Fs>wwldB2_cBS!3LJ!NX6JAF#Bg@m(!_<FVQ5uZJntwpA?*+P;{DXTX@eUpsZi<{Y5JN%H(S1)Xy30Ct`1r$6|*kO|p1t?*TFeovQ?fhsDN;ujjoDNI-cSJ=FwSe>kZoX?|vlZ1kapV9-0=85S0aHxqpy{@Jc*BYrvci8Y6M$#)(9(V?hpguGI*5$VesTrF!`$m?!g<T)4i;yi5EznPc^QzgZCEt{T<q0l7ej7ewmDAJnA|Y{zQj21tBnFTTjzOD>(1-!$$_ntyPy=UG*Ju(?DZDxjNq~0)$xTldYvG~K`Sx2V!p`f(Z`bi*&qpGUCLzlh^YO08NI=6?Q$~HYH~$kg`>U9ph**p2-uRgT*(5QBFMjU>hxhcHFD94ZC}u!}
_LDg&2DgW8I82Jdr<FgpW!QEu(EZNx=Q|KspM8)U=7je<_|I|NnPWtglz91%%MUQXG2C<qtG7P=e$)G=DcIf}sEZ}p5}TI-he~4#5?<FFGfh{IsBg(u&}B1sm*H$tB^c?lD|+Y%zBzzC+t=m^n$7NxGFKAh4`;5U17tc<IX=Ha8+U(IrXlUcnnHgdOiMLI+%=ejB1s?zI`hV*;6h?O?z^15sD*}-a3nhAYDiv<Z-qUm93LlhoXwJ}X%L^qt4UvWWC6w2L}km{5A@m%_0E#Sjh}>9?0fohHdi^GAiiUl?#wmk{LRt|;@3P<uVujX{yw&%&X-v$^=fq5Q#lollLu`%I=>G36Y7nBgyT?kRUUM+_Uqgi7G!1TnohG#SQ}vENC>pmeEzM8r0DfXP>e+_OuYRl$8HuJo!=Ar{{VwDi`0vh08e{K=G2MrbwH_j+uCvWA0X)~4Xqu07=|r=S!6pZ3_hUlFdfPu<cww;0K=v}C3J~0yglZOtUz^HCh(@Fd~VI8_jKCIg2k!WH)M=vqnn6zaJnciZ7HWQN06``9&I5klTBwU8HxJCmis$R?F<hQi|^T5w*v#^{9xkRpV$;HtdpkhBPW&-JbQb)x5WW?b#LCgBZ&YFaEmaGWL+Qs`Ibakhmj;0_l^YI<<TUA1mxD1(FF4pF;H)Q)BX7L`W)d8M586CnC`;`)#Z#wW=_=YI`ztj)uu&sl+qe@W=JHpJazP1cfr>lKs-BNbu`T{D{tBG*?V^*_KrCdYLvF<g0rt;eW=gJDE?qMnN9?S+HQ5=ZW*$gV$H4JQ_oeZylv7-VkRYgTe2IjUCu=h&(cgs$Q_y5%>SmNgNE_BCyz*~7YJVXe{!POr)jmXB#=mU6$Sr(0aI_$zNRMmC%0Z<^<T<`W3Z&rGIyKUusPK0#iU!k%R1)^j9~=I3SnCBPrO+7GEBK7cTOX<j2u~jewY&Rc|FWWFOLp6tasxyg-o(->8&2gb_6`peeu3tVDo5q{@%gT^4M@45+`7I
WMsU;cxJ8?7$Ckj1FTwL4>28}-6>ykTP9LpZ5JDGZ1~x6HHPWeSHxe9i{&T6_^}Be3E$qUyOV-s<JX?zn5dCM={%$mIV{21gKw9};HLF7AxA%HIPE+6jz6w&N?s1qI<{=N7LcD-`)?@4<p_PMo|rXCNJgT&vUhPYKtx+q;~3_#P}69B*z6qCMuuhEDdHA>u`9t%ZlHGLQtWehNsI_?38=>ZxEW@5z2bd)oORSoh_i*fi{^C^$eT$v<*?`7O)H}l9?x>Un29G=v{VwB-X%q!@ZZN^Q`fz~fp<<f+yJx>`Zm4B*g+C1JTVx8dB_Fsj^?SduB5?pE-2;d`V{W6=BJ(1W(J`K_7f5=kr&ZrIUJ==ydlq}I$%v}%n$;4NOVrkolF335Wsl@{LZ!;mI(qdhK~78H)SBW0IWyL`@`h6v+O$h;5RWI=eC*aeU=zkhL6=_LKvc)<a-o=Gg1A$&e{hza+4Ofy=iU1vszDe<u`bdgij`~pNL{E?Q&c3F2Ejxgyo-Z@8>*fsG(8_RxwG=j&4c4Oymx>t_htqd5kpb;q1WMK$ysW0c}S3%<pkdw;bG{Gu0O{YANvi&^a_mc6delY>4gXmqSYvq7*?5xpXZrl$;=d@UM-}q({vUE&#K?kWrqV%p`jf>{@)o$ngs@m<AG7+3OkB+u0C5pDDQ(UQZ#A8YV!G$U@wd8n3UKhBB)7h!t}wU+ep9$A>4U_crQ@H(M>;VO%=JaAQtqb)-pM_h&6+iLiD56&aKBHqc!yS+*(FOPZcxIG<9Mikl?T4_4mXwUtIf!4ZpeuR=Hbr!(D8;EZe*S|sOc^y**-eq6hysHwD$_p9wc3HnY*wmCXFDGB}DC(%;_tGNucN;gTktC5qE$zc+o+g&}YV(|Puw3Qp`j`-KbE0KZQCAP&Lzl|Dv*%ycoa@S6{w9iHJt!@%${|iTxMUr23cz;UwrpsU%<G66MXEbtT&D0LLQrx$d8d6o*B^kdPY{%Fky%0XVK5OZMl?0eI`H-1)
t+)#>c8%{q%o7}eGLC3f98aBBfcfvsLl7vdJncWCX#rDvGj&s#9l|LH^{purbVV%bc5!1J<LsCsg@8qb)IG}>PtVG`q$A1TRwKA+bl{$YZl#XHs{e<;Rq<Jou)s%>UfOt`SS4gtP~Vx9dP)q50?7FT=Gt^}2w+79(F;zye-2#sAl6L~mY8MotY(u)9GBvXT?{d^<|)_#AS0{htzQA&oI0a1S~7ttC)Pm3Xc*_k!?{Y7?5~>TSwLn(`|*0R;*yMcjoJ!`s~8-HwG^zc3(?cZo&48HL4Hd%e%E8EhE}1wkv+rX20~pMuPXR>shaM~UQ!*7@O&9_YjTYvqbT}!2SkK`+3;4laMswfld%iiy&$fBID?isq?26D#4IeUA|kAHZmniiB)rX-Ut3-vUryDG?oQ$)-Z@WmFVX(cOlsts-$)C}I1d<1@Lz!+Gi>fh-Sr5*2b#)@#)lQ{(d)pK^bIR@cyW1F_FDJ#02mvk(hj%QeqA3jmgL0CEJHn&S9WxyGNgsR4PRTz6GS_yf}NiykhnYeuQ*NwF%QIKQ_(xwlYPf)dl70cbDF9!VB27}-j_dsV|LdU6Ajz-#98<&=ZC9936z~0lETclte=I7KY`YIk5)XA_<%+bdvu}Fn{R^6-^j_RY@0K@`VW_G@j|COr!sYH*7Dp3As!i$<5Zwc+30PbL~pM8h3)(pgj*rMIsw;{G*s8>myG97@arO@)<q{)-W^l281`j<mcj~Y9LVP@yKFM6*wLMZD=yQ|CM>co;}t>i<~JB$@UkhebZI04pZ*{3*#ul(>T{^j9l(tm=QVEQm(2!5X$v)ysUHFt{g^n0f3KcTr6oPZVDsGM`_+0Ay4r+KDWK-CR@f6HPc*-RCOPo3CA|j9g|J?#b`T|7<R#Y^fvpP$8UjPV--4J`8|8&!)%h>h^6$u-?ZihBF$LD#<B9Z|ab;aSB?|$U#?~*O+lB&HbQx}Mnh86b!Sn^#Q|8|}t|#Sjj#hjNQzemldlE88y4Gan{2ER0
u{o-TqjgzBYe{l+@8`j?;|QUwTsf_(8mhT>gc#8vB=q*W8>@3GX#x+co`yH%g`)N<W&*gkJ3+#N;))ugSsIg9ET1aT>DSM_ywM@%ymypFVrngr)nM8G=z~W}wc2aYhmR_8SQh3CsPScFU>7?pa+y;YcJjYlMfT`+CmJSlrz`*fkw~154784;BV(dduHZi=B=K|-^Xv}B6W3s3w>JJI7R-=S3KmK1=!nZ~hz0aEpY_6}gd}FE*_0U6;2S@8Y()Ez6H{jSs-ehGf@<ObPZuE1e$iza<d17tUBL&N2~=5a!b#ZxGP3Bt{bdvb-eo1(j8<TjgD1HH^4zNwZJ)x?OkF0078nDRlIP|(;Jc=Psw|*(X-q?R1sc)pXv_Dpk~#ezoLc_imun1{LLo(Mw@7Vb?FGvsVjByfQ0Hh7_B6o-GJn<?<m4~4^dWkJmcg_%dxg}<6aJvz@7hjW5_DKpA33F>!E<*gaNaNt$bXOU;Yiwi+MG=>=&X_In2x9}3y`$!_ZYHN_8+ycDt?1lzW5lw;N~VxLN$$xhRt+Zxv%Ku_JDI~Om*Lr54d~N#=c+F3|Il4wW<_7h@%!dk?8oXCWv`g%-Z|7nr%I>3t=KyV%`Xq(F8f{;YaRm?11}i+>)vhrVkkty8X5<05hP1zZG>@U9}Iw${j`I8r$fC5%J)%Hc%>-QNK(-<~1E_D9!1EQkBQjx@?onw^MB7+%8~?Rz?ZHnINHang7ebZI7fk^f$P;?Pms~1a^c26{5+Oz-!Q;@>qt?`|Y!co2@sf&CU*(U*GwKYZM%ZZ2%oi>PyJq1A)ArM%Z~D%4cIz-aQ}sf_JDIL)rBvFI$n&Dys-aNKW!AEc{0_HmNK6yjB~m9n*c9_9RT6^Hyjg>+{N2gYo^=Yh63a48mk<qFtNql|+DM1_oj3D3!2dwM=`{+V|{*pBqUcC<wLhaA0-dg*%_WaN0{OGUCs^J&*Mk-CBF8={df-Q$gruB*!xDtm;JC@1-n=ccw}(Y0r{k|4%J;
C4nVX!D~gmF0dlLOWB~%)HmTAKV7g-A(-3d6!F<2jGl@%ngjOxtP&<JHG&YCf*w7+UA46_#s`}hb=V6!KKcy5-XR*rXQ?h0!|Xt-S@)C^)o%rx$e0Y{F3t{WN0b0pqA+lGsTqW}9%e!2vGWPe<@a@D8*j5*F(K^wD~g6_YQL`gR4xUC0UYn+<pi_z;>h}wHzF#kt~F6KZg9}ezS<NAwwWxQC8KPMcWU(I0hgmdH3EJE!gRR>hcFP{xWy8epYR4D545TQF)a4>%YAW%%>zkw`QgG9H&}aD$~t=oS3aI6!fCv!*qmpR)v*Txp?=Dpa22OUKA<u!000006A!2lLYh2b00H7H*0%uwaJs#FvBYQl0ssI200dcD
````````
<!-- /QSS-PRACTICE-V12 -->

## December 19 — tutorial review and zone formation study

Seven targeted English-caption tutorials were reviewed through Firecrawl. The review maps their rules and teaching ideas to QSS and records ambiguity and evidence limits. A prewritten, training-only zone-formation comparison found −0.3433R net at 2× assumed costs for 7,100 qualified ALL9 labels versus −0.4597R for all 65,241 labels. The labels overlap and are not portfolio returns. Do not add this filter as a requirement. Three unit tests, 80 aggregate checks, 360 independent sampled labels and 29,164 source-pivot checks passed. No Pine rules changed.

The v11 historical review draft still awaits its separate TradingView compile and visual inspection approval. Fresh beginner observation and matching-feed event reconciliation remain outstanding.

Recover the review, study code and reports from the following block in the repository root. The reference engine helper is recovered from the existing v11 kit in this same file.

~~~python
import base64, hashlib, json, lzma, re
from pathlib import Path
text = Path("PROGRESS.md").read_text()
m = re.search(r"<!-- QSS-FORMATION-REVIEW -->\n`{8}base85\n([^\n]+(?:\n[^\n]+)*)\n`{8}\n<!-- /QSS-FORMATION-REVIEW -->", text)
raw = lzma.decompress(base64.b85decode("".join(m[1].splitlines())))
assert hashlib.sha256(raw).hexdigest() == "60ae3df7a34bae6f28ab180532776f57ffb10ed7ea34b9ee40a895c2311b9182"
files = {name: body.encode() for name, body in json.loads(raw).items()}
v11 = re.search(r"<!-- QSS-V11-REVIEW-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)```", text)
old = json.loads(lzma.decompress(base64.b64decode(v11[1])))
files["qss_zone_focus_behavior_audit.py"] = old["qss_zone_focus_behavior_audit.py"].encode()
folder = Path("qss_formation_review")
folder.mkdir(exist_ok=True)
for name, data in files.items():
    assert Path(name).name == name
    path = folder / name
    if path.exists():
        assert path.read_bytes() == data
    else:
        with path.open("xb") as out:
            out.write(data)
~~~

<!-- QSS-FORMATION-REVIEW -->
````````base85
{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;QGusgk1nVh=wIRP8ii&4IH&=E4NDvEl2XqaU|GEmr=dQ*&^uO9ZO+`{bK+{w=03HwkfvCzaop157(cgde4?yckLAVVRoq3eZd(*)8wk4Iaz0pu2RC<drawV*EYD$L&pV9tQX4JQlBv;9>`EegAMUZ3pp?lcWZ_A7NdtV^CHV9UI}G$vdG@Qt-+{%xi6-t&!h<~T-N-_bqSVs8?DM!j_bmOR(~WC%S>Cq=W|)t&=BvRqyoLO%3lEp2f9%=Z_9vK+O3n$IUpOZ>o&&g019`!D0fB=E*tDELa0hxF&X_7fqcZxgdv<)g1LhcHW1wW_h$-{aPS%Z)B(;}${H%8ws_;)yv8!(&}!Xi5z>H8-m%gJC3Q-iz!g;5=G}NIhpCc@$BJtcmGfwiP981A4yAaP%R2;(YrM$P-M12!Ugm>qDf<ye$5<tj0nK~n`0o&B!Giqf;)fA6*j`kvT;Bq$@R-qu-D+WOEW0c*n!iRzh25!nvzF@`@oh!uk8H23alkL5yzPG^M6JEdZJMZuuXKL)FPh%7u5zJlMfV<}5o06y|AenMgQ`$`a*0T^x;;#b*TE*(1bB;YAD?{`sk?^mcg)f2SzM-WB~9NbGG*ftCVn*JSmCy+zmdL<;m2Kh!If|j77`aWXt*-ZYOHLP^`+j=m7q~If2t&!x}KAW;|6J|=*2y7$VUkm4VZQU<~}`2d<EQ_C!`;|IBf?6jzRaU>qv6xATvCXy!!zFGm1u3YC#p~1k2+maf1$cFZW__lByq)*Q2>;b*o3rHnavs9t@z85L@>5=XWN`>a9S?t|31(yjIEpTqG0-yAC-L70TANQ}pCw3?V?AGLhjBv+}6+9$SfAeHS)2UU|&WBf!KUE%Lb0{^Qy+2d96d_+8qOsq1Ezn2ddrx!Lcj=P({Wx+x)3upi)7cFC|O?q?Jd2|Mz*&}J;JBpELQbYF}M{2<Sv9)H>tg6#oO3?UwC%}>M1q$9d=-^1Sj
8A93x6e;H+H<gx>=Lsgkc>#l&t`BKvhU__o7hQr=5gsbbmW+6#xf`^`MD5y&71<4QW-Cb$!hk?v4um&qbDB+^H=@#<q#}aD`{s&OGQlXLNw^{Vh=feT>UBDN%Tb^b5(ZA<sJPYm9DDe6{(40;ZU=N4_c1qO!qXPk!|nt%>l+Q~VfrJUv>yL`eLBeP|6;d?ZPmmM2HERK@K?ugat{|<i-_L`!j}4gTOqib60u^XEiB$1-(n9S?6gq~u|Gz|5L6ezkWbe;bU_ZWv(+qcf~P{1#Vp-8!A`7jJEvKhcmf!6)J8=}k5B6nl*()eUoOp*-*5Z4h;y7t5z!XdG_Z5NSC0ZIgU1US6KrIbLo22_1&&Cz6{jreQZ#Jn+miDdv*c*aX+48{=32ted^^_n6z$CPDXv$JiM=J1Ox3EPp*P2B8NO&Jzv7xh>$`Cw*EW##oNmqe#I%8oTCd+^Y-`AjBsq_)C{{yN=0fQ}Hn%BWi+DKUMg0VnYYVcPnWO~#RG7CHgX}thOwG3Armh^eYBAxGbR-u#rcsyl?`)`=TXZ-o&4P^7IOt<JOL04PASxS6fc+}y^jCe*)2dE)^#LZ6Z}%b(rh5d46?j1H?|&a43dHh?U4AE?b$1)KvpxF@U66XpLQ^j}DawdzKhh@;s5(`u#r@+b@k4K1dGd2KJT<N0m79cVQiG(TUa<gxwVX}R``3kp!FgJZV1ntFk8(lQr?`eS>7;P&Ru)>vQU6#Y6(l0SfhuW$(=l)qe&&P9W)S)02m<f9et|i&3=aZSh}F}9Wyb~jWISu^LF7in{tRvfMYh8r#$+8)yF(gTBV5uE&-*(9KxXD$uld8Tf%b0g7#jo{WT0+7yDAOk1a2@7anpy^p5F-68IMIHu>AGa`58bbwPpUWr>!m^GjPSUE;y8!<)@AU)_VfW(6a+T@6_#!iRw*fVMS0(1S5{&noGC<GMO?qwISXCg)p)hjMGm%!}e8S_MIu+jLSVz)*xmBu!)4BM2LBkHF!~V$~Hbr
RYPNDqREEK1Z~j|Y;$r+9}}+x-kvc;G*byy<r~71waj<z-KQa6+W;$}%|_+mIfq&UzUv#ftt)f2$mTDhEPVhuC+bF9XKLKOM;x#6@oGjDzBcI;Zk_3j4z%|XZt1o%J$!gXJ|!Xwx^p+C)x3?t)Hv>xZW_0Y6m%ls7@5&cZh%uKB&VqX_uKmgTJ87GuWN3zMzvY;64U!V5fv^1QPXTvRcp7}(w)`AQm%QhEz1frkUGR$7snF)h3VJ%%=>Xy@1BE@BmD{vFK$>&=4t8?S~2&Rn#!O*!%7627Uk7v=Qr`&MM@T#RdI<w_a=V%YMoTSjc`!dPe!-xx>$cK__F*=%)6>~0=1!SRYP5&ALNUV#2a{`R>?M`F1{poDlgK~0uAoKKJwNNIzY{2DLm=}1duvh-LyhH3u6G%oIbI><PRoQt>K#}a!C;63<-z0{>;Uc{RJK{JOTeB_S{n%R@!wHHtCsH*4%xZdI6bZbyLbzfEzCxr{H0HHIw`nW`dgDfm#RH?da6XWycFL#48%C#llPyyA=4k7wct}0PeL-rZYXVlT)dizQAyt6^qQW_T9F>6OpjBhwPi*^dD?AJjzNnoQi}~3naO3{#o{w4+KQg=Hci%cS2bnogw^$dxFOVJu)UCZW$U2oxc>qm7#e+kXwEN1s$^CHEp94Ss3RV@4gP@YveNw(_tJGjm$NfealvO=i2}OKk<MenkpTm3-{ncn6DJwel{J7%tre|xO(JpPr=N+(9cG?av88kBI4ebDv7pr*U|Hp=ZzAnn|M%d9a2#*%s1?Q?1vo=0r6k-`X`Th5B2j%KB%O3hjr&ENf2G%rnK{rU1`htVg4pWX#53V&&#Q}B#gpE?^x=CjVMk4e1eU-n~dG8VjSnhj8ksYoEkf|pdt2>%qIz0tqi>c7pXO=eCJT=?MZ#cw<R-wy&*nOIAsE45bI$w3b=MpC-Gi@9K0&u@;Q?=ACzX75;7Z2D3V7VzmdOD|2?evS&u1_lMGG&$gGH$U_N8pzp9`!
OZcbY1`l~<lY`gI3_wOh_NJhQfXs+EkrJ@I4+(Y9uBH;}UVE2W)$&g6efJK=K1uLJ@4bz0x5+&{=)+Th{r>j-T~DO~rjo9F6O@L5QCZes^^p@0;WyxwaN2)Gc4-QbE4BL((j0~vN`nOIIo&XD5Se`DN!Mrs<7Lwqmj(xJLdn}#B^aLMp98{*Ok4pq8t@wZ4!R0%m+>D{)R52DCxAzC0zPdI5vwFbf#(%eJ6A2H`<q<K2Vpm3cT*K|5Dryow$9Q}{ClPidbCZrt7>mwi=PJKN*8;$e`E83Mn>_psB$L#5gv>X)M>leMmXqhb27nEg(EQ<e3VvEih=h_=9Y33;2Xzl)hQJb1%>e1eoTUx2Etyi$~>p1=Jc;0n*r4}$;i{`V#_a=TanS`8YsReyXdG%`Yg4h35bq>UfBN&7fs%^@%WRRP>W78+DNHHYlH9z>%_lL?ZO@?5FZT-I5iN-x7l@rNx?aLD9Wu<ii`*0t(0(-lBZ!S_D5ejaqo1&?z0*>k?Yc&gG|s>5S+A(;PRCbCrkfBn3qZeB3|0;<neEa9B%ZTos2;-_R?Uq990O3-4j?ncKa&3!JW8Tq?1PM9hBI-C;0q=03s<ZpDiJNgJSD~N_fTq7;98`TbpDJLf1|_t{%h-mKnL(4YG!n^QQ=+xz->|-J}7))tB@E1C>~mCGm?AK*Q6KA9VeaM42~y*aXB{W4rKTHjXRiI*5qM!nJA>id^z1@qZ3CuO4<dN?o|HogQdgR-^PMhc&XYleh$aD*L_a`G8B$0nFrijz0)F&N>2J^gn4lI-&t;G|u3q;h>Z#(S!7Yuq0~8t_4t9L|4BdP<vMaf=l0Nr?_Y8fw^dWgSZ>>++D6F(48dtXDP-bk8c@ir3KyVF`z@t*PExDZmt40VwSv?<1Th`gt!%epeoYg>h8bhtKv6>DOi|(IsdY3{n0paa!%O$+Q2zAV#C1;Ay=<1l@D}od}>lP|B9?_4}y7%^o-B{kiJ!H<10ymKp~pqSB0u~M`qEF
REQ@PxHXeUh0a@<K~wy-XT9xgZXminb|ycehxk1%TmioFo-u~m=CY^Pvr(hzObGQ4O=<|HIcny(^^~?07RGGQMLgpWh8vyFy~e1n{fFBg1ST)t=^IT@hj>EtB%lmNz;DTv0%|Tb)e(`=sR^_PM{%nW%+hj~+t(X{@W?Ah>}}y%bc{5&{yJN(8ufcMQKr2jSkzuwG&%e8yJn#wAMp{E2E$8q<?k9br#?w5hW6%4bweB$>qa)?U}zfY^SiG3eX&T!nuNfucmomhkTI9l!#~ViPj}%o8Nxbe82-B{a-}k|WICrDKbc%SBe{|k?BEev3Z-wuQ0)EwMaA*Yc8ir60P$K0Kue$~tuN$wX<>KNM8qQKGu)F+Si;vErWV}myvHBks&nR8&`THzc$<K+3GoitvxZ#1X9r!?(k39%FMVMp4kj1{KIZhI-Bc(G^7RMM4YS?g69cb!7Qv#a#7O<zs6MPE)$V2cKBj3gD6?dC;zj`^y*xr2M$CO=9pUGd$(K8PyTbfd6U<)iZ?ID0_BX|*vCPo2XPxpAa<KmT?*XOcNhZ+qcJ|Df;R)R;(ts-&53G5Bd+XcrwQ$cF`(nAVwXXY-q?5>~OwjqKkYBV}HK^H0zgksE=9%A&`ZBiyeTM6YNc(q9nKuq-p_MH*7fN3&N20Nt1{scil$Zi)PQPmX-M!$@gs{5A*l;Ia*=8A=m|s<7!*UimuSzJ=$yz3YlZD*LuMb-JN8WEVUvZ55pJ|cLH+^n$jIUd(&%OnybEvvifw%-Gtt#ikC)ILh*@aaFp9Oc05VOTdLTEELFdyaw)J3I~-IK1KpNVJ<WFwZo*EcF`yZS)+%72tGMWpCcefID}Y@=j18zPDY)Kop){{gUpNNpOc9DN$cod23hBba;mtr!{i_r#LV8yyFGPePPn9qnh{@K}tm2uX*xGYC$$$pTtTPWkQnuqf(;yvjsUW5<D!QgctP-Xe>r&Zou#G{@0~zFxr;#DFhVPl(Y-LoW@?$Vh~jEl)xYsUXYG
kkpmSWJL4y<RgXNr9*jjch&RGvNuoJ$gt}bdUC^t7RBCsm}-AFGj>1;(jmIPxah1({)X>TAJ4QT)~u&Q0yHTo4IowNMZw3}@~8n%u`7e1A^mvz#EAQSeqM2)?(t^&acw}<Lh_6qqWB{%pjh;Rk}^NSKB-#1QaGVVYZE}r7e@4;U%8|HTHYr>ypucA;8j~AM4ZAXQ^T#FW-7?aE**O*Aiet5`XJ`RKx#%QBL)S3hW_;~Q+mHW6w9Oekt6gjz3h=gelG-jv-zjN8zUEU${XYXZ;OyClCAQ<G#s2mOuYFlis?nR{{U#a`Sj7WnSk6PWbmh1&Mivts2WZj#OP`9Hg`Pmhi}9xfULccGFD6Kl|f<NgYUR9r%~y+uXU-x`LwdKae(!&-mngk#d2Oj2@s6Cvbfdf03?Z-y?q3I!tBC|qQ{QPbdP3hj-S|3vGAB(FZGL9LimUQ{#&_#O)A%3A;cY=brObABs1lC4~^HEc0EtfknBhjJG8oJ$|P{hQrpQx#={<!?j3AABrXLlhkrf;=Ko|BRg<>6O49t-0unw6ec2E(XXJP8nlEV}J;h)q?tZ)Sv4`c0(x!f97EOkp0}Y~+k2ht$nLL~oriCdy0hV-}OGA_%bf3!SAwN!=!&5$ni6@gtyELQo)<EyADyO7?g4MV7D?(@>c1?Jm`6f(#rlnLDyfbu}F#jrmA2KvqhTV~R7I-TG%3%;Tal~yLEHXXBcXA6`iwTyX`F|2>pQDpk?hUDA?Zq&CiK65H@};PaXf)pg%>+pD$CmE$oPPv(TtlMbuq8oIYpU)lafKOFCgaYDNVM$|eq@1_y~yphAw#u3@f+(2?|^$o58%wwB1mNK*?wf%62Loi>hrOi_C>QipqfG;X%(g#>PU9N*^IYHBo=UHpNXHIPHfV>Ap0*EKh65x^2}bQuB6C0Qs|>;1ntd56(bN+4J`+kbTqRk*8>L1Ya&UUqtsgsU79&sMzZlGfQ#0@@dG#RvX7exPM4p^Bk()he8sPcHW1=^
B9e@5WF_2QVH;%}id#68eMFdg;WRsDxaC>%!ZsEWqcut6uajlzfAB;-1wA5B8hJgBpAH|QjkO~buZ>S?)n0X6?B&t7i8(8wn-g~3+2BD8DoP!O?!FErZ4<MV_-HP@x!HjQ=cJ2nEJ-ZUZ3Mj~SLdj;d^kBO%EAnL=lgc~^fSnP^-NV1+XzM~C863iyv+*68{|r%EyMUiAoBiWqkn=F6#jh3_UeLEPxBbUz`y}EpD6BKRQtR*Sr<T!^~x$j+JccXA=><)R$_<Cw?(~W>VhyMfalKgh8%6|qTrqRKhg6)Dc0>v`w?h$0B9Cy(PK{__+=q(8+k;JCo|nc4fQ6M#JdCWrkA#q4$ERT0K5q(05YhwgCLyEP742PBizNZ!o3Yp;AI;Ik{!wusYeEgWJb#^7!<~zA_~MgR1luq-TOgbK5sH_Ua<+2*qLSiN%G^5%PoH+Sg&*;w&7;Ej4i5OiksbcQIj}*uj+W(==JDQd(8Y1i`U;rt=l#sJnzH;!;sGnh#e4y&@_atcFU}|&XIWlZ*Tj*h>8S+$SdY)M2lai8Nmq(_ez<xML>W_<&Aj2F{dc{=7YF=Ng@OiFq=HsjzMTsGchwRh&n{X0l%TlY54qe6;R*$Xk9sW^;Vy5f_&E#3$OJ5SkRI>E_Owli@}`r!01_LW0VS=WKPFZ(1h5Ngk}JT6$PvEg&_%?wQSPl3ZY!g?amO*UH`e>nwB@d?j|9@SC8%y9B(FOEoglbXw)6IIFxN_4AS@cLDsFHK;5;Sh>vo|49+$rdB033<#}Xi8M2xqg85HgeT!h63jyq!=}b$Z5;Nt17T$AQ&F9OJ6+Ta!P-!t2HKn3HgV~)L-FfY+yvPh0jDUF8U1FM2YVu}P*cutQR=t?Bj6xAPoHS4%!@K-VT>idemM`H6Y{6RDkUU4+Zyp?;{e7ZvNYGECmDj81a=TUNiBb|ND+IiWcf3#^@yfpHM)c6))WL}WVJcu?xcmp^uzbzgGb(-l9410OK+l)1v4o#<j_yIq
pX9B31&xVhb-cWBkthZ3W%5xxNU+}Ex+t6XA^{t)&gu3~r1EW0wwnpJNiR2l*7vInALH4$0Ti%|RJT#ZI$JaY3U?toq2PGvcrO)=SP9=>0cmgyCZNY<C*)Y#Zv@n!^z17=VmJhuDtt40INntxbNFvn_AnaE52)u-f5SIB9Dl<7dF2^#OOrKtNh0nvF5$C@ifXvDrRSPdTY4$&l|Okg_kjYyMCXNNhtO58YqV#d1gnr|yg>+5?g1z%tpp~fZ!mmf3m&_K_*X+x7Of?iDba7*ZX>`ODn3lEo(kM>kk#8+CT)gou2f)<_x8d%4ac5?v)miCVcdEfCf9}&`N9kt>YA&#_W1a-)94=m%Q_zF51hv}{E@iwiXs2LPGZ0<CC&-Bw#L-^Qr#oHwuhS;!uf<6+n5{?o*!}bJ^r@oD}5!mKlh3a+PdR`ta>%R3h<zsXXC)6sH*OkHpy}#xl-AR=+|C}1)y~Jp$dR=+=~*ikWGbj1m9$<=l<ki&a>JA2|8z|CX2kmbPfo0x5AVVJFJS+qi(#?IvW8e87&^_A(Q~#l}jsc)S{vtHLXlOzwB2@2BaOSXLt{3_4z@W{{uN%nRX|w)T0zne4;HtR`a0~8RzG)N^-tk90l`&IzYfZ+GKgjuksbkkg+4iluH1_dp;xApq-+!%Zl}*?;>~@Bi5@|>7~Km(=M=-gW5!~01IWX5Nwg24{YTVEIb1{7wD)JyR}ZF?m4<5=TEuudf0+G0f*9a4@{vZ+5OnWq|7wZG`F79)6Q#6%&VcaJyWMUO-q7Xf$;D45IC)Yvz?P9<CjHH(=WLpCkC>C<Q5gq>uC#F&EmL1J=b5)f@m&%M*&Fa4$uh^zoZLSssw(->x%?VI0i48m@&n)Ek_3Zn+|7QW?oRyy?iI(4exw`H+%s}Cb=FDD?QNs-qvgv;oZTQ>n?%xU_ECiY&OT`6g{ij<UFv8m#bHdiLrJcpkcY4#qS+62u}<~Xh{-W*YUIM7X7S?c*3RujfYYS1mpuG?S4m@
AO2!g27+}xfSt8G16(d0U+p?fwClI0Rz^e0n=GdFYZdd0Jo`n~|K?Mswvk2eE;*~?N>GaFsYlYcw(-%oU+esy?aJn{*QV9q<Esm|$uOgAK(X=lT>myrsi?K`brQ*6Pz<0Pnd)X&?X+ZY-%$AIiYP&K0<0njThiXMZH^)2rn;x3>6XnvLvmOqRoz~@CJ#YRL+vt+o-%OU!cTu#3!)ZKBxFhLoR4)_&-;X$?(gL-*Rs1-w;&d^5$p`I5W3Ibl^&4Gc-3v{K|N<J2rv?_Inf@>yM=!ttzPVFh3dO}!~z1{h|U1?Z!bFJxacJ>k(et*32I*0oPqmk?N&aKOLb;WYJh;&d`^kzXd7yzn^aZC)0_eFM#@&Ih!bg*x|XaZ9uqg>pfZX=%`oRR!LAkb3Gg}>TrFk!ZlXk*3#Pq>EMPM_#c~L@BvA<#`L`(DMi?A!ZfLQ*GON(v{MK8OQ~Tleh?Ig78GJw+soed6T9p5{(-YDRZZJ+-);dyY|7ec5u_NCGBQ4}VjRh~)sdC-swo+~D5dbWkv3klXSpuJqS&jhOO?=2&r!ezwXL(*U6A|ZqaUWj1=FHa4lp62_=B31jSBUL!?%s4Ho-Qz60~ll{Jkk#+At8P8;zx9xMt~xL0+quE^))0i1AYI$Z^d9Z?QMU6lv%Trn0|vX6-(>nj3n=8w)pZ2lO6WOC^t(*C`Pgr?5d+~n=RK+kFNI6jzy6@)CEXmDow$i*lL>H7W=8);!7)q-<)IgOgw|y?2_Il&PpV8PUfYI#w6vfu*&~DZaB1{PCLT_SWXY%uDUkMC>l26zr@;s3V{~o0Uj?&%b=V`7YP|r(1m>yTZk1izBkEU?y-Oq46`t2)BR+xj3-?ZCgs1Q@P8LATc#1u-K_<t<HC-zrR8>oAVFdnYjro56&g&soRL}Jad`SfVw!7hiPk5##PA!aul1~0A8C_%=dcp*I5rsrLWm_SC33lr!YVs-9NMkA$#i>?VIYiBli~+ox5Eb*0Y1{3#5)M@zbScL
td}F7rreLRzijd;E`gG_<mH3#xxNkY-AxdCalvsVWC^7Z<0?2=Fs-FRHUi=lxU!b1joB1eEsc~|r&mi4$xhK=M<60>(7Pi4z#y`Ajh&{k^Mq7R9aa6I6%o8F*o}m^(XJFRWkBywoBrzs>I|^9;7vp3gFt)xVOhlUU9NgUcS!e7AWiGtu~vmELy-R9Z}!Vf{&U~z6M7tWtCy9~y!F6bBa_nGre?(Lmt<}*26?W}VXH*AS(b0Qx7W}iqH)iETY(AIY&b#Vs_+cFX7|6or76WM|1U(l5z+lX%(L224}W~tl>0hXBr34YcAh+=D9?8{$IDacTI~?XZ!<x9%*+$i$p38bHUW$;8Ka^bHh;}c)EpA|2B25?I^4YsU@=Y)4Bp~uE`FCY3)n^Lp(GY0SmNGJ_7b^9{5WibAAV{JHb?3(8mZZXRfdzchMO}t9N1a6hk?y*E@sLFbgF5F^;DC-=*Try`y45MC6u;qK>eQBpWzq8%`?f5rMPgE;=O%5UQ3^=bSUZhK=lVnlFiPQ%vMYEbsoXBpBi@m34fqs7nzRP8`tb@E`v?ECD+}!hw0Zu^nJy66*SRT`J+*CA5Fv?ASkz^kJy(X6VwAL)nx5E(=MxXcQ~5tcGZ1zG8=oqT7vwDS5VPCC$trWh;45y*j}kTfI5SgJ{`%Wpm{UF&M?bLsxRa|6`~c`6UWyyQSaCl9S&RD*Yncd_HV2vvOor6YD6$E2%+8o{TKDjhx_j+3+#31D-KF1Iw<VAbIKZQq6#10$e659Gg%kXq`Adt|4%8#cS$H?5R>RcJ1O9>_%E$8QNd1X%dmI%o}>qv#bVFoJ&+|MN$-#&S{yBg87}V-5OY<*Z{v6yL`gQF;yPUL)?P6WpF&qkChJxSbxa9$!BrXtv?ID!GsBaD)L(f6zJhpN6{?`ou+d{}QNvZc0PN2hIAXRLcZw===j{k4Dtqn#k83k2f<V3uBgm%1Gy-C<)PV>VJ~Ew=X)QBm)q<E3tu>~dJHxy?+~~tJ#7^vc
_n}AR?8q!85&pRPdA3$p6^^(^Q2pWlDQf+39unIqVEV6W%+5j<+#MyKCP2%TL29hqRg*Y^PM0)r5F1G5U@xbLcAChd-czwtD$7pKwhaT{_B3wU?Q)<dt?h-3qyVTKMnQQMKwm(6&-xXn-vakSe3>anJ*@z|0y>fbf9;Y*^Q-+?@kRa>I6Kx=WWZSSUMKuCI`Y3eLCoT^|68SwUtb_i;~!2t%}^f>EPgFM<MBx^F4q8$SpTI5KmJ$W$#=PT>a+2}$B3P#I6jdoZ)`cEmWEMz`t$Y<XF6yhGxY{|b9o4#XXB96S#yo(H5?%#%N5lPdH0Yxowh;bBZuWh?!NSb$szVJdSEVUq9__Yf8ujqx^~mw^Vc4lI}ojxN?E*H)^5>JPa^~`mIQ$5Mn^q`eEM1l7`?!T$N?CXusCfE#hB!gUf_{Bozq5aIv;}WN^%?0hRBBEWB;7#cMY$)c?~1=>qSSVDN?e!*<Y=N0^2v(al7xd0-U3Qm3}X#_)}zJt!PbNW&hNSu$08I!lrwSY%K$^u#MzTOa-k3p6^X?Y^a|#|2NBEI`U)mgwLf;`meR|%1Wx`Y(VwPD?ej523GMLXlF$}wT%q`AA<I7k*xFzpk5y=e87X90gr!L3}nh~uR)8%tytL{(*!Rx*oWw|!YH-K=D}z9ps7EA&)L{E%1!?3xCrJwRT8v7Y&#P`<2tK#diUk9qQSx=n#S+sNR5^;tPIZDOROTg>TtB(HR@xQzlGQ*{vA@WY&BvbK0|H*T09`gw;rfuCkXm-5pDf8|Mg5<vj$U{G50o@Vy;8sbL=#z8?@&pxu{C^P+&wG_m{R1OM;;<PzkVXtTO{R)sq6>@&R9Lv3T%wUkLi<aSLR^$Q(2XYsTLbNy1Q%9k1RN(gY70-8miTttU4bc@B66?%Iwf4sv<Ry3i1pms0Iuro~2g0+L;c`E#T;6hCYw)s1_m!D731uhM-i^I#xEbj$;by^ivx)uw$)N0zq+c^G3LC-XIT2PsYv9j)IfAapgI
w{&T-8v-#$6?o~(ILbdbt1R47U&~Ab$>~}NbL1fr7+0!(jL$W2RTI7yUzk6-Pt%X_lQQdnvogrP&pCH}miJoZus(}`X{I9xCa$5c<$aKGk8OH(1grt3UooZ)%0m&c`BQJ6*CHElhwbDUd@d=%Lr_K%7fm!`K?E5W&)pUn4mV|Fz0zmg9#H4LLDh(VpZHFl)-vfk!fL3lx`7RjJGUHqNdBj#j?JE?5o@CO9RRHCvmhQ`lSWSe%Z~fhi&lO-4f*AP*$YJ^k_g#S?W6+r(b6wkL-(t)*C>HzhDASj$<RJD9=HMEHH8*R1^cI_K{BG#R>4C2T$mj&mV=!>Bt>`?Ee&4QV8~1j%{Ow`4HrwhL{vK2&UeDU%)&8oHk=9p`{?V$DKTP+gv@H2eSuL708^>DA7^gcKK8?h6D=HzoU)+G&KTYL?&n11EqAvHlc;sR@kh(8EV)bed;%UNH&yaN5s(`ut7=R7Hh$mKS)okuj&a*|4)h=*$_}~80T!6&xs|{C6$tCkRNCjZCh((D*xBS?hV?3rpA6xAnXWJ7*vU4mitu{`F9Zq^Y7B`yMR%SH_hv0B#CZ=Zxn1KcQ{W%grbdrSsW;dNZxY06A^3;xfSnPrtVMQb8prX#{sMwQf0xt;M#^67S?qSNu}$YtxBg2`k1o!+Zt|`0P11b*1%^&ms>pGdKqCu^F#=nHMu1pti>9OJsuZRztS=ZOzD$SQsBIA!68&Ag-<W?PXt1>fS2<39K#7=<Rb9*jNOL7jLWz1vlEUXro#O@LR-i7wYU_}wlJ$A%@T8Lg4Wljaix)fh4|^B@=m0^YQ_Pmmv};{3k7{p5XfEKtxY5<6BoknVmRj1@0>n`sMBXz{a+#k`g;3M&y-`~${tJe)=7eS!-y_59as@;ldKY!V=<02ti*LA<(NAOnaGPLL^sSYxbJ23Ox4d_LmyoeQQ@Z<CSoT<ZZARfDtNw+Q5^^79zE-8!tN>f{4x%tKL`zzYBx)HPiiP9>Wl9^O{?>}xRBWFX
UHG{8{z^u1gJkbJV%!^Z#Qg}G{Fa35;~41bMH855chEA;7DAyKJ#6eQg+P*)N{*v<)y=PQVtXA>JNR4}SF%4UvkS7t_@b-sVy@8ePu-QrWp_i+*GqRLdWrdQlL2CD(T8~$w?~3Ri!CRIyLO0>eA}iF>?tuVnFoJD<RWxBJJjYg?<owQTtLb2c`-9v+ryFHKBr+9V-;a`H#}EZNHHfdaAfviQ7ZCrHMs#yrRtowZrYG**@zTrdqX?ssfr%8iMM7-ygmR9oux<dxWA|lHBDl(!x<RW3IdGu8kf@qClq_8zY@uQm0@0LEMf%ma0ajQLB2lu`~at3z6?3a+5v6ViAk<`B3#fMv3EjyuPCXknmdn?GCXnwT1>@tV<{frnkqC$9xjoH{+WQizb)Bwy~P{0xQ_*SL&8EWSdf}Vz?NQd@eUfG{p*H-6T*Ieu*%{al&2z2CS4Xm@rv@T>o&B{Dv5kO+H=*8@q!-ZODII6Ntu5DF1)fPg>t|eHrveDWm4f-&oFMmY?D?P5%YGY|LTK<j!`i4X2vM47O+_SqrDeCWF&A=ab9rK1G|%H%b`7{FWN1jnxftY=YDS%nXMm{R!A~xaZG2f!a?o0brebc_x%J9Nx0Y6argPL&;&#w1V!(>{J&DDi1p}%eO&0%Kw{D<MEUiXD$>q){k#0FpW;wrsKlS=+p-YO_qh3W19%WTlqws={X6loR_1NR;Q_@Uiacg9iCgJ?!;amk3oY9)-Z9Q~oS?<;>iKRyRa62eUs@+b<z%>xk*cn&5T*Py%-)z$KaI0`t+DH01MC<20`VaNKTP-wc+Le@bE{aFMre;>dku}3Ud#Wkp>NgCDqidIrV^N!F>{3iL=hP-IQK0_&0q^GeaJT4;(tI9=<H<+{1uv?`G?_HM?-i1JB!%Ur%&PdzmRVM`24!K$qDRsgl>@nHnRjnUfA-$XuD6I0BqcRJ4Ugn!F&I!K2Dj$;U0+u<zSAuA0sFYh(+=#&9Mz)(ozx>X(Chg^ur41e3NCx
M!zEE6P&wqK~h8%H%t(_)mZBNgCBG9ftaGIN#jm0@W?@(9z$x0P=a%aG#YkK)p^ZXmkGkgbX^pf0t4cHyK$5_*4XoTj%b3%02C<%;kgT(KCCFHB7-)lr1DAAy6koaXj#@pnuu_dWv{@N>(5m8h}An4zvkqP#N5Svsj@KWc?U-@zrV=Ed^At!&ueh_=3m!SWcLZ#l(CQm9`1DY1;7RuEzOI)Ze#235lRH=Kj9AtkkF!VjU+lKWbU)EqfRb*-++c%O$7v`>->8t3a`L5=vC#&PHZ(YnppbN3VYIvyfr`S?Du?ZWvs&<deVzX9zYz+YgfffL0RWD{yZ?%QQ!)RBV85RAJJ+%4eKmXD;%^Uw=QUK>?FFV*N>@=aw5UkE0Q}FcUZbxnbK6Qcb`-hD=hpj{vnJpre`@rg!R443;VNmj)Llgm_3GJ2Z%iDHq!DZzc)2UHnVm^RsM}x#sK0|njX)?xf?!Gypw#Al&EYa&9Uy28Mx%}H3mNN-YHI6!GxYNuR(|S-|W@ao)HAk>e!-LavYM|-5xLGFO+KnaX`1!e&A!#y;p7Q(K8BXA|tsS*u15TrBNwwrCrU%KYr|^1(!HTTR&F91DN1{w?M)Tm`=bu8^^}=2UOH^Ii)yY>h&B(>|U79RsaHUa(@j;OTTYdeB%T@Q0~;%WAqwh+Za7C&cXWlFxL)e7Awnug>_~$;I)voFSQyIi{Ja4%Spytl2e+rDpsDrSa<LMjc}Ig>9kHf!m3KRZS#u26%eHoOXD%`WDQCx?6>2EzGw)TQoCPz&)pd>_0<J0_$Q9O<4T+7Qh;6DiR-#SMAlL6$sJgR5%yCr)Lc)lKbhuaUThBQ2B&)6&<EaGr7_uhR(r!YqX0#)1zc;yV`#B=xX(IjKjR)nfeblpSFk&O(hp0mzqZcPh!GX^^UJ$e(RSPK)3nMjARW2du<@(DrjhZ_78X=68~Pw}AU0?XEC<%1-<BIZR-Uc&oX??EtQTBo8A}Y%3@@qv0<dB4>;>QEJKS%2
l>JGhQvttM2fy_=U|PP*9u>PE8bOt+>|X|F(;mmEs4A*r;Ip$yT9k~rps)&!1Xo81U}gQ4c)0F!=DjtlSK>E+M#Eehd*WuDWATRhx$m#xP<SUYZqMuGdVd1r$^Rc8IN{pB`y%ty*NiP0;wa1bq&~E%^KTzS=K|MtgNtEtQDyfHG!jfrM&Nch(}&O}<<J?3O_w@Rpca15w!OVokSZ1=1o<FK1h}$wBa-?UmGjNQ3Xg@9FrOnA>=+t8-Rl~lm+K|Gg@i)aUnwQfQc{WOD@&hGw1oGiFhCz2FOYrO{fQoTJX5~BgP^`2W#hJnMZZ($k?>^6K%!^z2wS@c%KPP{dHiDnl;XiRz=ouv?=c8|uzuwcxf0*J5>P4VC|L9~zHG4f;c51+uu9Nwrje=N5#2`KmRIVc7=%3_brXWY>%{m~U~i$y{$MybOgcRQqW2<eqBV1&d*L_e<bIwOc9OK!%HoOB-)6zTdEwo(f8lY3LObc}{~S<U&(8R<PibO6k?@o?TIfA5msW%sP07B>@H8{Rgl|{cAH)f$-9abs?K3%mC~xwj(Pz2IF%@$M4%3H0mn3T=%gP8_-?^2+HwH0**vqo!JCKZQL75cXc<>}P_zO2>(Z6w|jGq-XH1{!5apzXUa+K0t_|-{pV<C_4ceVC@BtXTQQYL=8FOZDG+^4m9B&b<B%xNyM)y47-@(yd~h`QtM_DWhzy`1@m5BCC+lns0z<|T4{00t5??$5*2sDmC$W*CW@`jYqn|0aCWvq;ndH{a>SIUhPYzB&!STV#+O6Ljj`#Hk7?fQjCh`1VO#-B(_Z2K7)JKBgah)&Dmb_K2U3&HNh-)g(^W_9TdSlh}3z_JcqDcj2Y^-$$Y(f0t$gC5I<>H8LqT;b!Z4Yt;~fSjLdV8ZxvWWX>p{4&B>hWvk&CPN1<vfiiYZ`?IuMVyql9MTW)p&9=)zs}+6<lUDd|T5aJbOhu&7SmUZ`ay?TU|GFImLJ)k=fq>Ai4dMK5$#Y*gIK={+(u39&
`(Cx%tOI>e*k~18wQSYQZ@;D(0gLl^xvFExV><ahBZ621J9``~fp#>{RVx2VKUlUlF`CS$l2fp|M6q4k>+vO$HBePx;+EwQO=Z<q5}S4U#ogg4rX)tN4ea1TTBv<(XGiPepKY~j*_nVFMBw*7+7Ow!LJiTb3ZpR}VnjRWS<t|yqvaDo`-kP|NjeU5o-q4f;CL10{Bs4e301scEkZ<3Ak6$<JI`i&Gew)bmwd#ZG=9l)!kl;*m6T1Pb^&Wi&DM}CwSuJ!^RA{<KH2x%S^ah`Ijc*1kYQs4({Ou>?afcty&~kU8&xC(Qb-}F?eCjb+%QF}C1N62b!B7ZX*mYbNN7g7zF4P>O<nB9qBW{j%rahjJzm(-vNqF&7ml|&bnx%Th9+7*k%=4?D*%J{TgkCkZVGPi5WlNFk_lEK3tCQInjqM&F^WGKo6}$fC%hi0TZREYc~$H9V<^H=hb7R9&*wIYegk&#PrR!|XQ7Y~(HvU-o1_o#*&NP|pX#Z{f>lb)I1^Q?YV9F-N~jra21`HxVkPY{p!Lc5i*Xh(>D;GFV5UrNv@ngZJCD(>C(BHQ`%Ybait{Jmd}`op%|MrNfAP(;mFGr_6VlAFk`OlL%WM*;(AX#wY>JIuRU}I<ZtDe4Zak$El=)KJ2aC;I<(H6~`QW&LLutk(?7s)`j*7B;y|N_Aj(zMj7NeAnA1!kKcPrpRbHy7af~Fy-H`e{5XbT!uMw2OD(%Tl)`<cNGIGMMt6+H<DS|ie0gUkM4+tHdp8Z2l#Ryl#jLMIUrKKHBKwp7K3$(g$!%Xc+4HiH<FJRcg1v<Ov_*3;e3hVpX*x{*bb$O=C!Po7~w>SR=hGOVpj%533;J|zmgN-*7>Y}C=1!%{CSy**i*o1PZY>*~}gJ@8iqkPRzZ^R>`Wy;=&$j$N|MAxK5DK)H{l#1%ddHkRlbAvWXakdN=j$|^)i)S4#CRa8-}q15ZO%JJxjZ4aanX0P2Yd!QDYvNDEE2(pP|{E&}<JNSPFaK#jp
$bgPf0w^Ya7J4mPdEi9%aEVx2F5b|5pHVm;_;=k<^I%?eh)1XbA{9$*O)#mUjJ9hmj@GV&mG(3KgT<SD^w&rtODOI_7<Z|F_6uHlWC<d03e{3;9)|~8jrOTu^RJ*x|GuKk>ShfSH?cLJJgRj)X=vQtYB=EZbk5vah49C}>#lYAOq(q^kNG_X=ni$#e4-g#6q8IEgK*;Qi`-)1V-UBrXC)~&t6ij(Spk6K%h6aFI0RKWF~mzl!JfXQrsc3aByrS=aX|lZziQ-zLL#kF*ydQijI<Nk*N<KWvtqqY^Rq7(3iVQh!_tCK60tj(%7!TGhe<D(ke47gi{-Wm7%8TwpeI^KGH-+xa^2~`9`OK<%GaJ-kq030m1=&-0Edh6)|2wRRtN$6z*uY0`p3{SIKTE9F9BFME(oITIYl=+KR?FKNe(zJ!p>yh7ghu5fU6rMzX0OA=$3<BFoOZL=qrMa%NK67ci-)LWB5g?$tGgoY6~vR2}rWWVQ!YjmrsS}aR#d3sR5V>TxY$sQQb8N7qfq#QEaAN)H7beiDVTrC{WoX@pJkeEaNW>)iMX-K4?EnyM)`-x+#oU_6nF}wRvuABv@gfz^{IZQbMsFCp(ng3DS_sGN%mF(9b!Ag<h8eUOYn_cwJ5Lt((DX($?lE#k!UiN8Z05E98f82cVRsKG}{jm$lu=zr#*syAF66WTAP5PKr?g4OG}^5vF_B&D%puPz77!mI&lH&xr^U8o5#FqY6=4SgOAJ%BSlvBzuJRWeOQa#Of+xP|=%zKiJWKrVYOyfk+Yxj`Lp(|JNN?S`a-;HzvP1r&9!@mJYvZv-=I&G%_h{N*qBJ%r{2d)w7cl=#yG*eYP|D6wbz)dlHZ&B#)5`@sd!qSj-tmDe#$BPKPwC&QR`CFj`Tnnz{|Y<l}3KVl0Kw0JnMtt8M!>;0m_=Xbn9_a%gu>oUWFd-AapahL5bnwZ=14SL6G)lC)n+GKO>9W|-87g`+i{SUfXy3T)L?3fpEuaq}UtBvW2T
;}!s&ifYUgAkOzkHAg3mi_ruMpb()CHSxNj*(LdhVqL~WNpiOxqUv4lBzXn**X%7(5N!b*+X^K2z1UP5p_%v(^^ab_O9bE9)-b~Lkbhs6v=9&20(MXh8<{3}R{|0y7}0M6dv)lAiYW{8VJJbqWGEc@ZPsGlt!t=yjt!D1DnjIEkGRksE_;d$?i;+LaW?7b#26YeD&&1FIJF5gy7q5ls~>jEy30$(Ot+t>XT~^;2e04}L9iPIHMrEZ1q8w8lNE@MGP@w4*qB~Yx=uRrUhK5RzW3v3M5vVH6fuuD9MaM5t%HMwLjA1gW$cAQ=d);FClR0&;3nm+d*z+X`V&D<po>^-W`GFizmI-ae~J9juAZm9+MH$p=|lBVr$pyjJ;1s|6EifAT2PpXtyK7*op{J0tooRFit|2a(nA)92Oa~(h{Lrp9jnzIB&bf9>=)XgTK8_SHAoO)aAS`hDS4`Nf5JsX(msf|nuC-g4*U%;35>r$^&CTCMd@Anuk%6nWlX<exVccT4n)@}lm&Au8GFeP6jf9P6m;;K5My(bYOzFoeR#$RELw%~!^d2rANp(BEK_2*#zBIRgksK3<qe=2g^XA>QjkGv-|cj7Xq}1g+!8^)Td-Q9%1zm}CJd&B{`XAU&B&1A)ljmc+Flw>sSsVp(cSmVqt^lUbW(Y7U+yYrpv6q2FYtE|?NbjK_&tGOy~UD8%71B$wQ^~#061#jQm=Vc*|68@s)M9KGC^0m)=WXXhKEt`iCh4BHG}e5l+M^;Y|7@B>?$d+ann4|Abp{Ehc_?g`e?fqL+Q5FFVti^0kE4=bvF0t*M@5vD`CuNC5Y%IV*zE371pt5)Ep+@)G=pXkyLYd@zEa=JDlb~TJ##Jj2Hiah9B!)<tj5*VFwj<vDz#gei$rGW*!k(a#WG{T`yy=?<@;uCD*NtNl=+u_?Rr20`-r7_7MA78w_%tYy27j==Ob|s8%@)X&IAAVs=kBaGuC92n=4!YxAT4NpFOJQt@R7ssEjs&Ah8(
vR)|EG&IRp{e(t_(k4>v^)5yYl1xOKbFEX*GR-HH(Vg-m<uzG2d-AXt)Yf|hmj~-%eui}o9$IoCrSF&d5}`=wTzoRdVm+fLIoYty8l8I-ee`u){z!!^EZGI!gS>bEoQu#Zp!8Zc00E$J&GiESZ`l3<vBYQl0ssI200dcD
````````
<!-- /QSS-FORMATION-REVIEW -->

## December 19 — v11 historical candidate review

The local v11 draft adds an opt-in Zone review view. It pins a selected closed candidate, its own band, candle evidence and earlier break time. Candidate numbers step back through up to 50 selected bars. The ordinary view and C2a engine remain unchanged. Six local tests passed. A scalar training comparison checked 6,482 candidates on 142,095 XAUUSD bars. TradingView compilation, display inspection and beginner testing remain pending.

Recover v10 first using the blocks below. Run this block from the repository root to recreate the v11 study kit in a separate folder. It includes the builder, local tests, guide and proposed reader study protocol.

~~~python
import base64, hashlib, json, lzma, re, runpy
from pathlib import Path
text = Path("PROGRESS.md").read_text()
match = re.search(r"<!-- QSS-V11-REVIEW-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)```", text)
raw = lzma.decompress(base64.b64decode(match[1]))
assert hashlib.sha256(raw).hexdigest() == "7d521f880999c6bc251584f0e7caebd6da2c40a140464ef3490e054e94e9a76c"
folder = Path("qss_v11_review")
folder.mkdir(exist_ok=True)
files = {name: body.encode() for name, body in json.loads(raw).items()}
base = Path("qss_evidence_v8/qss_single_study_view_v10_draft.pine").read_bytes()
assert hashlib.sha256(base).hexdigest() == "e3faba49f107a4ac720016ea7d6785e13b8323611c9a4453cf5167c02d4a0d16"
files["qss_single_study_view_v10_draft.pine"] = base
def put(name, data):
    assert Path(name).name == name
    path = folder / name
    if path.exists():
        assert path.read_bytes() == data
    else:
        with path.open("xb") as out:
            out.write(data)
for name, data in files.items():
    put(name, data)
draft = runpy.run_path(str(folder / "qss_build_zone_candidate_review_v11.py"))["build"](base.decode()).encode()
assert hashlib.sha256(draft).hexdigest() == "d221bc0ea36f4eeb00ff525c55f537b0a65d263fd024b80078b32a2903aa008b"
put("qss_single_study_view_v11_draft.pine", draft)
~~~

<!-- QSS-V11-REVIEW-KIT -->
```base64
/Td6WFoAAATm1rRGAgAhARwAAAAQz1jM4PsHRkBdAD2Iiid8fwfk32NJtiWT7MRl5YvlSw+ylxoP
eu27jXozm37Eg44sr4312S9DJcr8r0q2UKpKaMUYJcrrrCyjRmnSb0fmL5CB8O97dam+0aShrsyL
LV9FXOJRPLRaIZ/Sra9YUTsj4Byk3lj2T0LfpIvXEwOqpZwiERJxcAV1bvAcoLy7Ei8np7HtYSaZ
9y9evOZPQv24xKefkPAQW/MR/uSgxJre3O++K0AE/jVEZEUQPPZf9GqIbguyDw4X9B4FA46cO+Zh
nLy1FA+SuxIgdO5InGlL0+hpRllePviMrx4gXsogIriD9RyMkJMxzUPMyV1Pqbp9A+mzPpG7Bq5n
8PheEiTCK1vLiknG73ccwJus6+9feWqZBaWwVNwyQ5L+/N7Sd1hhwreuuFirx6XXVxVF6cqSjEFW
ijCys5/6TUwZsi630Kh65C5JAu2LWuU9JeqBRhitY4YO+3DB7qn0CpN2dgTwK6OljOwmUU9t/Qg5
Q5YDsqi/o6hgNK56dJcWysfNt1jJaB0vNtAbp90jQhMPWo7DKOX5e09k9piclYF1V4iVUw2yl59D
QMgjh4KMqy3i0MjKjnImztocvYuGHxwPCaLcIC9w+QK+eh+WLqIqRd1RjlclEEII6O6wRRnfl2ln
F9CZIcfiS4tyMREI8FFCXXYO2ZlMqgJzpsZWEBnSuNbRGZNqJI863q1ayRZXz2m3CqwX59NlMxnt
ykPYhpC3jCRY7wS9E9O0VpLCGT01samR6fKa4GQZrYwuX8DI4l4SJaFZy+JkspKb1zhxJ2dBh9++
wJ1T33XT4wgzawFUkZMkI0Dq/Tk4eg0oQStXzffCfYYGfafQwiyD9RgWuhJLXLnO58QtSEv2oM6K
QWHyo8dm0362PbRbaExrzgTxHEEalnZqKi454/u7ImvC/7tiBmpOlTCS4LZH33IUXoU/UOx6tB67
nkWKfNukfZL21IaYWrze3boirkZbyMc4n6MeFwoCqGpt9IWyYzbl7NO5kKoamujtq91IoEUwNiQW
4dw9ruRm6BxAQyroC9gFXO59PH2yZfllzv+qsV7gEQ8Q9yM3S7UfEo7hXYUqRv139+me4R8tZuiB
RsvdNz5gro8gIaGVUjnDU7B9KFS9+SQKsVtXNO3pDmkiuRrMuAV2XBPQOltx4grRnLQs/2voX1sW
1lIKMA9fFNCn+Nd8AyMCTTA/ljs8KFpvi22V0COOJBhcAesXrBkMa3vyGdD0NMHqFJv8iIvMP/vl
mTYI4u5UYkCnKrwPqAYWl932TZQFTBroSZAbAnobkhQYScaDcuULI6uQAcIuqXPNc7Tf+pQxXktG
WVBp77j6TE4rqCfV1RiYefWTVKNz4F4E1t7QODc2jyzsGN+E6BTL7qz54zqYNntqALUSgNF9H6FS
IvZwzXCtWVNg1K7AxR07MuAgs19O5uEuwN5mrJarEzD8xCrE0T80IJIuU+hTCcfYzCyyN9si/E77
AtdXRQxl/NSxTgP8q8ppBayJ6JVowGuZJsha9CNgHnM6a3IiFX32YugGEcBAuJtVAhD2oqemC1Pd
OjONIniLLAXCF6Uf+Kotf+fCIr5AIZRfHI0nX7cqXQ9PVkkbgh60Am/2TQxx8BntmJco82ah6oX1
UGmc2IvCysuEbMLg74hbIU7Aktt/peRUt+i+a+HGilEXd1ONh8K9jOT5a9l+im/Pjp98o+/aRqzi
UJS7G43BswNKqJsjP9eZzMMsvnjneevzPxZMFwSAuQzvJdnoCMmDW9xYoA5TnaIR3cZzcAcJES5A
oVka6/DWLb/8jnKfoGQeGX+d4Log/sxoxOiHABDiwVQjBPSwqMrHgF9viaK84YmOWgZ7HRjZu5ab
YITHuZqrHxELJSHEwUDBdYvIUlz9C6/c+Czn0rbvfX4jrOOYn44Vh17+GtUIkseIPdWzbCyNlfoY
Gw4h5Ea9CW48G4BzPCHYuufMqwBrsgKoiJOCuQpmwm8AWNWh/wInjr+/1BkamkLsS9YnxgCBAOhY
HwpaAAFEWFIcHXf26mJiuH0R04Y2Z1wq3SI4map8AoAy+4vQRmtWwqVUa0ypewRSE80Sg3W/HEg+
Vd3YXz4X9e5wSyvGmhjEOAyDBmQC7nTMT1UT2Cl5Cn994ggjZLkoKQJKry22YbkNapAYTba85kDy
BD8lvVrQhMbMbQiZ0a9E5KQaJVCVPD+EIE3P4G9/swOCHY0cPuyGs8EITSbUkEDTRa+qUyfEVQ7n
/7AvMnSprjFpuTgfeiHlKQKwmlrzCjxPB+yhW3axkbn+fMZRQiUgBto0v3JkHGHVZNB0ZhP5PNi5
mYtit0jbEhvqlvhjk6tgWZTcduvXUJNKvj+3zySf7cHdTQi/AAkYaWwG+ezGdwLSDJphfxumKjwi
/2OUIIdL3MyRDbnlCfn82JIrTa1gCur3a4jvLyZ75z1x/U4WfOT9EkL9RxCohwuO1+TEojLlzq0d
pNuK2LJqNum2smFcXHAKErik2XJMw2je1lvLgNcrTzK8mbjUwuHYB/hhml4BpgFCN+YpHYNaPNUJ
rF6wQViljJ84v769ZEFNm/lK5Dd+r+jIspj/9Q2zBIzJp1Dc9s3qqQ/+Abky6bx/gC+/uH3C0Yzy
o4w4U/qdvih7lxjqX1xm6fHbA3iVEXv2hZuWRhfuQQgUtxi5qaGt9XMZ/qFxMtdLu7P9j5RWPzzu
x5ZpqV0I8ov0vs4orpeEJzEOph0SAzEEhqO2Fs8FLSIfZfi87P7c7CEj0O8ivS/9sJKd2n5fujPp
G9dKgpbXYckKht4yFDmUO/j0c1AElB0mPxwLGGFPm0YUPhLYr9pECvT5xVu5VHIqgDJ2cYMuh4AS
08Gv3/W+UbFbA7vy4NnN+B9E16cfHqzI8AKNXfVwdPhaBQpiF+SSRTa152fGHH0aGJ/yJg8bf50b
gEKylCkAlz9RBKhOcCmbGHT2nsoV76jErVieBAQRIrh+VJ2lIvzRVD8ucPhspv5ejq7lU6d6QARs
c63lnAHKIRafNtaa/8Vj9sXiiOEmJ4w9ZJ2UF4lfzpkqWf9qOfeVDpBQ3Bu8Wb1+ydPeWtkqlS/Y
jSf8fDodpAxQLISIFSOIFUId0U1xlRl6JBj5E0ti0doHnPFIY+P6+hYZi4yIdWvvE9SNt0lZc8eS
dVRXleQXeonX11qQfxgPLWv3wAl6tXIJU37RIhulcEqr+Ov8ejZpj6k8sdzWjfNKaVFOoYhZf0kQ
h3aGr4j1wsYM7Ynz1u/SlOGB6KJn0KyJakBHP/qL7Hz48iXtBDILnWEhkMQb3wmBaROUTofy5HBE
DlVnG/JC90TqqKAXxzDOBA6O5PLQ83nkTh/djf2bx8sS8SwtEOiTdQ9CMTlZ0MmmVm3sXWFRccNI
EO0E2A5R/OtRnkuf1V6AIP5i2TzpcGzXsvqvDnANl6ZL9Wg2tBXlgVDECBn9cAt90zoL5eXv3SeQ
MGVudzVwenQwp1zy0gROo4tEFpSXf79dXDNuNOLPwpI1kV0ekuzqlTQYKnQynhPDtgur5Ovyhyiz
EeYXcMgEMeN2ZipaD4Lgz8sf03IQuWRNSM/YScPU1V3Jav4cXp2ZofIxHgEAD7RP00k61g+tDDsc
aiyoyCWYKqVlvFdmniK2bvP+MXLkrQ3U8oqqxuvFWsfLFlqhfqo3n08dabVaU+knMlLakd4sGnS8
Zlhaqw895b/nHFsqXmTryc1HiOkRpYEjyZdh4+UW/5OzDY8INpStLGdlejSXirW7U4/SBH032oxm
7BO+sVJcTq8AqSPMs//OdptkuWM7ddjxTRsgUEsbPp1bQ/M+PX0b1WadDScg7+HI8JGaG0mU0y/N
PeQ+rFKwWNH7wy3QLef4fKPLoqqCNRg0fCYSOMzbDSpmQgyyYAXm9iCYx59590iLZVT8cmLUIX9c
AvJKK3QGje192coiO+1CWqmF9A/E+9bfkwEp82wB+s6tTiE5EL3YlRfpET9DWDvMkEhQfqwiXZUQ
eKEDZcO7wkzMmuFxtT5oW9Musc2nB/VpUZdGBj9KhSQ3nYIRc97whuYD4zIgtLJglQ+fFK43FVPy
+N1rLYCV8W02t8+Hl+Xg2iOPoxuC+0xa45IG/qoHJg48jdm49o7ivAQ5HAnXRUQDvd6t53hcF40u
4qM0ziiv6OEmCYE+fLWuMPqGjD7T/4AdMn4ljw0FUekh3OcX6nn0ylIOwo1jl9gxN4ZWV8LCUofY
pgZlEQh2smLUPVtU6RVbwA4RF9Y0h18pSOZaGIvR1I1Slv+5iE6OwsyWVd93hy9wUf1ZSp2+eQUY
Naj2dH8ebeC2sKoM3gd0exch7N3kvuayMokYNZMIHRQFavtFXLYqdyJx8kaE/zDSzkferhWgPkN5
pPdNkrYBbbT4aV6IefbSGa2LPVzSoLtv1gX8FY50QhnsjPo/3UGQRpZZzEYLe2Vmp5vsuigYnow4
+DNMUf/4bA0Sv0klA16bQUrRUNkGAfzNLEBU4E/KMyxIFU7CKtWqfBvcy5v3NnHzDJ8Tqiq2nzkU
7jY/41K4zkFQK4Q0mCFyEnRj2u8/4PsEL7W+mgGO637bmYzbhWosVO1vxJbRW30vO/JQ6CNmh09N
IT/ZpVTIU/kGsoeXIzAIRGhD/6EFWC1D+O/5/9utYbfImr+HJ+64ekWmI/Bbpi2a6PrtkM6Fy2t3
/1J813zQxW4oBd+9prvuG0RuyCp5eERNNDJi9HjKZzzwry6xoe8ryoiIKgYMfoco0+r+IfUqWWRH
Butvblur27fBmQrnhHYqZwH/+6Lckr7pQ1pB+E0+cPtjLvZj+Sy354nGy5K2uG87ns60Ax3zawUu
WewCDhNqnwxnm9Qh9sPw5eeQCh/am6IcM2EjPtY/Gh5gGKZbZoaVb6uJrIr5Oi9EoetWCLhtxtsO
tb+RNid62UXHbxYsou1yNjCH812JUeiEjck1ayPhISjNRJGLR+/LTq5L8NOBXC79tn3IVVkoR5uo
kfIpH8vjqkMOIlQ1ImRwNfBGbJVjDdfjvQB4HM2YJ9+GhT6sv2fTkO4l6Ay17kKbutbEDlqJ4My7
biZU0ZiaBxSCCLiE4NrO7gg2gtu/Jtg6af+MqBUYmUz9dOOS7dHTCsUdb4Huk3E9ggc0I7VXYGU0
MCPlf/etgcg4iF0sR9t0FnoAXIKbKCGQTFdc/DRVs9ZuuH7nvYta0076Zm5/AppJkJyOhvxkguFo
l99KJKtTADBFCZkzzWFscfmEOf3DMIvHkdv963VDEvTXrluNxh/dQU8ufLcYKu8NpBxvrMlKHDdD
rx6sSQqYnYtEJNMBwYyibSOdYLYnKPFtn0M+QF9+Z/0ZLubHnrDL3xbODVwHNzdI0b8UvB1g2BD9
0X2UynHve3OhK8ZtG374N/Tpjwks2jBybodCIpqlR7hZCVXS9RTeQKAToB16EgzZ5Fmv/GtG054m
R3mLgW93lQLGTIn4aKWQoW3I/S1I7JozIohmFqlDW8wCkz9IwvauZZWSElKhHXa/f6R754rkvB47
xhMLzXx4uSL+mSlVmT6ORckxucPVzLFlnz5EShThXRIOjU+VA37lWixEDFvsKh344Nwkuxxt3FYw
EOQzeJkb6qzmZS0vWdHykWtJZx4FJ/7qG3KbvnYjXsBqDwAUHJo4K/qej+w7OqO+v8I0fXz+kOfr
DeKzII5Uq6zcAtdzl1gZk5zHGgh97MFAm+4cHLm13O5OuO4p8BRJ+DsbjhQnTA2vOnHAuXLnZ2HK
m2kVGusjyRbsYpfISa7UQq1PzybLpkVB0xqyEEJ5NJdYrw4rE3fTWwsdkB2GCpkcpv+NewaTQrMz
I9vPnS/uKu91YASl7pOtbK5Cip1BFPLSmbgzWpKyF5AHYs2xho/Hsy9+pl7tc+YBLez5ZplDt1lZ
ud0+dE5QQqiSAJb2svjHwUC+CfSl5NiP7T6odXNyY8vFLz5hz+m6nzSYLH0MYyQfiHbs1OdpgSAU
L7gAUcMcCkUwqrO2bhq3ls6PpSrrPPIEDD4jdaMzhmPgoGkIwIWv8MuRlz7BwezVjt35aA70O75/
VD910/vzkolPhHZMxJUJynq0hqXvyRdqVDJ9gTUtz78IbIywh5Wdb0uJaaRBnrOOvFE6c1huE5EK
ox2+VEkzbxm9ICKGQG3XM4+s/Mns4XvzPOmjkz4fo0VvUPoS8i4tiW30voSCJu00o12/vE0oMuih
wmq3bL4dh3A4/1MMcsYOGr33SWJc2VPavUvDUyWr7O6n5Cd2hAZYSLMpdcXNoHUI/kYIvsqR8bW1
tcNC1KuVkrRMWfCk4oYM/12E7CPrID/c4IkCl88Ss38i3CbrohuwfkYbqa9xNnSTLN8Ernb3dGey
uRfYV8NfAWa1BI71VoOE0l+qIEiGzJNSX9ofSpyDb/vch0zrh4gDnyS2RlIwgh3mCJwQwQthBs4i
6BtQ9KY/z0rCcbCmfemfXcIfMqQNRVlqSstVYHw5MtLKtpUqGs6fbwfs5WkeUtVz5TcLPTxJAssl
lyJbOm7EAvuAFsAadm0nsmjdYZakBtnltywlNbkDenpCg5j3zh9hbGryhjMHlb09zOcvnxPkRVpm
y+QEokHHemL30D3IzwTzbBPIDJSL5SeP/s9+7LiAk++uuQSRJQDWWQD1nLhwfXIgzgdaBEUpAgSy
8TsF7l8F2GusXh+dOBDw5iFb9HOezOCczrrF9IouQokFuE0DeSOnNHGDlO7X7EYzwVKhODDophPH
tMNE0vChQY4iBZpPjsP+/1UbxM7H84uwT8rCm60++gTatHtuqAtXjHLyqco7+OW9VaPfv6jrBfCS
/eCWG253t4Kk1M1Wq25OEi4AWj4+YOmMWSnwVj2GhjBo50+CwHjK4xNRI8/neil6pY8mqzWC+H/r
/6J9WKFyXYZ0o4QNGcz99wixOYJbA2xkzG8dQbOZPQqJz53sc/JmFK5xP2b8z3VDlfrBC3E1UoDe
zbW/VLckd3Rfsms5zfAYzwiBhaoqq6vgL2gy3tshl2y5xYu2iaPhj0ul4s6BCSrcZIq3isABRyJJ
Mp7IIXbjVvd46UZJsLkPg3VJmTCg2K+p+GtGDoJ3gUfWaKcOm17poD4tOc1+uS9wseKZCX75OO7o
iZ8OsS/lxMI/gf5UVJBGBw0vHhx2aVcDzGzmTyeTZYR5GvA6Q6cKbRqBkPyw2AzcpsFYA2uHjGSn
NB/oS1rP8OLM896FD6YoWnyEB2QjdT5fBvshL9vVVq+s4chZswBQJuNW38SNifw5bJGUh2oWJkjg
fPlLp6TiDmzcJ/YkgFOEv+6tt451Kn/0tzZUaStozvoMquBWPsn9aKD0Q8NQ7BmxGAIa2Ca3t4iO
h4hIQ+aj8YiSwXEvcYa01SN0FrvoTElSmsrnOTDyJDn4AG4q50T0pAFXybX84/4bFHYQfBng4bL3
9kxLUeMsVwjO0eL956oyvGWqXyk+dTW7uRNhRWUdY0wCAp2gv0jAnZ4Xhq5ZJzgC0KINIQUoG8S7
PF9M4Kr3+oZ9WCpUtD7yjlBXv4Pxugz6rkOUBSeKjtlG7PeiL5kqYdFHwrwHw0YrNYQvpDOab1NM
34KendttvRodWjqR1bezYDvayyxarhKGPzDM04JQM3Ul/ceUK/ZCaJTqrI/lqdowhbLt1xNPFrh9
6bDRTIk6Ltq/Cu7VBK5LkgvpBq6eiI0IIjOqVDv1iO+PK+0vzjwC6g6KwljewI3z2yFjswKMTpr5
LBTHzDI2PjKjmV6GETlkFO8VSqiSsmuKn06gZH/XFVdnv4RL+3ioo+xNJcmcOChHZFiOTl/jtLxF
mqBFQig5AIO88deKitbS5m7GYupGbAwjpqIOyvexxudqHhnokyNpq653qt+2gTMPqtVcxbpXrbiY
WVnLuzTfto5qaR9BZg0xuDNLjKjHVr79eThqFPlTij5F8TdTUXNE5XtlZAvfR9fuu+VngqaSxYsv
cWeEkpufHVPK2GkvrLblxEIl2ap3vF4P9U0iRT+7kVjU3R9FeUpdBPExFGxv8uKrZ49nlxdu3sWY
jmdfXHO9fFE52Kw0E1PIjvDcKPQDI8gEQiNwD+uxjVvb7YHbUTdUKKRA8GeS+8gNOmWZG9YOoLvK
Kb1l+XOsQjGM3ZoEA76CyWJaaXi/17bB1vZpjWkA5S/F7If9WGu+vsYUbao/R8QxXf5DiJS7RLME
Wo6fGyPFtRBCv70v0U6pp9V5QnAmHVoCIsCnnSuT/ubXKWFleNgt8jJShhBgkfJtuakxvwxx3LYB
+9T7Ykm8e0MVB2meZZLi6vMU6zI3DkmPlNJrcAstpbvmy5pphPkzRi5QqgQ0UIoDolA7sbcd7jZ4
IiEJqkCfMUmVdRZVRYBJT0o4bphPs0YLPt+Gur59m7OCFxfJFxAufoeNclCyRFG3DVAqk2kiuYrB
ZGHtLnSlH27Bd7UA6WKMRX76fLFhoLdvt/PrHX0R1CIHGhU6QkFnEzxFUQNqmd/TzlroIDY6LEnd
l/QI48zKMaVynMQel5B3SlVDOnSWNNR2/kBWbAZ2ugLQJ0dcyUhbd/Z+tAvnQcC1ZClu6uFc7qRM
R0YDeQmt2fUPMx3AroBFiU118QxBJQg8Ze/aJl/GiCN2h2Xl2mlK3Vk+SMDYzUzPevrTKELkqLyB
qSnPH9TMgxeLP8F+1Tzhn0AgOF/u7Ljxz4wnW5r0IVmlzgiqfQPJnxTD+DNlvvc4UmIhUtr+hbeN
qCWMSla6yRyn5gH+SNlhiBHAIe8yqqrz9rTxVtIcH/RoOLAV6Ltvt7b8UTTvT8QfR3N7l9JiYLqS
Uf65opidmHMWN1O8+jih1GVREsR4U6JOweDJE9mp53kKB/m/i1YKZq7ty1yccBKh9b+c6jDzVwVo
odeH1hLYbTxZWuPGWj1dZ+NAOREy0cQtaI0xuC1Jom3RzesgQ31jK9Jle+e+aZ6b9ZpXFVopWEsl
E+cBgFlWQkDhckENcBpupb54Z45RRkLNHd/9KASEm4DBzARDFhns1IvefCPEym3Z1oEDkGaPKXAC
CEWdnwlzv76oFuV+vHoF/fX4tLEp1kt05YW7FpgRUuwNfLzqMDnQ4n7e3IN3UsQWhhphRn9bBRCw
mULZMw95X2rmvJYZmz03qbrmXx8RgpHOcjHGvzj7bP1hZDSANIHQ1vYhWezXdog33fKx+6d0h2vQ
zuH1QoSJor4awGyStaqS4LGqJZletla4b3lqfUzPhDnSfQdMv4NV3m5kYLSoZ3dCsokswIeUqQ+9
rnLrtltgjeHSuLOLhYfXKtOvQbQqEn6lpWyppuRnG2w7MUFNOBBUxtEaAWaIMfn3gOiOQycL9lLO
ER34IfQcwQoFB97aPZuaM9b6fY5MMvYTtJI7BC5uYJBJ6drgdDjBjZpikgOdwO83tteG3Z4N6GuR
0o4Ovu07WAQeLA/ymkseDkHSyBBetVPVUxh0qanyrol77SfhkCvPaNqtxyi9UXtGWkmO9E2tvBIQ
h/YxZK92gc9Pov3W0lHlFrfxqRs5vv3S7ADVriolcTwWirloH05c0SxRIRi9nf38mMEgC4awLeVG
1YmXSjEvutP5KcsldHShzTDAE/moUxKVVBmXdfEC26ZCTi0XG3jszQeV4s30WQPm1NcjHeffmNVK
S0kRNalduufJjinrIkLvmK/oq/UG2QH9DWD/9S4detHJuLSLRLZciYn8RJfYBYfb696O+mDbdzvf
Ir06PFqRweVMFdwhCd2fp/m484posvsfaT1OxKvnIj6JB52izjLCpMH2VuI6pjfe452lpUD60uYg
SdO2aKZ0gfT7XSU6k1SDvUAlg9OwYHcYSyvPaN98AH6yD6++uaXltzmZAq8F4FTH73oOocozW0jQ
9E4s5xxIEQEWM6N50ACuxZLseJO/5qKEPvNob++o+ULO4NjWhlTZK+Bj12pMLHdRn3k1BOZwskbe
EoIVmHNdE1cc9xWir7QbUxgF2KEXUUC9GHZDGwUqBZILRhRYzL//qH0J2Iqe09FV2kSOGSnlKQX5
4Nmb2WCqukwzqj47jF/vfKHiuANL/8CxEXwCY6U7WxciNVOV0Y/3Qx+O/v61E5ldDzZEm2aolfyK
Ogow4KbD0wMwYHlWW9eg0RDQeeZaGo00xQ1OZ5Un3RCRUOS90wFjzHJzIs4pQRSC/wIlKjnQojQn
Wjx6KMp69GyX116gdo9URt6XAiNKtCBEnhxm4JL6ksxzWxm5NedcXq6+MhVSI6vcDJTk4OVPGTHs
2uUY2S9e31ke3DXGdlLe7Hcjp7hbw3toIV4yZiSyMwMjOryI60aWebCLVco4jg+4ft3jvGWVOIMx
xv9K09wGm1RlUrjxVNTQ3F0LYQSukwa+3S1su1Em0w0njH29kNODgn8LcdYfrw/hC7Gwh7TDfyct
yyt4jP0+dUfxF/6JnMrWeyIN2UYuuFtkhOCTgGzLabizi9cxEjR8vhXgmmVYNefPczJJnP1w6BfS
cklmMOo23waFfK6M2UFCtKRGgaYsoJe1p9T/9FhtMCjqfnUB/ic4Fe9aRvfYTC1KjjrErOjWI062
zo0VpSB0roOHFr9K5xIi5LHhDvD5qdyZ7v9lOiXLdDZX5hHTjsD1YaPfY2Nf+sIazxVEIKzo6GBP
XhLwTlflkHIUJvTsuq51dbCdhRFT4Dl9BvgL+foO39EpHP4EXmCfDXxn7TwkcyL6JRrVtEaxk1iO
qkm+AcbA31ruoJXMnhhOAfr4Hflgk+AU8RpLh2eLQt4bbxexesmGzAIHgmsBjeBO7J7OtXhOw5Lu
N0UDC8PsHmzq8V0Olv1DlfoNehs0zupPcBwOZDYBDSLOWt+N6msJo0H90HsZM23HWkYachFqjXQP
Gcy04G4lFrF4GfHREr+DTd3D7PvpXCzCIJ1kNOR4gVAFnRHCbgn7/iS3aC1Nb6j/GI+Ss6KCDkpG
+qAerYdtWmpLyWMozeJkvlje5DLOsq2sS4fXjAmN6Wvab+KL7nEGU2gWs4hFgxF9Dof2mS36HAH9
cmvI5PUqIESkK1U9BeQ2yOzh6J+oeid8t3El/Ew5AgWrrWqPIveCOeeoHar/ciB0QheAC+FhBzgB
fPzqY3/aUoiGbIL2Vx/CVuhg+I0wUhb/xRNSvVorBBKfXHDKVkXAwTkZWfJXxhMr9sj5waXvyAx/
pnI11IEvE9uW7avVETzrSB75WwXzbZuxiLdYSIru+PfOo95pHOTnqDlBWHg1Q5eDsVz1NxIYe6gz
u5JXBJqPnTp+3b5+0NmzwQ+UfiJNS3iYWiy18rLFY3huKNTiN1omzLps2drODzB3A3ohl8THseAe
+nkpD7QySfm+JutabRJ+ohsokMkN0/IkRV2uz7Llq79qyiUWpzfzvmKcy080PIid0xlnIO21BSPl
JuQnZmmQ7q5A7MB3cbhpP9Zbr3BuMDu5r8A/tl6ctL6GN3r0tx2b3jLEL+m7DNQLWsgyYkRFcv9N
Gm9k4yeNBJ0Ak2m3zuQIqcpNkYP2w+hUlX/1RDCO+aQTgn8rVylTYk8SDjeBXs2mUP3tx7vjkjcM
xDgA5yE0kS8+THN5sUlmm4t41wePjz36lg6+lx32vvYPILbdgkoyVlAQSr9KmO1qHSBSMGEpn6eO
dKPcAXrKfzBGFkqOKNo/UPkvJN7duNEcE+jozqO22e4u/eOM3Q4ncNlADMUEEhqBgUzBsVIh5ptz
5/ebd4pn7IpUhad2QZN6oc5jba89S1acRaKjXcEArz7iN8Yh9YWN1heClZqdVImS29YpE19xSejj
iZ+0CZGYwZ4AHgSuWBolKxOXpGXSxtANK6AJxSU49m+lG+50fWEofGTCJCzupLhjhhrv5t91TpFB
K4Af7oU4h4k9viJgU2dZmoOzcwhTClVGt8BE21Z64+7JjM7l2Fy2bxApMhVOFeIYOX9/5YF0kKj4
/1DwTOLLHYoSoIWz2iEvz/TQZ8J3f0SxtyT8qCKcBc2lHyges67AKKgZMPF0o20tizMGB8LTOtzU
14zu/OlhOSVGH47qDIY4Fmj6G+uhuXkDlnejaWfnuwCzry3EkpdTUXtGOb/uJtiyXzsXbGIuQgI3
MhyXYW2behrqoqgnYNzh+fdQcUviQ8J5TCc6/MYxnlyoimEwjp4cfjHkwPpbD9PWFmA2KkbTr1Rt
cdiiKxE3HG1mYvBbVQ1jsOg3wCoO9i90p0Sxcx16eQqaPfNL3aWbtYiQFHx66DaXSwBp3T+5S6jG
zD3V/mV38p8aWHhl1N6Via4py4rsmeDC4JRO5pXzMjtqYfdZgL6dvu5QkoLC9qkSp802YXFifT38
raTJhDuhVAxNoRkjHR+cjcrEfTFv+hEwnt9PzJb0+gf9ndRRqtWbEGOEn0++cPmJG3k2P4NRTGOC
AAeMV3rySoT34HAbbHw+r0U4z333v9NZhR95bULO6xP4YzqHwgtSQWz0qMaxxOJdEup1gtIiMKr0
hjHHSgeqgsaoDFLg/3m9DG2pCqOlkTRPhZz/So9LwKWu6Bn3eUezbLg1uVn8H8EzxGQ6CF7RIOB/
RHSv4uAx/J6lSzaUDmP4Zo6Wg3bNKepKJIEWEUWTmPfM2q6EXyti1ynzqE3pIdBLVKKDCizdFEb8
csa8rhCvn+vWToWYKb5OrNlNAxbhFGUIcj7ClX7a267LABeXPn9jD2Lga9cXjg/myqQZe4Fhpesa
C9yy2Q7I2XGFall0oafOhzukarnXRVPGu+vs4EJsCF/BdE5qTa0XO215maq11k+aWrSngHPgmaOW
K0KaLAI2hi0dK0v9AWKBbZfS/0jjdcQUGwVsuFvt3vpYrUfZ3FRrxcxmMoxfhjVQwHELNRJ5gRxk
YAXH2cIggZ1bUwBJ349oku1JCi3OtmBYPxshIzhkM+Jt1QVHmpHLi+Lp6LGyIZ9qRiRuMTWAl5iu
bYVHXDGu4/F2f3mBrVz5NMMCSB6RyUVozEELcZzDlQ/NgTnzuW/FenFokL4REmYZLZTGLPZ4d/60
FpbpQLT5BSJRJ8H5dNH1lYr+FsF8H2lQryWEu/i2A8caQYNMPapUtPXPla/UZEYgUWwrI4u45MBM
t2eMJfSaDm+b0cChXpfj30S6luxne7f7yg5pXSvoOKENV2rR9si4tbZKCB2Eefmtn9PFjJTpI+Y6
cRnrM4pUDE3JFVjLu3HYmGKSgKNWOXwnMgzW1ag6YNK2NnB3DNa7OAWwFf736G112zpRqIIwmE2Q
TwV3uvjRZuLci97OFfNqRRqBWltzVdKcKVm89Ca2MuuCxtO/UlAki2DIOiPDO2UinSzup7yqWAKQ
hTjsdQfme7MY0cfUnmYIixgcGrnhrBC0ZaX7P3hsPWEAn5iWc2ZjK9KHz62xKPOHbn4y8Vyi5VWj
m08mIEP0Fw6X19t1h3+xEYW8JjRTfQJRo3GlMNMFfc7Tqjh3jXnpNbvbzoTrVo2IQjzJNxfKsxY1
Cu79atJEHihpmKyGT3BBbXBnrqCz8F2YV2GPomwhsVvn3Zxanc/MtwfwJMMUyr73AN/8qC8YjyPk
h0naOAD2PLKgbeqWZ3hw8l+kWNxcKAPPyU0WkyFOjkWEeJeWEWgb5ieYfmG+nzxPUinMeI6aDkQa
Yvtlft+NCjP6+wWUIiPpjUFuaAxxkLSL82ML+OvdnvCHVfYPES8XiojjyF60JOdABoFaDZY63pXQ
AEyevzbJR0s5lXwcb/a0Zl+P37dgjaNm857XkdhBK3e+Usy3SECfEsHNIcsc3kRhd6AfdtciZOM/
EfxVecPlDk0TFfT6xcV9Z0oOXcCh63HgZNrsgwmcMEPpovGkQd3L/DcAJG3CRR4sMTkR7MFHqp/A
2elJuNma6Xkczgoaw52KCsURZYOJF0PLRdGczXSM6/UVTh5FRbXWAlGavOmNHUK/JV95YXP725bO
SqGNNNHqR7WuaEpJbJNx28HnO3ObLzBO0jpenzB/AVdAgtwBWCb1IKanCflZ/2e4Rl5WkyosyTWp
m3594DlyLA5xt8jfuvem/wg96J4DJwc5+u8TfRRp/niFbbpvZdJauoLWXF8TedyEGOnRtGhelhDl
SDkJNJw+juEgW7Zp8Rlwju+35eligcXI2oqRkFeNzK4Efvzg+ELvrbn0F8xn8BHEyBZBUVrjg3o1
DrBaoRD7maOV6x0ii2Fs9j0LAqEjjinoE7gTZbxE9DUrXsJPqwsdsbgi/hybCIS0QX+VJyy1gtLG
jqZI5815Kjxr2E0r/sYFxpvSOy/Ua7KVtHpodEQy+jKXAOHXc4J6JnLFllqxA9arfYhzyRhmNzwW
sUhXd/OIbFaNTbJJm3W8+f1F9bjL8hAozxBnn/ZJETBO3vE7nOiU4DbHrlJCfRY/OA29IyZ4wctW
dTKJ0xlJeXh9N3/H9lzTEC0FPjs9PGduRojNyHMuvh/lrnorgrFKVJrSjC/XEspLiD5P2TGzsOdk
bsvX5MVrzQl6jSWjGMNyYQ8V43Y5A9SV1jqIWdxF6rR530WZzBpeCh1MDMtz8X0YThJBb61radqZ
lhBpALdxFWkgF3okYIv/92KI6hXNthLyvmgVEPjEn5sNjP6l1RR41Py4zIm7CdC3Tp5kIMYkH1SM
QB3S1OyN+3fG1UmvX0xVBLJYcCiOQKxQsV6L48UlyL02NI+0XDY67jiLgforO5/MLQ6VauneCWwp
+yzLjRetcies2pbq3aYs1dFgEZx0nLCRPfh7bBCHM+ze9LffhMQKFm9lwe3NKkRy/yqM30518Hte
THykBxMqk0dWr2leX+fWWyJYLn/E/RHcHuSPDqg0hR8BKe1UMNQNyticgq3vHAAClPhjC4LJ5FfP
3Gf9HND+LtlViwHDHrqAErxtXwzSzdsRX5Gd7YgZLjNGMN69SAgKwp5GFnhHx3kb4V5beiCTHR9J
eEWy54EAicPYdmbatnpz+TZauT91SKoR2Xf5kjpSvpfX08kTVwW7VEfQ2hJTqEL+pdWdOeiztcZN
nWPwgNDn5w9N3hEVsopxFo5v08Ayyzuffg9uuqo+JWspKkev5wP7h5oISjcttf3PZ/Kg2/W0gdzS
7UWYH/MW5qC8TYzktKN2xG/K/johu/JW98b+o5nXKhBmig9LatGIzkuzurkI5CC33emVqwccFUWO
ZtMhp3Gj/+p1KBO5h25DIxKF689NQGLoqP7cWmNzpCEx+tnevVZBIhW2uds6dJwJnen3j+w8ov7z
ovj6rV/VoRTNwyH0yuR7EmaJ+pu72DrarTeOuuQUfrQYwH2PNvlNiIT7yiYRVYRSRYMkiqneBn71
7gIWvMjpMvCyXpd9F/JJRIoK+sDqeqfFAJD8wKVFryz3ifVmgoLRP7qb3e1z7LvZFrsOqxBD4q3k
LPUrmokAWewunRCU3IXTmBu0ga+/JA4N08zv2cuPSQL7mW6KdBSehUITenV4okljbIxvttE+7DAW
DtW7pCQD2A06PfqDky/kXkdx0QwCIUW9vfII9N3md6fAxX1L/f21YyFZRNsZUJ0esge4oqlvhkje
zZn36j5X2FK6QyISYZkWoJcAulduX1Roqe3rpKedRYmFuNQaUTv0DNFPRmauBY0weyLf4z8jxLuu
4E2E/NIfyuUhMKgee5cEMT+4q5TkQm0YfYjcq9LRmEF/SYjp2Q0IOa2clUFAAZOrndtKypHk8kK5
SaTK5C+X7h71r7NDNyv6nw7crQEUsbEllkEqvTRwvOo3QA2a90+AMZlofwGEIC5mVG8uiQs1inBH
fdhjfO2/hdiqAtDBcRowvYldglLNBRCommt2MLyUtb5LE5OgvL8QRb5EpV3j8K4TrAYSG2Wi5oXr
idWLinoDq9AKQI/VgaO15MA0vqV2MZr6U8h7PjOAt7nC70+M1t7VuJjoqK4Du8HHUEioBaOOQnlJ
N0jiCPCNsONHSBENYmJ3jG9hFSmAs2zzC5fCOXIhVUhyTqIsR9rZMx+ufvklIAKD+PT6oxPsdODX
XkFXhfvcggZ5e9h4f/OapFJu0+wdhFYbXbHLQS5DkJit3392HuEwvAMrujI18TNXBqAE5TFLOYQ6
q+m1fhXYIb+nWzPMH7Oecf2EkG4c/j18pXcFFaghWh4tdv4zn836lDali35o7AhOhOZVKlE5q1VP
H7Pz1vqZH6kyHDivxjsuclUG+1KMNA9M5TNVve2lEtDKAYo+Aw8EK82dG19eBfFUDrMxhXCWqYDP
XO0rT+1m3PfoPhbHH860KlwYRYz/19ruoREP8gAK/oTlyaX2tdvsRDIlflO0dXFxOfm5ODYy3rz4
7OxETYZ0B1k6CTVGT2WIalTRvdxeWx1xtfHFSu5iXji4cq6gGcmTrcTPBZY8Hgg9KyRCCg1jmiiy
Oq7yrHzGekcM6RvBVBCj5fz5FE0Bp4sgOAkQDydxHz4kjt/res6oEFpOZy8Ql9xK+GjC/UmIP6P/
5ZA4IDcfHaLj+qzsr/5Xyp6pKQCKtd/gajTQeulxyE2c6zJrlkdP7jRFQIheJ1bpLja4DuagAETA
OepjLR3ogS30ljjPYSrkW1/v8sVsu+dShxhiP7RCiux6lpa9xySGEEA57svbMgbSjkPfYQygCke0
0gGsViHLy6OP7TH5o/G2+FdSznqhVKqEudDyYh7NlcHwBKVuT6TaornUztzM+nq2P2YGvzONmpkm
KHVL/BR0SkEnkWMVEjQHvqUKJmijZozn9CFnJ8ZZ3naa9U19nLCnNztw27go2nKyBqHxhQ3Gp6Vm
FNeeOerm7Dt3VHLV0O3r2UPXc1z7Ayq+WjgUjIRIaei060RebEoG69I6qpjRY26UkIpfP8gxsEsu
KHw+BN7HLyTPcIyky6H5pzL5ln90tFd/OLORW5yIfHDsbOWDVd7ilFls9ecKYZ91+jVdGNFAHF88
3+VcE0pQsjHB0DlITDJjB5JOYuTJjD3A+Ec2/CgOUMTcczN+Gend50eW37K2mRrqT721DP9lrxsR
JZO7UWWl/Ju49VQCsSvYScBDe0kAkqtxONGlVt3gd3Ilr5rTK03D0udQuPxP8EwMOmf0ozxtkRij
abs9ipHNSDfNiJiPoZ6leJAmXQVraKcFaIrJHi3Iqu4cIdZHAgZqjj22klxoH4KHcbIMBmtlt584
j2NNkOubiPCwDo5DgDHGvuugL/5dxVNh/iHOdKsvHM2tgS84vuaKjNYLDVDcYgSj5aS9pgmgeP2z
MuaPdA93TSdW4SE9rHd4ZoAiN6EZ6yDEBj0lYNhWpeW+a6hNAXjIfmG5pc8KVEAe5g/PKqMB0rNW
ruijBclf1htJEy4mASCTNh0rwRAIP32unO9jnq+eSeHBhjOGv6wtXpH5dHT6Uc+B1PO4r4JKK0on
A5fVCTD97JxH/7489beXGT4lhiEZ74gwqxkto44s9kc//2dm2iBOU+63/IKEyAUdDXg+I/u2o1H6
/s6pzyrtWHv668qim+GI3rpC/Effn/XXV2f6i1Lxg4x8lfLNEYoQkRmKCnT+EsxSJ2cAAhynrM8y
6RrsYAtzWjYf4ERMYDzcbk27K6BBeiDfnNImCt5bbak9gA+b7F/GLz2NLg3QX+SJTyN14LrJbHnf
WYluiTUSS9S5wWNOk4BHyx1Yk08BoEeqozuTwkUddT7I9keVU+ly67XJ3GMAxFQXNa620Kuw1MM5
MsWDBV5JrUuXgTNiSUcd9u1g6EKjx8PDvIdQkZUf906RdA5kFuUKX6HnEE7lAydfTQZpcQlXbz2h
Ty14EpL+PELtBjWJJYu2/e/6EeYbKUKZB0P25tArTuZx5QxnwJL6uDBNd/gP7STfkKef4tZwLKvi
ksectFd8cLGq1EQ6cOip5OWkKl7ojGo2mhGBnl5r6ZWbqXQ10R8lq3c2bDgVXlbQ+mH0NiUndSVe
a8zoxHyXnc55EHDmS8nJI1yIE6SrDF4/g4le23TauZ6R6D4OSYbNLfmFyG/98p8nNl0MFTt+NThw
lmMUvN30g5UYzyWhoAnvkodHM+rbBZNHJWm1g/2lsBh4cjYKwI3FGmAVhxJlQbaooCimGCZJEXTB
uhSaVZ0ndzcylq+0rjnpCE70pbR6jvdN7ng7kLvY+2XjbICdWlEvFw4ybkdox23SkQnojGmsubW0
N/Bdj0FVENTl9p1dosVZFaFmvU3kBPYnn2/wy7w/cgbvCDznYxKtixpsuyzIvDjKzTbFD5mX/xlw
JGAoEta+L1YqXA9lN+Op6dEIJq5JLv9L5dj9cc0yRVbwsiO3kAxJIid2L0LABL4qkQNe+qhaOKxP
M61JxqsKE2qE0vlWF/lVtTj7uoT4eZweCPVFeSLAFZBBLhKEV02l2yK2XfQh5epojs0K+AX3Z6L3
o4x/Ba1pgbiOQ7wqDN2LaZLgP+pKjWGfUU/R159947ESDFge+qkLUH1ziutz1tHU5yuP/oiFKe+O
TLvDQdFVMIWXBQPce3ivVfU5wW2qrxKaXHfesBLdom9GERdjri5AS37fAPbwwSZRT3TG6kIsfsty
7+qqqyR1W7Hxwte0bghUN5tm7BWNFRe3rzaceJAqOnUNcXkoors1EU0I2RGelsx/KZ0JTVw3w3MM
XMkNy74+JO3ih0E4LW97hnHchqUdyFresuogODmpFckel5N8POBXGauBiA3YITq/FzSKbxPFtRWm
3WdXPJ0WRcdX0Fk2gQ1YNnnmcGaxsB4bi+cnh8pIh55CWYy1V0RxEMtrrkXlFv0SfFrfhk1woYWm
HU593QseY3zgAgCzAeVJxZ/+SMcpQkb1aMrJuaKQmzGT9cRi5IBzfgB7SYrAzkgkpBUChUmGr4ry
0k0Grz67xvfWmTYdmV8GxWbSy/xjLXNvmSmo+CFmfYXUeVIyF8fZ/45NO6FDhv/07OUTfais+Lpt
RJCKOf/uDpiJZV38eoVOrBD5CItcc0fE2t9yEX95Ut6jc2KSNGUC5uuqWlihQJKHvD4qhvi/9cG0
0GUJy4h5ssJRySnaS7TNKBClAZHHi7pOQw2djeaaht4kNYpmlE6iRhuK/E3cd8zUJ7Ep3Ns2NwZU
4aMEwXtZuTCb8qZjz1KwuMilvNCQvrcPAbeTLCvioMtCDncDchQ79W7co9cAhbnDXdg5Km28lO2p
GD7PqEbVNR0I09UYRVkP16W/v2b6UXcEJUhSijWC7OxOLGalPThWG5HN+qZQrUXBkoMkg8dDcHxT
69AUQxgFKzTbyVnCTX5TMls67YT9Ba794l2JfPDKfUF41DHobD5ZOO16GW8+p1IwMZ50YTasaXxa
Pjp1VihOKIkBgSIs1Ct4ZWaUzPKzYumEywTGM6c3WmfXgNZr6oCvChEvw3341VKCLvVlu9UZdsm+
iR/HBd3O0wVzy4vM0lUWeewdautoh3VpmS9qwun6ssV6jrjueD7Rvt4ojP0plIOaokYzlOAsdo8l
mpZcDDZOc0BimA683dLszB901nyTbmUe/a9OADkBQFPLlY53b9vlU1PtTJInvU3rJIFRaovJmHxo
O9ZN7e0Fh4k/Iafv3KmCh9AXiYc3oOrlIUVTyAto0gGW86ZQYStm3cKbbMLLc8XxrAXOsba65XSK
EJfxkblLjvrxWMXJzWKRmBP53WeowkgsySIKwGAWGOptU4J6iU9ElLojMA/CvP2v/GvJINLV6bsH
xoR7Ht2h/B+BPFculJJ26ulmQmfx2fh20Q7rJmxsjfjv9O4IOCuPLG5TuMCWetmfjXjQjRqwA06C
ZKwSSlykWSlx+vSxvDaQjj5OfYFaYXRuCHHj56pXXA3dtqR2DaXglB3C/3hVyMrcxzKGLH+Ng8h6
IkxL1SmZ6juiwjNUi+BqQlhHJrM34Pvn9OxyYIimNcnhRRKQI6BfXT1JBvkB9ATG6LDHPNXuVxUb
pR64XbInMq/7rDjyVK7nzqBkfCpfIc3DOIFJHUP84k7hw4lMcimwSg5ZCb1E0mfGabYdQvJn9KvP
gvt/1g88vi7OwIg7eI8VOPpP8uDMUd+RUmsOiJ8/feN08CoVQAjuSwaTbDq56gOjoNX70gLewqjc
0yCEqGyDWjJh5GxLgBV8xE6PWt7aRFz2RXmjEVbzcVyvcgigLRkp//aDWF1bB5W0JcjE63PCrA/f
Xh/YXhFSjqxVL5ZPKGRlZnEf+CxSCB8EwCFOANl77pemAwzBzbYPnoPCYYDsuizBcVgMNObXzBcE
mvf7opZuHA4Ws/3a16AGwhrNfaGdUvHQVrhczCkZ2T2UlULACUWyVLNe03IuCHJ6DkzEe/bfi39n
pDhBRbsG61T/P4cXX+kbXU4k2dTQr55PpA4BGN+VoUEAcvwMEeO+EtgAxBMbUzxS3OjmXd9SvUoE
FV+M1/YFxFPX/0TwYRZwtoy5B/ESG3bb/T8XnOthz73iQf2TJpxP+UNBa9jLhgsGbtbH31w+aQ1t
V/i6Qz9GwApaQtBw3C8jp4o874AFWELPuTuNqOdXLkbWHRxc40A6TrPGYxTe73XBclC1S2ZlJsv3
joD7C8BiCs7/LNwbxLacaE0MHE0y2gj3bWXmIiQhXWzDKrXOPYDnSPyrjvWaMmS1P0PDA60jjrcB
lZoEsK+B7TMdqg74iQrjU32OhfTjGen1Hrb4G0TU9JfzaFFLXikC8dkxOHr482sH1luGdPGZhAFf
Ty9f3OjikEoSXm075gKwHDvuBdks8FAZaHVo5FZVN2hvNuIx68D/Iv9PF/hvQOHng5G6wFczVrOf
O9K8uXNi52wW4EbxYUoWyCSGAIWPBmB31jdEgVE5VbcA6PSveI731fsqkgrfq/hr3jyxW6xzoJzK
E5fj5FKAk3qjejpe4LpZaY7J19ogUuIssIL3ox161+QX5MzWSt9bydD+kn1nua+9TQyGqSqAeTfX
TNR2qsuKFXhVEjGb6wWYky0txHnWCYJyzfYQuo31ZmUounukPjtoE6lWJIAFRY3e8m6/7QzM4YYX
5+0LuQrmYMDcIhFzHP8s35YO+1aeCnn1122Jm5DQI3DUzOFalCIJhnMBKFLYJuN545TGn77MeWV0
Z3zoXr2PaI2fDe1aIw5g+4f2DKCAoiEX/NJ14RBncicZ3cF/HIYFINcK3Cw6YYO7BVM3tksoEsQ4
m9AA+quyqYLf1U9RypO0YRKDReFgCnJYMBDyXp7g7z/HyQLHLacui+w/00AYxlEJYT//8bXkGouA
lR5m6lWSUoHwH1Z3bEslqdvLqeJFffILTQPo9ZwOEKtJwrr69Vxp/rWh/YiCmWpUvPzSwCyIs5Av
X0slxGDreNZIoMtFPceCs+S/8MHIkrHnsVmGez67G0uuL2n2citILTI32D8954oswCzv5td4dvzT
9YrdUDLHA2CeZI84goHghFi/3ELIG1ka+Wnb5/o/AMlS9jVvfTtQKPsWa95ZhObvenFx4CX/KHJo
KgmuzeC+uyrhGxLxCcD9CRZw3ShOdFV2JPXJwhVa4J2RLy1QjtuLNT3hfJoBfQUl7SGuqw9YohKX
2aciLMLtW3Bpsz+qoAzYGeRM5WZzMSSt/n7vlhIeFgGPlhw3lpFjAT1IDdcFXqbklBbcGsEUxE6A
Y2Td+rsCJ5qg/kZ2VXkFOhMYg+c4WmXZUuezv/IXIluPzPfiDqqhEMfa+x3QeJA8rYHKYnfMqR6F
ToCD1odkEsb9HX6+ZCL3C4RW22La7FCUjbcgfEckBkEbpbvcqqBsJXMZe8Zfyv+DG8NMjFRsm8cZ
KBwfaGSfwE8qHE+V7BtYpphWiVCHky4AEkZ2xrWCwITGKv7YDgu0RjWSd8zOED5/kQ7cWr4ksgka
0oETqAToLtLQ/fAYdPZVBaB/+B8rvPjR3CAnSG3yBR0JW+sUP5GcykfX/b5yFhSu33Jfputv4zgs
Q/tcjl0NMBNRaUiIT1ioAdQxO+vF14TRVsp+vN+q+AMR/X1a1qz6+pauVhqdaGX73Cvz45z1fdB/
mPvKfz3CjZqnP42ZwCkXDmi+OnclF/avQSYGWjpxCCwLrzU3mgJkR9GAOUXJvuNcYbv5qvU3Gui4
FGcP7v7+OycD/srwWdJ+F6wlp0D1b3e9pUQOth6v3F/IiWPOPRgAylSpHTYc72p/weasJF54dwRf
twaUur7JA0EP8MIdLkcfLFw96zEyO1gfL6rL7nTz08LsLhO1tYWs7dhUud8sLiqpXmX1vOWLhZI7
t7zKUHkLLBZbaSDz9Rj8Ecq9CcbEW2WmVD4+zcVx+LLwxByKvPuh/9ZJoFjPy+GOHnwbk1ufTGm/
NhvJDgGcc8Xnieopyg9PJ/RvhBzoFGyUHQO1zRb/1oM5EVOd/ka5j3zdoqGHJ6B0qflalN2301LF
kSKmdg5WfJALXd/+zKesAzTwqLuxGO3+VNEXJ/zyHeWAI+OD+1zDMHDKEFDgaXp51QMgRicVrOok
t8mfogdxii1DA/sBBsucHV3IUmIW7orA2POomKVhQS/pPJ7Xlavxq09GuOKSStKEU5nN1GW107Cp
7gLS3N4ipwYsPAgQ9E/l0eeEHH/sMpJLEKHSH8oLb5uc0yUoH5phedmbnrtcqalqRLEzjLiYCf4c
PvPnJ7iZWkuCFxmFO5l6bCrg5WjE4M5IXVm0LoRuEXY3qmDsgoo1qZr50Lv7DTHaLL74iLB/dCst
SoDA92g6cX0QUrv3dUK3CgwApI7czuPUFwSfZfe4E5wxxtMMgRQnxBZARE3yynW3cMh+Q7ReZRYe
Sbqzubtnf6WUkGgoFI8RdvX7b5b9AErMZTQQOd5M44EplYAmQBRTIetGkxivLR3VZxMIkqWkXaaL
rcdFIB/TPp87tfK3QvWW39nlI7DiBD1a0cUJlD6wNS3O1YJK4hEmhd0ii/eqZTU/pqF7OoKvpc+K
/LHZN7Y+773Ycq7ts/vHBy9yR7eqHCrY9yXxBGiZLrJG4qRPnTxBkzc9SfO7G22yyPnYwH4RN09N
Cl/OOi5If8JoR0F7dySvyNZSXSkPY/wT5n1I/hyagWuI+UyzSbu9LyhxGRuXoM1Rk7VxsG3cDSFz
Caaq81ZVXH6MIkotFKpK5p8MTixjyZMoC8lJ/kOTUlE18NY72P1oArUGQmM/4t9/RVeLV2hYtdN2
Fs004byUrW8mJ2ZmkOzoiIYwAwFck0yrixSns1Lor6hosnrSRe5BhtIS8jT6jre6jkiu/u2RQc/K
dhhPOol13Fsy+XNAc3Bc0UbNwVH6y7uybKvjsg2h6yJAwx5NASUjs/LbLBcxgL2u61nhQWILLjqx
xZvgisSrbe+4Hrmdh+UUFBHnt3uUftTC8oeN+6wATf8Atct296M/6s4LJYLOOzU4LCsW0Vszonas
dsHbqxjMqm7ZnWNQ/oyaMb1SHOX8UCFyvkkY1bYIdnNa28eXt3bIrbJ0NiYKqzXXSA2fbE0hQnYf
mpIyEDdT3smV8FhtxhYUFcjUx8TeggIOGDH5pdxUs9wL6/w61zuJKRZ2/9f57WsgV+ZgNdhCAaE+
KZCF5soTa+gx4JGdggl1eJFdeStjt72PgWUvNuK1GQylJ7sW8hOL8RH/Itzrzzt1Vfnl7tY7MfUJ
OriB0nluPeX2lcfku4YRpoBTxynIhNYrCdB+q1IZeu/YrcXL8UbamBUTkTqXYomRwHEZu0x6INOV
iIOO+gEPuTzWwZRnpl3xC3JH2MstSr2VbknoD4hrxr0yM3I+WJj6fdIc5X6K4vgbU1p75xKoP1fx
RKqU/6sdnEtM0XX9Cq5rPZcCxkz8Muv+ALQ7Z5abbro8q+AeWhzf2nWP2MIYPCGnGvsJm/JHzw9Y
lTQmsa4ZrKS/BB8DEX+hGFcqpT9CdViMJl4voHNfqEIB3gtpo1Yn3lJN3Sa0Ttt7nBHhVNxbto68
ChO5XDt5sE15rpM6lHRa1g2AOU38J2XUuub3vcTdIiNtpKHEQbYxi8iHrGa9Kv6oPYwySBo4sdGK
BfQNOgrDyYfavZhXkOqCukyKfFRl9r4mG4u2nt2T4v/k/P5wUI/+Y2vYEs0g+B6ilDTtdF64S2Si
1b0Ygoyj3EhsTwi62/nG68Y2hnR+KyBdfdo5QLC/+KVJF6YPB7ttjZ8/Zw74RCvTrIAJr6s2Tder
nmkUADwywS0hbAVzAAHcjAGI9gPGb8pescRn+wIAAAAABFla
```

## December 19 — v10 first-use pilot and evidence review

The local pilot kit pins the v10 source and prepares separate Zone and C2a studies using independently reviewed, redacted chart captures. It records uncoached answers, assistance, timing, setup observations and critical misunderstandings. Historical Zone cases distinguish the selected band and its Data Window receipt from the latest panel. Nine synthetic tests passed after unpacking the kit. Empty manifests correctly refuse assignment. No participant sessions have been recorded.

The new evidence review covers opening-range breakout, observed intraday transaction costs and a 2026 futures preprint. The studies use different models and markets. No QSS profit or independent replication follows from them. Keep v10 for study, collect real first-use observations, reconcile matching-feed events, then evaluate frozen rules on untouched data.

The approved temporary TradingView session collected seven locally cropped captures on FXCM:SPX500 and OANDA:XAUUSD. Zone examples include historical same-band and different-band receipts, an inside-band noncandidate and an outside-band no-touch state. C2a examples show a waiting long with size withheld and an idle gap. The original chart, study visibility and autosave were restored. No scripts were saved or published and no alerts, replay, strategies or orders were used. Captures, an index and tentative review files remain local. Independent review and reader sessions are pending. The pilot viewer offers image zoom and rejects incomplete review settings.

Recover v8 from HANDOFF.md and v9/v10 from the blocks below first. Then run this block with Python 3. The pilot files go to `qss_v10_pilot` with the exact recovered v10 source. No participant data is included.

~~~python
import base64, hashlib, json, lzma, re
from pathlib import Path
text = Path("PROGRESS.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-V10-PILOT -->", "<!-- /QSS-V10-PILOT -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
raw = lzma.decompress(base64.b64decode(re.search(pattern, text)[1]))
assert hashlib.sha256(raw).hexdigest() == "81f41c43c58cabb71433adbd752c8fc6e9cb2067aa116517c860e5b460c954f6"
folder = Path("qss_v10_pilot")
folder.mkdir(exist_ok=True)
source = (Path("qss_evidence_v8") / "qss_single_study_view_v10_draft.pine").read_bytes()
assert hashlib.sha256(source).hexdigest() == "e3faba49f107a4ac720016ea7d6785e13b8323611c9a4453cf5167c02d4a0d16"
files = {name: body.encode() for name, body in json.loads(raw).items()}
files["qss_single_study_view_v10_draft.pine"] = source
for name, body in files.items():
    assert Path(name).name == name
    path = folder / name
    if path.exists():
        assert path.read_bytes() == body
    else:
        with path.open("xb") as out:
            out.write(body)
~~~

<!-- QSS-V10-PILOT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-V10-PILOT -->

## Readiness decision and next steps

Keep v10 as a study draft. Zone and C2a remain separate. A candidate is a closed-bar rule match, a modeled fill is an assumption, and a broker order requires independent confirmation.

The next priority is an uncoached first-use pilot on the actual chart. Ask new readers to identify the selected band, explain the event and next condition, and say whether an order exists. Include no-candidate, rejection, retest and cancelled or expired states. Record first answers, time, help and critical errors. The retrospective practice lesson should come after the first attempt.

Then reconcile matching-feed source times, candidates, waits and modeled fills against the local model. Freeze rules and costs before testing genuinely unexamined data. Report results by market and period with costs, drawdown and uncertainty. The existing C2a intervals cross zero and the explored training data do not establish a dependable edge. Check small screens and avoid overlapping Zone panels.

The local project includes QSS_Readiness_and_Next_Steps.md for a consolidated guide. The recoverable v10 notes below include the settings, source codes and local checks.

## December 19 — v10 historical Zone band receipts

V10 adds opt-in boxes on historical candidate candles and four Data Window values for the selected band, source and age. The signal rules are unchanged. Five local tests passed. The scalar comparison matched 6,482 XAUUSD training receipts, including 315 with another wait active and 11 with multiple candidates. This is an approximate source-bin comparison.

TradingView compiled the exact draft on a regular FXCM:SPX500 five-minute chart. A long retest and a short rejection showed source 3 and band 7181.52–7209.45 in the Data Window. Their ages were 230 and 120 minutes. The temporary study was removed, the editor reset and autosave restored. No save, publication, alert, replay, strategy run or order was performed. This limited display check does not establish feed parity or beginner comprehension.

Recover v8 from HANDOFF.md and v9 from the older block in this file first. Run this block with Python 3 to restore the v10 source, tests and notes into that folder.

~~~python
import base64, hashlib, json, lzma, re, subprocess, sys
from pathlib import Path
text = Path("PROGRESS.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-V10-BAND-RECEIPTS -->", "<!-- /QSS-V10-BAND-RECEIPTS -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
raw = base64.b64decode(re.search(pattern, text)[1])
assert hashlib.sha256(raw).hexdigest() == "fb233f94e138a7d0ec74887ff90f6eb1d0f9afbbb4d68243020bad9d2d398ca0"
folder = Path("qss_evidence_v8")
assert (folder / "qss_single_study_view_v9_draft.pine").exists()
for name, body in json.loads(lzma.decompress(raw)).items():
    assert Path(name).name == name
    path = folder / name
    if path.exists():
        assert path.read_text() == body
    else:
        with path.open("x") as out:
            out.write(body)
draft = folder / "qss_single_study_view_v10_draft.pine"
if not draft.exists():
    subprocess.run([sys.executable, str(folder / "qss_build_zone_band_receipts_v10.py"),
                    "--base", str(folder / "qss_single_study_view_v9_draft.pine"),
                    "--output", str(draft)], check=True)
assert hashlib.sha256(draft.read_bytes()).hexdigest() == "e3faba49f107a4ac720016ea7d6785e13b8323611c9a4453cf5167c02d4a0d16"
~~~

<!-- QSS-V10-BAND-RECEIPTS -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-V10-BAND-RECEIPTS -->

## December 19 — C2a training-period uncertainty

The causal 2.5R ledger was checked against its original pooled results. At 2× fixed cost, CORE5 averaged +0.0494R per trade across 1,127 trades, with 2025 at −0.0133R. The descriptive two-quarter resampling interval was −0.0444R to +0.1414R. ALL9 averaged −0.0379R across 1,965 trades, with an interval of −0.0853R to +0.0141R. Both intervals cross zero. Eight quarters and prior model selection limit interpretation. No Pine rules changed.

The source, report and results can be recovered with the following Python 3 block. Inputs remain in the local causal ledger and are identified by hashes in the results. The analysis is exploratory and does not verify TradingView execution or future returns.

~~~python
import base64, hashlib, json, lzma, re
from pathlib import Path
text = Path("PROGRESS.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-C2A-UNCERTAINTY -->", "<!-- /QSS-C2A-UNCERTAINTY -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
raw = base64.b64decode(re.search(pattern, text)[1])
assert hashlib.sha256(raw).hexdigest() == "36e10b68dc9272a72e45021c5c1edda32555078082146a6f8950bb99f52bae07"
folder = Path("qss_c2a_uncertainty_evidence")
folder.mkdir(exist_ok=True)
for name, body in json.loads(lzma.decompress(raw)).items():
    assert Path(name).name == name
    path = folder / name
    if path.exists():
        assert path.read_text() == body
    else:
        with path.open("x") as out:
            out.write(body)
~~~

<!-- QSS-C2A-UNCERTAINTY -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-C2A-UNCERTAINTY -->

## December 19 — v9 optional Zone candidate history

The local v9 draft adds an opt-in history setting to focused Zone views. Past marks can be studied while the focus box continues to describe the latest selected band. The default remains off. Existing non-focused views and all signal rules are unchanged. Four local gate and round-trip tests passed, including an exhaustive marker truth table. The extracted kit rebuilt identically.

V9 has not been compiled or inspected in TradingView. Historical marks do not reconstruct each past band in focused mode. See the included notes for limits.

After recovering the v8 folder from HANDOFF.md, run this block with Python 3 to recover the v9 files.

~~~python
import base64, hashlib, io, re, subprocess, sys, tarfile
from pathlib import Path
text = Path("PROGRESS.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-V9-CANDIDATE-HISTORY -->", "<!-- /QSS-V9-CANDIDATE-HISTORY -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
raw = base64.b64decode(re.search(pattern, text)[1])
assert hashlib.sha256(raw).hexdigest() == "569c684ff02c67428aa556324ef80ffacaedffd1b8c96dc15550ba44cf2f699e"
folder = Path("qss_evidence_v8")
with tarfile.open(fileobj=io.BytesIO(raw), mode="r:xz") as src:
    for item in src.getmembers():
        assert item.isfile() and Path(item.name).name == item.name
        with (folder / item.name).open("xb") as out:
            out.write(src.extractfile(item).read())
subprocess.run([sys.executable, str(folder / "qss_build_candidate_history_v9.py"),
                "--base", str(folder / "qss_single_study_view_v8_draft.pine"),
                "--output", str(folder / "qss_single_study_view_v9_draft.pine")], check=True)
~~~

<!-- QSS-V9-CANDIDATE-HISTORY -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-V9-CANDIDATE-HISTORY -->

## December 19 — historical Zone chart practice

A local five-example lesson lets a reader reveal closed XAUUSD candles and inspect the selected band, source confirmation, touch, close and next check. It covers long and short retests, rejection, cancellation and expiry. The extracted kit rebuilt byte for byte. Candle values, source prefixes, event evidence and interface controls passed local checks.

The examples were selected retrospectively from 2024–2025 training data. The lesson does not establish TradingView agreement, reader comprehension or profitability. Keep it away from uncoached participants until their first answers are recorded.

After restoring the v8 folder from HANDOFF.md, restore the lesson and tools from this block with Python 3.

~~~python
import base64, hashlib, io, re, tarfile
from pathlib import Path
text = Path("PROGRESS.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-HISTORICAL-ZONE -->", "<!-- /QSS-HISTORICAL-ZONE -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
raw = base64.b64decode(re.search(pattern, text)[1])
assert hashlib.sha256(raw).hexdigest() == "0dc99b203bf84dbad032be7d1737f2d56dabf4a471d983d57e28f8f7ca030f3d"
with tarfile.open(fileobj=io.BytesIO(raw), mode="r:xz") as src:
    for item in src.getmembers():
        assert item.isfile() and Path(item.name).name == item.name
        with (Path("qss_evidence_v8") / item.name).open("xb") as out:
            out.write(src.extractfile(item).read())
~~~

<!-- QSS-HISTORICAL-ZONE -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-HISTORICAL-ZONE -->

## December 19 — v8 higher-timeframe source check

Restricted local projections of the pinned Zone and C2a source functions matched the local reference on 142,095 XAUUSD training bars. All six Zone lanes matched, and 492 C2a signals matched across 11,850 hourly checks. Six regression tests and prefix checks passed. The extracted kit reproduced the report.

UTC bins, pivot ties and local built-ins remain approximations. TradingView compilation, matching-feed runtime, reader studies and untouched economic evaluation remain unverified. No Pine or trading behavior changed.

After restoring the v8 folder using HANDOFF.md, restore these scripts and findings from PROGRESS.md with Python 3.

~~~python
import base64, hashlib, io, re, tarfile
from pathlib import Path
text = Path("PROGRESS.md").read_text()
fence = chr(96) * 3
start, end = "<!-- QSS-V8-HTF-SOURCES -->", "<!-- /QSS-V8-HTF-SOURCES -->"
pattern = re.escape(start + "\n" + fence + "base64\n") + r"([A-Za-z0-9+/=\n]+)" + re.escape(fence + "\n" + end)
raw = base64.b64decode(re.search(pattern, text)[1])
assert hashlib.sha256(raw).hexdigest() == "c07402f311898a54574ac5cc783ca87a80a20bedb9f971206e884dbe2115abc9"
with tarfile.open(fileobj=io.BytesIO(raw), mode="r:xz") as src:
    for item in src.getmembers():
        assert item.isfile() and Path(item.name).name == item.name
        with (Path("qss_evidence_v8") / item.name).open("xb") as out:
            out.write(src.extractfile(item).read())
~~~

<!-- QSS-V8-HTF-SOURCES -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-V8-HTF-SOURCES -->

## December 19 — v8 source conformance

Zone and C2a restricted source checks matched their local references on 142,095 XAUUSD training bars each. Ten regression tests passed, including deliberate boundary changes. Source signals and bands remain shared inputs. TradingView runtime, matching-feed and reader checks remain pending. Recovery code is in [HANDOFF.md](HANDOFF.md).

## December 19 — Evidence guide v8 local candidate

Built a display-only v8 that explains selected Zone candle evidence and C2a source checks. Nine expression tests, 11 preview cases and training-only local checks passed. The extracted kit reproduced the draft, preview and reports. Estimated panels can be taller, with Quick start available for smaller panes. V8 TradingView verification and real reader studies remain pending. Recover the draft and supporting files from [HANDOFF.md](HANDOFF.md).

## December 19 — Beginner v6/v7 reader study toolkit

A local toolkit now prepares separate Zone and C2a studies from independently reviewed matched captures. It balances versions across four groups, creates blinded participant packets, records first answers, and summarizes two-reviewer scores and disagreements. Twelve synthetic tests passed from the extracted kit. No actual novice results or v6/v7 TradingView checks are established. Recover the kit from [HANDOFF.md](HANDOFF.md). The next evidence step remains the permitted chart check and matched reader sessions.

## December 19 — Beginner View v7 compact candidate

Verified the v7 C2a display and sizing expressions on 6,113 sampled local historical states. The full training comparison matched 219 resolved trades. Five illustrative risk scenarios checked withholding, budget limits and cost sensitivity. The current plan differed from the original in 205 repeated snapshots. The verification kit is recoverable from [HANDOFF.md](HANDOFF.md). TradingView and novice review remain unverified.

## December 19 — Beginner View v6 local candidate

Built a display-only C2a draft with state-specific idle guidance, last-close location versus planned entry, clearer passive-entry wording, and size-withheld and zero-cost warnings. Seven source checks and eight limited expression-behavior checks passed. A local historical check sampled 6,113 snapshots and matched 219 resolved trades in the full training comparison. The engine source is unchanged. TradingView compilation, chart review and novice comparison remain unverified. Keep the v5 pilot frozen. Recover the separate v6 kit and review plan from the top of [HANDOFF.md](HANDOFF.md).

## December 19 — Historical C2a chart practice

Created a local interactive lesson with five historical XAUUSD bid-bar episodes, including a same-bar stop, invalidation and expiry. Source-prefix and price checks passed, and the portable kit rebuilt byte-for-byte. The local browser preview was blocked by URL policy. Visual layout and novice comprehension remain unverified. The lesson is supplementary to the matched TradingView pilot. No Pine or TradingView changes were made. Recover the kit from the top of [HANDOFF.md](HANDOFF.md).

## December 19 — Fixed channel benchmark

A fixed 20-bar close/next-open channel adaptation was verified on 2024–2025 bid data. ALL9 resolved 38,473 trades at −0.3429R net per trade with 2× fixed costs; CORE5 was −0.2937R. Prior causal C2a was −0.0379R ALL9 and +0.0494R CORE5 under different trade conventions. These are exploratory results. The portable report and source are recoverable from the top of [HANDOFF.md](HANDOFF.md). No Pine or TradingView changes were made. Continue the matched first-use pilot and matching-feed reconciliation.

## December 19 — Beginner v5 first-use pilot materials

Prepared a portable Zone and C2a pilot kit comparing v4 teaching views with v5 Beginner. It includes a protocol, blank manifests, pinned drafts, chart-check notes and a scorer. Four synthetic scorer tests passed. No actual participant sessions or matched capture results exist. The next step is independently reviewed captures and uncoached first-time sessions. Recover the kit from the top of [HANDOFF.md](HANDOFF.md).

## December 19 — Beginner View v5 TradingView check

V5 compiled and displayed both Beginner panels on a temporary FX:SPX500 five-minute chart. Zone showed a 1h band, confirmation time and no current candidate. C2a showed a waiting buy and planned levels with an example risk warning. The temporary indicator was removed, a blank editor draft substituted, the chart reloaded without saving, and autosave restored to on. No script or layout was saved or published. No alerts, replay, strategy runs or orders were created.

One desktop chart cannot establish small-screen fit, all model states, novice comprehension, event parity or profitability. Next run the matched-capture uncoached pilot and retain missing states. The local-draft section below describes the earlier pre-compile status.

## December 19 — Beginner View v5 local draft

Built a display-only v5 from the pinned v4 source. Zone and C2a now default to a Beginner panel with ordered reading steps, source times and risk limits. Older views remain selectable. C2a warns outside the regular five-minute lesson configuration. The trading engines and sizing calculations are unchanged.

Seven source checks and three synthetic display-expression checks passed. Exact reversal reproduces v4. The checks do not compile Pine or establish chart usability. TradingView compilation and inspection require approval for this new draft. No v5 upload or chart review has occurred.

The portable v5 review kit is in [HANDOFF.md](HANDOFF.md). Next inspect both panels in TradingView with approval, then run the uncoached first-use pilot. Matching-feed event parity and untouched cost-sensitive performance remain open.

## December 19 — Beginner research and decision practice

Reviewed six public tutorial transcripts and primary documentation. The gap review maps Zone and C2a to source timing, current state, next conditions, risk limits and accessible labels. It also compares trend, mean reversion and session models. Published research and historical simulations do not establish a profitable QSS bot.

The offline practice contains 13 fictional cases. Local checks passed for answer handling, example arithmetic, three simulated interface sessions and a deterministic build. Browser visual and accessibility review and a real novice pilot remain open. V4 Pine and trading rules were unchanged.

Recover the review kit from the new block near the top of [HANDOFF.md](HANDOFF.md). The next product check is an uncoached pilot using matched real captures, with missing states recorded. Matching-feed event reconciliation and an untouched cost-sensitive evaluation remain separate work.

## December 18 — Single Study View v4 TradingView review

The exact local v4 indicator compiled and was added in a temporary unsaved Pine editor. Its SHA-256 is `97d03594d8149b3cd05de59aecd16bcf249fead80ec0445ba6f1c43daaf4b62c`. The check used the saved QSS layout on regular `FX:SPX500` five-minute candles. This was a display check, with no strategy run, replay, alerts, publications or orders.

Zone Focused showed a 1h resistance band of 7307.92–7319.44 and described the last close as inside the band, with no bearish close below it. C2a First use showed a waiting long, a planned entry of 7203.81, stop of 7173.20 and main target of 7280.35. Detail showed matching current and at-arm plans. The chart closed at 16:45 New York time and the C2a setup source closed at 11:00. The risk panel withheld size pending the exact symbol ID and verified broker specifications.

The changed-plan notice, modeled-open and same-bar-ended cases were not observed. One chart is insufficient to verify all states, visual fit on smaller screens or beginner comprehension. The Detail panel covered part of the chart. No profitability or execution claims follow from this check.

The temporary indicator was removed, the editor replaced with a blank draft, and the chart reloaded without saving. Autosave was restored to on. The original tab was closed while navigating and the saved QSS layout was reopened, so any earlier unsaved view cannot be guaranteed restored. No script was saved or published. Older pending-review statements below describe the earlier state.

## December 18 — Noise-band comparison and first Zone chart

A separate [SPY intraday noise-band paper](https://concretumgroup.com/wp-content/uploads/2026/02/Beat-the-Market.pdf) supplied a time-of-day reference model. The fixed SPX500 CFD proxy evaluated 479 complete 2024–2025 sessions. At 2× assumed costs it compounded +4.88%, with −5.14% in 2024 and +10.56% in 2025. The matched session-long baseline was −8.98%. These are training simulations with fixed costs, incomplete-session exclusions and different data from the paper. They do not establish a durable edge or justify adding a gate to Zone or C2a.

Seven synthetic checks passed. An independent implementation matched 479 sessions and 18 metric groups. A standalone first-chart lesson teaches candles, source confirmation and a later Zone retest, with six checked synthetic paths. The lesson is a single-band approximation of v4. The page structure, rebuild and JavaScript syntax were checked. Browser visual and interaction review remains unverified because local-file access was blocked. No novice participants were tested.

V4 Pine remains uncompiled in TradingView. The earlier request for a temporary compile and inspection is pending. No TradingView scripts or trading rules changed in this work.

The portable revision contains the protocol, results, verification, lesson builder and template. Restore the pinned v4 Pine file from the earlier Single Study View v4 review kit before rebuilding the lesson. The full local review kit also contains the generated lesson and session ledger.

<details>
<summary>Portable noise-band and first-chart revision kit</summary>

ZIP SHA-256 `adde42d18b3c1e1b8d22fa21166dff424daa3abe6dfc2e7e084bdaaf44d69a95`. Recover from a local copy of PROGRESS.md with Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("PROGRESS.md").read_text()
match = re.search(r"<!-- QSS-NOISE-ZONE-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)\n```\n<!-- /QSS-NOISE-ZONE-KIT -->", text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "adde42d18b3c1e1b8d22fa21166dff424daa3abe6dfc2e7e084bdaaf44d69a95"
Path("QSS_Noise_and_First_Chart_Revision_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-NOISE-ZONE-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-NOISE-ZONE-KIT -->

</details>

## December 18 — Single Study View v4 first-use proposal

The local v4 C2a First use view puts the current state and next check first. It uses seven rows, with the setup source time during an active setup and the latest check while idle. Detail retains the full source and plan comparison. Zone, model decisions and sizing remain unchanged.

Five source checks and seven synthetic pilot-scorer tests passed. The extracted review kit rebuilt identically. Two caption-based teaching reviews are included with timestamps and limitations. V4 has not been compiled or inspected in TradingView. No participants were recruited and no comprehension results exist. The prior v3 chart check cannot verify v4.

The pilot protocol calls for matched actual captures and first-time readers. It records first answers, assistance and critical misunderstandings. Missing states and unmatched captures prevent a provisional pass. Next obtain approval for a temporary v4 compile and clean regular-candle review, then run the pilot with consenting readers. No repository trading scripts changed.

The portable revision contains the builder, checker, protocol, scorer, tests and guide. Restore the pinned v3 baseline from the earlier v3 review kit before building. The full local v4 review kit also includes both Pine files. V4 SHA-256 `97d03594d8149b3cd05de59aecd16bcf249fead80ec0445ba6f1c43daaf4b62c`.

<details>
<summary>Portable Single Study View v4 revision kit</summary>

ZIP SHA-256 `d4085514f235463c0a828c7836d561f916d9ff6288f78b320a31c97758dafc9f`. Recover from a local copy of PROGRESS.md with Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("PROGRESS.md").read_text()
match = re.search(r"<!-- QSS-SINGLE-V4-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)\n```\n<!-- /QSS-SINGLE-V4-KIT -->", text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "d4085514f235463c0a828c7836d561f916d9ff6288f78b320a31c97758dafc9f"
Path("QSS_Single_Study_View_v4_Revision_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-SINGLE-V4-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-SINGLE-V4-KIT -->

</details>

## December 18 — Single Study View v3 plan receipt

The local v3 draft distinguishes the current modeled fill, stop and target from the original plan at arm time. First use points to Detail when displayed levels differ. Detail reconstructs the original plan from retained inputs. The existing C2a model still rebases its levels on a modeled fill.

Five local test groups passed, including exact reversal to v2, long/short examples, clamps and 10,000 arithmetic cases. The exact v3 compiled in a temporary unsaved TradingView editor on FX:SPX500 5m Heikin Ashi. C2a First use showed a waiting long and planned levels. Detail showed the matching Plan at arm row. Zone displayed the intended pause message on the nonstandard chart. The changed-level notice, modeled-open and same-bar-ended cases, regular-candle Zone behavior and narrow-screen readability remain unverified in TradingView.

The temporary indicator was removed and the original report panel reopened. Autosave was restored and visually confirmed on. No script was saved or published, and no alert, replay, strategy run or order was initiated. Existing overlays obscured parts of the chart during review. Next test a clean regular-candle layout and observe a beginner explaining the waiting state, modeled fill and original plan. No repository trading scripts changed.

The portable revision contains the builder, checker and guide. Restore the v2 baseline from the earlier v2 revision kit in the archived history, then run the builder. The full local v3 review kit includes both Pine files.

<details>
<summary>Portable Single Study View v3 revision kit</summary>

ZIP SHA-256 `b6613323bd6089e838f34d29402f680cbc203741df7926fad7ab376dde9688fa`. Recover from a local copy of PROGRESS.md with Python 3.

~~~python
import base64, hashlib, re
from pathlib import Path
text = Path("PROGRESS.md").read_text()
match = re.search(r"<!-- QSS-SINGLE-V3-KIT -->\n```base64\n([A-Za-z0-9+/=\n]+)\n```\n<!-- /QSS-SINGLE-V3-KIT -->", text)
assert match is not None
raw = base64.b64decode(match[1])
assert hashlib.sha256(raw).hexdigest() == "b6613323bd6089e838f34d29402f680cbc203741df7926fad7ab376dde9688fa"
Path("QSS_Single_Study_View_v3_Revision_Kit.zip").write_bytes(raw)
~~~

<!-- QSS-SINGLE-V3-KIT -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-SINGLE-V3-KIT -->

</details>


## Archived progress history

Earlier progress sections and their embedded kits are preserved losslessly here. Keep this block when adding future updates.

<details>
<summary>Restore historical progress sections</summary>

~~~python
import base64, lzma, hashlib, re
from pathlib import Path
text = Path("PROGRESS.md").read_text()
match = re.search(r"<!-- QSS-PROGRESS-HISTORY-XZ -->\n`{8}base85\n([^\n]+(?:\n[^\n]+)*)\n`{8}\n<!-- /QSS-PROGRESS-HISTORY-XZ -->", text)
assert match is not None
raw = lzma.decompress(base64.b85decode("".join(match[1].splitlines())))
assert hashlib.sha256(raw).hexdigest() == "473f743ff05d8b547749e7c386a0b69616c41e50f720a6d268cfe15f36172e2e"
Path("PROGRESS_history.md").write_bytes(raw)
~~~

<!-- QSS-PROGRESS-HISTORY-XZ -->
<!-- Payload archived in the pinned historical file -->
<!-- /QSS-PROGRESS-HISTORY-XZ -->

</details>

<details>
<summary>Recent archived headings</summary>

- December 18 — C2a execution-convention comparison
- December 18 — Single Study View v2 timeframe handling
- December 18 — Closed-bar practice walkthrough
- December 18 — Single Study View draft
- December 18 — Expanded model research
- December 18 — Zone Focus behavior audit
- December 18 — Zone Focus View draft
- December 18 — Beginner display study revision 2
- December 18 — Quality roadmap and chart spot check
- December 18 — C2a time-explicit first-use revision

The restored history contains 133 headings.

</details>
