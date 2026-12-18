<!-- QSS-COMPACTION-GUIDE -->
# Handoff archive guide

Older large source and patch blocks are stored losslessly in expandable history blocks to keep this handoff below GitHub's content-size threshold. The surrounding notes and the most recent material remain readable. Each archived block contains a gzip-compressed, base64-encoded copy of the original Markdown block and its SHA-256. The full original handoff can be reconstructed with Python 3. Save this file as `HANDOFF.md` and run the following in the same directory. It writes a separate `HANDOFF.restored.md` file.

```python
import base64, gzip, hashlib, re
from pathlib import Path

text = Path("HANDOFF.md").read_bytes().decode("utf-8")
pattern = (
    r"<!-- QSS-HISTORY-BLOCK v1 sha256=([0-9a-f]{64}) -->\n"
    r"<details>\n<summary>[^\n]*</summary>\n\n"
    r"```text\n([A-Za-z0-9+/=\n]+)\n```\n</details>\n"
    r"<!-- /QSS-HISTORY-BLOCK -->"
)
def restore(match):
    raw = gzip.decompress(base64.b64decode(match[2]))
    assert hashlib.sha256(raw).hexdigest() == match[1]
    return raw.decode("utf-8")

text = re.sub(pattern, restore, text)
text = re.sub(
    r"\A<!-- QSS-COMPACTION-GUIDE -->[\s\S]*?<!-- /QSS-COMPACTION-GUIDE -->

## December 18, 2026 — Zone Linked Band local proposal

The Compact chart review left a connection gap. A reader can see a band number in the panel while several chart bands are visible, and a frozen retest can refer to an older band than the latest pivot. The separate local Linked Band draft outlines the panel’s selected range near the latest bar and adds its role and source confirmation time to Compact. The outline can be hidden or offscreen. The panel reports the last closed bar. The signal rules and existing plots were preserved as text after removing display-only assignments.

Source SHA-256 `fa3f87d16a4a5495ce73cde7dd0f57f192013f621e4d96726b934b3942792c32`. Local source comparisons and seven fictional preview cases passed static and interaction checks. The new source has not been compiled or inspected in TradingView. No strategy, replay, alert, order or performance test was run. The previous Compact chart check does not validate this revision.

The design notes add a limited review of Mussweiler and Schneller’s chart experiments and Lui and Chong’s chart exercise. The former found effects of salient highs and lows on judgments in experimental settings. The latter compared volunteers grouped by prior knowledge. Neither validates the QSS panel. The preview includes neutral reading checks. Actual uncoached reader comprehension remains unmeasured.

Next, obtain permission for the exact draft’s temporary TradingView compile and display review. Check a frozen wait with a newer pivot, a cancellation, hidden zones, an offscreen band and paused settings. Observe first-time readers before claiming beginner readiness. Event parity and profitability require separate evidence.

The following gzip/base64 payload contains the complete portable documentation-and-draft patch for the preceding 27-file starter package. The verified new archive has 30 files. To recover the patch from this handoff, save it as HANDOFF.md and run the following in the same directory with Python 3. Then run `patch -p0 -i qss_zone_linked_band.patch` inside the unpacked preceding starter directory.

```python
import base64, gzip, hashlib, re
from pathlib import Path
s = Path("HANDOFF.md").read_text()
m = re.search(r"<!-- QSS-LINKED-PATCH -->\s*```text\n([A-Za-z0-9+/=\n]+)\n```", s)
raw = gzip.decompress(base64.b64decode(m[1]))
assert hashlib.sha256(raw).hexdigest() == "2db95f02fe314fbf237ec7629f4d26563191c125cd55a3fcabde47c3700440f0"
Path("qss_zone_linked_band.patch").write_bytes(raw)
```

<!-- QSS-LINKED-PATCH -->
```text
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
UQgUDpITtJTWlSFpdaz8P9u8Phj/xAAA
```



## December 18, 2026 — Zone Compact chart review

The exact Zone Compact draft (SHA-256 `751db86b75f8d9099e92a61ccae4d3522f8755b18326cb260042d0eaa4019388`) compiled and displayed without a visible compiler error on a temporary FX:SPX500 (FXCM) regular five-minute chart. The market was closed, with the default four-hour source and three right-side pivot confirmation bars. Compact and Detail were inspected at bottom-right/Normal and top-right/Large. Compact showed six rows and Detail nine, including separate pivot and source-confirmation times. Historical L/S triangle and circle marks were visible. The last closed bar had no candidate and showed resistance 7198.10–7220.80. Top-right/Large overlapped chart content; bottom-right/Normal was clearer on this screen.

Autosave was disabled for the temporary inspection, the temporary tab was closed without saving, and autosave was restored and visually confirmed on in the original tab. No manual layout save, script save, publish, alert, replay, strategy run, order or performance test was initiated. A fresh QSS tab initially showed the older Zone Ref while the original tab showed its existing QSS studies. The cause and persisted layout state were not established. The check covers one closed-market view and does not verify live behavior, other states or screens, runtime parity, accessibility, novice comprehension or profitability.

The source remains unchanged. The documentation-only patch below updates `QSS_START_HERE.html`, `README_qss_zone_compact_reference.md`, `REVIEW_STATUS.md` and `FILES.sha256` from the preceding 27-file starter package. Extract the fenced diff to a file and run `patch -p0 -i <patch-file>` inside the unpacked preceding starter directory. The resulting archive was verified locally.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -13,7 +13,7 @@
 <p class="tag">QSS study starter</p>
 <h1>Start with the chart</h1>
 <p class="muted">Extract the complete starter folder first, then open this page. Follow the Zone Retest path or explore the separate C2a study.</p>
-<p class="note"><strong>Draft status.</strong> The First Session and Compact drafts still need TradingView compilation and visual review. The original signal reference was viewed on one temporary chart. The examples are fictional. No model here establishes a profitable trade or confirms a broker fill.</p>
+<p class="note"><strong>Draft status.</strong> The Compact and original signal references were viewed on one temporary chart each. The First Session drafts still need TradingView compilation and visual review. The examples are fictional. No model here establishes a profitable trade or confirms a broker fill.</p>
 <section class="card">
 <p class="tag">Step 1 · Chart basics</p>
 <h2>Read one five-minute candle</h2>
--- README_qss_zone_compact_reference.md
+++ README_qss_zone_compact_reference.md
@@ -4,12 +4,12 @@
 
 This is a separate, local Pine v6 display draft derived from `qss_zone_original_signal_reference.pine`. It addresses a concrete issue seen in the December 18 temporary TradingView review. The original explanation panel conveyed useful information but occupied a substantial part of the lower-right chart. The new default gives a shorter reading path while keeping a detailed view available in settings.
 
-The compact draft is **uncompiled and uninspected in TradingView**. It is a signal study, assumes flat for wait consumption, and has no order, alert or broker integration. The original repository strategy and all existing drafts remain unchanged.
+The exact compact draft was compiled and visually inspected on one temporary TradingView chart on December 18, 2026. It remains a draft. It is a signal study, assumes flat for wait consumption, and has no order, alert or broker integration. The original repository strategy and all existing drafts remain unchanged.
 
 ## What changed
 
 - **Compact** shows the last closed bar time, current state, band, next check, mark legend and study limits. The band summary uses the first line of the existing band text. Choose **Detail** for the pivot time, confirmation time, hypothetical risk preview, rules and last-bar wait changes.
-- **Panel position** offers bottom-right and top-right placement. **Panel text size** offers Small, Normal and Large. Normal is the default. The actual chart space and overlap still need inspection. TradingView warns that an oversized table can extend beyond the visible pane.
+- **Panel position** offers bottom-right and top-right placement. **Panel text size** offers Small, Normal and Large. Normal is the default. A temporary chart review found that placement and size affect overlap. TradingView warns that an oversized table can extend beyond the visible pane.
 - Candidate marks retain their existing shapes and positions and add **L** or **S**. A triangle denotes rejection and a circle denotes retest. A mark below the candle is long and a mark above is short. Text and position carry direction alongside color. Labels may add clutter on dense charts, so inspect them before adopting the display.
 - The two rule switches now say “Enable … candidates.” They affect which rules participate. The show/hide switches for marks, zones and the panel affect their display.
 
@@ -27,8 +27,14 @@
 
 The source comparison checks that the decision section remains unchanged. Local checks cover source structure and the preview’s controls and sample values. They cannot establish compilation, runtime equivalence, usability or profitability.
 
-With separate approval to share this exact draft with TradingView, compile it in an unsaved editor and inspect a temporary five-minute regular-candle chart. Preserve the layout and restore autosave. Compare Compact and Detail at both positions and text sizes. Check dense marks, hidden zones, a wait, an ended wait and the paused state where available. Record the feed, session, settings and exact source hash. Further event comparisons or trading tests require a separate plan and authorization.
+### Temporary TradingView review, December 18, 2026
 
+The exact compact source compiled and rendered without a visible compiler error on FX:SPX500 (FXCM), standard five-minute candles, with the default four-hour source and three right-side pivot confirmation bars. The market was closed. Compact and Detail were inspected at bottom-right/Normal and top-right/Large. Compact used six rows and Detail used nine. Detail showed the pivot and confirming source times separately. Historical triangle and circle marks with L/S text were visible. The last closed bar showed no candidate and a resistance band of 7198.10–7220.80. The large top-right panel overlapped the chart header or candles, so bottom-right/Normal is a better starting point on this screen.
+
+Autosave was turned off for the temporary inspection. The temporary tab was closed without saving, then autosave was restored and visually confirmed on in the original QSS tab. No script was saved or published, and no alert, strategy, replay, order or performance test was initiated. A fresh QSS tab initially showed the older Zone Ref while the original tab showed its existing QSS studies. The cause and persisted layout state were not established. No manual layout save was selected.
+
+This single closed-market view does not verify live behavior, all panel sizes and positions, every wait or cancellation state, source-to-runtime parity, accessibility, novice comprehension or profitability. Further event comparisons or trading tests require a separate plan and authorization.
+
 Ask a first-time reader to explain the last close, band, next check, mark direction and study limits without coaching. Record errors and help needed. A single visual review cannot establish comprehension or accessibility. TradingView’s chart tables have platform constraints and this draft has no verified screen-reader support.
 
 ## Design sources
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -88,4 +88,11 @@
 
 ## Compact original-zone display proposal
 
-The closed-market chart review showed that the original reference panel occupied substantial chart space. A separate Compact draft keeps the original decision block and adds a shorter default panel, optional Detail view, placement and text-size settings, and L/S text on candidate marks. The source has not been compiled or inspected in TradingView. A fictional preview demonstrates eight situations. Local structural, sample-value and interaction checks passed using a simplified document model. Actual chart fit, accessibility and novice comprehension remain unverified. No strategy, replay, order or alert was run or created. See README_qss_zone_compact_reference.md.
+The closed-market chart review showed that the original reference panel occupied substantial chart space. A separate Compact draft keeps the original decision block and adds a shorter default panel, optional Detail view, placement and text-size settings, and L/S text on candidate marks. The exact source was subsequently compiled and inspected on one temporary chart, as recorded below. A fictional preview demonstrates eight situations. Local structural, sample-value and interaction checks passed using a simplified document model. Actual chart fit, accessibility and novice comprehension remain unverified. No strategy, replay, order or alert was run or created. See README_qss_zone_compact_reference.md.
+
+
+## Compact original-zone display — temporary TradingView review
+
+Source SHA-256 `751db86b75f8d9099e92a61ccae4d3522f8755b18326cb260042d0eaa4019388` compiled and rendered without a visible compiler error on FX:SPX500 (FXCM), standard five-minute candles, four-hour source, three right-side confirmation bars. The market was closed. Compact and Detail were viewed at bottom-right/Normal and top-right/Large. Compact showed six rows and Detail nine, including separate pivot and source-confirmation times. Historical L/S triangle and circle marks were visible. The last closed bar had no candidate and showed resistance 7198.10–7220.80. The large top-right panel overlapped chart content. Bottom-right/Normal was the clearer starting point on this screen.
+
+The temporary tab was closed without saving, and autosave was restored and visually confirmed on in the original tab. No script save, publish, alert, replay, strategy run, order or performance test was initiated. The fresh QSS tab initially showed the older Zone Ref while the original tab showed its existing QSS studies. The cause and persisted layout state were not established; no manual layout save was selected. Live behavior, other chart states, parity, accessibility, novice comprehension and profitability remain unverified.
--- FILES.sha256
+++ FILES.sha256
@@ -1,17 +1,17 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-bb003892ffc4faa4cb03178dd5feafdc294ccd1ebfa1f5f41fc1f6246020a80b  QSS_START_HERE.html
+5e1e63970282e9a7a2f6c095a26cac71bc522772eb6cb92f5e03f927b15b9cb7  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
 1a5325c01b5bb87a801831e659cfb1a6371152b92b5e2c692e10a761b290b0c2  README_qss_model_evidence.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
-fe3bfb03a01b4c7cc40a58230059048150091d9402713c6a773fe6a97267288a  README_qss_zone_compact_reference.md
+eb895c1b45ed23f7be7ee6d62a34d34504652de68e946a34287eb87ff47af3c4  README_qss_zone_compact_reference.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
 8cfb88c9fc30172a307dae19b1873ba613422daac062b7184d1eaaff3acca13d  README_qss_zone_original_reference.md
 f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-d76bda28afce6ddf4fea8e7f10304e543c0de311fd039a6f989f6256d6846204  REVIEW_STATUS.md
+1d467286ac6680f5045ecc658048764e30b9ed63ffe39fda75c36e7f082471e1  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
```



## December 18, 2026 — Compact original-zone display proposal

The prior TradingView review showed that the original signal reference panel occupied substantial lower-right chart space. A separate local draft, `qss_zone_compact_reference_draft.pine`, proposes a shorter default panel with optional Detail, position and text-size settings. Candidate marks add L/S text alongside shape and placement. The decision and higher-timeframe calculation blocks match the original reference as text. The draft still assumes flat for wait consumption and has no orders, alerts or broker integration.

The compact source SHA-256 is `751db86b75f8d9099e92a61ccae4d3522f8755b18326cb260042d0eaa4019388`. The accompanying `qss_zone_compact_preview.html` illustrates eight fictional situations. Its controls, sample OHLC bounds and basic source structure passed local checks. These checks do not compile Pine or establish chart fit, accessibility, reader comprehension, strategy parity or profitability. The new draft has not been shared with TradingView.

The design notes cite W3C guidance on color, contrast and text alternatives and TradingView documentation on table sizing and plot text. The next proposed step is a separately approved unsaved TradingView compile and visual comparison of Compact and Detail, followed by an uncoached reader check. Preserve existing layouts and restore autosave. Trading tests and replay require separate authorization.

The starter archive now contains 27 files. Its checksums, local links, JavaScript syntax and incremental patch were verified. The patch below reproduces the new display draft, preview, notes and updated starter documents from the previous starter package. Save the fenced diff as `qss_zone_compact.patch` and run `patch -p0 < qss_zone_compact.patch` in the previous starter folder.



## December 18, 2026 — Original Zone Signal Reference chart review

The user approved sharing the current Zone Original Signal Reference with TradingView for a temporary compile and five-minute display inspection. The local source SHA-256 is `c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860`. It was pasted into a fresh unsaved Pine editor and added to the temporary chart. The indicator rendered with no visible compiler error.

The chart was FX:SPX500 (FXCM), regular five-minute candles, market closed, default four-hour source and three right-side confirmation bars. The panel showed no candidate on the last closed bar (2026-12-18 16:45 America/New_York). Its resistance band was 7198.10–7220.80, with swing pivot 2026-12-17 14:00 and source confirmation close 2026-12-18 06:00. A historical red triangle and cyan circle appeared near the band. The panel described the marks and flat assumption. It occupied substantial lower-right chart space on this desktop display. Existing drawings were also visible.

The temporary tab was closed and autosave was restored to on in the original QSS layout. No save or publish was selected. No alert, strategy run, replay, order or performance test was initiated for this review. The original layout remained visible afterward. This is one closed-market display check. Live updates, other symbols and screen sizes, exact strategy event parity, first-time reader comprehension and profitability remain unverified.

The starter archive was rebuilt and its 24 files, checksums, local links and JavaScript syntax were checked. The following incremental patch updates only the two review documents and the checksum manifest in the previous starter folder. It does not change Pine source. Run `patch -p0 < qss_zone_chart.patch` inside that folder after saving the fenced block as the patch file.

Chart review patch follows at the end of this file.

\n\n",
    "", text, count=1,
)
Path("HANDOFF.restored.md").write_bytes(text.encode("utf-8"))
```

Original Git blob `ca1b2cb6497dab5c8fb1bef87be6afe435a378a9` and SHA-256 `bac3534669b53c6018d8e497ddea814f2bbe795c1ac46853eea8981bebd3c741`. The restored file reproduces the handoff as it existed immediately before this archive guide was added. Later updates remain in the current handoff.
<!-- /QSS-COMPACTION-GUIDE -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=d12bb8a2426c2b4a7c39c447f0a9cb57443b18cd3b40f4ff12c484ec0556ec09 -->
<details>
<summary>Archived diff block · 16742 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


## Beginner chart walkthrough — local teaching artifact

The Codex workspace now contains `outputs/qss_fvg_beginner_walkthrough.html`, a standalone interactive walkthrough of the C2a indicator's default passive-limit model. Its full path is `/Users/jayshields/Documents/Codex/2026-12-17/tubealfred-plugin-app-6a9c3aa2320c81918c620f6f8b29aeca-openai-curated/outputs/qss_fvg_beginner_walkthrough.html`. Open it locally in a browser. The HTML remains a local deliverable and is not committed here.

The example uses three completed hourly candles with OHLC values 99/100/98.5/99.5, 99.5/105/99/104, and 103/106/102/104.5. The bullish gap is 100–102. Assume an hourly ATR of 4 and usable RVOL of 1.6× from prior history. The middle candle closes above its open, the 2-point gap exceeds 0.3 ATR, and the volume condition passes. At default depth the planned entry is 102. The structural anchor is 99 minus 0.2 × 4, or 98.2. The 3.8-point distance is within the default ATR bounds. TP1 is 107.7 and TP2 is 111.5. Before a fill, the lower cancellation edge is 100 and the extension threshold is 104.5 + 2.5 × (104.5 − 98.2), or 120.25.

The walkthrough arms on a completed 5-minute bar, then offers a later entry touch, a stop, a TP1 reference followed by TP2, or a gap opening below the cancellation edge. TP1 is a visual reference. Bar prices cannot establish actual fills or intrabar ordering. The walkthrough is synthetic, uses no market data, and provides no evidence of profitability or beginner comprehension. The local Pine dashboard draft remains uncompiled and unchanged in this step. The next useful validation is an approved unsaved TradingView compile and order-free replay of C2a, followed by a first-use comprehension session with novice participants. Approval for the C2a TradingView upload remains pending.

## Zone retest guided study — local review draft

A separate indicator draft now explains the user's preferred zone-retest patterns. The source and guide below allow another chat to reconstruct the local files. The repository's strategy remains unchanged. The local copies are `outputs/qss_zone_retest_guided_draft.pine` and `outputs/README_qss_zone_retest_guided_draft.md` under the Codex workspace at `/Users/jayshields/Documents/Codex/2026-12-17/tubealfred-plugin-app-6a9c3aa2320c81918c620f6f8b29aeca-openai-curated`.

The study shows confirmed pivot bands, pending frozen retest bands, closed-bar rejection and retest candidates, and a guided panel with the last candidate, preview levels, transition history and elapsed retest bars. It pauses candidates on synthetic-price charts. It has no position state or order simulation. Its candidate and pending-state history can diverge from the strategy when the latter is occupied. Compilation, replay, chart fit, parity and novice comprehension remain unverified. The next gate is an unsaved compile and order-free replay with permission for this new draft, then a comparison that accounts for position state.

### Reconstruct qss_zone_retest_guided_draft.pine

<!-- QSS-HISTORY-BLOCK v1 sha256=daa67c5141f6cd0f990c36f7e40115b1ef325ccbb2bc2efa366027000f23eef0 -->
<details>
<summary>Archived pine block · 16046 bytes</summary>

```text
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
foVn4t1f6OVd1g75d2L+8ePH/wDVI1R1rj4AAA==
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=16030a7f6e874dbf1f984840dc2870d8bf58a0e69f43161a30917569bb37abc2 -->
<details>
<summary>Archived pine block · 18957 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=3130da35bb79a145af34fae2d5fe86eb77c70245131850dec11c28afab9076da -->
<details>
<summary>Archived python block · 6362 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


## Zone retest beginner walkthrough

The local `outputs/qss_zone_retest_beginner_walkthrough.html` turns the approved original-strategy replay into a step-by-step chart lesson with a comprehension question. Open it locally in a browser. The guided study README links to it. The source below allows another chat to reconstruct it.

The lesson uses the displayed OANDA:XAUUSD five-minute bars from December 11, 2026, with temporary 15-minute zones and 1/1 pivots. It illustrates the 4:20 PM break, waiting, the 4:45 touch without confirmation, and the 4:50 RT+ confirmation. The times are chart display times. No broker or Paper Trading orders were placed. The historical example has no predictive or performance claim. The HTML has not been rendered in a browser or evaluated with novice participants.

### Reconstruct qss_zone_retest_beginner_walkthrough.html

<!-- QSS-HISTORY-BLOCK v1 sha256=e81b13cfb57f9049333ba8e7f291817e98d4f0d54aa22bc8c2dda70ebadb4249 -->
<details>
<summary>Archived html block · 11388 bytes</summary>

```text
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
AGv6y4kL/YHxp0+f/hdcGek/fCwAAA==
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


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

<!-- QSS-HISTORY-BLOCK v1 sha256=9aa531f16ccb7b2d046703a12969a1c9d6f8e88032ed229f2dbc1c04b86da9c5 -->
<details>
<summary>Archived pine block · 27655 bytes</summary>

```text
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
0NadxAdsAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=a2702329cff959b4c0c67e7826ed601a2c0ad7064ffcf49720dfe407763a8151 -->
<details>
<summary>Archived python block · 14451 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


## Context study explanation panel · 2026-12-18

The reconstructed context study now includes a **Why this bar** row for the last closed bar. It explains the observed rule outcome, including waiting, incomplete touches, cancellation, conflicts and unusable stop previews. The candidate rules remain unchanged. This is an uncompiled draft and has not been reviewed with beginners.


## Context study beginner walkthrough · 2026-12-18

A local interactive lesson uses hypothetical candles to explain the active band, older reference, pending retest and cancellation. It includes a glossary and a comprehension question. It has not been rendered or evaluated with learners. The full file follows for reconstruction in outputs/.

### Reconstruct qss_zone_context_walkthrough.html

<!-- QSS-HISTORY-BLOCK v1 sha256=a2c26f0476e00ae14c84018d22fdd9a4c3626ec0d1e77b9dceb0aed56b832ce9 -->
<details>
<summary>Archived html block · 10986 bytes</summary>

```text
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
u4nf2OoqAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


## FVG size display precision · 2026-12-18

Static review found that the local dashboard draft formatted configured size to two decimals. Small sizes could appear as zero. The revised draft displays up to ten decimal places, labels configured units as estimates, explains missing sizing inputs, and adds unit and cost caveats to alert text. Signal and size calculations remain unchanged. No Pine compile, performance test, or broker action was performed.

After reconstructing the earlier FVG dashboard draft from the source revision and patch above, place it at outputs/qss_fvg_dashboard_draft.pine. Apply the following supplemental patch from the workspace root with `patch -p1`. The original repository indicator remains unchanged.

### Reconstruct FVG dashboard precision patch

<!-- QSS-HISTORY-BLOCK v1 sha256=144ea9ab967b0c679f6492876358cbf8cf7238ab5d4dfeaad7ef0a838a649f62 -->
<details>
<summary>Archived diff block · 5952 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=06e4e4336235cf893a1ff066f62f107cc332165c5658642d8cd8ffdfa4dffd04 -->
<details>
<summary>Archived diff block · 8022 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


## FVG timing explanations and alert context · 2026-12-18

The local dashboard draft records a dated note for selected mixed-level candles. It explains when the model counts the stop, defers a target on the entry candle, prioritizes an intrabar entry, or cancels a reclaim. Dynamic alerts include the note for the affected bar and identify a prior pending setup that ended when a new one arms on the same bar. Model event decisions and signal rules remain unchanged. These notes do not establish the actual price sequence. The draft remains uncompiled and unreviewed in TradingView.

### Reconstruct consolidated FVG dashboard patch

This consolidated patch supersedes the earlier FVG dashboard reconstruction patches. In a fresh workspace with the exact repository source blob `0e97c398a4d33ce88e453f4d4fbd02f962cd8d80`, create `outputs/qss_fvg_dashboard_draft.pine` as a copy of `qss_fvg.pine`. From the workspace root, apply the following patch with `patch -p1`. Keep the repository's original source unchanged. The updated README is recorded above.

<!-- QSS-HISTORY-BLOCK v1 sha256=363ceff987b9372138de8dc9fd560b57802f3d13a383a827be1d496ad8646c5c -->
<details>
<summary>Archived diff block · 32589 bytes</summary>

```text
H4sIAAAAAAAA/+0923LbRpbv/opeZmtChhAlSpbkSxhbtmRbtbKkFRnP1jopGCJAEmUQYACQsuy4
aj5iq/Z9f2Lfd/9kvmTPpRto3HgTNZtkRpXIFNB9+tz63PrCDx8+2O5g8GBra0tY28E0nkzjaPuX
KDIHs6FpW9HoOrBC27RDaxC3Jq7vPGg2m+J6uabPn4uttrEvmvjr+fMHYnv7+cwJIzfwOwcPtlzf
dvtWHIT12r92u+LVu9fibTB2/Hg6Fu9f7lribe/VzzVDRKMgjGM39pyOaghPA4DkWbedOJw6hhhb
n0wPxozMfjD1487+zg4/vA4+FR961rXjaU8bD5olyCAK74/daALDiGMkqwwberFxfAQyS3SW/qHm
KMWjljg9v/yx1yXuP9w3DkQTfh8S/xEj0/kUO75tXlthJIToCNcHSbZcP663dw1R611ud8/EGbQU
J9RSvICWQODY9WeW12GU8dMBfByGwXTSGYYTc/rJEHEQeLE76dTeBDdiYIUiHjkiioPJdmyFQycW
oBw3rj+MBCMBHahJ6A5HcUsoXge+d/tUuNA8cCLhB7FqbvkiCG0nhN+iP7L8oQOtIgHIuLYb37Zq
wDiQz40ZT9rEfkE/isZrQK/O8ql1oZnoXbbFlTNwQsfvO0xz/TiIY8du1Cppw54RYjBybUAP8Uc4
YQJHEgmC8OGtG4lEt6ghPJi50dTyJJ0IYBzYjvdtBJx1fSAWSIdWvcvdlKJkgi2gKJhsXSE3xbHq
8Gw+KYoSwsP5BALwrRhmKDDbBsFEH7ecKHbHVuyIieU7Xkv0kKZENFIOkTv0LY/40re8/tQjIBES
0NSMgxNbrqcREMUhsKpeez0FFGzAtJbgLY6pMU6tCcHqvNeavZp6nmBwtZ8rCeT2xEGWVH8agpBi
UEokCEn0QbdEPwAR4SAtoQEWlm1zN5TgzLVRaEwokO30P0YEIXbCcZTVXpLbulP4RUt0e0fnx0dX
x+LizdlL8SfxpveKzNHJ+evT8xOa2gcHOLUPDo32Ds1t/EF1EObMHCJxHRKPOY0cM5yJZwLVRDwR
dXgffIS/6/DYdAYD8UNH4Md4FDbwPfUa9M1Z4DUaDHfgBRY8vB5aEwALlsMEhjifsOcuQvJAjbZA
i4aj97s/I5Cd1k6mZzSnJ3SRnVXPJvYEZvRGTkS8dyYw+1Fskuukpq7P5sUaw69gGsLMS8QYCSDb
FmBVg5sWw2PeXIN0gT0TZEEBHxQmE4ksAXtnWnEovhP4TwaIA/3mAokWA8H+MJHAKtyWwdEFikiX
D1SvQrfBr/teEDnv2z+LH2ASOT584hdSRzKDAFFVg1SQkx/k+zmDSEX4HMMYTNAzgWqDCklD05+o
C0+EbzVIxQ8PjMei+agNv5WGK01UEkBkOmA241ELvBJjaqASNcQ2szzHRyDBtj3HtF3sWORPniUV
7RNSH2xh+/dgIfG5wYPIT9CdP32O5b/X/K/l9+WHWLbgqcifcX7SJzWaoelt0kNngdYmRVdrlnn4
M2vh7wllIzNxc8DUA8DHBw1SnyehM9OQ28VP2TlHvBAPtt6P4oEZGwL/wWHkJ4DPnz7Ld5+v+V9g
hfwQyxYh2Er+BB8AMn8mXqRgFeUp+NyTLC+0ZunDn0EHQ+eXKbjkVuSAM4Oopx7Fthndjg3pmsx4
YIiBib0hMq9jdC6nrSHgl+k5viEQT/qAqKPpd6KR/MMLgo/XVv8jBIPsO5C2AbhDJsg26UHkAcID
CHnIEBgCe1kjx7I7YEHGDkR7reSRGfgQBfyO2JyDpkbSVE4hhCqXfEaV4z/wUwbJrOb9jsUIUY07
EGg7BiF4XsgbTKAA/G5UTx9OnNAN7Aa6jNKWCYUyvggh74F2LScMMQF7ObLCOO0pxtMoBl+ODsLB
nMKSnp8jsXQEiBgH1tSLn4j9McalAOTGjUeiPZJtMSyjpLRNeVF7d8doPyTfMgMPxL4lDi0b2AWB
rzmB3AKiKKviNfse9ZojWeFZUWw6MwxWOqJ2fnF+UnvQhFjmJI2sIw4RZXgzcB0Pokwf+oQYd0Iw
iXmIxTmBIFAQwuAQkKMx/An4OxPp5vGb+fHpPcRxDuEQAOrWcAjxUB/csocRFbDSwsBYqiSgKLsn
PU3MXDBJRBDaewjE4F8TM8hcCyAyEwJDZtWHbC2SCQ6IMHT6yJdfIIx2B7cITooQowVMRZJUSIwI
UxvSuzztSINrW4hhNQPSRhoXiuOWMEKowfCJiXPAhu47uecD1/NKX0DiF9FjVLPdhxSj7+4/Nh4l
EYz+Q2EG2AqIuGbQy+rH7swxI8zGOh3RxgAZrYInvu8gedN+bMKEBcM4CigHxpcjnGXQH3Jec/KJ
IvjkcVUfApj2qUAsDqYQb9uLEPPcsRsXhk6eFoGD/ZA0cyRS8l4OXf4ef0r09AlI+cSPw9st6k1K
BXrQdzzORfXsIOhTImiDpsJ/jpwYpLKQWIxJCWXnCCzPIAghN55Z3hQggfpQzYKbtmpFAokIn6oS
oII2+gjEDhOwYmMYwdFJLoVG8pAjzpVIHyLZgkD6EK6m8iDN3D8kzTzclZUhjfc5zLMISXdrqkJO
/aPjJJ7NSLOHnNjBG0LO5iLHFSMyoi01KyhQdKRuMI1E5MTTiY5bju+a3cV+p+fvjs5Oj496J8e5
hpz5P6Gpq//oHH2SzOBHO8SnxwdG+7AwhdkjeNgtnuyCVCafyDKIZgbadxAVW+MJsNOGz9DSDEP0
owUBYyqLlMOEXTzp8JWXn3P8MMvbLGhZiKsGn0ICTBP46aD4tGQAB2ceyB7hSadQMgKCCjQVBfD8
KFXQEtg8EQG4GVKtaQFv0LCByQPoS5jIQuO8bcygA9NDFxKamBxniyZrnqkyqDpKcKj0J6UDYQ55
aapYsc8myilmkB6SisVRUmHlV5PQ7cPfGFpiJdKNxNT/CJPYBzOVQUxZHY2a1TBn2hH5NZBFs0vl
RoIkje8iDNfh71qcRZPGuNJkxkSf4KQlT6SGGkioK5DD84T8Cyhu7dKKItBkcYbaL+oYMo3HWOyy
GzUatDCvUreWTIg1eGIpk5t1kR5YUG8Ok44GMVbfoS91pWqcoYVtQ6BFVUwhUsZxmSmgmEFIJfqs
3dOjqSZM5OzbnILmqVzBG6Ex39ujqH/vIO/0lGwox7PCyLyxXPLzYB/QKNFSCdWKg1h5YQ4Nf1PO
UQKZ7xhP/u3y9OpuTnHvkJzi3uNHubCWPY0HFM9zMBzNesVg1cuGixyDgrecD476YjMNHg0hn4Gn
TbiJ+sToUd2eYeeYXT5zuovMNJWhN2arRQHjjWgazTboGMEkpdlGa4TtNi0SPlR1Vu4D6dweTPhw
DKnpDabQuP7AigaGAhTGt3GRBhcotJopcABnBsiL1hE4W5YFB8VQWTaus9KBLHca6HzTv9vUgBdU
J6mtvHIguQROXfJ8qDWkcwYeARtAM4ZcWAZYyd+OFabyLcsfn3CJorIR5Y/QSBH2LIPnswQrm6Sr
DAfxqQbqWDuiDFJyrkYaWsoUBNX96E4mnJSkJpVWA6FBjZVbH1q1vxm5nqPGABwihQdhkG/FYMm1
YVOeVzW11APMVKSSlOZxtpHV0wS3dXWVtPHwIWrj/k5mYUv9gKkEzExagy9PqXLm7ujqrei+ubjq
1dAOYOZZnN//xPWLpHdaXckoR66yAu+KsB401130O26Jy7OLXlf8SVxedE97pxfnonv676fnr8XL
I5xiq4ElVj7CukNzf/dA2mmU3dR3qapF09O36mgNzIkT0guemZlHEKzD9AStp5LX9dQGw2dOI1ts
i1zXJ1QKC8HUQfSSjCOHSYYmWLReA9lTEKYvCGBsRrEzaUCalH5muGoRGrJZKxpRAU6Drg/aSFx1
kbxnOfy+yxFLY21F7mdwNLK6lwcO8+5H35pZrmddew7NyizM73GnBFjZGJu+wBVIcR0GHyFugufu
eDquUdYTtuJArn5n+hui9k3rm2/AVDRFTTDIuqK+UWs82EoYkOJYwh3C9K9/+Y/lMJSoPeWYTiEc
Tj0nIiPyzzVAJ4N0yZBZ1GXZpA8dItwFsIirXXgP9K7I2n7gD9zhFIOnVdirfiSuGpQSjjfvg+Pl
iG+A0eC/B2ZSFOe9RXVZHMWSu+j8IE09JjEDLMqLijo9VejRlOzvPDZ2d8GWPDwwdvfkXq6VzBwt
G2AgjV6i5UZoTTmHzOxu4eVULKnGqAP4G5HDzy2IQ+qTIOJ9GhBGmbRtyBC7hsCdS9e0Nci8ce14
1GnL2GBlSIW9Khh5yG0nILz2LgipvV8xmuQyrb9cWxH4hPgTxq7ZBRm0gLlFIlSLN4ADJlcD8jRi
V1y9uziDdMPCYIdn4Uu5ewXfGJxTZWYMGsvaGfbW+9ZUSCfRQxFMFWq1WuYd7oYpf+Pi2ljoRFMv
aXAeyOhBRjdqHHeQWQbp4KayXXF2cf66hiFEyTvporeScCI3GLryt1rkDZRhsVTLsct65PAT//Pf
zFqOgCQMPaKXFKt8MIcobouroAFeLUMCZRGbxB2ziflIvzo9O2vOwVy9Xwb9V5ynq8qPDFUp88EA
9S4EDUpBY2meIM+jMMlo57NeT5GTkj7WJtbEO5oDcB66mcr0EihrJe/NoV0NVGjJHNimKXiQsRtF
WH+49gLcfNVJ1pNJXLkl5ST4SpfpixBpX5Zcrg48uwJyCiH5k959r692s3vae2wcgnc6PCwuZ4Cv
zm8NoHRTPdc2COSy5cQWIj//LDM74BWwKpgOR+zBKb1Dn13ic5NVbnbTWEWKA7WOxBsucWMVEseM
0TN/VJ9UPzRDLHlIgZq0xMjvhHWYk6L1DwaDmtrPp7ESnE9eZKqH5kqeCpYJuZ38S05j+XEhXEk3
amgxyv/+53ahYWbLQqYtAU0AYX1Ha4vYTqyIMbtWwSvkr7lS/fLcekdN0ARRcXMVtsmuGm9a4hXD
kTpN842RLWssn9GGTcvzcJuq7EE8zkUSqEa/JYaLEoZPJzSd2BwBt/OTD6Frm1l06IWJimW8HWzh
BzhT8hiUjm8HN34JBvqGwUUY6G1XwSBjMCgMW8owyE2tkDmIHydkEUplnN3cpMmvKOnMZiE9VTjq
XcHEhY9ZKcGrxlMxDB3HF7wLSpUyE8XI750EltzK3NAPGHpLHAPv5xCQ2Yt1RwLyYmYSOJsqJyC3
mbOUAGxdsBj4psZ+5vCRsb8nmgftA6P9MC1PqcAaM1xKE2WAXEzmclWULHGQkNHSj+AGYgJmREXW
ypuVFTwy/q4i8cy5kgymoK7ZB4DMTz7l427Em6h5LShNWbMVjfxi153Bp3Dn+cMlRiEBqMIDPHma
FpJ4JRLrPyT2bI7PMl+ZqPxwP/knKwxXQufCQeugDb9MqQYZoEaZIRYtULt/8n/sHiNT5ZEr3fFQ
GEPI3gKrB0GLz0X0b5lHOEjCKGG7EfaxWzRZpOSSt7RukQLGnXxeUot2VX0Zd95tLUdQASWszwIp
Nb2uV0VyFU2SDygHCMGQMVYseiHlx+9c5+bbCDJ/17sVCIsJlZPynRO6g1ul8JMAqyYYweEhryme
MvFcB7dkUuE05pKZrjocghbxXV25cuLMMX6eRFuiWyHRFAuVrgCyCgQRS7RSxFx8TN5xdUKOIPwi
nAHiNe6AS5mao2pFxLN7Nwnp3HbO9RCeq/G4xTSYxrikTiWlmVy5UVMecI5xjT2P85po9IOpx9Pg
2kmOWsFYgzAYZ484OTFmLIky/p5m3pIYw7AvU6eBywXFyEMtJJQXfmlJl51Nsat0naU9W+KKHS1F
Isz9z04Y4HowIeL6/dDB06xRS9kQlA7bkW8jqjMbGdWn4geKmG2IeIkFXXoKcU6EAY06bMdLuOgx
2Kj2Aw9UnXKFoUxwMqkLvaeqJ38Cbhlib7+hIt7yqD/fi+JDQ+xTP3507Vn9j8qyJwmXlmdl0NAX
Tijc5cUGZIttxZYYOFhkpWXOxfmNmEVid2eLtsSAfllDh0I9LbGrgyfzAWRUlGwhFVJQuYT6VE8G
VWJZwmRtMI0fy2aPc6SSfxXQlgJ6uymhZUvWqdTUUqgMNhWJqbVSTTHJKaTOytgkRjlbCSoDUpJW
qzo3h+JoxqWIYdaw6yhPs1uZKvkSvSe42z5Ou6fIp6hKDkmzimcpO2UJOJ8EkZYiUacCGCraM5Di
GkAZWD5UkoeLdOoVmXLxKE5QwJnij4ZvVjIr5GkSGiMzsTLRTHYxI+vF1ODNDtrmS7U/CUdKCG+W
rn5ggXLEKyBy2YKOcBKh+E55NXrYKJLLI3bB7fZjWZGbZ0U0OwLAl7USuW6rV01omS878/joKqeb
yaLM3GqjPOyK9cRWdrIWTxpp+lcYJ1/WRMSd4jicSEdlM1vWUOPMknux2pp/mSm55idI5rxlReWB
99ZUZPXoj4nrAwiMaosY0E2YSdsaNdUBlkC4R8Wbujy6VruFn623b7dsW7x582Q8xvsgZMyD7T4H
vtNIq3S5N/NQYfVdsfyTRDHbxS7FCkqmhqJrr34mGvhHIch81Z1Hw8o1oE1RoR3KvjsVbwtFpFTJ
MjUfOvyvpi3eGtIRe1uyG2DzlFdiO8oZgdmVRvUpUdBRh6LGwYyixaeijU8deZBlC1OIp3RvRCe9
YsLAuyHo3LPrtyAG1i5cQAOZ3Z1n0BkyXE5747gfITw9ikYuH4/TQkheGMedwHX4aIgd+i+5C+Wv
f/kv3AAI+n49pCiigycCnRBiIQN48Ck2+SlHGDcjFzPcUsBtApzOjT6Ew65NIsVB+Nheed20eMCQ
1Uae5lqq2IpjsDsKIGpxwFT68UpE6bablvbUABzzWvWSXYaYIpXuKyx92mSPx6cgFximksE2Y6aK
5wEz9CV75BLStJ1x+QecqC1NTgJ7o5QMaQ+Hmd3goJxnuhU1X7hZfu0wEwjlR1O+tsKjyztFsp5W
97aZhdFcclGyCrsYGRm558stuDF5lgnqZYCNm4CzUXIlesut266AYVoixkPTtN5OBxVaImEpvlQ3
uZQxtbRgJLcIls1XKueVHTflnVJl7/mkaWfRNt7FhB8p1HF7bjQPmMYAiySUp76K7HpxqS23KKYk
l4u+eKf2ohW1pHM2Ossv0c6dJBbHo5ovxZPf4CgdR22lRxdPB3NAJfp0fqVQfS0W2soGRa3n3RG6
zsBQcbJIzxHCQobn1C05xJTujS7klXyWhxQat0DUxAvekIFbYgz5WsjXVugUg6TkCJsh2Ja2QA7o
WNMSV2kfOuBW2idXv17hzNIKAubzD3HAm5m0A1RybhfLceqWF7yCTB3L2Sqc2mkw2VIe1Ch0KFLi
dReN3cXJkT3ds5TiMNI4V+UR3lKzlHg/IJhOlPGRLmpBC/+gQnxuZAGWq02h5CS0xVezCEza4fEN
Roc0iWidJplBVaNnR65iBVsnF88fxP2ROilddsSxJc4DeZcbco6PUMyNRiFurP0ZDQCAH1kTPoL2
TAtIaY6tFY+2DW1P5CoAVfgwb9NoyrX7CLErgf8hwuw5qvBSv8htJS2Yx7K7aUIFurtKc2Hq08TQ
0NUqsuthDMBzs3FTwAHzPUPafpLxBrHeM7SQW9s2z6NtloiHfMh64zQ8rKCBBluBBAhn5xOwj7dy
ktWMRD29ZnKb7Gljk8q0X0ES2+xViIody5tP1QFQdYWneLaz2w02Sc9Bnh5wOtm9DZXbFVCQ+mrj
sljdOujM55N+aMjtYYUbaTZJPIySq08sCzxyvZkTzqfhEdDwltw9XvazSbwRMhcLlJTUhUlHnhPG
ePUo5TB8GJRiCAj5N0nbYyUfTqhlkXCTNMIIhcrjJiloY2Ch7S3dJO4IW666pFB5WXRNd95W/AZx
0yGUYMMYw/+ZQtZarM6GwP8I5lYgrDqqx9joPHMD76qCrwrqAfI9REQbyELuJf6s5vCdYrgq5iZA
N8vdu2vDglB5TY2o5u5dgssq5iqYm4wh7zOSX1cTqrm62Yi3is8wyn0Etveab6yhFtVsxhC8q29R
3BRnDySqCHfDJuJvmgytqx7VLD/cUNZTxflD4/7Sljury8JUbX2Vqeb4I2NxgCNXvCgWry0f1FYJ
4dGGA+RNKc2CbPFOilMtAMymerhLQvxJ1vzpQNumNP6xke7B2KCduUe1WZD8rqw6c2rmmJJw1rwp
dhPIt04UWcM0L/eFhYOkN+Rxbq6+rmX57HwJwWxInRZk5+uq1BxZYOpwMnNt8lcc5a9ctaiUCgJ/
Q7v+3D59SclYbgiSXzJz6frO9uVtPIInEwtv4uMlbFzH4xN0uBFghvvUXVyI2XgxYj0tXFSHuHdN
FIsrF3eV6aLKxW9Xrrt/kzomDnOPhcz23r1X+3CI+y33PbzvCtrDu1bQ1r0X7VVLvDi62np5cf7q
9OrtybE4Oju56nXXuQ/tYG/PaD8WzcP9R+oSIzIWSbGhrl8vB8Twl7zRN9FRpZsv5OAb/brYBr8V
jQ1QJ/OtcW8vjk/ORPek9+OlOCKs6XoV3MTz5YvziU/xfP365MsXruV9/SrqX77g8d9wZnlfv+Kl
UyW44Y4Q0wtAvriJTP5dgSygiNe1iPo5GMEXdOioMRddQBLvgoEOFz3x4uriX06uGndF+Mb18b7o
ElbSZT6cx+H3fNGm/fncfHt0ei56R1evT3ri+KR38rIHGK+C31YRP7r8LfLKRI15znKIdXsXl+th
1LxPjJZGpCVeasew1Jev0e4VNiZWFE3Hk+Tr3ETyZRD83iQq1BctlH2BBG61xNU3PszxK9eSS+5O
zByRoRW5HOzSL58ohV7SEm0QbmbiOY7TiMMpGkL7CsrC3MWrkyTc0hI8vsiX2elFvesOuZvKG+ia
AoDFW6eKZxXlHejlG7l+Fd2S+1bm7Pz6lbaJF3rwxbiVY2CGqZ9jN5hDrUHo/GIGEOjQdYl4bSc5
TOk4/sHFTBft2H+en7JF9lw53dagjnzCrPWmNh24b1bNhmZx9i0UlNAnAPmNJWcAe6+/G+Hd1xT4
O2Pjb3sOJMFU9RxQIRGZLi0uEhdXxxgdzZHk85KzTDjg/5NE1lfgPw4PNqAuC2ym4hXP8981s+6u
MH8AJqypMVusMTL5kbmaDOzlX/LayDnu9+TdyXnvCaGqXSDZTCLcUv79SiUvSxlU6lNbLErAt74c
wulZXi2Mzj/jWaKfvSJETCwO4NHGqpGeZS5vr4jhl2GYNtw6DFtL7B8+fPg/fwjnrU1/AAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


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

<!-- QSS-HISTORY-BLOCK v1 sha256=515d620d700d0360c78c1bc5c09a6fc97da653a7c1d42196cf72f8248be21aa7 -->
<details>
<summary>Archived diff block · 9927 bytes</summary>

```text
H4sIAAAAAAAA/9Va23LbOBJ991f08mWl0iWWLNuJK87E6ziXKjvx2q552ioaIiEJJYpgQMiXedpv
2Z/Y9/2U+ZLpboAUqYtjJ87sLsuxSVwb3adPN4BcX1/HajTa6nQ6IF7ouc3mNn/xNc/D0c04jEU+
GWph4jA2YmS7mUrlVqvVguHjmr59C53edq+9By3603sFb99uwYsXQNMdd+Hy6ujqBM6Ojj9++nwC
jU/vTk+g8wbOTz6/+/T5A71+wfcmdzl89LMFWy3s8E7lWSLuOzpN7sHISJu4C0eQylv/BSqHmYgl
3E5kCgJyaecZyDTOQRuqNBIHiGTc3WrZ+0zCmY5lciEjqTK71QJ8VGohmghjQ6tmclGWq9h/5dao
dAyorkgXLUaJFhZw7DSVcShTa+6rFTOaZl1FbnUWJvJGJtVSK8xY2mq5nzOWVigs2mrdCFMTHhKR
29D4j0NIBbYCasXCW2Ellm7D8oNa3T4kK7Whd+it1Ib+IVlp0V9EVt3IkHRAo1QqzAyXNcQvnpLQ
0e+9avd60Orv9Nu9HYZH8Qy1TmCkElJFqm+xz0gkuVxqoNIbkagYJd7Qyiv7LqSh/FqLOq+oSKSR
TFAfItepHyUIEEblIGoEbI2QbINQhOBc5DmuEk7VTFlooGL1bIbYkXEzWPTzfWsaOYRevYFvlNs4
1PD6kJYU5kmY3REMXekbV2ozLF3t7FBX18PBIVgzl4u1Vp/VBWPz4GoiqSZOJOhMIjQBFYciDOW9
TvHDd0uEVToFxls3WJVGovpr60lIRRsFr1i4kHltu8KC2IhHdvBB2LxC9Az2CUVV9GzoulmWqtjJ
WjNM/nQzYE00ketVD7fKTpBWsNIThoPosklkzRtKOUd1ZC3h7fX/Ld7e/Fy8DXYomPX3ttv7zwe3
yVorJH+6FX4UbqtQw4CxOwMkx0SoGRzrdKTMDBofzq/gMpMRHDUPVjqcG3mj9DwHChRRonOSaGSl
obBN4xBly3gsKT9AGbCCouBEcY+/5hS/0hgzEUYV6VilzLxDLHZW3B2wFff7j7Ois/9aE/5Us6Ty
zrpF3IqcUghehsUakST6FvXiNQJGpKiPhe9QGwxu88jOjUg4cXgcL6D+jycympLaMmFQvXB5SgNf
ncPQ6CnKMpQjbST6kclR7XoeTdrUoPKNIVgleSHc6iQcuDMjQ9QThtrl6Ai/QKN0ALcK8gxU0wTn
WUvGTThwfbh4U5+6RzUdFvYw8RggGF5ifroZDagOXpqM19fTkwk7QftZGRIYOc8hS56Qm3ScYhCB
dd+K0FqK3tC+UTQ3Bo2KxTotnLJbeg+nHq5zXhhBIs7mOBJ6BJnca3wdSz4TLI/WUgOiU6UsQcEk
jEcvZAHSQlidPkTjD6qZkePHQ01txk4Eb0ryLcERwetF4UY7l8NvtrRvEnJC+3AY2UwSPN1TLELP
equcGxXJQnNsB+bmNgzntmqWWMWAAHWsinyIfq6d3ayhjRCpsbuc+C7JWJettpFAUaq7jC5utRq0
L2pXzdSG4NhBCEX1CCkiChFu0C5t1MZkffFvdektaKzxOcrOA8QB/jqA4B9pgO1Wmy3ZfxSyTmjz
eovelDemUmYhtrWa9SgMklUsl2Ejb0J5lymzCQXI3TEOh1u5uE4KWRHk3KazouOAaWln+xWFqJ2d
3oYQ9RDZMM2IYvK1HitR62tcFjfIHGkp6HBXigV5m9uxkWCMdsz5G3d0RtC8jDXkc6WNsiv5J+kw
dEkXtFb2PpQBiZkk+ZGvV3H/Xfg6q8CJdUHxr06rNZT5UE9FNEjxYrN++9vI+QH0lOrBzjlqdVU9
HmNUj3KVGGOEYA5KCHm5swEhqFry9VQ0cCFhMkw2UF4ihphYIw7Du/uiaRvuCLNoePyukWVB0xM7
ImXk4a1QHH8w7pI+qYx1TnPXePIZiOPE+9pTaMMluJR5jufUN1fjVCQdAm4hOnfkKOYz4G7wv0UP
fhBHDQN3oDbo7y4ZnnwpQaEs658sh+9LE65njUvyD+o0E0QKfKBU4wjy0SWiuCopIdLz1OY+58RE
k6syDkm5/DqXyD50mjZPp0jatdhfSvwM2DhbyCKdx9cgQRjhl9z9ccB+hH9/p+kf9usNPj3os08P
BsumpYdDdGhUPg0zVPcBH2VtaiGsWW5RJlgeGM+t8gp2/vuaxw4b9I41xOx1vQ/2WO8rG0JWC+Ge
YzNLSx2xhDjNJZt8WOpSz+DCnxizMxT0wj7MycgR54v+pDngvNTZzG1zF06JQ11OVZa53cAi+so7
9G5sELiUtjp10f52otBJi9NsIjUvB0uw3MoNy4GSmjr7Bk2vUkRLsVRihwYaAm0/DodzbI+bqvJb
1ozHxxqFbM+As1KrT+J9d9T/dY6J1eie7cDMX57qr9roR2i/snrcM+PMxfl3TWe/oK0OoNNj1O0i
6vahtbtfRPCn3nKQoinekq67KifdunRnom8XFzJbHZKKzuCtGKLR8TeKxe+s8UznvAPt0u2CUeOJ
bQMmPpULHb5H4Lz6wxwXFVN23UMPgt4uKkGbWBp0q9hODntNZ+5nn22HZttbnY017o/xzY1O0Hty
9CF7R9caXJBoPaWdTp+8lbIWiq0h1egp+c1HlIEy3hFjE/pw8euXU0oEKDLn7DTHtC9Hq1JN2yW6
GM3EDcpJ62JHDk6pd7VvuY/y4pGZ5oVogYvle7v7RDx7Lwft3kvGQK0Le4uDre+H2dwSJ5HDNHEh
a6lqbWkLAvjPv+GY7q34kM2fvtJGCSfuoo/NhLvRWjcZutY9Pp2zs04cw8ePB7MZOmF+P1PpSHep
xW+YZzd5Gh5yqaa2wkoQqK2Py2tLK1sWq1oUtGib9/jllGP/8Eqqt22e1Ar7ftbAt0FMkwXjFJs9
SLSgOs8kmBK1PG/6jL1Kk82V+ypiFj9PtWG3egoSnOqC8ifa2GAxSFVQOtwsBvOwoIXWRvVXl0/V
ctF9cT36POpeXgIGeZTr3F2m+r1oIZTVTmN1iWoXr5ifsORdnMuqaFrR9npzdGvXs816eFsWjBR6
Vj0u/4ZotbEfEG29EjiNf3iCxRXyyugFAM4qe4CHB6vePD8gLB+BfVNN6DC1uF6zQ21aHyH+wiz6
DZWsoNlfilfdacxhJqTT9gU7FzOXicx2Lb9BUPAOGIN6OBYZ5dtNcvWiHBOispyZfn+bmX4fY/7L
WorpQiMd0DTwtQ09/NluAwUoFAYj3jjSiTaHHNzGmD6TmK6If3cxlbOyuXlAHKyHg7oAZd31CdFm
sBjbDTREkpp+xwQ9N0GNyh87dq6SG2kqYFknfb+Q3jGqy56fKP3GCXpuggp0nir7AuQP2QB/gr9f
XsL7Xz/A7//8Fxz3RWUNE8wZMK/5LgP3ePAFW0ZTaVTM7kwTMQGzJ4+YhkeGDtz41KdRfncz7KNj
RwIvilR5faciIRk1yzn4jNVodFyJ6XFqn7Qwdo8Bn3fuv9p+hHvs4Gr13ES4b+Lzye822ibADX62
uwx+prvs/mx32f0xd3nyRsf/h7H3Xfjb0UXn+Mvn958uzk7ewdHpycXV5db19fUf66H3d8cmAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=159b11e5f5dd11cc43159b15bab71903129e3173148bf62f5a2e703f5a6c1bf6 -->
<details>
<summary>Archived python block · 8508 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=0bc61207a6e1e90e03d21c96ae5792857961ea55a6d6809a7362cfe2b57354eb -->
<details>
<summary>Archived diff block · 4544 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=76c4e224034d4f3ec8701adffe8df63011dcc7306fe2d5625849ae5435170c56 -->
<details>
<summary>Archived python block · 11590 bytes</summary>

```text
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
LQAA
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=c53608ef3f3606d3b887e693751545f3de5b1767da00690ddb4da8a95f9d2fb1 -->
<details>
<summary>Archived diff block · 10704 bytes</summary>

```text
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
7on/4eHhv0TUREnQKQAA
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=46485f6a4d2bba3dad7b15a3999ff1a2727a6ad186dc6c08409a169881b4b3ae -->
<details>
<summary>Archived html block · 20777 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->


## Guided no-setup reasons and selective classification · 2026-12-18

The local decision-guide draft explains the latest completed source candle in the Guided panel. It distinguishes unusable source history, a nonmatching pattern, a blocking volume gate and a skipped qualifying signal. The existing model rules are intended to remain unchanged. This is a review draft and has not been compiled, performance-tested, viewed in TradingView or evaluated with beginners. The repository indicator is unchanged.

Recreate the prior `qss_fvg_dashboard_draft.pine` using the consolidated dashboard instructions above. Save the following unified diff beside it as `qss_fvg_decision_guide_draft.patch` and apply it with `patch -o qss_fvg_decision_guide_draft.pine qss_fvg_dashboard_draft.pine qss_fvg_decision_guide_draft.patch`. Save the guide below as `README_qss_stand_aside_research.md` in the same directory.

### Decision-guide draft patch

<!-- QSS-HISTORY-BLOCK v1 sha256=4fb92f564f1197f903a48b38c4479e690c7142a5f77637ceb5a8b849ccc4eb60 -->
<details>
<summary>Archived diff block · 5946 bytes</summary>

```text
H4sIAAAAAAAA/61Y3W7bNhS+91Oc6cqGZddN0gYo5jZpiw0DhqJr0vZiGxRaoi0ilKiKlJPsas+y
l9j9HmVPsnNI/VmRf5JFCOqKPDw/3znnI6mrq6tILJeDyWQC37QOlutVEDEdLxTLoyDK2dJMM5Hy
wXg8bgR4KLRQabAqRMTbUmdnMHnuv4Ax/XN2NoBnz87WPCfh+cvBRKSRCJlR+dD75eICfvjyI7w7
YvDre6Ezye7gPWn63fNBxyo3RhjJ51bSTuC4QmUoODd5wX1I2G0g0awOQlWkZv5iNnODC3V7f1Cy
BZet0dFgvNWfMkD4kQLc7padfnK3gGCD+cGPFacEnk/hpw8fP19euDycPPdfYibw59TmQptcpCvI
OEadrgL8CUwsdLBgOczB86yeKhUqlXdT+MRDlUcaTMwhUdpAzkOeGvhWMCmWd6ROi1XKJLA0gljd
lJIRlxDjkOQRCDMdwBptCFwomTZBiDMiYoYHRiQcbadsMN4ioVWRh21Bq6oMpSObKkNC3gfV46BI
QSoWoUMYM6b8zmu8opGA5QlOzmHWGV8KKcsJgvXk9IhgPTk9LmGlZ6GUBHSElKDkED0Bk6O1IJRK
8wbokQVqONSGka+odAQqh+b9uRVwBZUFhCSNep84ZiXk8NElzxuNnGGxhJzdBBhjsCikJF31O2e5
E6KnD/hXc6DfwXiLUBt7lI3NMjBbNVrwUapC4c1GUG/qECJbIjdMGJscborMg1fgnVv4WTkywqFh
L4Kk6uJaZBlKY4c29cZvhQEUIG0d05X8TSwkr2ygD7ryw3rQlXJqKf1WlIVGrHkb+SpUm9JdaRg1
qOGyxjdbUKezY/9oBuPT2Qv/+KguqeqhjhOZCcytgTFWAvzzN2CBW+fQWXLP21Bv81KumkbcMCHh
O9ffu/T+lnow7lvsyuMeNVzGXHPUwrRKNURch7lYcJsPifEhV4QqySQ36KQrJMILGWFaK0QVd5By
rHXIWG5EKDJCRris2iT5NkDfJtcnWJnkOanGsjPI0LrUVhKC3ZCigBAutA1tDs2LA2BTNOW3phRE
hMZ1M5e1j/FFd+Bqf4UNWXJHoK5t1qnPUza0nTHqjjBTtnv5Aq9h1pWharGKa+H2JJZOPXnfNwTL
8DwlvtlQVfpWjyUiQtiDSOSOazZUt4VprCV836Kj0kCXjTKvnN3OGy6mXZxe8oprol5Cn+9teIxq
38odrf+A1VsooWaEhtYHk1ZL9iYbzfbmeQKtp1ulSLDeV3Qclricp6pYxdQMS2HZs9zqXJ/pqdcw
OzmBuWpXdTPZMtTqHDL1OWULDNwo4GsmCwoO6ads53of7VP0KI9tETAotLV6fvmpHQKekngnjrID
DokEKdOlHv1HqAl9rHEeEolAXkh+QBiXLW6zm9ImsaFC174J58bWKRmikFxTTWqxtl09hRoehmx4
02HLFm1XCBQaU7hWsuYLKiJ8r5p5iaxdbZs4vL+ivihZYC8KDUXK1ria8LcUD2s3hSWPSMNCqvBa
Oy8JzY0a2w7+W1qGcCH2pb6WnQOBr7Bs0AtjTs5kTGOgB3kLCx4yRK+qsHVv3PsQ76BNr3bue6Af
PKjkXMcPAR0vAOXJOeffCowPGRN3RdmqDJqk1dtaB52edJ3uJ+etrFzRsf3tmT+QjPcHfl65ThSq
dym71xrd6LeFPbzHt/B6DnR3TURqXw/fIXct7uyYDyFvBlQoNSlQeZuYOfJwFy4t/uCdkneE0Ql6
v1FHXEhbGzWDphqacs20F/Cm3B7V9q7SEUaRFMlTNr7Gw3BIR83SEO1wdMrr7y7XokpGfftL71nn
wC3GHQianaYErVSyP+C+lhuDtystbrOo22EjnMd6XW5AbZj/z/boNNgUVGV23rAy5Qjj0agwt0ct
nvZthMTdKqEzQkXUxBmsBUUY4yXC0kbJ4HVGmwtXHUB5C0DdIZeBpVtNdwB4yxFmXl473DSU0wzH
6ZKEa6dGOQ1Dka4DLYPs1qf8JMxMsbzxLnM9oszZyu1dY7Jta6ab9zmeGrxw1F8CPiKYlK2fRYIl
MaQvNEnCU8zGyHP3yeMj/xSvkycvWx8o6DF2d8N45BD/68PM/tVfvv798y/6+uX5sFiFSqp8HmMT
8TxYrHwwlGg3av+d4onY8NF25c+tcn2HgS3VlGLjOR6PCBIy5HJFwCztxrPMWcLdt7Bh/T7NcI2K
HJDPqmbqX1S2q1mOahskmOUKM8nx3paapwlsZmPz3hV5Tl/CbG21MLPvOzVPdkCGf017PkTpeLfS
e63/EN27oDhCKL7StoVXhBtmwrgFhVOykCy8flwBHfldnnkq5ej5sV92lq2fByq+urr6D0olnEI6
FwAA
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=bbab70dadb21f40341d21d350a0cd80b63c3645ea3dd19aab17d161f7b2a3d72 -->
<details>
<summary>Archived diff block · 15483 bytes</summary>

```text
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
9TFCneHp1aeOf3d391/+lDTcezwAAA==
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=3652ba3f5cb434321618b98455ce6de35d28cb19c474df36e7837a1c81ea6018 -->
<details>
<summary>Archived diff block · 4442 bytes</summary>

```text
H4sIAAAAAAAA/+1XX3PaRhB/96fY8GQPoBhi4mlmmDi2kzzETV3jNDNNMviQVnC10Cl3J2Pyxfre
T9bdPf4ISByYpjN9qIYRsNrb/7u/1c3NTaLTdK/ZbMJn5/pfTI79AQ51nqPtFyrHrJ9Ylfqo0Dnu
1ev1JVuqrfP90mGV4+QEmq1GB+p8OznZg8ePT+7QOm3y7tO9ps4THStv7H7t114Pfic5cIUenYcP
pzO1cMlq4ZyFfqo1wI2M9V77DLvh0GsiGhKaqWnX2xIbMFb3/UwNMHP92JS577YPD/bqDyl7xcbD
O4cP6Hn1bjtFwF7Cy6QkZeSnyiBWpDpRHsH5MplGcD3SDlxsdeEhMeggNx5cORhrD8aC0+MyY3Zj
EwpWJAJflzrBBEgUpGWWgWQD7jROSNRIWQQ/IgVqjBV9zK0ytB5iQzS2h8RxVo5aTxpPoc5f7bak
Zn45b3U+BG9V7uTENd576EKmnL9eEKEO+xUWTWq7XajV4DnfnkEN/vqTbnVYY6oTkcluOtZ5aiJP
RK6fgw0DMryjwM6U52qf9b/MvZ0esI63BgqL7D5M0YtGeSjC035hdYzVI6z3MYk2xQZHj4hzBq/s
EP0Gy7WQN22kqHoycG4kZbF0apDhGSXEs5mXijoiAYqXm+aUIK/jpoiFmFnE7rPMUOFVVQ4510IO
ds1CmfYHlNBLE8JZ4WqA/O6VRUFFe2q8N+NV2rUpGlBz4Q8U+s742k6yr9Bp51Ue44r4JTlosIv/
cyV79XnMqIjPtSuofZomz6YUvHGhrHYUnIn2I6nfBFNVZh5mqaX4pnpYWumkaEXUC+o+H4+W/UON
TKHXjkjKK/hcqkz7aQNYh59yXxXWpJqYND+oSJsl06Evi3Oaf2iRHHDA9bzk0ilwsaaWWiwq0GqT
wCNi6VR4RNq6mDoxfcxDSWiqF3tHMyERBgepNWPxvNOkhiipZ/FejYsMo1XV3CPXqShsHx1up1JG
nDOlpWxs6DtqjujJN7RJ7i4w9azwicSOKVd6OFqSlLcXmA8pc0RpHTGJrXzh7XudBOph1D7cytRL
Fj+X0JzIeWL1lBc3s33NRCuj+1SRT6SofSiDkzr5wpjbgYpvmdqZE8mmS5UEi1rCGhr9Ss5GQgnd
SxX9B8YyKCvEU4vqNoDFdu4oT3nOQ9GFUn7Am2r9XaFKTPmNafKWrKLmSpRNwvyI4Gw+6x0wBhQy
byKeK5vlPJ/P56tNNrcsEgC0OCTwsQIiGRJREBHKnJBPp3omvHZWUlzH24mQeb9mzUouBf5GZsIF
674S4HlQKmXN0yq4PNJJgvladcwl/qzsLZX9d2UuwkhTRU6sioaKaAHe39hrDmiA5QqHcOU+jEcq
zwCNZC9tGCQ/0k6Gmh0TLDyXiULh5K8PrU+rUmZlEcY4nyUx1YJgcI9LS/H0s8dkz9IRGqsMXRDz
FE/YAE4+k97QKiSzf7EoSL2wDEaysB88+alxTPtBp0Nf1fWAL8Jl5FCsWzNR2vd4b9q07dH3bFvV
wJc4/pah9RkdfgG8ElnmhTEVH3hTxgE0aKZ9wVxKIigWQKW1zExAewcDQSx5xH9NsZpTvhg6MIox
y/Ylvw04lM9yVZRE0wY4GMYmM7Yre9/psAG8APQDTe7RZKQ97TPNh+W3gvwQPFmU1sFltrKE+c0c
AQN2MKG+jQnLTSymwtfJfCuId7aM6R/zRbfPOmwHe7+fEjK5drFWOT9OQUs+lYYTh36heiFVYUui
LhkX+9XmPvjmTrs0jBC/xH/meZs8fz+a7uKt9HHnqfTxcfsrffzVCBw3ZLsO7x6CYLOlkFf5+JZG
UgQ9zAgk4RW/iCTolc5o5i0hLqVTFmOk9xsnbSfbg9QRocE2YXE6I7ypxIVHzq4texa28x/ftD1+
jQN5z1285vzfvf+N7l3A2L/QfYpRh1CO3jt2sfvm5uZv8Y5TBloRAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

### qss_fvg_first_use_draft.patch

<!-- QSS-HISTORY-BLOCK v1 sha256=90b1aa86512019d95f6323c6e151a3c276883de3cb9ccab6865d7c4a60611361 -->
<details>
<summary>Archived diff block · 4477 bytes</summary>

```text
H4sIAAAAAAAA/+1X3W7bNhS+91Oc6GY2bCu2GyftgKAp0qUosHZZ07QX68DQ0pFEhCY1kkriXe0h
9gR7id3vUfYkO6RkR5ljpy1yM2CGYdmH5//nO/TFxUUqsqwzHA7hF2tZdpWzFBNhhVYsr0SKLDU8
c3EpFHb6/f6KKxPGOlbZOwxHRzAcD6bQ9x9HRx3Y3T26QuO1He53hkKlIuFOm27049kZnHx4BccT
Dj+9bCzCK28RXnqFP0cDsIU2zgkn8TAIhGOia9Ip+eLQmQoHMOc3TJJ1yxJdKXc4HY1q4kzfrBMl
n6FsUXud/ia3TnyIcG63eHRycv7o/oBPGxx+9iuw+wK+iOH129Pz92ehDvtPng6eQd8/Jk9DMZYv
K9msyjI0jDtDhmAUT0bAVQpzoZgR9vL2YNockKftg0lzcKvUlWNmwtl4KeTKSUNasjeZKtlcU53p
IHqdK20QPhZCIrxInLjCqFba6wz9Y6a1BIMWuUkKVhqdESebc5cUcAjJhDNTSUprTQlmxRwzw+cY
l2iEToOdadTpP6q6cJYU3LhYWGYd/eSmyUeipTZQIE8px7OcFG+w+LxmjXPDF/Bt80Phdbf+pg1X
OXXUxHdFqJwzQuWwVFII5bYpj0Lfwt+//QGn1JC7pwtX0JSV3Ai3gBKp71UekeHo+Pzs/Q9viPN3
mHGLvn2p5gtQ2gEvS7lo0ked9lLYkpodtJKLGI59BigPmFxaUEjl9Ukhr8EVpILKLL+xQHTlbFzr
aIKw6KqSefRBgypBS5FEjRmRBcvr6e2venhNuk/in9RbrZbMjXjjIpXRW024gloqvrW1VuKdVsds
s1arpiqgueKyUWwhM3oe4p8OyWjlEPCGz0uJLZtW5IpL5rJgbH/0GdbOgghYXZkE142NhwWd3GPK
w7WfbD+7O36on4yA+pN+MonKk8Z7D1t/xUty+lf0oi/evwMSzV2xdCO+Wzm/F8wVjRox02NpZxIM
+wPmCmrbIhj34EBkLxeOpNaXM55cTpbUjAvJEqktpowYHvb1g5bVHP2xo6Lb9YpTO5pFjUI+/afc
WkIe+J6axEH3HSZ6PqfxwLQXeSdq9hRLR0OWuDqLdSyYSC7mbObhIJAnU08nPUSj8vgA9x/2+Dtv
wQtec+Ga8djg+1343mngO9hsofdOg96e3gbvnQaNid5AdqsEDWK3eO4A9s4mwH64dZ0uB+C4ydG1
1G6J0tedtu01C1NMkGYu7cN23njAqeEG6s0KnLwtRJqiWmq/A0CGUFpXHkbvASSPSAFHMeOVpPbE
K4HXK6/jcDkwmFeSGw8tKa2OuL4tQKUoRpEJTOMAse9WslUJf/3pR2RNNIL+uhvtnULY5rBeKeFr
WNKrNXK7OfxCGcD+qEeWuyvO8T2cyx2zV/PyUFFmRbpRIjeIagDTae+elWUwDUe9cI9pZbseoVCT
tvMTn95QNUyBlpeErq/8zOhLNL2QuHo0JBVVRuFmc7C3NziA/sH+E3r4i01tiJom5baYacJ+mlVH
oBEqGG6NadS6qvAZ4WOCUnbp6wBG4b26+/l1Sfc/utfN8hDU4WqTUwvjjWM1tQ74uhAOm7vKfcrH
Qbld0HBmOnYiobhESnWOgqHQ3eDrnrHVGqrT1P33WuoFqd1mdWwQWu2V3sqGZ2xfGb4osP5/KDB/
8EndDlEz218U77YuoZCj48oYjy6hg1s9spzMr9A8Du/wbyv1Vx1XWeZu3KPoJq8n5PXHgtMVSNN2
oZthy+tayUzStt2sPMzcwTjM3LNRM3PbgiGLtBdRlO5uHNutWSEJMZtYCLnx/4n9f2I/Z2IfnNnQ
/cJCQX9lUNE2ev6Yg/t1E3txcfEPUxgu230RAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=581885dffeb7a979d44a6400242e4d0936789f2e0ed24b4e09418fafd9becc0d -->
<details>
<summary>Archived diff block · 26687 bytes</summary>

```text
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
OjDXLH0uCmpMPy8t379//39J1Aa/P2gAAA==
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

### qss_fvg_execution_reference_strategy.patch

<!-- QSS-HISTORY-BLOCK v1 sha256=b4aa24a63b6e9ed79cdeb9c2c333dec3512809ad0e1f6a805271a714ed4e8134 -->
<details>
<summary>Archived diff block · 5608 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

### qss_execution_reference.py

<!-- QSS-HISTORY-BLOCK v1 sha256=ca1620c7c0f555e9b545be5a76e7b763af75b476b04aa326bf625e33f94a2447 -->
<details>
<summary>Archived python block · 4553 bytes</summary>

```text
H4sIAAAAAAAA/6VXS2/jNhC+61cQPkmF7TZXww76QIsWWOxum6A9LAKZliibiESqJJU4i/74zgxF
PWzLSbC62CLn8c03D1Lb7bZ+cQetotls9ufdHau5tfJJLEpZSfd90ZTlwnGzF459+v3DL8yIQhih
MsEqnYtyGUV/CSu4yQ4sN7xwS3Z/kNZvWsaZ4pXImQV1XTAw3VS1k1rZOVPasZ3Rj8IwcRRZQ8vL
6A/Hci0sbe+FEoY7wazcK16CkpVfBau1la2R7IDYWKatgzdtmGkUeN3x7NEJ65YYVRQVRlcs545n
JUAA47KqtXH9kpeouDuELWkLqaQTfse91FLtw94HWDe8jKI7h+A2YeHLrBYqB8HZnM00/J89RB/F
0b0qBr+wInKQj6IfO1Qx+P4q1ObeNCKJaIn9zM0qYvCg4ooVpeaO3g9yfxi+l/p5+JqV2oqw8JqT
zyVX3ouVOWgF4Ddztrh5oA2hnHkZOrBO18N3XzTDFameeCnBMaQuPRUfbZ7rVtw8Csd3pUi5S22z
qySUqQYGdlqXwO1vUB7iLexBuTala6PDxKxYlyNaVOI5LWRZtu7Zf+yjVpg+/PGxH6VLayMzcUVG
5akR3CJE68wliX8bXqa5BBDQTmkNxXcWTS6gafInEthxE5NijdmhHM3pHTZWGNl8GBPF065Q86RS
QRKBZJs+c8hnvgLO3bxl90iLvUy7mbDF7Slp0FE/eUgMI8q0KqTBJgccDCYA9LM7CMZNhSswIFDp
HlYyXpawaZu6LiU0IUp5bIvgl3FoZq5yGDOOS+VltJF7CVIU+JLMfcImd1IAShYYZNSp2BbMaVKE
tBpRCRgM+EYjCQaG1tY7J0vArjC2k2UQi3UtBGx2DwFdFTBdrKg5DSQjnqR4XgZCfAkXHiH2DI0v
ABdTyyQ4mSgx3frZDEg8u/gYLgHR37xsxK/GaBPP7tAkgvJGqgYw7gSjllnOEtJ8QnkLxRMj7Whz
TgnAweD/wUjwf2gYzD1aauT2PzblvIPhH9rwDdlKnfXxpXWvkQRiMGxIfxzGakxoEyKV/iIpPoKr
RHzGrrMdAd5YYKD1E7exsvWGVVKd0EGxJ7THj5N7gbirYOhAbGknRLmwmZGAi/vUkJkeXF8d37G4
J58tevbJ+Q9YLufC7TG8GOTNi1+tHDBKldNqB+a0glahg1TQkLd4PqNhBZ1MtgfAJyYIW3uo5+MD
dm6uofoHpPFAzXSjnD2vZ3+C6BRTABXNd7bLFMTfJSeIYbIvSsFGKyQB7qY3uWnVuqMz9Y3fi6yD
YQgwJnVksc8KmIDG9gNZS4zizZ2XIKcDp3BTEizu6Bob6VR7a2SExNsMqTRciQCEHxEAz8+V0ZkW
zp9huwy0+5TBIUsXQFAYFeKA39Mq7HRDpU+d2chosL8aTZtxIHhwj7YHUQQcXSQXozjtuVP0fceN
ccDp0xjVH3xxez2bdxDmgyzN0AzsYZEkb/bdDkh2+63evaHOP5kq/HljYGSDLs7Wr7KOfZ3O23r9
crN6SEZcTVYDPpnReHVO/cjaDOo1POSQ3Q4KA4Mj/8W4cW7OdKkFvIH10MCaDIzEk3HJFGNkqzPT
rxTVSWH1vifiuygyVYBeTdepx5hf5A0ZWm/6isQX7+t9vJ2YuM6br5qruMZm2/Nj/a6MDkPrDZDh
6zkdknae0rd0SH+hmWjQ1tOYiG/wFe5IFxtyqkDOrbcfhL3xC98Jm6HlcOs6yeLgEnT51oZjOJwr
2KhTd7jLEw1zTjkeOZy2NfQ4CWvgMOlp6+K7RltISv/dtZkNVGfXeAw1N3HLud1c+kB6JxZxrKV5
A45za/2HwrTmdrv9H2feBrrJEQAA
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=1a1396c6ff504800b1aa6b9e06de289bd17baa706905fb4b83c86bb2805b424d -->
<details>
<summary>Archived python block · 11800 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=a3e27486aefbbf2f1605ef7f7f20d5d6269f2adcd079a41606316089b69c70a2 -->
<details>
<summary>Archived html block · 20675 bytes</summary>

```text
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
H374X6mKUrzDUAAA
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=065371f432bc97a68d0c5eb3a876d5a5d9e05e6ebd41ce37ec898b17461160f7 -->
<details>
<summary>Archived html block · 9249 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=5359365dc7d307ccba8841caa14bd35b89c4a48ce91b856f7f093dd511c287ba -->
<details>
<summary>Archived pine block · 27138 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=80d58d9e39e8be130ce01b40baf35d03ad40f613e3d935bc87efcdfb35258c10 -->
<details>
<summary>Archived pine block · 27554 bytes</summary>

```text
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
QIRQuO2M1bEq+EIL+M2bN/8PGszt0aJrAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

### qss_zone_guide_reading_practice.html

<!-- QSS-HISTORY-BLOCK v1 sha256=15e9962994acef01ed10f5d41e431f03292ad22fcf67545bf494825ed1248fe5 -->
<details>
<summary>Archived html block · 11220 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

## QSS C2a source receipt and FVG tutorial review · 2026-12-18

Reviewed public automatic captions for JonyTrading's FVG indicator tutorial and TradeSmart's FVG strategy tutorial. The former explains source intervals and historical fill displays. The latter separates trigger, reset, stop, target and costs. The creators' examples and claimed returns were not independently verified. The detailed report maps the lessons to QSS.

A local C2a display draft distinguishes the latest completed source close, the source of an active setup and the last modeled event. It shows the latest and preceding relative-volume ratios, the selected ratio, the configured average length and the gate result. Guided and Detail views explain model state and estimated risk. Signal rules are intended to remain unchanged. The original trading files remain untouched. The exact C2a draft is uncompiled and unrendered, and no parity or performance tests were run.

The C2a Pine blob is `f14b1862a259c05d0df9d7f3eb367dbafaf02e50` and SHA-256 is `3a74ba97124d48fad673755bbfa0d5bb8223d890479451327ceed4b35a4a2036`. The fictional practice lesson covers older events, latest volume, missing data and an active waiting setup.

The user authorized the separate zone-learning draft for an unsaved chart inspection. TradingView opened the saved QSS layout with automatic saving enabled. No draft was pasted or chart changed. Permission to temporarily disable automatic saving and restore it after inspection is pending.

### qss_fvg_source_receipt_draft.pine

<!-- QSS-HISTORY-BLOCK v1 sha256=d41c624bd8765e286a073ddd4812d2d1242651300abb334a8c8762d9e1c2f703 -->
<details>
<summary>Archived pine block · 39608 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=38490ff84e7b7f4b64c539d9103cfdb51ae40afb954c385d1425b7e12781c0cc -->
<details>
<summary>Archived html block · 7635 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=750acc11e465f03605db7f33430a0dc770a1083fbf69a4d89bfbf75f84ac6b38 -->
<details>
<summary>Archived diff block · 7191 bytes</summary>

```text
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
iPOrj927XuX+/v5XoenHqBccAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

### qss_zone_focused_receipt.patch

<!-- QSS-HISTORY-BLOCK v1 sha256=5cfc9e12f503c664445d2e2588b19dc01d611949a01f2a162b7c9c26b9403221 -->
<details>
<summary>Archived diff block · 5337 bytes</summary>

```text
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
M213f/2LJfUoTK6urv4LXiZcG9kUAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=43fb4476d48f9cf0865074a58c0fe1b7a775536060253fe00e5b01d752e3e93c -->
<details>
<summary>Archived html block · 10736 bytes</summary>

```text
H4sIAAAAAAAA/61a627jSHb+76eoVW9AaUzRFGX5Qlka9PTObgLMZRN3dn84BrokliRuUySHRd2i
NTBvEQRInmP/Z99kniTfOVWkKFmeGSABGhZZl3P9zqWK/enTp0W5TC4efhNl03KXK0Gv44sH+hGJ
TOejlkpbNKBkhJ+lKqWYLmShVTlqrcpZ965VDadyqUatdaw2eVaULTHN0lKlWLaJo3IxitQ6nqou
v7giTuMylklXT2WiRj0iUsZlosb//Pgo5qs4UpGI1DTWcZaKvJDTEpsfrsyaiwdd7uj3i/0k23Z1
/O9xOg8nWRGpoouRl0kW7fZLWczjNPSHEzn9PC+yVRqF73p+7z7oD6dZkhXhO6Vm1zM5nEHSsHeT
b6963mAg9E6Xatldxa6Wqe5qVcSzl6WMU5DcGgXCe9/Pt0PLQq7KbJjLKCIxAtARREwMsORl0XMX
wT6JU9VdqHi+ACMvwOiemJLoKpwmcpm3g0It3cF64/bx0KlIe4FaCv8FJA7re15/gDXVEl/4okes
vFLO91azu0j5kT88bPLuaEuiyhI20rmckqyef4fBUm3LbllA11lWLMNVnqtiKrUyuzdG6lvff/GW
q1JFFYspGESzF28qi2h/ZGMZ3PVvhsYfYQ+W0FkSR+LdtT8Y3NzZiW4ho3ilw941DFkZr3d3sCrb
EEzhjFzvo1jnidyFs0Rth/SnuylkHtKf4RwPt42NAW+crMoyS12tEjUt2XxhnC7gzPLE/Wfw8Vr2
m8Ht5N4/kf2uIfoduR2cLd/9dFVoMMmzGGFQ2NEnWcSyi6mCIoM0e95bkseOO35rShj0+9F1YOmF
s2y60t014mSSKKvr6eBqCcPsjkf32aokUIb9g4qz2XR2eze0M91sNkOU04KKGXwgsTfaZ4Sfchd6
g6FVM1IzuUrKF2vtyluTJJt+HpqQ6fn+P1QuuiUPGXPp9fzt5W+6pvLAPeG+yDY1iXkRR0P600UM
Y6RUZNnVMtXhMk4RwO0eha7bmxUd0Z8VwzptQMXla7Qy9TCRuuxOF3ESWXeFPk8IXRZZOnfNcy7T
fQUHCDbcLGKwp2BTYV6oLpl1mK1VMUuyjcGvTHcbYFI1qR0FU3DTv7uWLwcGRya5DvwgohBMErit
glKiZmV4fdDkHIqC/v11cIg7ChmOxGPzDuqo6pZZzsteSsJAA7WJzDWSmH1oeq+Rfe6RfV6Q+Mto
z+lGJvE8DUnQWoabA/c3nWGxfBpcnl7CAvtTfhcPV7ZQPFzZAkaVYfxAyRwvUbwWSL5aj1pInS2u
Pf/zNzGLUW2yVCaNwoOlVAV74z8vdiKCROVCiWUWqURsZFx+CQY9LMgrepwpW+N/AVeh422Dpp6q
FFkg065QcroQm7hcgFqhFHRdFVMlpjKNEqU98TsUwEiJzUKWzM/WRaAAbLFKqC0QHqee+LiItcAe
jWqpVRppkWaCbam9h6ucKqZiASr5KGlzXQ/Gj6UsyqYYlj9UCkil8cd4SbqulRazIlsK8pooM1FQ
YSDeSpBZxV/gDS2k3e9okeUqhWcF3sE30/ScF7CnNrvKRZwKCgpRkClAPy61WIAsb0GQeOJ9Klb5
BtIKZHkoHGssQcikbBFQwEzNEDsEDCEnEJbnZ3Ghy8M8kbb2OPaUYAC1xr/PCtqnFTihKMMKTMY6
BqR7YoFnl0epDyppcCCQWkBGm3GJCJdzY7Il8rxYKqlXBe8PPN83NhArtEDYQZoymNASLVdLVhML
fa/vi2yGKVkTMFZbUzpT7Cu9yJKIxfIGvijhJ92UwKp6ZX3/NgpOA+GPFvdQgRTQFf5pXRyNWlyS
W9UW+8alLZETlYxaHxZZBiPKOoIspda4DqWAKXFDR6MGazzGjeO2bJ3EksXxem4WkfFbgtrNr7Lt
qEVd0A2MENz7LVFkaCpb8XLelAqFa7KzGz8SW+PA3yk9BXEW5ED5o5HrIwdEI3iPIrTqRx8i0Djs
tRSvaBQ/kLhWDc792FTNws6oFqGLjhM9frBZzmQPAHFaQdhGD2jaFQ+cjPHD6e2hLOgRKQaRR3YE
6Q+8EZIuXk19j/A8O/GPCJOzE99km7PjHxDclscVyXBVycN5gRQ3gpOmpUnBV1byq0rrX4NTgIRt
QhjnLGhxU+GSxw4YOx/jHw8BjQhC04KfGRIlpTQO64wCnzb0uhTs1vYm+EzK1yX6CkH+LeKJ0iZD
IwxtY5fsxERRskNTPf2sImQxZOVylXPSRmVCzhYUF8hScoYChkChTqU4xpeYkWF+dRDDEjbsSAsu
DamkhdZIHAQCLT7BNIM7WihmMSoQa2MSlSw5DZdUTmwGRGnjncyYmjsLdEPhIctZlrVMVkBDa/xo
1kDPbIKT09pKYJZRNPA8VWLuKZlYodZKJi1R9ZfjxwUS+ZEGZnXD1TOFcIZ1WwczcA9URTxsCzyg
eShVC3k/ilQ6bqaxo9w1bkqDTm0dZytNadA81eyby1KK4/F3+HuYtvQbvnobgnWB0TF+49mu0VIA
ibKue7mkM1tKIEKZTGzZISQtkOdhtBnQS97TqP/gqrmkRLKUtIUJEmfGH8rbLE4SwmqawUtiUmSf
gTtuFSqk2e6IwJ3DU0jHqKETHAhHT0/3996Ni+bOxcM1/bl7dp/w7vUw2jND9/wY8AR++W1Am7w7
fu49Pw8tVWqGlB49XYg9XR+EziOLKYulihzXFoLQ+dhottAkUGzULYANGZogd6kN4s1xKZw0doKb
//f/cNzKqTRyyyOM+tD5Bg23NQ41cohaxzVp4VQYRrwOn1iail5VjQvCKVylNWxdlXTrOfHDCu3u
LCYqzvsjk7PY5BGeI8JGcEtPJlmqLFXn2cUJfUNHD3ez2Bmj1M3CnS/+/jfTXYzweu27jS6Iewnb
X9g0hoBI6jxDvRmJzRuoBaPGzSys9TQCoSEx9kNLokrTbFDvgYG6H+GejX1kXEZIhQ0BNmtgY27P
eXEPbqe4IG1OnN7s7wB36i6ph4PhqNVDb5S+avN++vE/TaPnCoSlgYjKJcufkrE4BoF2x2Xq4SuU
9i1KGyC6ewWioAmi77IqnbNqBwRhgly0VEaQQv2wiguKRhxSTiFlfZnguIXskGar+cJiotkSNr3c
G0BHZSxRN5DY8yeDST5Nq8iagOSqIdQ7QIipcnnuUkd6YqwsRTEjTqYXrdPWq+bWE5Yro1UfjG+F
N3Ke7WqbQPi2CczTDPAatBXdCrT1CQPeNcub7q2zk///490jYflUSEmVBTsJplNfN440Jsap3jZd
fpRWqA+oE8SxFfgErEWUbdKDd4PjBEHpyNIzmQgtWXpU438uKZSC7eXbTqU+09E4GcrsPa5VUEpn
Fdq1RWeTOArcOTMdQQHNphX7BAfm+FSxiu0RDXsEFYdmRqjUa9aD4JWz+7/K2VVQMd7qQE7QuiRN
736VoTdmtyFZFdV6kyOtB09yqgmYyrucMmWCSo/O2VaGc5nfpkFDgk+ApIYn/mzO8YdAPZwTyWUs
hzmmVhBbJTZVUHZN1eZMev421nx4P+sOW7GOW1fK1WkmVtzQVawOR10m17XD8xVBh5NNw1P/mso1
cE/7f6Z8/5K7Vk0qb5RwW9pwZi7iyMKVZarSL8v32kS1OwmOFGikNPWwea7g+uhsuj3hGp/WKnuR
atxyHEbWmPaQYY1qwu8tEasiXklItViX1AHyTcqRk99b0NVtUO1l1HMolMR0QOGWiKooU0HMRtUN
D0lPRkzAB8u40sfzNCPRSSAbsHRaiumoXTIn/X9r1syNlGwIyDA84OCPNk2Yo000NIrXXQj7A9ak
TNf07DFUGuLDHTiWTC1MKKwqLLznZa+6O15dQalmTuLzF7I4XZFrU1rOKdma7mw2tzF22lc2qm0V
9aeO+KxwzrErrAiV7yxQPuDYSwmL748aIcX9lGVMN0zVTeGrwKd8DkBd1M39b0c4J42jbLqiRsGb
q/LrhHuGr3b/FLXjqOOmeuQsyjIPr642m4236XtZMb8KfN+nWxOHPldVcB/5w4vZKjUn36iQm/ZE
FrqzvxD2JLGej37bdvhw5HSGjLE2Bj2+tQcFL1HpvFyMgw6N0oX+B5rxcByHsdqdYUVpN8pH42Bw
3W3nXfQLQecq8G6+CIIBVtQSyChql3LuwhOFdilMOnuzPR3VGk8RUKWySn/32E6xUs47Q5zB22bx
02d3/UwN0feTv+DM6GFdAX+2mWynk3pwwXs8x/CvamNxZxjP2sTuN6MRgWYWpyrCOhr6YD+40vOQ
lKRElEasZjvtDF8uxIFzTlzpOMc9L/dE9GSOcYPnzp40dOhy1nH32144GLjbILzp++6uF+7aecfd
BeaXPlp8RnC+619f3wxunJfOkPeSGLQ3vL51d7z08tqlioal5tshgsJ8DEgRboUTOpAWY/U1vhP2
ghc398rs9/FWRe1eh5UwCqCsjggCT8Ez/rmURc27//zUAwYFDIU1Y5qw2hQwMUsEZUgiTHdc871i
cDtw7ffZXZu3dO28lXhycz+ZSZIO7137AcwJvaD/wkIRaw/m/VpOF+32U+Yu3MSdPrtxZzS2yNiO
egP/Mv4C+EZuTUbT8Sj70nk3uJkOZATt36nZXXA7dYYnpt+S5bfG7gtr96S2Oyi5jnk236adsF+5
oFZ42+3dQeVvZbnwcE5o79oZCLWnnUr//k2lvlkjt+3A5Uc50by8y8utPYhpsQ2DU1+DR3B79wte
Nq3giaOvX1zH3FUK57IdX7KvKSiroKZbVadzBHTn9Hq2/nLCyXIh6WvJhGoTGqCNPj0LTlS5UarZ
L9afHsy5kz9AfM33r+b+kjs622Hy/aXnDC9eDnkJaQZ5vN3ISiNzw/Fks9izSzgZPdFtCoDqas8Y
469/5ZEejTBvOxA8P7uo2w2gd48wDuPwFfSJYdqWHax46dAnLedSe1Tlh2RNU9ZPtmjPjg8PydUw
sHfWp7b/A6qLc4nJOjwDYtb4ttE4q8KlWHkVdI4XQ7LqswedDB3D0Nga/Gyp/WAzOHL0cZThrRlf
ZfFG6oWRCtSEpxOAuZ7ngQTAnrfXo/G6IVvnueayPtCP3qYfgX4ZHVloPSyLoxRcRgzppoZH08UB
8XyRfdYCzRz+xBezLt+9chV5enIeG9UYIda7Dn0fvcST8+3h5hr9lMcPNP4n29M735hyTlAxld04
qG5YaaJ6oY2PzTt0ImmeLp1/S5tCRMLK8ExhYeOiQPJ+y5ZRvIYxscLjq9Pv6L8VOXh1hmavfHOn
+XzudNzJ20tgWVCXR55iMw4nx94jo7IUxkdt6U6M76xrmq7DMvIMykDN94eVKnbmMjwr3idJ23nH
d83C3BWDwAHGDOJ4NBrZsP1yclz3neb/GnEo26vc6YQT27u8tbBTp0/qZc+gifrV7/livu2cvbcH
L6KC3GDa4YPMa5a5SZzqQIPg2n2EVOm8HaNoWEGqO3usNjfyo7JYcU4yXwAwXn0CqGcqxDXnqpZw
hKYQS1KTnc5Mm+RrO79uj3K1HaoV0c0M8jZuKq+doITzyEmKnZApvqZDxTfotMGtgJWSGGq7bWZl
xYuHVbmwWYHxcYKsickJJ4Y+pb6Q6VxZ8met2dxvPtWMRo4zfNsnlmlN6RdUOl/sTugfGe6cRBYx
2jMnn86XKPCy+VVKHS6snNBpfEWp7sHKTPz043+RKyxinypiz5fOTz/+N/Z1MIkD1XndZzhx18o3
oPfz6qPTtCqP/U7l32634V9L0SL111J7OMFvTfvy8oR2/UYfn+x3m4cr/tJK//eF/1Pnp0+f/hft
Dnop8CkAAA==
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

### qss_zone_focus_practice.html

<!-- QSS-HISTORY-BLOCK v1 sha256=a155a648f88fd4ccdf3d8835d59af00fb59179af1c3ef717f6c596d3acacc4c4 -->
<details>
<summary>Archived html block · 7941 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

## Regular-candle visual follow-up · 2026-12-18

The exact Zone Focus and C2a Guided Decision drafts were inspected on temporary 5-minute FX:SPX500 regular candles. Both appeared with no visible compile errors. Zone Focus showed the selected 4-hour resistance band, source timestamps, four visible bands and zero active waits. Repeated rejection labels overlapped and distant bands occupied much of the price range. Existing drawings were present, so the contribution of each chart object to scaling was not isolated.

C2a Guided showed an 11:00 setup source close, a 14:00 latest source close, a long setup waiting, and no qualifying gap on the latest source. The latest volume ratio was 1.27× and the previous ratio was 1.76×, selected against the 1.50× threshold. The plan displayed illustrative levels and size. An older FVG marker and the current wait describe different moments. One desktop view does not establish parity, performance or novice comprehension.

The temporary tabs were closed without saving, the original Heikin Ashi layout was restored, and autosave was returned to on. No script was saved to the library or published. No alerts, orders, replay or new strategy runs were initiated.

A new local Zone Readable proposal filters drawn bands by distance and defaults to symbols without repeated words. The decision engine remains intended to use all eligible bands. The new draft has not been compiled or inspected in TradingView. Its code and documentation follow as a patch and notes. The patch applies to the exact Zone Focus blob identified below. Only HANDOFF and PROGRESS are being updated in the repository. Trading scripts remain unchanged.

Base blob `5bcf9dbc2926b2d9f6dd4904d6fc08cbfdb5f848`. Target blob `76f78faeebc1f8ae06e3402be5a723bc8cd622d5`. Target SHA-256 `c84348081dc1bbcb5c6732cb8b5e7aa306a84e21ac011961ba5810535fb6ea63`.

### Patch from Zone Focus to Zone Readable

<!-- QSS-HISTORY-BLOCK v1 sha256=72818c92f5773d966d250d0bf62d2a02ccae2f4705201d5ff569d6605f22c0e2 -->
<details>
<summary>Archived diff block · 20952 bytes</summary>

```text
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
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=f787a3c3636c3a517a1adc674a62cd233b9ac5eb566c912f17ad0ec576d11c78 -->
<details>
<summary>Archived pine block · 43860 bytes</summary>

```text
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
Nej+8MMP/x+LwFJYVKsAAA==
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

<!-- QSS-HISTORY-BLOCK v1 sha256=45b648ec4522b541de01ad6d16af720808f9910799a3b5eae5502fd320316625 -->
<details>
<summary>Archived html block · 19525 bytes</summary>

```text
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
hX6H/6ewX3/99f8By11s1kVMAAA=
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

## Zone First Session and tutorial comparison · 2026-12-18

The next local zone proposal makes First use the default panel view. It separates the selected event, band, next check and hypothetical preview. Guided and Detail remain available. A fictional, step-by-step guide covers a break, later retest, rejection, cancellation and expiry. Its optional facilitator form records unassisted explanations and help needed without sending or retaining data.

Three additional public video transcripts were reviewed for zone sequencing, higher-timeframe display and strategy evaluation. The tutorial comparison records source links, approximate times, caption types and limits. Creator examples do not establish profitability. No third-party code was incorporated.

The decision block and plot/alert block were textually compared with Zone View and preserved. The new wording follows those decisions. The source is Git blob 7d90fbf900aa3dea6e576e20d77863761a318c43 and SHA-256 bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18. The guide's JavaScript syntax, unique IDs and local references passed static checks. The new Pine source remains uncompiled and uninspected in TradingView. The guide's visual interactions and novice comprehension remain unverified. No trading tests, replay, alerts, strategy runs or orders were initiated. Existing repository trading files remain unchanged.

The complete portable files follow for cross-chat use. Save each fenced block under its heading in a common folder. These are handoff copies, and the trading source has not been added as a separate repository script.

### qss_zone_first_session_draft.pine

<!-- QSS-HISTORY-BLOCK v1 sha256=f4a5155766e137c584bead54951401456e3d0648eb090aea6e148f26b012a945 -->
<details>
<summary>Archived pine block · 37699 bytes</summary>

```text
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
Mhn9cVzMVAx2u2Z7Efrjjz/+H51wL4BDkwAA
```
</details>
<!-- /QSS-HISTORY-BLOCK -->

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

## Zone selected-band plot receipt · 2026-12-18

A static review found that the panel can name a frozen, newly confirmed or lower-priority band with no current plot even when its prices are nearby. The Zone First Session draft now compares the selected range with the current source and highest-priority wait plot series. It explains an unavailable display range, an out-of-range band or a selected band with no current plot. An isolated plot-series value may still lack a visible line segment.

This is a display-only change to the same local draft. The decision, plot and alert blocks before the panel were compared as text and remain unchanged. Compilation and visual behavior remain unverified. The prior TradingView approval request named Zone First Session and C2a First Session. The Zone First Session source was revised after that request, so confirm the scope of any response before sending the revised source. No source was sent to TradingView during this work.

The previous source was Git blob 7d90fbf900aa3dea6e576e20d77863761a318c43 and SHA-256 bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18. The updated source is Git blob 3829efb3b4ab6d5548147c72e2c496df90f133ad and SHA-256 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a.

To reconstruct the updated package, save the patch below alongside the four previously embedded files and apply it with patch -p0. Replace FILES.sha256 with the updated manifest below. The patch was checked against the previous copies and reproduced the updated files exactly. The local ZIP was rebuilt and its contents verified. No trading tests, replays, alerts, strategy runs or orders were initiated.

### qss_zone_band_receipt.patch

```diff
--- qss_zone_first_session_draft.pine
+++ qss_zone_first_session_draft.pine
@@ -468,9 +468,23 @@
         headerNote += "\nSource labels hidden"
     if panelView == "Detail"
         headerNote := standardSymbol + " · " + boundary + "\n" + headerNote
-    bool focusHidden = usable and not na(focusLo) and not na(focusHi) and not f_near(focusLo, focusHi, displayPrice, displayAtr)
+    // A selected frozen band can be absent from the plots even when nearby.
+    // Compare its edges with the source and highest-priority wait plot series.
+    bool focusExists = usable and not na(focusLo) and not na(focusHi)
+    bool focusInRange = focusExists and f_near(focusLo, focusHi, displayPrice, displayAtr)
+    bool focusOnPlot = false
+    if focusInRange
+        array<bool> sourcePlots = array.from(v0, v1, v2, v3, v4, v5)
+        for i = 0 to 5
+            if array.get(sourcePlots, i) and array.get(lows, i) == focusLo and array.get(highs, i) == focusHi
+                focusOnPlot := true
+        if pendingLane >= 0
+            if f_near(array.get(frozenLo, pendingLane), array.get(frozenHi, pendingLane), displayPrice, displayAtr) and array.get(frozenLo, pendingLane) == focusLo and array.get(frozenHi, pendingLane) == focusHi
+                focusOnPlot := true
+    bool displayRangeReady = showAllBands or (not na(displayPrice) and not na(displayAtr) and displayAtr > 0)
+    string focusNote = not focusExists ? "" : not displayRangeReady ? "\nChart display range unavailable" : not focusInRange ? "\nOutside chart band display range" : not focusOnPlot ? "\nSelected band has no current plot" : ""
     if panelView == "First use"
-        string firstBand = bandText + (focusHidden ? "\nOutside chart band display range" : "")
+        string firstBand = bandText + focusNote
         string firstHeader = usable ? "Study only · " + (exampleInputs ? "example inputs" : "custom inputs") + "\nConfirm regular 5-minute candles" : "Paused · select regular 5-minute candles"
         table.cell(panel, 0, 0, "QSS Zone · first use", bgcolor=head, text_color=color.white, text_halign=text.align_left)
         table.cell(panel, 1, 0, f_wrap(firstHeader, 38), bgcolor=head, text_color=color.white, text_halign=text.align_left)
@@ -501,7 +515,7 @@
         table.cell(panel, 0, 3, "What to watch", bgcolor=head, text_color=color.white)
         table.cell(panel, 1, 3, f_wrap(usable ? watchText : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
         table.cell(panel, 0, 4, "Band", bgcolor=head, text_color=color.white)
-        string bandDisplayText = bandText + (focusHidden ? "\nOutside chart band display range" : "")
+        string bandDisplayText = bandText + focusNote
         table.cell(panel, 1, 4, f_wrap(usable ? bandDisplayText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
         table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
         table.cell(panel, 1, 5, f_wrap(usable ? previewText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
--- qss_zone_first_session_guide.html
+++ qss_zone_first_session_guide.html
@@ -63,7 +63,7 @@
 </ol>
 <p class="note">The new source has not been compiled or visually checked in TradingView. A stop can execute beyond its planned price. This lesson does not establish an expected return.</p>
 <details><summary>When the chart differs</summary>
-<p>Check the symbol, feed, interval, candle style and settings. A standard-chart flag can also accept other standard styles. Nearby mode can hide a distant band while the panel still names it. Check the Band row and the display settings. The panel describes the latest closed bar and does not follow your cursor.</p>
+<p>Check the symbol, feed, interval, candle style and settings. A standard-chart flag can also accept other standard styles. Nearby mode can hide a distant band. A selected frozen band can also have no current plot when its source changes or another wait has chart priority. Check Which band for its prices and the display note. The panel describes the latest closed bar and does not follow your cursor.</p>
 </details>
 <details><summary>Explore the separate C2a study</summary>
 <p>C2a uses a higher-timeframe three-candle gap and a volume check. It has a separate <a href="qss_first_session_guide.html">first-session guide</a>. Its source and the zone source are independent proposals.</p>
--- README_qss_zone_first_session.md
+++ README_qss_zone_first_session.md
@@ -12,7 +12,7 @@
 
 1. **Bar closed** identifies the last closed five-minute chart bar used by the study. Times use the symbol's exchange time zone.
 2. **Now** names the selected candidate, break, ended wait or current waiting state. A direction conflict selects no candidate. A candidate is a rule match on a closed chart candle.
-3. **Which band** gives the selected event's range and its pivot and confirmation times. When no event is selected, it can describe an active wait or the nearest eligible band. A selected band may be outside the chart's nearby display range. The panel identifies that case.
+3. **Which band** gives the selected event's range and its pivot and confirmation times. When no event is selected, it can describe an active wait or the nearest eligible band. A selected band may be outside the chart's nearby display range. The panel identifies that case. It also identifies a selected band with no current plot, which can happen when a frozen band is no longer a current source band or another wait has chart priority.
 4. **Next check** explains the next condition. A break starts a wait. A retest needs a later candle to overlap the frozen band and close on the breakout side and beyond its own open in the same direction. A wait can cancel or expire.
 5. **Preview only** shows a hypothetical close, stop and target when a candidate has a usable preview distance. One R is the price distance from the preview close to the planned stop. The preview is not a position or a broker order.
 6. **Chart marks** identifies triangles as rejection candidates and circles as retest candidates. Below a bar indicates long and above indicates short. Yellow identifies the highest-priority active wait. The selected event can belong to another band.
@@ -25,7 +25,7 @@
 
 The script applies its existing overlap priority. It tracks a break and freezes that band's edges for a possible later retest. A break above resistance can start a long wait. A break below support can start a short wait. A later retest requires a range overlap and a directional close beyond the appropriate edge and candle open. The wait can cancel on a close beyond the opposite edge or expire after the configured age. Rejection is a separate same-bar rule. Multiple directions can conflict, in which case no candidate is selected.
 
-Nearby mode uses the last closed price and chart ATR to hide distant drawings. It leaves the decision engine's eligible bands intact. A band can remain relevant even when it is not drawn. The proposed six-ATR display threshold has no demonstrated optimum. Chart scale, other indicators and existing drawings can also influence readability.
+Nearby mode uses the last closed price and chart ATR to hide distant drawings. It leaves the decision engine's eligible bands intact. A band can remain relevant even when it is not drawn. The panel compares the selected price range with the current source and highest-priority wait plot series. A nearby selected range can have no current plot after its source changes or when a different wait has priority. A plot-series value does not guarantee a visible line segment on an isolated bar. The proposed six-ATR display threshold has no demonstrated optimum. Chart scale, other indicators and existing drawings can also influence readability.
 
 ## Use the guide
 
@@ -36,14 +36,14 @@
 ## Review plan
 
 1. Review the exact source and settings. With separate authorization, add this revision to a fresh unsaved TradingView editor. Adding it creates a temporary draft. Preserve the layout and restore any changed autosave setting.
-2. Inspect First use, Guided and Detail on regular five-minute candles. Check whether the panel fits the screen, whether hidden bands are explained, and whether the selected band remains clear when another wait exists. Record cases that are not visible.
+2. Inspect First use, Guided and Detail on regular five-minute candles. Check whether the panel fits the screen and whether the selected band remains clear when another wait exists. Inspect a newly confirmed band, an older frozen band, and a lower-priority wait when those cases are available. Confirm the panel explains a selected band with no current plot. Record cases that are not visible.
 3. Observe first-time readers identifying a candle, the band and confirmation time, a break, a later retest, a no-touch wait and an ended wait. Ask what the preview can establish. Record prompts and errors before offering help. Revise any wording that leads readers to infer an order or guaranteed outcome.
 4. With separate authorization for behavioral comparisons, compare event times, directions, band edges and alert conditions on identical data and settings. Include conflicts, newly confirmed pivots, missing or zero-width bands, cancellation and expiry. No such comparison has been performed for this revision.
 5. Evaluate performance and execution assumptions separately if authorized. A stop can execute beyond its planned price. Source-level similarity and a readable panel do not establish profitability or real fills.
 
 ## Implementation and source identity
 
-The decision block and plot/alert block were compared as text against the Zone View base. They are unchanged apart from the added first-use wording block after the decision calculations. The new source has Git blob `7d90fbf900aa3dea6e576e20d77863761a318c43` and SHA-256 `bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18`. The base has Git blob `76f78faeebc1f8ae06e3402be5a723bc8cd622d5`. Text comparison does not establish runtime equivalence.
+The decision block and plot/alert block were compared as text against the Zone View base. They are unchanged apart from the added first-use wording block after the decision calculations. The new source has Git blob `3829efb3b4ab6d5548147c72e2c496df90f133ad` and SHA-256 `cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a`. The base has Git blob `76f78faeebc1f8ae06e3402be5a723bc8cd622d5`. Text comparison does not establish runtime equivalence.
 
 The guide's JavaScript syntax, unique IDs and local links were checked statically. Its visual appearance and interactions remain unverified. The Pine source still contains candidate alert conditions. No alert was created.
 
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -12,7 +12,7 @@
 | --- | --- | --- |
 | First-time reader understands a candle | The start page supplies an annotated fictional candle and a quick check. | Observe an uncoached reader identify open, high, low, close and the limits of a wick. |
 | Reader understands zone lifecycle | The zone guide has separate break, wait, retest, rejection, cancellation and expiry examples. The indicator proposes a First use panel. | Observe readers identify the band, source confirmation, next condition and why a wait ended. Record help needed and misunderstandings. |
-| Readable chart | Nearby-band filtering and symbol-first markers are in the zone source. Earlier inspection found crowded labels and distant bands. | Compile the exact revision and inspect regular candles on more than one screen size. Check hidden bands, simultaneous waits and marker meanings. The six-ATR display setting has no measured optimum. |
+| Readable chart | Nearby-band filtering and symbol-first markers are in the zone source. Earlier inspection found crowded labels and distant bands. | Compile the exact revision and inspect regular candles on more than one screen size. Check hidden or unplotted selected bands, simultaneous waits and marker meanings. The six-ATR display setting has no measured optimum. |
 | C2a state clarity | The panel distinguishes the latest source from the source of an active setup. The lesson includes a historical observation and fictional cases. | Compile and inspect this revision. Observe readers distinguish a waiting setup, a modeled fill and a broker record. |
 | Rule and event fidelity | Zone decision and plot/alert blocks match the Zone View base as text. C2a changes were intended to preserve model logic. | With separate authorization, compare event times, directions and prices on identical data. Cover missing inputs, simultaneous events, cancellation and expiry. Text similarity cannot prove runtime parity. |
 | Execution and risk | Previews show hypothetical levels. The execution contract records open questions. Earlier C2a source comparisons identified differences in bracket anchoring and same-bar handling. | Reconcile indicator, strategy and Python event ledgers under frozen assumptions, including gaps, cost, sizing, rejection and partial exits. Review reclaim mode separately. |
@@ -35,7 +35,7 @@
 
 ## Source identity
 
-- Zone source Git blob 7d90fbf900aa3dea6e576e20d77863761a318c43, SHA-256 bc44c60f745da12f49e5f391b09f893e416f0b92d79f974b00c345b9fc9c5c18.
+- Zone source Git blob 3829efb3b4ab6d5548147c72e2c496df90f133ad, SHA-256 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a.
 - C2a source Git blob 373f79956d1e293ff99164aaed051db1a132d8a7, SHA-256 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e.
 - FILES.sha256 lists the included file hashes. Research reports describe their own dates and assumptions. Older reports may refer to other files in the project repository. Historical findings do not validate the included revisions.
 
```

### FILES.sha256

```text
9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
670d440aca30c414a05f2d6d583dab52c492f2b5e93cd3d0c5be4dcd5aa952f2  QSS_START_HERE.html
32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
1599e34a4d786d0a0737540a8f429516784a1d1915f3c66f387c4865715c589b  README_qss_zone_first_session.md
3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
03a4c2fe53b389f5356de408bc6c1cc57227cbb19523a79931eade2ffa6df419  REVIEW_STATUS.md
4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
cd59e71a6261345fccec6b2a8bc8428102634927620c7e812aee47ba4bca0ef8  qss_zone_first_session_guide.html
```


## Zone First Session static source audit · 2026-12-18

The exact source SHA-256 remains `cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a`. Local structural checks found 24 plots, 8 plot shapes, 12 fills and 2 alert conditions. A conservative count of 50 is below the documented limit of 64. Three eight-field requests total 24 tuple elements against 127. Each returned field uses a one-source-bar offset with lookahead on. This does not establish compilation or runtime behavior. No trading test, replay, alert or order was run. The source remains uncompiled and uninspected. The previously requested TradingView permission remains pending for the revised source.

After the preceding portable patch, apply the following incremental patch to the reconstructed starter files and `FILES.sha256`. It changes only the two documents and manifest. The updated archive was checked for integrity, hashes and local links.

```diff
--- README_qss_zone_first_session.md
+++ README_qss_zone_first_session.md
@@ -48,3 +48,11 @@
 The guide's JavaScript syntax, unique IDs and local links were checked statically. Its visual appearance and interactions remain unverified. The Pine source still contains candidate alert conditions. No alert was created.
 
 See [the tutorial comparison](README_qss_zone_tutorial_comparison.md) for the research behind the display priorities. TradingView documents [confirmed higher-timeframe requests](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) and [temporary script drafts](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/). These references do not establish the behavior or performance of this draft.
+
+## Static source audit
+
+The exact source identified above passed a local structural check. It contains 24 `plot` calls, 8 `plotshape` calls, 12 `fill` calls and 2 `alertcondition` calls. A conservative estimate counting all fills and the four variable text colors as additional plot counts is 50 against TradingView's limit of 64. The compiler remains the authority on the actual count.
+
+The three higher-timeframe requests each return eight fields, for 24 tuple elements against the documented limit of 127. All eight returned fields are offset by one source bar and each request uses `lookahead_on`. This matches TradingView's documented pattern for requesting confirmed higher-timeframe values. The source also gates decision updates on a confirmed chart bar. These checks do not establish compilation, chart behavior, event parity or profitability.
+
+See TradingView's [Pine limits](https://www.tradingview.com/pine-script-docs/writing/limitations/), [higher-timeframe request guidance](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) and [bar-state documentation](https://www.tradingview.com/pine-script-docs/concepts/bar-states/). Compilation and visual inspection of this exact revision remain outstanding.
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -47,3 +47,7 @@
 - EXECUTION_CONTRACT_DRAFT.md contains a proposed C2a comparison contract and outstanding conflicts. It remains a draft.
 
 [TradingView’s script instructions](https://www.tradingview.com/support/solutions/43000711497-how-to-create-a-new-script/) explain temporary drafts and saving to a personal library.
+
+## Zone static source audit
+
+The exact Zone First Session source listed above passed local structural checks. It has 24 plot calls, 8 plotshape calls, 12 fills and 2 alert conditions. A conservative estimate is 50 plot counts against the documented limit of 64. The three eight-field higher-timeframe requests use 24 of 127 tuple elements. Every returned field is offset one source bar and the requests use lookahead on. Decision updates require a confirmed chart bar. These findings establish source structure only. The exact revision still needs TradingView compilation and visual inspection. No trading test or order was run. See README_qss_zone_first_session.md for documentation links and limits.
--- FILES.sha256
+++ FILES.sha256
@@ -4,9 +4,9 @@
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
-1599e34a4d786d0a0737540a8f429516784a1d1915f3c66f387c4865715c589b  README_qss_zone_first_session.md
+cbe479343652e2318c6cdd1c0484098945e994fbf91abf6568dd662683b9ee6c  README_qss_zone_first_session.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-03a4c2fe53b389f5356de408bc6c1cc57227cbb19523a79931eade2ffa6df419  REVIEW_STATUS.md
+2cf3e084920d20cf326cab22eede5c17f10acb04dc1cc96f185c169977ea9bd0  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
```


## Independent zone practice · 2026-12-18

Added a local, offline twelve-example lesson for unfamiliar support and resistance cases, waiting, cancellation, expiry, newly available bands, competing matches, pivot confirmation and the difference between a candidate and a broker fill. The examples are fictional and supply the prior state. A local check verified their classifications and exercised navigation, feedback and summaries using a simplified document model. Browser layout, accessibility and novice comprehension remain unverified. No Pine source changed. No trading test, replay, alert or order was initiated. The TradingView permission request for the revised drafts remains pending.

After the preceding portable patches, apply this incremental patch to the reconstructed starter folder and its FILES.sha256. It adds the practice page and updates the start page, zone guide, notes, review status and manifest. The 16-file archive passed integrity, hash and local link checks.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -35,7 +35,7 @@
 <section class="card">
 <p class="tag">Step 2 · Zone Retest</p>
 <h2>Follow a band through a break and later retest</h2>
-<p>Open the <a href="qss_zone_first_session_guide.html">interactive Zone First Session guide</a>. Move one closed candle at a time. Try the rejection, cancellation and expiry examples too.</p>
+<p>Open the <a href="qss_zone_first_session_guide.html">interactive Zone First Session guide</a>. Move one closed candle at a time. Try the rejection, cancellation and expiry examples too. Then use <a href="qss_zone_transfer_practice.html">Zone practice</a> to check unfamiliar support, resistance and waiting examples.</p>
 <ol>
 <li>Identify the price band and when its pivot became known.</li>
 <li>Read the break, then the later wait and possible retest.</li>
--- qss_zone_first_session_guide.html
+++ qss_zone_first_session_guide.html
@@ -68,6 +68,7 @@
 <details><summary>Explore the separate C2a study</summary>
 <p>C2a uses a higher-timeframe three-candle gap and a volume check. It has a separate <a href="qss_first_session_guide.html">first-session guide</a>. Its source and the zone source are independent proposals.</p>
 </details>
+<p>Ready for unfamiliar examples? <a href="qss_zone_transfer_practice.html">Open Zone practice</a> for support and resistance cases, including a newly available band and competing matches.</p>
 <p><a href="README_qss_zone_first_session.md">Zone design notes and limitations</a></p>
 </section>
 <section class="card">
--- /dev/null
+++ qss_zone_transfer_practice.html
@@ -0,0 +1,184 @@
+<!doctype html>
+<html lang="en">
+<head>
+<meta charset="utf-8">
+<meta name="viewport" content="width=device-width, initial-scale=1">
+<title>QSS Zone Practice</title>
+<style>
+:root{color-scheme:dark;--bg:#101722;--card:#1b2839;--line:#586e83;--ink:#f4f7fa;--muted:#c4d2df;--accent:#9edcff;--gold:#ffdb89}
+*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,sans-serif}main{max-width:880px;margin:auto;padding:24px 16px 48px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(2rem,5vw,3rem);line-height:1.15}h2{line-height:1.25}a{color:var(--accent)}.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:16px 0}.note{border-left:4px solid var(--gold);padding:10px 14px;background:#29271f;border-radius:5px}.muted,small{color:var(--muted)}.grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(220px,1fr);gap:16px;align-items:start}svg{width:100%;height:auto;background:#101b29;border:1px solid var(--line);border-radius:9px}fieldset{border:1px solid var(--line);border-radius:9px;padding:12px;margin:12px 0}legend{font-weight:700}label{display:block;padding:6px 0}input{accent-color:#9edcff}button{font:inherit;color:var(--ink);background:#26394e;border:1px solid #8298ae;border-radius:8px;padding:9px 13px;cursor:pointer}button:disabled{opacity:.5;cursor:default}button:focus-visible,input:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid var(--gold);outline-offset:3px}.controls{display:flex;gap:10px;justify-content:space-between;align-items:center;flex-wrap:wrap}.feedback{border-left:4px solid var(--accent);padding:10px 14px;background:#20374a;margin:12px 0}textarea{width:100%;font:inherit;background:#14202e;color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:10px}[hidden]{display:none!important}@media(max-width:650px){.grid{grid-template-columns:1fr}.card{padding:13px}}
+</style>
+</head>
+<body><main>
+<p><a href="QSS_START_HERE.html">Study starter</a> · <a href="qss_zone_first_session_guide.html">Zone lesson</a></p>
+<h1>Zone practice</h1>
+<p>Try unfamiliar examples after the zone lesson. Read the band and the closed candle, then choose what the draft’s rule would identify.</p>
+<p class="note">Every example is fictional and independent. The page has no market connection. A candidate is a rule match. It does not confirm a broker order or a fill.</p>
+<section class="card" aria-labelledby="case-title">
+<p id="position" class="muted" aria-live="polite"></p>
+<h2 id="case-title" tabindex="-1">Example</h2>
+<p id="context"></p>
+<div class="grid">
+<div id="visual">
+<svg id="chart" viewBox="0 0 360 260" role="img" aria-labelledby="chart-title chart-desc">
+<title id="chart-title">Fictional candle and price band</title><desc id="chart-desc"></desc>
+</svg>
+<p class="muted"><small>Shading shows the example bands. Yellow shows a frozen wait. A newly available band is drawn here for explanation and may be hidden on the draft chart.</small></p>
+</div>
+<div><h3>Information available</h3><p id="facts"></p></div>
+</div>
+<form id="quiz">
+<fieldset><legend id="question"></legend><div id="choices"></div></fieldset>
+<button id="submit" type="submit">Check answer</button>
+</form>
+<p id="feedback" class="feedback" role="status" hidden></p>
+<div class="controls"><button id="previous" type="button">Previous</button><button id="next" type="button">Next example</button></div>
+</section>
+<section class="card">
+<h2>Your session</h2>
+<p id="progress">No answers recorded yet.</p>
+<p class="muted">The first answer for each example is kept during this page session. A result is practice feedback and cannot establish trading skill. Reloading clears the session.</p>
+<button id="summary" type="button">Show session summary</button>
+<textarea id="report" rows="9" readonly aria-label="Session summary" hidden></textarea>
+</section>
+<details class="card"><summary>Rule reference</summary>
+<p>A resistance rejection needs a touch and a close below the band and below the candle’s open. A support rejection uses the opposite directions. A break can start a wait when the close crosses the relevant band edge. A retest needs a later touch and a close beyond the breakout edge and the candle’s open in the breakout direction.</p>
+<p>A wait ends when its age exceeds the limit or the close crosses the cancellation edge. The draft checks expiry before cancellation and retest. Newly available bands are excluded on their first chart bar. When multiple eligible bands match, the draft prioritizes candidate events over new waits and ended waits, then the higher source interval within a class.</p>
+<p>This lesson uses the proposed Zone First Session rules and supplied example state. It does not calculate pivots from chart data or reproduce TradingView execution. <a href="README_qss_zone_first_session.md">Read the design notes</a>.</p>
+</details>
+</main>
+<script id="practice-core">
+// Each case supplies a single closed candle and the state known before it.
+// No market data, order logic or performance simulation is used.
+const band=(name,side,lo,hi,rank,extra={})=>({name,side,lo,hi,rank,...extra});
+const examples=[
+ {id:"A",context:"A confirmed support band was already available before this candle.",prev:102,bar:[101.4,102.2,100.5,101.8],bands:[band("4h support","S",100,101,3)],expected:"long",why:"The low touched the support band. The close is above 101 and above the open, so this is a long rejection candidate."},
+ {id:"B",context:"A confirmed support band was already available. No retest wait was active.",prev:100.5,bar:[100.5,100.6,98.9,99.4],bands:[band("4h support","S",100,101,3)],expected:"started",why:"The close crossed below 100 from at or above 100. This starts a short retest wait. A later candle is needed for a retest candidate."},
+ {id:"C",context:"A break below support started a wait on an earlier candle. The frozen band is 100–101.",prev:99.5,bar:[99.6,100.4,98.9,99.2],bands:[band("4h support","S",100,101,3,{wait:{age:1,limit:20}})],expected:"short",why:"This later candle touched the frozen band and closed below 100 and below its open. The result is a short retest candidate."},
+ {id:"D",context:"A break above resistance started a wait earlier. The frozen band is 100–101.",prev:102,bar:[102,102.4,101.2,101.6],bands:[band("4h resistance","R",100,101,2,{wait:{age:2,limit:20}})],expected:"waiting",why:"The low stayed above 101. The wait remains active, but this candle did not touch the band."},
+ {id:"E",context:"A break above resistance started a wait earlier. The frozen band is 100–101.",prev:102,bar:[101.3,101.6,98.8,99.6],bands:[band("4h resistance","R",100,101,2,{wait:{age:1,limit:20}})],expected:"ended",why:"The close fell below 100, the cancellation edge. The wait ends without a retest candidate."},
+ {id:"F",context:"A break below support started a wait. This example uses a two-bar limit, and the current candle is the third later bar.",prev:99.4,bar:[99.5,100.4,98.7,99],bands:[band("4h support","S",100,101,3,{wait:{age:3,limit:2}})],expected:"ended",why:"The age is three and the limit is two. Expiry is checked first, even though the candle touches and closes on the breakout side."},
+ {id:"G",context:"The resistance pivot has just become available on this first chart candle. It was not available on the preceding candle.",prev:100.8,bar:[100.8,102.2,100.7,101.7],bands:[band("4h resistance","R",100,101,2,{fresh:true})],expected:"none",why:"The draft excludes a newly available band on its first chart candle. This candle cannot start a wait or create a rejection candidate for it."},
+ {id:"H",context:"The confirmed resistance band was already available. The prior close was inside the band.",prev:100.8,bar:[101.4,102.2,101.3,101.7],bands:[band("1h resistance","R",100,101,4)],expected:"started",why:"The close crossed above 101. This can start a wait even though this candle never touched the band. A retest still needs a later touch."},
+ {id:"I",context:"The resistance band was already available and no wait was active.",prev:99.8,bar:[100.3,101.5,100.1,100.8],bands:[band("4h resistance","R",100,101,2)],expected:"none",why:"The high reached above 101, but the close remained inside the band. The close did not break above it or reject below it."},
+ {id:"J",context:"Two eligible bands match on the same candle. The frozen 4h resistance wait and the 1h support band are both shown.",prev:102,bar:[102,103.4,100.5,103],bands:[band("4h resistance","R",100,101,2,{wait:{age:1,limit:20}}),band("1h support","S",101.2,101.8,5)],type:"priority",expected:"4h resistance",why:"Both are long candidates. Within the candidate class the 4h retest has priority over the 1h rejection, so its band is selected for the panel."},
+ {id:"K",context:"A 4h pivot uses three bars on each side. The pivot candle has closed, but its three right-side 4h candles have not all closed.",type:"concept",question:"When can the pivot be confirmed?",options:["As soon as the pivot candle closes","After the three right-side 4h candles close","After three 5-minute candles close"],expected:"After the three right-side 4h candles close",why:"The right-side bars are on the 4h source interval. The draft requests completed source values and excludes the first chart bar on which a new band appears."},
+ {id:"L",context:"The panel says “long retest candidate” and shows a hypothetical close, stop and target. No broker record is shown.",type:"concept",question:"What does the panel establish?",options:["A broker filled a long order","The closed candle matched a rule","The target will be reached"],expected:"The closed candle matched a rule",why:"The panel describes a rule match and hypothetical prices. Only a separate broker record can establish an actual fill."}
+];
+const outcomeChoices=[["long","Long candidate"],["short","Short candidate"],["started","A new retest wait started"],["waiting","An existing wait continues"],["ended","The existing wait ended"],["none","No candidate or new wait"]];
+function classify(example){
+ const [o,h,l,c]=example.bar;
+ let chosen=null,active=false;
+ for(const b of example.bands){
+  const touch=l<=b.hi&&h>=b.lo,side=b.side==="R"?1:-1;
+  let kind=0,dir=0;
+  if(b.wait){
+   const cancelled=side===1?c<b.lo:c>b.hi;
+   const confirmed=side===1?c>b.hi&&c>o:c<b.lo&&c<o;
+   if(b.wait.age>b.wait.limit||cancelled)kind=1;
+   else if(b.wait.age>0&&touch&&confirmed){kind=3;dir=side;}
+   else active=true;
+  }else if(!b.fresh){
+   const broke=side===1?c>b.hi&&example.prev<=b.hi:c<b.lo&&example.prev>=b.lo;
+   const rejected=side===1?touch&&c<b.lo&&c<o:touch&&c>b.hi&&c>o;
+   if(broke){kind=2;dir=side;}
+   else if(rejected){kind=3;dir=-side;}
+  }
+  if(kind){const score=kind*10+6-b.rank;if(!chosen||score>chosen.score)chosen={kind,dir,score,name:b.name};}
+ }
+ if(!chosen)return {outcome:active?"waiting":"none",name:null};
+ return {outcome:chosen.kind===3?(chosen.dir===1?"long":"short"):chosen.kind===2?"started":"ended",name:chosen.name};
+}
+</script>
+<script id="practice-ui">
+const $=id=>document.getElementById(id),ns="http://www.w3.org/2000/svg";
+let index=0;
+const answers=new Map();
+function svgNode(tag,attrs,value){
+ const n=document.createElementNS(ns,tag);
+ for(const [k,v] of Object.entries(attrs))n.setAttribute(k,String(v));
+ if(value!==undefined)n.textContent=value;
+ $("chart").append(n);
+}
+function draw(e){
+ const svg=$("chart");while(svg.children.length>2)svg.lastChild.remove();
+ if(!e.bar)return;
+ const [o,h,l,c]=e.bar,levels=[l,h,e.prev,...e.bands.flatMap(b=>[b.lo,b.hi])];
+ const min=Math.min(...levels)-.3,max=Math.max(...levels)+.3;
+ const y=p=>225-(p-min)/(max-min)*200;
+ for(let i=0;i<=4;i++){
+  const p=min+(max-min)*i/4,yy=y(p);
+  svgNode("line",{x1:48,x2:345,y1:yy,y2:yy,stroke:"#34495c"});
+  svgNode("text",{x:44,y:yy+4,fill:"#c4d2df","text-anchor":"end","font-size":12},p.toFixed(1));
+ }
+ for(const b of e.bands){
+  svgNode("rect",{x:48,y:y(b.hi),width:297,height:Math.max(2,y(b.lo)-y(b.hi)),fill:b.wait?"#ffdb89":"#469ad6","fill-opacity":.24,stroke:b.wait?"#ffdb89":"#469ad6","stroke-dasharray":"4 3"});
+ }
+ svgNode("line",{x1:70,x2:115,y1:y(e.prev),y2:y(e.prev),stroke:"#c4d2df","stroke-width":3});
+ svgNode("text",{x:93,y:250,fill:"#c4d2df","text-anchor":"middle","font-size":12},"Prior close");
+ const col=c>=o?"#72d6b5":"#f49ba6";
+ svgNode("line",{x1:228,x2:228,y1:y(h),y2:y(l),stroke:col,"stroke-width":3});
+ svgNode("rect",{x:212,y:Math.min(y(o),y(c)),width:32,height:Math.max(2,Math.abs(y(o)-y(c))),fill:col,rx:2});
+ svgNode("text",{x:228,y:250,fill:"#c4d2df","text-anchor":"middle","font-size":12},"Closed candle");
+ $("chart-desc").textContent="Fictional prior close and current candle. The price ranges are also listed beside the chart.";
+}
+function correctAnswer(e){
+ if(e.type==="concept")return e.expected;
+ const result=classify(e);
+ return e.type==="priority"?result.name:result.outcome;
+}
+function optionList(e){
+ if(e.type==="concept")return e.options.map(v=>[v,v]);
+ if(e.type==="priority")return [...e.bands.map(b=>[b.name,b.name]),["Both equally","Both equally"]];
+ return outcomeChoices;
+}
+function render(focus=false){
+ const e=examples[index],saved=answers.get(e.id);
+ $("position").textContent="Example "+(index+1)+" of "+examples.length;
+ $("case-title").textContent="Example "+e.id;
+ $("context").textContent=e.context;
+ $("visual").hidden=!e.bar;
+ if(e.bar){
+  draw(e);
+  const [o,h,l,c]=e.bar;
+  $("facts").textContent=e.bands.map(b=>b.name+" · "+b.lo.toFixed(2)+"–"+b.hi.toFixed(2)+(b.fresh?" · newly available":"")+(b.wait?" · frozen wait, age "+b.wait.age+" of "+b.wait.limit:"")).join("\n")+"\nPrior close "+e.prev.toFixed(2)+"\nOpen "+o.toFixed(2)+" · High "+h.toFixed(2)+" · Low "+l.toFixed(2)+" · Close "+c.toFixed(2);
+ }else $("facts").textContent="Use the information in the example above.";
+ $("facts").style.whiteSpace="pre-line";
+ $("question").textContent=e.question|| (e.type==="priority"?"Which band does the panel select?":"What does the rule identify?");
+ $("choices").replaceChildren();
+ for(const [value,label] of optionList(e)){
+  const row=document.createElement("label"),input=document.createElement("input");
+  input.type="radio";input.name="choice";input.value=value;input.checked=!!saved&&saved.answer===value;input.disabled=!!saved;
+  row.append(input,document.createTextNode(" "+label));$("choices").append(row);
+ }
+ $("submit").disabled=!!saved;
+ $("feedback").hidden=!saved;
+ if(saved)$("feedback").textContent=(saved.correct?"That matches the rule. ":"Review this example. ")+e.why;
+ $("previous").disabled=index===0;$("next").disabled=index===examples.length-1;
+ $("next").textContent=index===examples.length-1?"Last example":"Next example";
+ if(focus)$("case-title").focus();
+}
+function progress(){
+ const correct=[...answers.values()].filter(a=>a.correct).length;
+ $("progress").textContent=answers.size+" of "+examples.length+" answered · "+correct+" matched on the first try.";
+}
+$("quiz").addEventListener("submit",event=>{
+ event.preventDefault();
+ const e=examples[index],a=document.querySelector('input[name="choice"]:checked');
+ if(answers.has(e.id))return;
+ if(!a){$("feedback").textContent="Choose an answer first.";$("feedback").hidden=false;return;}
+ answers.set(e.id,{answer:a.value,correct:a.value===correctAnswer(e)});
+ render();progress();
+});
+$("previous").addEventListener("click",()=>{if(index>0){index--;render(true);}});
+$("next").addEventListener("click",()=>{if(index<examples.length-1){index++;render(true);}});
+$("summary").addEventListener("click",()=>{
+ const lines=["QSS zone practice","Answered "+answers.size+" of "+examples.length];
+ for(const e of examples){const a=answers.get(e.id);lines.push(e.id+" · "+(!a?"Not answered":a.correct?"Matched":"Review needed"));}
+ lines.push("Practice only. No market data or broker connection.");
+ $("report").value=lines.join("\n");$("report").hidden=false;$("report").focus();$("report").select();
+});
+render();progress();
+</script>
+</body>
+</html>
--- README_qss_zone_first_session.md
+++ README_qss_zone_first_session.md
@@ -56,3 +56,11 @@
 The three higher-timeframe requests each return eight fields, for 24 tuple elements against the documented limit of 127. All eight returned fields are offset by one source bar and each request uses `lookahead_on`. This matches TradingView's documented pattern for requesting confirmed higher-timeframe values. The source also gates decision updates on a confirmed chart bar. These checks do not establish compilation, chart behavior, event parity or profitability.
 
 See TradingView's [Pine limits](https://www.tradingview.com/pine-script-docs/writing/limitations/), [higher-timeframe request guidance](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/) and [bar-state documentation](https://www.tradingview.com/pine-script-docs/concepts/bar-states/). Compilation and visual inspection of this exact revision remain outstanding.
+
+## Independent practice
+
+The companion `qss_zone_transfer_practice.html` adds twelve fictional, independent examples after the guided resistance lesson. It covers support rejection and break/retest, waiting, cancellation, expiry, a newly available band, a gap across an edge, a wick that closes inside a band, competing candidates, pivot confirmation and the difference between a candidate and a broker fill. The first answer is retained until the page is reloaded. The optional summary can be copied locally. The page has no market connection or account storage.
+
+The exercise supplies the band and prior wait state. Its small rule checker follows the stated one-candle conditions and priority for these examples. It does not calculate pivots, evaluate a sequence of trades, reproduce all Pine behavior or establish comprehension on a real chart. A local automated check covered the example values, expected classifications and interaction handlers using a simplified document model. Real-browser appearance, assistive-technology behavior and uncoached reader performance remain unverified.
+
+The confirmation example follows TradingView's [pivot plotting explanation](https://www.tradingview.com/pine-script-docs/concepts/plots/). The feedback is designed around clear, nearby form notifications as described in the [W3C form notifications guide](https://www.w3.org/WAI/tutorials/forms/notifications/). These references do not validate the exercise or the indicator.
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -51,3 +51,7 @@
 ## Zone static source audit
 
 The exact Zone First Session source listed above passed local structural checks. It has 24 plot calls, 8 plotshape calls, 12 fills and 2 alert conditions. A conservative estimate is 50 plot counts against the documented limit of 64. The three eight-field higher-timeframe requests use 24 of 127 tuple elements. Every returned field is offset one source bar and the requests use lookahead on. Decision updates require a confirmed chart bar. These findings establish source structure only. The exact revision still needs TradingView compilation and visual inspection. No trading test or order was run. See README_qss_zone_first_session.md for documentation links and limits.
+
+## Independent zone practice
+
+The starter now includes twelve fictional transfer examples covering both support and resistance, waiting and termination, source availability, priority and the limits of a candidate. A local check verified the fixture outcomes and exercised the interaction handlers with a simplified document model. This provides evidence for the examples and handlers only. Browser layout, assistive-technology use and uncoached reader comprehension remain unverified. The exercise does not calculate pivots, run a strategy or use market data.
--- FILES.sha256
+++ FILES.sha256
@@ -1,14 +1,15 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-670d440aca30c414a05f2d6d583dab52c492f2b5e93cd3d0c5be4dcd5aa952f2  QSS_START_HERE.html
+c0fba2d9cab5c23b9ec77c0f4e312cc9cb373c322fbf65e2a70f60b0165c5425  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
-cbe479343652e2318c6cdd1c0484098945e994fbf91abf6568dd662683b9ee6c  README_qss_zone_first_session.md
+9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-2cf3e084920d20cf326cab22eede5c17f10acb04dc1cc96f185c169977ea9bd0  REVIEW_STATUS.md
+c2415e1da505bcd9fb82c492abc6c23c08942787f2aaf472a5006e52817577ee  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
-cd59e71a6261345fccec6b2a8bc8428102634927620c7e812aee47ba4bca0ef8  qss_zone_first_session_guide.html
+b020b03d13b87f3c21c38e419a8a1870ca5040b857e7bbb09eb2314ff277573b  qss_zone_first_session_guide.html
+43f9faa375419aa02e5bea68498d61824e5b18e3b6a6d69c846dd1701c08aaed  qss_zone_transfer_practice.html
```


## Public MTF source comparison · 2026-12-18

Reviewed the LuxAlgo page’s publicly supplied Support and Resistance Signals MTF Pine source. Its chart-window pivot length scales with the selected interval, while QSS requests confirmed higher-timeframe OHLC. The reference also backdates boxes to pivot indices and uses different interaction conditions. These findings are source observations, not verified performance. No source was incorporated or run. The updated starter has 17 files and passed integrity and link checks. No QSS Pine source changed.

Apply this incremental patch after the preceding portable patches. It adds the comparison report and updates the start page, review status and manifest.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -63,7 +63,7 @@
 </section>
 <section class="card">
 <h2>For the project reviewer</h2>
-<p>Read the <a href="REVIEW_STATUS.md">review status and evidence checklist</a>, then the <a href="README_qss_zone_tutorial_comparison.md">new tutorial comparison</a>. Broader research is in <a href="TRADINGVIEW_AI_RESEARCH.md">TradingView and AI research</a> and the <a href="README_jooviers_gems_five_video_review.md">Jooviers review</a>.</p>
+<p>Read the <a href="REVIEW_STATUS.md">review status and evidence checklist</a>, then the <a href="README_qss_zone_tutorial_comparison.md">tutorial comparison</a> and <a href="README_qss_luxalgo_mtf_source_comparison.md">LuxAlgo source comparison</a>. Broader research is in <a href="TRADINGVIEW_AI_RESEARCH.md">TradingView and AI research</a> and the <a href="README_jooviers_gems_five_video_review.md">Jooviers review</a>.</p>
 <p class="muted">All included guides work locally. Research links open external pages when selected. The package contains indicators and documentation, with no broker connection.</p>
 </section>
 </main></body></html>
--- /dev/null
+++ README_qss_luxalgo_mtf_source_comparison.md
@@ -0,0 +1,38 @@
+# QSS and LuxAlgo’s support/resistance MTF model
+
+## Scope and source
+
+This review examines the publicly supplied Pine source on LuxAlgo’s [Support and Resistance Signals MTF page](https://www.luxalgo.com/library/indicator/support-and-resistance-signals-mtf/). The page describes a Vela indicator and also lists TradingView availability. The source reviewed is the one embedded in that page on 2026-12-18. Its SHA-256 is `5dc42fed8e37c691c862893cce7d8082114833b79cb40fccad87342263e37a82` when encoded as UTF-8. This identifies the reviewed text and does not establish that a separately distributed TradingView version is identical.
+
+The source header credits LuxAlgo and specifies CC BY-NC-SA 4.0. This report summarizes behavior and links to the original. No source was incorporated into QSS or executed. No compilation, chart inspection, backtest or profit verification was performed for the reference.
+
+## What the source actually does
+
+The following observations refer to the page’s source text, with line numbers counted from its opening license comment.
+
+1. **Detection and timeframes.** The chart-bar structure takes its prices and volume from the chart (lines 70–76, 124). The detection setting converts the selected interval to a minute count and scales the pivot length against the chart interval (lines 142–159). The pivot calls use that length on both sides (lines 224 and 286). The reviewed source contains no `request.security` call. A four-hour setting on a five-minute chart with length 15 gives a nominal 720 chart bars per side. This approximates elapsed trading bars through a longer chart window. It does not request confirmed four-hour OHLC candles. Session gaps, alignment and chart style can therefore matter.
+2. **Band construction.** A resistance box starts at the pivot’s earlier chart index after detection. Its width depends on the recent high-to-low range and a margin setting (lines 226–248). Support uses a corresponding lower-side construction (lines 286–310). A box drawn back to its pivot does not mean it was available at that pivot. The reference keeps arrays of prior zones and has an option to consider historical zones.
+3. **Interactions.** The source maintains state for breaks, tests, rejections and related interactions. Its optional false-breakout setting changes the price threshold for a break (lines 351 and 371, with corresponding support logic around line 522). Its test condition around line 399 can accept a close inside a resistance band. The QSS rejection rule requires a close beyond the opposite edge and a directional candle body. A visually similar marker can therefore represent a different rule.
+4. **Context and alerts.** Volume is compared with a moving average and used in contextual labels, including wick-related markings (lines 164–174 and 413–415). The break threshold inspected above is price based. The source includes alert calls and separate optional wick zones. The reviewed text has no explicit `barstate.isconfirmed` gate and uses a mixture of alert frequencies. Historical appearance alone cannot establish what a user saw during an open candle. TradingView explains that indicators update as realtime price or volume changes in its [execution model](https://www.tradingview.com/pine-script-docs/language/execution-model/).
+
+## Comparison with the Zone First Session draft
+
+| Question | LuxAlgo reference | QSS proposal |
+| --- | --- | --- |
+| Where did the band come from? | A chart-window pivot with a scaled detection length and range-based width | Confirmed daily, 4h and 1h requests, with wick-to-body or ATR boundaries |
+| When did we know it? | A box can begin at the earlier pivot index after detection | The panel records pivot and confirmation times; a newly available band is excluded on its first chart bar |
+| What does a break mean? | An optional margin changes the price threshold | A close crosses the band edge; the frozen band then waits for a later retest |
+| What does a rejection mean? | A test or rejection can use different within-band conditions | The candle touches the band and closes beyond the opposite edge and its own open |
+| What is shown? | Several interaction labels, historical boxes and optional wick zones | Nearby source bands, a highest-priority wait and a selected-event explanation |
+
+These differences matter when comparing screenshots. Neither a matching label nor a similar interval setting proves matching event times. The source review cannot establish that either implementation is profitable or that the reference behaves identically on TradingView.
+
+## Design decisions for QSS
+
+- **Keep the source and confirmation receipt.** Add an explicit explanation of the delay between a pivot and its confirmation in the first-use lesson. The current practice page includes that distinction.
+- **Keep the event vocabulary small.** The reference shows how many interactions can be labeled. QSS first use should continue to distinguish rejection, break, waiting, retest, cancellation and expiry. Use Detail for extra context.
+- **Treat volume and wick context as separate hypotheses.** A feed’s volume may be unavailable or represent ticks. A wick does not establish manipulation. Any future filter needs a definition, a source and separate evidence.
+- **Consider a historical-zone study only as a separate proposal.** A useful question is whether a reader can identify an older still-relevant band and its last confirmed interaction. Define retirement and priority first. The current draft uses a limited set of recent bands.
+- **Review the real chart when authorized.** Record exact source, symbol, chart style, interval, session and settings. Inspect what is visible during an open candle and after it closes. A later behavioral or performance comparison needs its own authorization and frozen assumptions.
+
+No QSS Pine logic changed as a result of this review. The reference’s labels and public description provide design inspiration. They supply no independently verified trade ledger or net performance result.
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -55,3 +55,7 @@
 ## Independent zone practice
 
 The starter now includes twelve fictional transfer examples covering both support and resistance, waiting and termination, source availability, priority and the limits of a candidate. A local check verified the fixture outcomes and exercised the interaction handlers with a simplified document model. This provides evidence for the examples and handlers only. Browser layout, assistive-technology use and uncoached reader comprehension remain unverified. The exercise does not calculate pivots, run a strategy or use market data.
+
+## Public source comparison
+
+Reviewed the publicly supplied LuxAlgo MTF source and documented how its chart-window pivot scaling, band construction and event conditions differ from the QSS proposal. The source was not run or compiled. The comparison supplies design evidence only. See README_qss_luxalgo_mtf_source_comparison.md.
--- FILES.sha256
+++ FILES.sha256
@@ -1,12 +1,13 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-c0fba2d9cab5c23b9ec77c0f4e312cc9cb373c322fbf65e2a70f60b0165c5425  QSS_START_HERE.html
+4e90bd32df458eec23422d831e7a3175d48b091aa1625bec5c887fa23b64daa7  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
+5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-c2415e1da505bcd9fb82c492abc6c23c08942787f2aaf472a5006e52817577ee  REVIEW_STATUS.md
+cf383fa279fe5125520a3ab3fca6562f677b5da9dcaaf59e7b83bfce028e07bf  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
```


## Selected-band display proposal · 2026-12-18

Created a separate local Zone Selected Band draft. It adds a dashed outline near the last bar for the panel’s selected band when within display range. The yellow highest-priority wait can be a different band. The source’s decision, plot, marker, alert and request sections match the First Session base as text. The new source SHA-256 is `3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54`. A fictional preview and local source checks passed. TradingView compilation, chart appearance and novice comprehension remain unverified. No trading test, replay, alert or order was initiated. The existing First Session sources remain unchanged.

The 20-file starter includes the separate draft, preview and notes. Its archive and incremental patch were verified. Apply this patch after the earlier portable patches to add the three files and update the start page, review status and manifest.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -41,6 +41,9 @@
 <li>Read the break, then the later wait and possible retest.</li>
 <li>Explain the panel’s candidate and hypothetical preview. A candidate does not establish an order or fill.</li>
 </ol>
+<details><summary>Optional selected-band display draft</summary>
+<p>The separate <a href="qss_zone_selected_band_preview.html">selected-band preview</a> illustrates a dashed outline for the panel’s band. Review the <a href="qss_zone_selected_band_draft.pine">Pine draft</a> and <a href="README_qss_zone_selected_band.md">notes</a>. This revision remains uncompiled.</p>
+</details>
 <details><summary>Review the Pine draft</summary>
 <p>Open <a href="qss_zone_first_session_draft.pine">Zone First Session source</a> in a text editor and read the <a href="README_qss_zone_first_session.md">design notes</a>. The guide uses prewritten examples. It cannot inspect your chart.</p>
 </details>
--- /dev/null
+++ qss_zone_selected_band_draft.pine
@@ -0,0 +1,558 @@
+//@version=6
+indicator("QSS Zone Retest Guide [Selected Band Draft]", shorttitle="Zone Trace", overlay=true, max_labels_count=12, max_boxes_count=1)
+
+// Local research draft. No orders, position tracking, or performance claims.
+// Standard-price zones from completed higher-timeframe candles only.
+
+string boundary = input.string("Wick to body", "Zone boundaries", options=["Wick to body", "Pivot ± ATR"], tooltip="Wick to body is a proposed single-pivot approximation. Pivot ± ATR follows the original module's band shape.")
+int leftBars = input.int(3, "Pivot bars on each left side", minval=1, maxval=20)
+int rightBars = input.int(3, "Pivot confirmation bars on the right", minval=1, maxval=20)
+int atrLength = input.int(14, "ATR length", minval=1, maxval=100)
+float widthAtr = input.float(0.20, "ATR band half-width", minval=0.01, step=0.01)
+int waitLimit = input.int(20, "Maximum 5-minute bars after break", minval=1, maxval=100)
+int stopBars = input.int(5, "Preview stop lookback", minval=1, maxval=100)
+float stopPad = input.float(0.10, "Preview stop padding in chart ATR", minval=0, step=0.05)
+float targetR = input.float(2.0, "Preview target in R", minval=0.25, step=0.25)
+string panelView = input.string("First use", "Panel view", options=["First use", "Guided", "Detail"], tooltip="First use explains the current band and next condition. Guided and Detail retain the fuller receipt.")
+bool showMarkers = input.bool(true, "Show candidate markers", tooltip="Display only. Hiding markers does not turn off candidate alert conditions.")
+bool showZoneLabels = input.bool(true, "Label source zones")
+bool showSelectedOutline = input.bool(true, "Outline selected band", tooltip="Display only. Draws a dashed outline for the band named in the panel near the last bar when it is in display range. The chart right margin may clip the outline.")
+bool showAllBands = input.bool(false, "Show all eligible bands", tooltip="Display only. Nearby mode hides bands farther than the selected chart ATR distance.")
+float bandDistanceAtr = input.float(6.0, "Nearby band distance in chart ATR", minval=0.5, step=0.5, tooltip="Distance from the last closed price to the nearest band edge. Applies to source bands and the yellow waiting band.")
+bool showMarkerWords = input.bool(false, "Add words to candidate markers", tooltip="Display only. Triangles show rejection and circles show retest. The panel explains the selected event.")
+
+// A pivot becomes known only after rightBars source candles close.
+// Each returned value is offset one source bar with lookahead_on.
+f_levels() =>
+    float ph = ta.pivothigh(high, leftBars, rightBars)
+    float pl = ta.pivotlow(low, leftBars, rightBars)
+    float a = ta.atr(atrLength)
+    float rLoAtPivot = boundary == "Wick to body" ? math.max(open[rightBars], close[rightBars]) : ph - a[rightBars] * widthAtr
+    float rHiAtPivot = boundary == "Wick to body" ? high[rightBars] : ph + a[rightBars] * widthAtr
+    float sLoAtPivot = boundary == "Wick to body" ? low[rightBars] : pl - a[rightBars] * widthAtr
+    float sHiAtPivot = boundary == "Wick to body" ? math.min(open[rightBars], close[rightBars]) : pl + a[rightBars] * widthAtr
+    float rLo = ta.valuewhen(not na(ph), rLoAtPivot, 0)
+    float rHi = ta.valuewhen(not na(ph), rHiAtPivot, 0)
+    int rTime = ta.valuewhen(not na(ph), time[rightBars], 0)
+    int rKnown = ta.valuewhen(not na(ph), time_close, 0)
+    float sLo = ta.valuewhen(not na(pl), sLoAtPivot, 0)
+    float sHi = ta.valuewhen(not na(pl), sHiAtPivot, 0)
+    int sTime = ta.valuewhen(not na(pl), time[rightBars], 0)
+    int sKnown = ta.valuewhen(not na(pl), time_close, 0)
+    [rLo[1], rHi[1], rTime[1], rKnown[1], sLo[1], sHi[1], sTime[1], sKnown[1]]
+
+string standardSymbol = ticker.standard(syminfo.tickerid)
+[dRL, dRH, dRT, dRK, dSL, dSH, dST, dSK] = request.security(standardSymbol, "1D", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
+[hRL, hRH, hRT, hRK, hSL, hSH, hST, hSK] = request.security(standardSymbol, "240", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
+[mRL, mRH, mRT, mRK, mSL, mSH, mST, mSK] = request.security(standardSymbol, "60", f_levels(), gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
+
+// Regular-price, 5-minute charts are the review configuration.
+// chart.is_standard also accepts some non-candlestick styles. Select candles.
+bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5
+
+// Fixed lane order gives daily priority over 4-hour over 1-hour.
+// Within an interval resistance precedes support when bands overlap.
+array<float> lows = array.from(dRL, dSL, hRL, hSL, mRL, mSL)
+array<float> highs = array.from(dRH, dSH, hRH, hSH, mRH, mSH)
+array<int> pivotTimes = array.from(dRT, dST, hRT, hST, mRT, mST)
+array<int> knownTimes = array.from(dRK, dSK, hRK, hSK, mRK, mSK)
+array<string> names = array.from("Daily resistance", "Daily support", "4h resistance", "4h support", "1h resistance", "1h support")
+array<string> tags = array.from("D res", "D sup", "4h res", "4h sup", "1h res", "1h sup")
+
+var array<int> seenPivot = array.new_int(6, na)
+var array<bool> waiting = array.new_bool(6, false)
+var array<int> breakBar = array.new_int(6, na)
+var array<float> frozenLo = array.new_float(6, na)
+var array<float> frozenHi = array.new_float(6, na)
+var array<int> frozenPivot = array.new_int(6, na)
+var array<int> frozenKnown = array.new_int(6, na)
+
+array<bool> visible = array.new_bool(6, false)
+array<bool> fresh = array.new_bool(6, false)
+for i = 0 to 5
+    float lo = array.get(lows, i)
+    float hi = array.get(highs, i)
+    int pt = array.get(pivotTimes, i)
+    int oldPt = array.get(seenPivot, i)
+    array.set(fresh, i, not na(pt) and (na(oldPt) or pt != oldPt))
+    bool eligible = usable and not na(pt) and not na(lo) and not na(hi) and hi - lo >= syminfo.mintick
+    if eligible
+        for j = 0 to 5
+            if j < i and array.get(visible, j)
+                if lo <= array.get(highs, j) and hi >= array.get(lows, j)
+                    eligible := false
+    array.set(visible, i, eligible)
+
+f_price(float p) =>
+    na(p) ? "—" : str.tostring(p, format.mintick)
+
+f_time(int t) =>
+    na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)
+
+f_band(float lo, float hi) =>
+    f_price(lo) + "–" + f_price(hi)
+
+// Display filter only. The decision engine continues to use all eligible bands.
+f_near(float lo, float hi, float price, float atr) =>
+    bool valid = not na(lo) and not na(hi)
+    float gap = valid ? math.max(math.max(lo - price, price - hi), 0.0) : na
+    valid and (showAllBands or (not na(price) and not na(atr) and atr > 0 and gap <= atr * bandDistanceAtr))
+
+// Keep the guide readable without letting long sentences cover the chart.
+f_wrap(string value, int limit) =>
+    string result = ""
+    array<string> paragraphs = str.split(value, "\n")
+    for p = 0 to array.size(paragraphs) - 1
+        if p > 0
+            result += "\n"
+        string line = ""
+        array<string> words = str.split(array.get(paragraphs, p), " ")
+        for w = 0 to array.size(words) - 1
+            string word = array.get(words, w)
+            if line != "" and str.length(line) + 1 + str.length(word) > limit
+                result += line + "\n"
+                line := word
+            else
+                line += (line == "" ? "" : " ") + word
+        result += line
+    result
+
+float chartAtr = ta.atr(atrLength)
+// Keep the display filter steady while the current candle is open.
+float displayPrice = barstate.isconfirmed ? close : close[1]
+float displayAtr = barstate.isconfirmed ? chartAtr : chartAtr[1]
+float swingLow = ta.lowest(low, stopBars)
+float swingHigh = ta.highest(high, stopBars)
+
+var string closedText = "Waiting for a closed 5-minute bar"
+var string eventText = "No event recorded"
+var string watchText = "Waiting for confirmed zones"
+var string bandText = "No eligible band"
+var string originText = "No source receipt"
+var string previewText = "No candidate on this closed bar"
+var string endedText = "No wait has ended"
+var string sourceNote = ""
+var string allWaitText = "No active waits"
+var string firstNow = "Waiting for a closed 5-minute bar"
+var string firstNext = "Select regular 5-minute candles and wait for a confirmed band."
+var float focusLo = na
+var float focusHi = na
+bool longCandidateNow = false
+bool shortCandidateNow = false
+int candidatePattern = 0
+
+if barstate.isconfirmed and usable
+    closedText := f_time(time_close) + " " + syminfo.timezone
+    focusLo := na
+    focusHi := na
+    int chosenKind = 0
+    int chosenScore = 0
+    int chosenLane = -1
+    int chosenDir = 0
+    int chosenPattern = 0
+    float chosenLo = na
+    float chosenHi = na
+    int chosenPivot = na
+    int chosenKnown = na
+    string chosenText = ""
+    bool endedThisBar = false
+    int eventCount = 0
+
+    for i = 0 to 5
+        bool resistance = i % 2 == 0
+        bool wasWaiting = array.get(waiting, i)
+        float lo = array.get(lows, i)
+        float hi = array.get(highs, i)
+        int pt = array.get(pivotTimes, i)
+        int known = array.get(knownTimes, i)
+        int kind = 0
+        int direction = 0
+        int pattern = 0
+        string reason = ""
+        float eventLo = lo
+        float eventHi = hi
+        int eventPivot = pt
+        int eventKnown = known
+
+        if wasWaiting
+            float wLo = array.get(frozenLo, i)
+            float wHi = array.get(frozenHi, i)
+            int age = bar_index - array.get(breakBar, i)
+            int side = resistance ? 1 : -1
+            eventLo := wLo
+            eventHi := wHi
+            eventPivot := array.get(frozenPivot, i)
+            eventKnown := array.get(frozenKnown, i)
+            bool cancelled = side == 1 ? close < wLo : close > wHi
+            bool touched = low <= wHi and high >= wLo
+            bool confirmed = side == 1 ? close > wHi and close > open : close < wLo and close < open
+            if age > waitLimit
+                kind := 1
+                reason := "Retest wait expired"
+            else if cancelled
+                kind := 1
+                reason := "Retest wait cancelled beyond the band"
+            else if age > 0 and touched and confirmed
+                kind := 3
+                pattern := 2
+                direction := side
+                reason := side == 1 ? "Long break-retest candidate" : "Short break-retest candidate"
+            if kind > 0
+                array.set(waiting, i, false)
+                if not endedThisBar
+                    endedText := array.get(names, i) + " · " + f_band(wLo, wHi) + " · age " + str.tostring(age) + " · " + reason + " · " + f_time(time_close)
+                    endedThisBar := true
+        else if array.get(visible, i) and not array.get(fresh, i)
+            bool broke = resistance ? close > hi and close[1] <= hi : close < lo and close[1] >= lo
+            bool touched = low <= hi and high >= lo
+            bool rejected = resistance ? touched and close < lo and close < open : touched and close > hi and close > open
+            if broke
+                kind := 2
+                direction := resistance ? 1 : -1
+                reason := direction == 1 ? "Break above · waiting for a later retest" : "Break below · waiting for a later retest"
+                array.set(waiting, i, true)
+                array.set(breakBar, i, bar_index)
+                array.set(frozenLo, i, lo)
+                array.set(frozenHi, i, hi)
+                array.set(frozenPivot, i, pt)
+                array.set(frozenKnown, i, known)
+            else if rejected
+                kind := 3
+                pattern := 1
+                direction := resistance ? -1 : 1
+                reason := direction == 1 ? "Long zone-rejection candidate" : "Short zone-rejection candidate"
+
+        if kind > 0
+            eventCount += 1
+            if kind == 3
+                longCandidateNow := longCandidateNow or direction == 1
+                shortCandidateNow := shortCandidateNow or direction == -1
+            // Candidates first, then breaks, then ended waits.
+            // Within a class the higher source interval is displayed first.
+            int score = kind * 10 + 6 - i
+            if score > chosenScore
+                chosenScore := score
+                chosenKind := kind
+                chosenLane := i
+                chosenDir := direction
+                chosenPattern := pattern
+                chosenLo := eventLo
+                chosenHi := eventHi
+                chosenPivot := eventPivot
+                chosenKnown := eventKnown
+                chosenText := reason
+        array.set(seenPivot, i, pt)
+
+    bool conflict = longCandidateNow and shortCandidateNow
+    previewText := "No candidate on this closed bar"
+    if conflict
+        eventText := "Both directions matched · no candidate selected"
+        previewText := "No preview because directions conflict"
+        longCandidateNow := false
+        shortCandidateNow := false
+    else if chosenLane >= 0
+        eventText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\n" + chosenText
+        if eventCount > 1
+            eventText += " · " + str.tostring(eventCount) + " events on this bar"
+        if chosenKind == 3
+            candidatePattern := chosenPattern
+            float stop = chosenDir == 1 ? swingLow - chartAtr * stopPad : swingHigh + chartAtr * stopPad
+            float risk = chosenDir == 1 ? close - stop : stop - close
+            if not na(risk) and risk > syminfo.mintick
+                float target = close + chosenDir * risk * targetR
+                previewText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi) + "\nClose " + f_price(close) + " · stop " + f_price(stop) + " · target " + f_price(target) + "\n1R = " + f_price(risk) + " in price"
+            else
+                previewText := "Pattern matched · preview distance unavailable"
+    else
+        eventText := "No qualifying event on the last closed bar"
+
+    // Show the highest-priority active wait, even if a newer pivot replaced
+    // its original band. The frozen wait remains independent of display bands.
+    int active = -1
+    for i = 0 to 5
+        if active == -1 and array.get(waiting, i)
+            active := i
+    if active >= 0
+        float wLo = array.get(frozenLo, active)
+        float wHi = array.get(frozenHi, active)
+        bool longWait = active % 2 == 0
+        int age = bar_index - array.get(breakBar, active)
+        watchText := (longWait ? "Wait for a later touch and close above " + f_price(wHi) : "Wait for a later touch and close below " + f_price(wLo))
+        watchText += longWait ? " and above the candle open. Cancels below " + f_price(wLo) : " and below the candle open. Cancels above " + f_price(wHi)
+        watchText += " · age " + str.tostring(age) + "/" + str.tostring(waitLimit) + " bars"
+        focusLo := wLo
+        focusHi := wHi
+        bandText := "Frozen " + array.get(names, active) + " · " + f_band(wLo, wHi)
+        originText := "Pivot " + f_time(array.get(frozenPivot, active)) + "\nConfirmed " + f_time(array.get(frozenKnown, active))
+        if chosenLane < 0
+            bool touchedWait = low <= wHi and high >= wLo
+            bool closedOnSide = longWait ? close > wHi : close < wLo
+            eventText := not touchedWait ? "No touch of the watched frozen band" : not closedOnSide ? "Touched the watched band · close has not returned to the breakout side" : "Touched the watched band · candle body has not confirmed the direction"
+    else if chosenLane >= 0
+        bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
+        originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
+        watchText := chosenKind == 3 ? "Review the candidate and its preview. No order was placed." : "Wait for a new confirmed reaction."
+    else
+        int nearest = -1
+        float distance = na
+        for i = 0 to 5
+            if array.get(visible, i)
+                float lo = array.get(lows, i)
+                float hi = array.get(highs, i)
+                float d = close < lo ? lo - close : close > hi ? close - hi : 0.0
+                if na(distance) or d < distance
+                    nearest := i
+                    distance := d
+        if nearest >= 0
+            float lo = array.get(lows, nearest)
+            float hi = array.get(highs, nearest)
+            focusLo := lo
+            focusHi := hi
+            bandText := array.get(names, nearest) + " · " + f_band(lo, hi)
+            originText := "Pivot " + f_time(array.get(pivotTimes, nearest)) + "\nConfirmed " + f_time(array.get(knownTimes, nearest))
+            bool isR = nearest % 2 == 0
+            watchText := isR ? "For rejection, touch and close below " + f_price(lo) + " and below the open. A close above " + f_price(hi) + " can start a retest wait." : "For rejection, touch and close above " + f_price(hi) + " and above the open. A close below " + f_price(lo) + " can start a retest wait."
+            if array.get(fresh, nearest)
+                watchText := "This band is newly available. Wait for a later closed bar."
+                eventText := "New confirmed band · first chart bar is excluded from candidates"
+            else if low > hi or high < lo
+                eventText := "No touch of the nearest eligible band"
+            else if isR
+                eventText := close >= lo ? "Touched the nearest band · no bearish close below it" : "Closed below the band · candle body was not bearish"
+            else
+                eventText := close <= hi ? "Touched the nearest band · no bullish close above it" : "Closed above the band · candle body was not bullish"
+        else
+            bandText := "No eligible confirmed band"
+            originText := "A pivot needs enough source bars and a nonzero band."
+            watchText := "Wait for a confirmed pivot with a usable band."
+    // Keep the explanation, band, source receipt and preview on the same
+    // selected event when another lane also has an active wait.
+    if conflict
+        focusLo := na
+        focusHi := na
+        bandText := "Multiple bands · no candidate selected"
+        originText := "No single source band selected"
+        watchText := "Both directions matched. Wait for a later closed bar."
+    else if chosenLane >= 0
+        focusLo := chosenLo
+        focusHi := chosenHi
+        bandText := array.get(names, chosenLane) + " · " + f_band(chosenLo, chosenHi)
+        originText := "Pivot " + f_time(chosenPivot) + "\nConfirmed " + f_time(chosenKnown)
+        if chosenKind == 3
+            watchText := "Review this candidate and its preview. No order was placed."
+        else if chosenKind == 2
+            watchText := chosenDir == 1 ? "Wait for a later touch and close above " + f_price(chosenHi) + " and above the candle open. Cancels below " + f_price(chosenLo) : "Wait for a later touch and close below " + f_price(chosenLo) + " and below the candle open. Cancels above " + f_price(chosenHi)
+        else
+            watchText := "This wait ended. A new break is needed before another retest."
+
+    int countVisible = 0
+    int countWait = 0
+    string waits = ""
+    for i = 0 to 5
+        countVisible += array.get(visible, i) and not array.get(fresh, i) ? 1 : 0
+        if array.get(waiting, i)
+            countWait += 1
+            waits += (waits == "" ? "" : "\n") + array.get(names, i) + " · " + f_band(array.get(frozenLo, i), array.get(frozenHi, i)) + " · age " + str.tostring(bar_index - array.get(breakBar, i))
+    if chosenLane >= 0 and countWait > 0
+        int otherWaits = not conflict and chosenKind == 2 ? countWait - 1 : countWait
+        if otherWaits > 0
+            watchText += " · " + str.tostring(otherWaits) + " additional wait(s) listed in Detail."
+    sourceNote := str.tostring(countVisible) + " eligible bands · " + str.tostring(countWait) + " active waits"
+    allWaitText := countWait == 0 ? "No active waits" : waits
+
+    // First-use wording follows the existing selected event and wait state.
+    // It does not participate in candidate selection or alert conditions.
+    if conflict
+        firstNow := "Both directions matched. No candidate selected."
+        firstNext := "Wait for another closed candle and read its result."
+    else if chosenKind == 3
+        firstNow := (chosenDir == 1 ? "Long" : "Short") + (chosenPattern == 1 ? " rejection candidate" : " retest candidate")
+        firstNext := "The closed candle matched this rule. Review the band and hypothetical preview."
+    else if chosenKind == 2
+        firstNow := chosenDir == 1 ? "Close above the band · retest wait started" : "Close below the band · retest wait started"
+        firstNext := watchText
+    else if chosenKind == 1
+        firstNow := chosenText
+        firstNext := "This wait ended. A later retest needs a new break first."
+    else if countWait > 0
+        firstNow := "Waiting for a later retest"
+        firstNext := watchText
+    else
+        firstNow := eventText
+        firstNext := watchText
+
+color dailyColor = color.rgb(151, 119, 222)
+color fourColor = color.rgb(71, 151, 218)
+color hourColor = color.rgb(46, 171, 148)
+bool v0 = array.get(visible, 0) and not array.get(fresh, 0) and f_near(array.get(lows, 0), array.get(highs, 0), displayPrice, displayAtr)
+bool v1 = array.get(visible, 1) and not array.get(fresh, 1) and f_near(array.get(lows, 1), array.get(highs, 1), displayPrice, displayAtr)
+bool v2 = array.get(visible, 2) and not array.get(fresh, 2) and f_near(array.get(lows, 2), array.get(highs, 2), displayPrice, displayAtr)
+bool v3 = array.get(visible, 3) and not array.get(fresh, 3) and f_near(array.get(lows, 3), array.get(highs, 3), displayPrice, displayAtr)
+bool v4 = array.get(visible, 4) and not array.get(fresh, 4) and f_near(array.get(lows, 4), array.get(highs, 4), displayPrice, displayAtr)
+bool v5 = array.get(visible, 5) and not array.get(fresh, 5) and f_near(array.get(lows, 5), array.get(highs, 5), displayPrice, displayAtr)
+p0a = plot(v0 ? dRL : na, "Daily resistance lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p0b = plot(v0 ? dRH : na, "Daily resistance upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p1a = plot(v1 ? dSL : na, "Daily support lower", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p1b = plot(v1 ? dSH : na, "Daily support upper", color=dailyColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p2a = plot(v2 ? hRL : na, "4h resistance lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p2b = plot(v2 ? hRH : na, "4h resistance upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p3a = plot(v3 ? hSL : na, "4h support lower", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p3b = plot(v3 ? hSH : na, "4h support upper", color=fourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p4a = plot(v4 ? mRL : na, "1h resistance lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p4b = plot(v4 ? mRH : na, "1h resistance upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p5a = plot(v5 ? mSL : na, "1h support lower", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+p5b = plot(v5 ? mSH : na, "1h support upper", color=hourColor, style=plot.style_linebr, display=display.all - display.price_scale - display.status_line)
+fill(p0a, p0b, color=color.new(dailyColor, 86), fillgaps=false)
+fill(p1a, p1b, color=color.new(dailyColor, 86), fillgaps=false)
+fill(p2a, p2b, color=color.new(fourColor, 87), fillgaps=false)
+fill(p3a, p3b, color=color.new(fourColor, 87), fillgaps=false)
+fill(p4a, p4b, color=color.new(hourColor, 88), fillgaps=false)
+fill(p5a, p5b, color=color.new(hourColor, 88), fillgaps=false)
+
+int pendingLane = -1
+for i = 0 to 5
+    if usable and pendingLane == -1 and array.get(waiting, i)
+        pendingLane := i
+
+// Separate plots prevent a line connecting unrelated frozen bands when the
+// highest-priority active wait changes source or direction.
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
+fill(w0a, w0b, color=color.new(color.yellow, 91), fillgaps=false)
+fill(w1a, w1b, color=color.new(color.yellow, 91), fillgaps=false)
+fill(w2a, w2b, color=color.new(color.yellow, 91), fillgaps=false)
+fill(w3a, w3b, color=color.new(color.yellow, 91), fillgaps=false)
+fill(w4a, w4b, color=color.new(color.yellow, 91), fillgaps=false)
+fill(w5a, w5b, color=color.new(color.yellow, 91), fillgaps=false)
+
+plotshape(showMarkers and not showMarkerWords and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny)
+plotshape(showMarkers and not showMarkerWords and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny)
+plotshape(showMarkers and not showMarkerWords and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny)
+plotshape(showMarkers and not showMarkerWords and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny)
+plotshape(showMarkers and showMarkerWords and longCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Long rejection candidate with words", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text="Reject ↑", textcolor=chart.fg_color)
+plotshape(showMarkers and showMarkerWords and shortCandidateNow and candidatePattern == 1 and barstate.isconfirmed, title="Short rejection candidate with words", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text="Reject ↓", textcolor=chart.fg_color)
+plotshape(showMarkers and showMarkerWords and longCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Long retest candidate with words", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny, text="Retest ↑", textcolor=chart.fg_color)
+plotshape(showMarkers and showMarkerWords and shortCandidateNow and candidatePattern == 2 and barstate.isconfirmed, title="Short retest candidate with words", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="Retest ↓", textcolor=chart.fg_color)
+alertcondition(longCandidateNow and barstate.isconfirmed, "Zone long candidate", "QSS zone study: long candidate on {{ticker}}. No order placed.")
+alertcondition(shortCandidateNow and barstate.isconfirmed, "Zone short candidate", "QSS zone study: short candidate on {{ticker}}. No order placed.")
+
+var box selectedOutline = na
+var array<label> zoneLabels = array.new<label>(6, na)
+var table panel = table.new(position.bottom_right, 2, panelView == "Detail" ? 11 : 7, border_width=1, border_color=color.new(color.gray, 60))
+if barstate.islast
+    for i = 0 to 5
+        label prior = array.get(zoneLabels, i)
+        if not na(prior)
+            label.delete(prior)
+        label newLabel = na
+        if usable and showZoneLabels and array.get(visible, i) and not array.get(fresh, i) and f_near(array.get(lows, i), array.get(highs, i), displayPrice, displayAtr)
+            color c = i < 2 ? dailyColor : i < 4 ? fourColor : hourColor
+            newLabel := label.new(bar_index + 2, (array.get(lows, i) + array.get(highs, i)) / 2, array.get(tags, i), xloc=xloc.bar_index, style=label.style_label_left, color=c, textcolor=color.white, size=size.tiny)
+        array.set(zoneLabels, i, newLabel)
+    color head = color.rgb(38, 51, 68)
+    color body = color.rgb(20, 29, 40)
+    string status = usable ? eventText : "Paused · use a standard 5-minute chart"
+    bool exampleInputs = boundary == "Wick to body" and leftBars == 3 and rightBars == 3 and atrLength == 14 and widthAtr == 0.20 and waitLimit == 20 and stopBars == 5 and stopPad == 0.10 and targetR == 2.0
+    string headerNote = usable ? "Study · no orders\n" + (exampleInputs ? "Example inputs" : "Custom inputs") + " · confirm candles" : "Paused · select 5m candles"
+    if usable and not showMarkers
+        headerNote += "\nCandidate markers hidden"
+    if usable and not showZoneLabels
+        headerNote += "\nSource labels hidden"
+    if usable and not showSelectedOutline
+        headerNote += "\nSelected outline hidden"
+    if panelView == "Detail"
+        headerNote := standardSymbol + " · " + boundary + "\n" + headerNote
+    // A selected frozen band can be absent from the plots even when nearby.
+    // Compare its edges with the source and highest-priority wait plot series.
+    bool focusExists = usable and not na(focusLo) and not na(focusHi)
+    bool focusInRange = focusExists and f_near(focusLo, focusHi, displayPrice, displayAtr)
+    bool focusOnPlot = false
+    if focusInRange
+        array<bool> sourcePlots = array.from(v0, v1, v2, v3, v4, v5)
+        for i = 0 to 5
+            if array.get(sourcePlots, i) and array.get(lows, i) == focusLo and array.get(highs, i) == focusHi
+                focusOnPlot := true
+        if pendingLane >= 0
+            if f_near(array.get(frozenLo, pendingLane), array.get(frozenHi, pendingLane), displayPrice, displayAtr) and array.get(frozenLo, pendingLane) == focusLo and array.get(frozenHi, pendingLane) == focusHi
+                focusOnPlot := true
+    bool displayRangeReady = showAllBands or (not na(displayPrice) and not na(displayAtr) and displayAtr > 0)
+    // A right-edge display aid for the panel selection. It does not change
+    // source bands, waiting states, candidate selection or alert conditions.
+    bool outlineVisible = showSelectedOutline and focusInRange
+    if outlineVisible
+        int outlineLeft = barstate.isconfirmed ? bar_index : math.max(0, bar_index - 1)
+        int outlineRight = bar_index + 4
+        if na(selectedOutline)
+            selectedOutline := box.new(outlineLeft, focusHi, outlineRight, focusLo, xloc=xloc.bar_index, border_color=chart.fg_color, border_width=2, border_style=line.style_dashed, bgcolor=color.new(chart.fg_color, 94))
+        else
+            box.set_left(selectedOutline, outlineLeft)
+            box.set_right(selectedOutline, outlineRight)
+            box.set_top(selectedOutline, focusHi)
+            box.set_bottom(selectedOutline, focusLo)
+            box.set_border_color(selectedOutline, chart.fg_color)
+            box.set_bgcolor(selectedOutline, color.new(chart.fg_color, 94))
+    else if not na(selectedOutline)
+        box.delete(selectedOutline)
+        selectedOutline := na
+    string focusNote = not focusExists ? "" : not displayRangeReady ? "\nChart display range unavailable" : not focusInRange ? "\nOutside chart band display range" : outlineVisible ? "\nDashed outline = selected band" : not focusOnPlot ? "\nSelected band has no current plot" : ""
+    if panelView == "First use"
+        string firstBand = bandText + focusNote
+        string firstHeader = usable ? "Study only · " + (exampleInputs ? "example inputs" : "custom inputs") + "\nConfirm regular 5-minute candles" : "Paused · select regular 5-minute candles"
+        table.cell(panel, 0, 0, "QSS Zone · first use", bgcolor=head, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 1, 0, f_wrap(firstHeader, 38), bgcolor=head, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 1, "Bar closed", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 1, f_wrap(usable ? closedText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 2, "Now", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 2, f_wrap(usable ? firstNow : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 3, "Which band", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 3, f_wrap(usable ? firstBand + "\n" + originText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 4, "Next check", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 4, f_wrap(usable ? firstNext : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 5, f_wrap(usable ? previewText + "\nNo order placed" : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 6, "Chart marks", bgcolor=head, text_color=color.white)
+        string firstMarks = "Triangle = rejection; circle = retest. Below = long; above = short. Yellow = highest-priority wait."
+        if not showMarkers
+            firstMarks += " Candidate markers hidden."
+        if not showZoneLabels
+            firstMarks += " Source labels hidden."
+        if showSelectedOutline
+            firstMarks += " Dashed outline = selected band."
+        else
+            firstMarks += " Selected outline hidden."
+        table.cell(panel, 1, 6, f_wrap(firstMarks + "\nMore in Guided or Detail", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
+    else
+        table.cell(panel, 0, 0, "QSS Zone Guide", bgcolor=head, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 1, 0, headerNote, bgcolor=head, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 1, "Last closed bar", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 1, usable ? f_wrap(closedText, 38) : "Standard 5-minute chart required", bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 2, "What happened", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 2, f_wrap(status, 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 3, "What to watch", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 3, f_wrap(usable ? watchText : "Select regular candles and the 5-minute interval.", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 4, "Band", bgcolor=head, text_color=color.white)
+        string bandDisplayText = bandText + focusNote
+        table.cell(panel, 1, 4, f_wrap(usable ? bandDisplayText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 5, "Preview only", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 5, f_wrap(usable ? previewText : "Paused", 38), bgcolor=body, text_color=color.white, text_halign=text.align_left)
+        table.cell(panel, 0, 6, "Chart key", bgcolor=head, text_color=color.white)
+        table.cell(panel, 1, 6, "D purple · 4h blue · 1h teal\nres = resistance · sup = support\nYellow = highest-priority wait\nTriangle = rejection · circle = retest\nBelow/above bar = long/short\n" + (showAllBands ? "All eligible bands enabled" : "Nearby bands only"), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
+        if panelView == "Detail"
+            table.cell(panel, 0, 7, "Source", bgcolor=head, text_color=color.white)
+            table.cell(panel, 1, 7, f_wrap(usable ? originText + "\n" + sourceNote : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
+            table.cell(panel, 0, 8, "Active waits", bgcolor=head, text_color=color.white)
+            table.cell(panel, 1, 8, f_wrap(usable ? allWaitText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
+            table.cell(panel, 0, 9, "Last ended wait", bgcolor=head, text_color=color.white)
+            table.cell(panel, 1, 9, f_wrap(usable ? endedText : "Paused", 38), bgcolor=body, text_color=color.silver, text_halign=text.align_left)
+            table.cell(panel, 0, 10, "Study only", bgcolor=head, text_color=color.white)
+            table.cell(panel, 1, 10, "Candidates are not orders or fills.", bgcolor=body, text_color=color.silver, text_halign=text.align_left)
--- /dev/null
+++ qss_zone_selected_band_preview.html
@@ -0,0 +1,94 @@
+<!doctype html>
+<html lang="en">
+<head>
+<meta charset="utf-8">
+<meta name="viewport" content="width=device-width, initial-scale=1">
+<title>QSS Selected Band Preview</title>
+<style>
+:root{color-scheme:dark;--bg:#101722;--card:#1b2839;--line:#52687e;--ink:#f4f7fa;--muted:#c4d2df;--accent:#9edcff;--gold:#ffdb89}
+*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,sans-serif}main{max-width:920px;margin:auto;padding:24px 16px 48px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(2rem,5vw,3rem);line-height:1.15}a{color:var(--accent)}.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:16px 0}.note{border-left:4px solid var(--gold);padding:10px 14px;background:#29271f;border-radius:5px}.muted{color:var(--muted)}.grid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(220px,1fr);gap:16px;align-items:start}svg{width:100%;height:auto;background:#101b29;border:1px solid var(--line);border-radius:9px}select{font:inherit;color:var(--ink);background:#25364b;border:1px solid #8298ae;border-radius:8px;padding:8px;max-width:100%}label{display:block;margin:8px 0}input{accent-color:#9edcff}a:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--gold);outline-offset:3px}dl{margin:0}dt{font-weight:700;color:var(--accent)}dd{margin:0 0 12px;white-space:pre-line}.key{display:flex;gap:10px;flex-wrap:wrap;color:var(--muted);font-size:.9rem}.sw{display:inline-block;width:13px;height:13px;border:1px solid white;margin-right:4px}.dash{border:2px dashed white}@media(max-width:680px){.grid{grid-template-columns:1fr}.card{padding:13px}}
+</style>
+</head>
+<body><main>
+<p><a href="QSS_START_HERE.html">Study starter</a> · <a href="README_qss_zone_selected_band.md">Draft notes</a></p>
+<h1>Selected band preview</h1>
+<p class="note">This fictional schematic illustrates the proposed display. It does not run Pine, read market data or show a TradingView screenshot.</p>
+<section class="card">
+<h2>Compare the display states</h2>
+<label for="case"><strong>Example</strong></label>
+<select id="case">
+<option value="source">A current source band</option>
+<option value="frozen">A frozen band and another active wait</option>
+<option value="far">A band outside the nearby range</option>
+<option value="empty">No eligible band</option>
+</select>
+<label><input id="outline" type="checkbox" checked> Outline selected band</label>
+<label><input id="margin" type="checkbox" checked> Show space to the right of the last bar</label>
+<div class="grid">
+<div>
+<svg id="chart" viewBox="0 0 480 285" role="img" aria-labelledby="chart-title chart-desc"><title id="chart-title">Fictional chart display</title><desc id="chart-desc"></desc></svg>
+<p class="key"><span><i class="sw" style="background:#469ad6"></i>Source band</span><span><i class="sw" style="background:#ffdb89"></i>Highest-priority wait</span><span><i class="sw dash"></i>Selected outline</span></p>
+</div>
+<div><h3>Panel explanation</h3><dl id="panel"></dl></div>
+</div>
+<p id="explanation" class="muted" aria-live="polite"></p>
+</section>
+<section class="card">
+<h2>What to inspect on the real chart</h2>
+<ol>
+<li>Check whether the prices in Which band match the dashed outline.</li>
+<li>When another wait is active, compare its yellow band with the panel selection.</li>
+<li>Check whether the right margin hides the outline. The panel keeps the price range.</li>
+<li>Check the display-range warning and the outline-disabled setting.</li>
+</ol>
+<p>The Pine draft remains uncompiled and uninspected. Actual chart scaling, drawing visibility and panel placement can differ.</p>
+</section>
+</main>
+<script id="preview-core">
+const states={
+ source:{selected:[100,101],source:[100,101],wait:null,price:101.6,atr:1,name:"4h resistance",explain:"The selected band is also a current source band."},
+ frozen:{selected:[100,101],source:[103,104],wait:[98,99],price:101.8,atr:1,name:"4h resistance · frozen event",explain:"The selected frozen event has no current source plot. A different wait has yellow chart priority."},
+ far:{selected:[110,111],source:[110,111],wait:null,price:102,atr:1,name:"4h resistance",explain:"The selected band is more than six ATR from the last close, so nearby mode hides the drawing."},
+ empty:{selected:null,source:null,wait:null,price:101.6,atr:1,name:"No eligible band",explain:"There is no selected band to outline."}
+};
+function displayState(s,enabled){
+ const gap=s.selected?Math.max(s.selected[0]-s.price,s.price-s.selected[1],0):null;
+ const inRange=gap!==null&&gap<=6*s.atr;
+ const outline=enabled&&inRange;
+ const same=(a,b)=>!!a&&!!b&&a[0]===b[0]&&a[1]===b[1];
+ const plotted=inRange&&(same(s.selected,s.source)||same(s.selected,s.wait));
+ const note=!s.selected?"":!inRange?"Outside chart band display range":outline?"Dashed outline = selected band":!plotted?"Selected band has no current plot":"";
+ return {inRange,outline,note};
+}
+</script>
+<script id="preview-ui">
+const $=id=>document.getElementById(id),ns="http://www.w3.org/2000/svg";
+function add(tag,attrs,value){const n=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,String(v));if(value!==undefined)n.textContent=value;$("chart").append(n);}
+function render(){
+ const s=states[$("case").value],d=displayState(s,$("outline").checked),margin=$("margin").checked;
+ const svg=$("chart");while(svg.children.length>2)svg.lastChild.remove();
+ const edge=margin?360:460, min=97,max=105,y=p=>242-(p-min)/(max-min)*215;
+ for(let p=97;p<=105;p++){add("line",{x1:46,x2:edge,y1:y(p),y2:y(p),stroke:"#34495c"});add("text",{x:40,y:y(p)+4,fill:"#c4d2df","text-anchor":"end","font-size":13},p.toFixed(0));}
+ const near=b=>b&&Math.max(b[0]-s.price,s.price-b[1],0)<=6*s.atr&&b[0]>=min&&b[1]<=max;
+ function band(b,color){if(near(b))add("rect",{x:46,y:y(b[1]),width:edge-46,height:y(b[0])-y(b[1]),fill:color,"fill-opacity":.22,stroke:color});}
+ band(s.source,"#469ad6");band(s.wait,"#ffdb89");
+ const candles=[[100,101,99.5,100.7],[100.7,102,100.4,101.5],[101.5,102.4,100.7,101.1],[101.1,102.1,100.5,101.7],[101.7,102.6,101.2,s.price]];
+ const last=edge-22;
+ candles.forEach(([o,h,l,c],i)=>{const x=last-(candles.length-1-i)*51,col=c>=o?"#72d6b5":"#f49ba6";add("line",{x1:x,x2:x,y1:y(h),y2:y(l),stroke:col,"stroke-width":3});add("rect",{x:x-12,y:Math.min(y(o),y(c)),width:24,height:Math.max(2,Math.abs(y(o)-y(c))),fill:col,rx:2});});
+ if(d.outline&&near(s.selected)){
+  const left=last,right=margin?Math.min(476,last+108):480;
+  add("rect",{x:left,y:y(s.selected[1]),width:right-left,height:y(s.selected[0])-y(s.selected[1]),fill:"#ffffff","fill-opacity":.06,stroke:"#ffffff","stroke-width":3,"stroke-dasharray":"6 4"});
+ }
+ if(margin)add("text",{x:413,y:270,fill:"#c4d2df","text-anchor":"middle","font-size":12},"Right margin");
+ add("text",{x:last,y:270,fill:"#c4d2df","text-anchor":"middle","font-size":12},"Last bar");
+ $("chart-desc").textContent=s.name+". "+(d.note||"No outline message")+". "+(margin?"Right margin shown.":"Right margin clipped.");
+ $("panel").replaceChildren();
+ for(const [k,v] of [["Which band",s.name+(s.selected?"\n"+s.selected[0].toFixed(2)+"–"+s.selected[1].toFixed(2):"")],["Display",d.note||"No additional display note"]]){
+  const a=document.createElement("dt"),b=document.createElement("dd");a.textContent=k;b.textContent=v;$("panel").append(a,b);
+ }
+ $("explanation").textContent=s.explain+(!margin&&d.outline?" The right margin is clipped in this illustration.":"");
+}
+for(const id of ["case","outline","margin"])$(id).addEventListener("change",render);
+render();
+</script>
+</body></html>
--- /dev/null
+++ README_qss_zone_selected_band.md
@@ -0,0 +1,30 @@
+# QSS Zone Selected Band draft
+
+## Purpose
+
+`qss_zone_selected_band_draft.pine` is a separate local display proposal based on `qss_zone_first_session_draft.pine`. It keeps the existing First use, Guided and Detail panels. The new optional outline identifies the band named in the panel near the latest chart bar. It addresses a specific reading problem. A selected frozen band may no longer match a current source plot, and another active wait may have priority for the yellow chart drawing.
+
+This revision has not been compiled or inspected in TradingView. The earlier First Session source remains unchanged. No alert, strategy, replay, order or performance evaluation was run.
+
+## What changed
+
+- **Outline selected band** is on by default. When the selected band is within the existing display range, a dashed, lightly shaded box marks its price edges near the latest bar. The outline uses the chart foreground color.
+- The outline begins at the latest closed bar when the current bar is open and extends four bar spaces beyond the latest chart bar. A narrow right margin can clip it. The panel still lists the selected band’s prices and source times.
+- The panel identifies the dashed outline. If the outline is disabled, the existing plot-availability note remains available. A band outside the display range stays hidden and the panel explains that state.
+- When no band is selected, the outline is removed. The box is updated in place while it remains visible.
+- The source band plots, yellow highest-priority wait, candidate markers, alert conditions and decision calculations are unchanged as text. The outline is a display aid. Runtime equivalence remains unverified.
+
+The outline marks the panel’s selected band. Yellow continues to indicate the highest-priority active wait. They can refer to different bands. The proposed six-ATR nearby filter remains a display setting without a measured optimum.
+
+## Review
+
+1. Open `qss_zone_selected_band_preview.html` for a fictional schematic. Switch examples, hide the outline and reduce the right margin to see the intended differences.
+2. Read the exact Pine source. Its SHA-256 is `3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54`. The base source SHA-256 is `cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a`.
+3. With separate authorization, compile and inspect this exact revision in a fresh unsaved TradingView editor. Record the chart feed, style, interval, session, settings and right margin. Check a selected current band, a selected frozen band, an out-of-range band and the outline-disabled case.
+4. Check open and closed candles, scale changes, panel overlap and small screens. Record any cases that could not be observed. A visible outline alone does not prove event parity or novice comprehension.
+
+The schematic is an illustration of display intent. It does not run Pine or connect to a market. TradingView documents [box objects](https://www.tradingview.com/pine-script-docs/visuals/lines-and-boxes/) and [chart colors](https://www.tradingview.com/pine-script-docs/concepts/chart-information/). These references do not prove that this draft compiles or renders correctly.
+
+## Local checks
+
+The creation script compared the decision, source plot, marker and alert sections against the First Session base. The new source adds one box and no plot or alert calls. The base’s static plot and request counts are unchanged. Compilation, visual behavior and actual beginner understanding remain unverified.
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -59,3 +59,7 @@
 ## Public source comparison
 
 Reviewed the publicly supplied LuxAlgo MTF source and documented how its chart-window pivot scaling, band construction and event conditions differ from the QSS proposal. The source was not run or compiled. The comparison supplies design evidence only. See README_qss_luxalgo_mtf_source_comparison.md.
+
+## Selected-band display proposal
+
+A separate local Zone draft adds a dashed outline for the panel’s selected band within the existing display range. It keeps the First Session source unchanged. A fictional preview shows a current band, a frozen event with a different active wait, an out-of-range band and no eligible band. Local source comparisons found the decision, plot, marker, alert and request sections unchanged as text. Preview state and interaction checks passed in a simplified document model. The new Pine draft has not been compiled or inspected in TradingView. Visual clarity and beginner comprehension remain unverified.
--- FILES.sha256
+++ FILES.sha256
@@ -1,16 +1,19 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-4e90bd32df458eec23422d831e7a3175d48b091aa1625bec5c887fa23b64daa7  QSS_START_HERE.html
+a4c78fdf4059bd150d2eb760bafa546f84e23751ca8b845ed3deb7e18ea9cf5f  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
+f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-cf383fa279fe5125520a3ab3fca6562f677b5da9dcaaf59e7b83bfce028e07bf  REVIEW_STATUS.md
+7b6b3539676646cc4aefd99af9b8e5e9f35db7e56bc49225d2a654764b7163a2  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
 b020b03d13b87f3c21c38e419a8a1870ca5040b857e7bbb09eb2314ff277573b  qss_zone_first_session_guide.html
+3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54  qss_zone_selected_band_draft.pine
+8ba799fdef527fac4d331af82ec3abfaba5635bb851a957b2e5723d06dfe2996  qss_zone_selected_band_preview.html
 43f9faa375419aa02e5bea68498d61824e5b18e3b6a6d69c846dd1701c08aaed  qss_zone_transfer_practice.html
```


## Original zone signal reference · 2026-12-18

Compared the pinned repository module with the multi-timeframe teaching draft. The original uses one source interval, pivot-ATR bands and mutually exclusive waits. The teaching draft uses different defaults and independent lanes. Added a separate signal-only reference that retains the original source and band calculations and mirrors key signal expressions. It assumes flat for wait consumption and cannot establish strategy fills or runtime parity. The new source SHA-256 is `9bf6195f80c84457f0cdf146fa242538cd7bdd4305ddfe8dfeca71717a09184a`. Static checks passed. TradingView compilation and visual inspection remain unverified. No trading test, replay, alert or order was run.

The 22-file starter includes the reference and a rule comparison with hand-calculated fictional examples. Apply this incremental patch after the prior portable patches to reconstruct the new files, start page, review status and manifest.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -35,6 +35,7 @@
 <section class="card">
 <p class="tag">Step 2 · Zone Retest</p>
 <h2>Follow a band through a break and later retest</h2>
+<p class="note">The original repository strategy uses one source interval and ATR bands. The separate multi-timeframe lesson below uses different band and wait rules. Compare the <a href="qss_zone_original_signal_reference.pine">original-signal reference draft</a> and <a href="README_qss_zone_original_reference.md">rule comparison</a> before treating their markers as equivalent. The reference assumes flat for wait consumption and remains uncompiled.</p>
 <p>Open the <a href="qss_zone_first_session_guide.html">interactive Zone First Session guide</a>. Move one closed candle at a time. Try the rejection, cancellation and expiry examples too. Then use <a href="qss_zone_transfer_practice.html">Zone practice</a> to check unfamiliar support, resistance and waiting examples.</p>
 <ol>
 <li>Identify the price band and when its pivot became known.</li>
--- /dev/null
+++ qss_zone_original_signal_reference.pine
@@ -0,0 +1,236 @@
+//@version=6
+indicator("QSS Zone Original Signal Reference [Draft]", shorttitle="Zone Ref", overlay=true)
+
+// Local signal-only reference. It cannot know a broker or strategy position.
+// Wait consumption assumes the original strategy is flat on each candidate bar.
+// ── Inputs ────────────────────────────────────────────────────────────────
+string zoneTf       = input.timeframe("240", "Zone source timeframe")
+int pivotLeft       = input.int(3, "Pivot bars left", minval=1)
+int pivotRight      = input.int(3, "Pivot confirmation bars right", minval=1)
+int atrLength       = input.int(14, "Zone ATR length", minval=1)
+float zoneAtrWidth  = input.float(0.20, "Zone half-width (source ATR multiple)", minval=0.01, step=0.01)
+int retestBars      = input.int(20, "Maximum bars to wait for retest", minval=1)
+int stopLookback    = input.int(5, "Stop swing lookback", minval=1)
+float stopAtrPad    = input.float(0.10, "Stop padding (chart ATR multiple)", minval=0.0, step=0.01)
+float targetR       = input.float(2.0, "Draft target (R multiple)", minval=0.25, step=0.25)
+bool useRejections  = input.bool(true, "Enable zone rejection entries")
+bool useBreakRetest = input.bool(true, "Enable break-and-retest entries")
+bool showZones      = input.bool(true, "Show current zones")
+
+// ── Confirmed higher-timeframe swing levels with frozen bands ────────────
+// A pivot is recognized only after pivotRight source bars confirm it. Store
+// ATR from the pivot bar, then expose the completed source bar's values.
+// This keeps each zone's center and width fixed until a newer pivot replaces it.
+f_latestLevels() =>
+    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
+    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
+    float srcAtr = ta.atr(atrLength)
+    float latestHigh = ta.valuewhen(not na(ph), ph, 0)
+    float latestLow  = ta.valuewhen(not na(pl), pl, 0)
+    float latestHighAtr = ta.valuewhen(not na(ph), srcAtr[pivotRight], 0)
+    float latestLowAtr  = ta.valuewhen(not na(pl), srcAtr[pivotRight], 0)
+    int latestHighTime = ta.valuewhen(not na(ph), time[pivotRight], 0)
+    int latestLowTime  = ta.valuewhen(not na(pl), time[pivotRight], 0)
+    [latestHigh[1], latestHighAtr[1], latestHighTime[1],
+     latestLow[1], latestLowAtr[1], latestLowTime[1]]
+
+[swingHigh, swingHighAtr, swingHighTime, swingLow, swingLowAtr, swingLowTime] = request.security(
+     syminfo.tickerid, zoneTf, f_latestLevels(),
+     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
+
+
+bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5 and timeframe.in_seconds(zoneTf) > timeframe.in_seconds()
+bool showMarks = input.bool(true, "Show candidate marks")
+bool showPanel = input.bool(true, "Show explanation panel")
+float resistanceHalfWidth = swingHighAtr * zoneAtrWidth
+float supportHalfWidth = swingLowAtr * zoneAtrWidth
+float resistanceBottom = swingHigh - resistanceHalfWidth
+float resistanceTop    = swingHigh + resistanceHalfWidth
+float supportBottom    = swingLow - supportHalfWidth
+float supportTop       = swingLow + supportHalfWidth
+bool newResistanceZone = not na(swingHighTime) and (na(swingHighTime[1]) or swingHighTime != swingHighTime[1])
+bool newSupportZone = not na(swingLowTime) and (na(swingLowTime[1]) or swingLowTime != swingLowTime[1])
+float chartAtr = ta.atr(atrLength)
+
+
+// Original touch and close conditions. Decisions are recorded on closed bars.
+bool inSupportZone = not na(supportBottom) and low <= supportTop and high >= supportBottom
+bool inResistanceZone = not na(resistanceBottom) and high >= resistanceBottom and low <= resistanceTop
+bool bullishRejection = usable and barstate.isconfirmed and useRejections and inSupportZone and close > supportTop and close > open
+bool bearishRejection = usable and barstate.isconfirmed and useRejections and inResistanceZone and close < resistanceBottom and close < open
+bool brokeAboveResistance = not newResistanceZone and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop
+bool brokeBelowSupport = not newSupportZone and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom
+
+var bool waitLongRetest = false
+var bool waitShortRetest = false
+var int longBreakBar = na
+var int shortBreakBar = na
+var float flippedSupportBottom = na
+var float flippedSupportTop = na
+var float flippedResistanceBottom = na
+var float flippedResistanceTop = na
+var int longPivot = na
+var int shortPivot = na
+
+float longStopCandidate = ta.lowest(low, stopLookback) - chartAtr * stopAtrPad
+float shortStopCandidate = ta.highest(high, stopLookback) + chartAtr * stopAtrPad
+bool bullishRetest = false
+bool bearishRetest = false
+var string statusText = "Waiting for a closed 5-minute candle"
+var string bandText = "No band selected"
+var string nextText = "Wait for a confirmed source pivot."
+var string previewText = "No candidate preview"
+var string closeText = "Unavailable"
+
+f_price(float p) =>
+    na(p) ? "—" : str.tostring(p, format.mintick)
+f_band(float lo, float hi) =>
+    f_price(lo) + "–" + f_price(hi)
+f_time(int t) =>
+    na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)
+
+f_wrap(string value, int limit) =>
+    string result = ""
+    array<string> paragraphs = str.split(value, "\n")
+    for p = 0 to array.size(paragraphs) - 1
+        if p > 0
+            result += "\n"
+        string currentLine = ""
+        array<string> words = str.split(array.get(paragraphs, p), " ")
+        for w = 0 to array.size(words) - 1
+            string word = array.get(words, w)
+            if currentLine != "" and str.length(currentLine) + 1 + str.length(word) > limit
+                result += currentLine + "\n"
+                currentLine := word
+            else
+                currentLine += (currentLine == "" ? "" : " ") + word
+        result += currentLine
+    result
+
+if usable and barstate.isconfirmed
+    closeText := f_time(time_close) + " " + syminfo.timezone
+    string ended = ""
+    float endedLo = na
+    float endedHi = na
+    int endedPivot = na
+    if useBreakRetest and brokeAboveResistance
+        waitLongRetest := true
+        longBreakBar := bar_index
+        flippedSupportBottom := resistanceBottom
+        flippedSupportTop := resistanceTop
+        longPivot := swingHighTime
+        waitShortRetest := false
+    if useBreakRetest and brokeBelowSupport
+        waitShortRetest := true
+        shortBreakBar := bar_index
+        flippedResistanceBottom := supportBottom
+        flippedResistanceTop := supportTop
+        shortPivot := swingLowTime
+        waitLongRetest := false
+    if waitLongRetest and (bar_index - longBreakBar > retestBars or close < flippedSupportBottom)
+        ended := bar_index - longBreakBar > retestBars ? "Long wait expired" : "Long wait cancelled"
+        endedLo := flippedSupportBottom
+        endedHi := flippedSupportTop
+        endedPivot := longPivot
+        waitLongRetest := false
+    if waitShortRetest and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
+        ended := bar_index - shortBreakBar > retestBars ? "Short wait expired" : "Short wait cancelled"
+        endedLo := flippedResistanceBottom
+        endedHi := flippedResistanceTop
+        endedPivot := shortPivot
+        waitShortRetest := false
+    bool longRetestTouch = waitLongRetest and bar_index > longBreakBar and low <= flippedSupportTop and high >= flippedSupportBottom
+    bool shortRetestTouch = waitShortRetest and bar_index > shortBreakBar and high >= flippedResistanceBottom and low <= flippedResistanceTop
+    bullishRetest := useBreakRetest and longRetestTouch and close > flippedSupportTop and close > open
+    bearishRetest := useBreakRetest and shortRetestTouch and close < flippedResistanceBottom and close < open
+
+    bool longSignal = bullishRejection or bullishRetest
+    bool shortSignal = bearishRejection or bearishRetest
+    previewText := "No candidate preview"
+    if longSignal and shortSignal
+        statusText := "Both directions matched"
+        bandText := "No single band selected"
+        nextText := "Read the next closed candle."
+    else if longSignal or shortSignal
+        bool isLong = longSignal
+        bool isRetest = isLong ? bullishRetest : bearishRetest
+        float lo = isRetest ? (isLong ? flippedSupportBottom : flippedResistanceBottom) : (isLong ? supportBottom : resistanceBottom)
+        float hi = isRetest ? (isLong ? flippedSupportTop : flippedResistanceTop) : (isLong ? supportTop : resistanceTop)
+        int pivot = isRetest ? (isLong ? longPivot : shortPivot) : (isLong ? swingLowTime : swingHighTime)
+        float stop = isLong ? longStopCandidate : shortStopCandidate
+        float risk = isLong ? close - stop : stop - close
+        statusText := (isLong ? "Long " : "Short ") + (isRetest ? "retest candidate" : "rejection candidate")
+        bandText := f_band(lo, hi) + "\nPivot " + f_time(pivot)
+        nextText := "A rule matched. This study assumes flat for wait consumption."
+        if not na(risk) and risk > syminfo.mintick
+            float target = close + (isLong ? 1 : -1) * risk * targetR
+            previewText := "Close " + f_price(close) + " · stop " + f_price(stop) + " · target " + f_price(target) + "\n1R = " + f_price(risk)
+            if isLong
+                waitLongRetest := false
+            else
+                waitShortRetest := false
+        else
+            previewText := "Risk distance unavailable or too small"
+    else if waitLongRetest or waitShortRetest
+        bool isLong = waitLongRetest
+        float lo = isLong ? flippedSupportBottom : flippedResistanceBottom
+        float hi = isLong ? flippedSupportTop : flippedResistanceTop
+        int age = bar_index - (isLong ? longBreakBar : shortBreakBar)
+        statusText := isLong ? "Waiting for a long retest" : "Waiting for a short retest"
+        bandText := f_band(lo, hi) + "\nPivot " + f_time(isLong ? longPivot : shortPivot)
+        nextText := (isLong ? "Later touch and close above the band and open." : "Later touch and close below the band and open.") + " Age " + str.tostring(age) + "/" + str.tostring(retestBars)
+    else if ended != ""
+        statusText := ended
+        bandText := f_band(endedLo, endedHi) + "\nPivot " + f_time(endedPivot)
+        nextText := "A new break is needed for another wait."
+    else
+        statusText := "No candidate on the last closed bar"
+        bool hasR = not na(resistanceBottom) and not na(resistanceTop)
+        bool hasS = not na(supportBottom) and not na(supportTop)
+        float rGap = hasR ? math.max(math.max(resistanceBottom - close, close - resistanceTop), 0.0) : na
+        float sGap = hasS ? math.max(math.max(supportBottom - close, close - supportTop), 0.0) : na
+        bool chooseR = hasR and (not hasS or rGap <= sGap)
+        if chooseR
+            bandText := "Resistance " + f_band(resistanceBottom, resistanceTop) + "\nPivot " + f_time(swingHighTime)
+            nextText := useRejections and useBreakRetest ? "Rejection needs a touch and close below the band and open. A close crossing above starts a wait." : useRejections ? "Rejection needs a touch and close below the band and open." : useBreakRetest ? "A close crossing above the band starts a wait." : "Both signal types are off."
+        else if hasS
+            bandText := "Support " + f_band(supportBottom, supportTop) + "\nPivot " + f_time(swingLowTime)
+            nextText := useRejections and useBreakRetest ? "Rejection needs a touch and close above the band and open. A close crossing below starts a wait." : useRejections ? "Rejection needs a touch and close above the band and open." : useBreakRetest ? "A close crossing below the band starts a wait." : "Both signal types are off."
+        else
+            bandText := "No confirmed band available"
+            nextText := "Wait for enough source bars to confirm a pivot."
+
+// Display follows the original source bands and frozen wait bands.
+rTop = plot(usable and showZones ? resistanceTop : na, "Resistance top", color=color.new(color.red, 35), style=plot.style_linebr)
+rBot = plot(usable and showZones ? resistanceBottom : na, "Resistance bottom", color=color.new(color.red, 35), style=plot.style_linebr)
+sTop = plot(usable and showZones ? supportTop : na, "Support top", color=color.new(color.green, 35), style=plot.style_linebr)
+sBot = plot(usable and showZones ? supportBottom : na, "Support bottom", color=color.new(color.green, 35), style=plot.style_linebr)
+lTop = plot(usable and showZones and waitLongRetest ? flippedSupportTop : na, "Long wait top", color=color.aqua, linewidth=2, style=plot.style_linebr)
+lBot = plot(usable and showZones and waitLongRetest ? flippedSupportBottom : na, "Long wait bottom", color=color.aqua, linewidth=2, style=plot.style_linebr)
+tTop = plot(usable and showZones and waitShortRetest ? flippedResistanceTop : na, "Short wait top", color=color.orange, linewidth=2, style=plot.style_linebr)
+tBot = plot(usable and showZones and waitShortRetest ? flippedResistanceBottom : na, "Short wait bottom", color=color.orange, linewidth=2, style=plot.style_linebr)
+fill(rTop, rBot, color=color.new(color.red, 93))
+fill(sTop, sBot, color=color.new(color.green, 93))
+fill(lTop, lBot, color=color.new(color.aqua, 91))
+fill(tTop, tBot, color=color.new(color.orange, 91))
+plotshape(showMarks and bullishRejection, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny)
+plotshape(showMarks and bearishRejection, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny)
+plotshape(showMarks and bullishRetest, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny)
+plotshape(showMarks and bearishRetest, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny)
+
+var table panel = table.new(position.bottom_right, 2, 8, border_width=1)
+f_row(int row, string title, string value) =>
+    table.cell(panel, 0, row, title, bgcolor=color.rgb(38, 51, 68), text_color=color.white, text_halign=text.align_left)
+    table.cell(panel, 1, row, f_wrap(value, 38), bgcolor=color.rgb(20, 29, 40), text_color=color.white, text_halign=text.align_left)
+if barstate.islast
+    if showPanel
+        f_row(0, "QSS Zone reference", "Signal only · assumes flat")
+        f_row(1, "Bar closed", usable ? closeText : "Paused")
+        f_row(2, "Now", usable ? statusText : "Select standard 5-minute candles and a higher source timeframe.")
+        f_row(3, "Which band", usable ? bandText : "Paused")
+        f_row(4, "Next check", usable ? nextText : "Paused")
+        f_row(5, "Preview only", usable ? previewText : "Paused")
+        f_row(6, "Chart marks", (showMarks ? "Triangle = rejection · circle = retest. Below = long · above = short." : "Candidate marks hidden.") + (showZones ? "" : "\nZone drawings hidden.") + "\nNo orders or broker fills.")
+        f_row(7, "Rules", "Rejection " + (useRejections ? "on" : "off") + " · break/retest " + (useBreakRetest ? "on" : "off"))
+    else
+        table.clear(panel, 0, 0, 1, 7)
--- /dev/null
+++ README_qss_zone_original_reference.md
@@ -0,0 +1,58 @@
+# QSS Zone Original Signal Reference
+
+## Why this exists
+
+The repository’s original zone module and the newer multi-timeframe teaching drafts describe related ideas with materially different rules. A reader could reasonably assume the newer chart is showing the original strategy’s signals. This reference makes the original band and signal rules easier to inspect while preserving that distinction.
+
+`qss_zone_original_signal_reference.pine` is a local, signal-only draft. It does not submit orders, simulate a position, create alerts or report performance. Its wait consumption assumes the original strategy is flat whenever a candidate with a valid risk distance appears. The original strategy checks its position before accepting an entry. The two can diverge after a position would have opened. This draft has not been compiled or inspected in TradingView.
+
+## Source identity
+
+The comparison uses [the repository module at the inspected commit](https://github.com/jshields55/qss-indicators/blob/02ecf9e660d6e51b94a8a489af51f64fd3786ee7/zone_retest_module.pine).
+
+- Repository source Git blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0`, SHA-256 `caceeb769002d66e6568b6029888de4f5473688d48cabb3502db2d5802de388f`.
+- Local signal reference SHA-256 `9bf6195f80c84457f0cdf146fa242538cd7bdd4305ddfe8dfeca71717a09184a`.
+- The separate [Zone Selected Band draft](qss_zone_selected_band_draft.pine) is based on the multi-timeframe First Session draft. Its source SHA-256 is `3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54`.
+
+## What the original does
+
+1. **Source.** It requests a single higher timeframe, default four hours. A high or low pivot becomes known after the configured right-side source bars. The default is three bars on each side. It retains the latest confirmed high and low, their pivot times and their pivot-bar ATR.
+2. **Band.** Resistance is centered on the high pivot and support on the low pivot. Each half-width is the pivot-bar source ATR multiplied by the width setting, default 0.20. The width stays fixed until the relevant pivot changes.
+3. **Rejection.** A candle overlaps a band and closes beyond the far edge in the expected direction. Its close must also be above its open for support or below its open for resistance. Rejection can occur on a newly available band.
+4. **Break.** A close crossing the relevant outer edge can start a wait. A newly replaced band does not count as a break. The broken band is frozen for the wait.
+5. **Wait.** A later candle must overlap the frozen band and close beyond its breakout edge and its own open. A close beyond the opposite edge cancels the wait. Age greater than the limit expires it. A new opposite break clears the other direction’s wait.
+6. **Entry and exit.** The strategy accepts a signal only while flat, when the opposite direction has no signal and the stop distance exceeds one minimum tick. It derives the stop from the recent chart swing plus ATR padding and the target from the closing price and requested R multiple. It submits strategy orders with a close-processing setting. Its default commission is zero. Actual broker execution and costs are not established by these settings.
+
+## What the signal reference preserves and changes
+
+| Area | Original strategy | Signal reference | Multi-timeframe Selected Band draft |
+| --- | --- | --- | --- |
+| Source bands | One source interval, latest high and low, pivot ATR width | Retains the original source and band calculations | Defaults to daily, 4h and 1h lanes and wick-to-body boundaries; optional ATR boundaries |
+| Break and rejection | Original close, touch and fresh-band conditions | Mirrors those expressions on confirmed 5-minute bars | Uses multiple eligible lanes, overlap priority and excludes the first chart bar for a new band |
+| Waits | Long and short waits clear the opposite direction on a new break | Mirrors that structure, with flat-assumption consumption | Tracks independent waits by lane and prioritizes events for display |
+| Chart scope | Source must be above the chart interval | Pauses outside standard 5-minute charts or when the source is not higher | Designed for standard 5-minute charts |
+| Positions | Checks the strategy position before accepting an entry | Has no position state and assumes flat for wait consumption | Indicator only, with no position state |
+| Prices and costs | Submits entry and exit orders; zero default commission | Shows hypothetical close, stop, target and 1R only | Shows hypothetical previews, with different band selection |
+| Visuals | Source and frozen bands, candidate marks | Adds a plain-language panel and explicit rule switches | Adds nearby filtering and selected-band outline |
+
+The reference is closer to the original signal definition. It cannot establish original strategy fills, trade counts, returns or exact event parity. In particular, a wait consumed while the reference assumes flat can remain active in the original if a strategy position is open.
+
+## Two worked differences
+
+Assume a confirmed 4h resistance pivot at 104.0, pivot-bar ATR of 4.0 and width 0.20. The original band is 103.2–104.8. Suppose the pivot’s upper body edge is 101.2. The multi-timeframe draft’s default wick-to-body band is 101.2–104.0. Assume the band is already available, no other band competes and no wait is active.
+
+- A candle opens at 103.8, reaches 104.5, falls to 103.6 and closes at 104.4. With a prior close of 103.8, the original close remains below its upper edge. The wick-to-body close crosses above 104.0 and can start a wait. Neither observation establishes a later retest.
+- A candle opens at 104.5, reaches 104.6, falls to 102.7 and closes at 103.0. The original band is touched and the close is below both its lower edge and the open. The wick-to-body close remains inside its band and does not meet the rejection rule.
+
+These are hand-calculated fictional examples of rule differences. They are not market observations, trade simulations or performance results. Choosing Pivot ± ATR in the multi-timeframe draft can align the width for a matched pivot. It leaves the other differences in the table.
+
+## Review order
+
+1. Read the original strategy and this signal reference together. Decide whether the product should teach the original single-interval rule, the multi-timeframe alternative, or both as separately named models.
+2. With separate authorization, compile the signal reference in a fresh unsaved TradingView editor and inspect its panel and marks on standard 5-minute candles. Record symbol, feed, session, source interval, settings and exact source hash.
+3. With separate authorization for behavioral comparison, compare the original strategy and reference on matched data. Record event times, band edges, direction, wait transitions and risk eligibility. Include cases where a position is open, since the reference assumes flat. Keep any unexplained difference open.
+4. Observe first-time readers explaining the original band, break, later retest and no-candidate state. Check whether they understand that a candidate and a preview do not establish a fill. Evaluate costs, execution and performance only under a separately authorized plan.
+
+## Local checks and limits
+
+The original input, higher-timeframe source and band-calculation blocks match the reference as text. Local checks also compared key break, wait, retest and stop expressions and checked basic lexical balance. They cannot establish compilation, chart appearance, runtime equivalence or profitability. The repository strategy and the existing multi-timeframe drafts remain unchanged.
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -63,3 +63,7 @@
 ## Selected-band display proposal
 
 A separate local Zone draft adds a dashed outline for the panel’s selected band within the existing display range. It keeps the First Session source unchanged. A fictional preview shows a current band, a frozen event with a different active wait, an out-of-range band and no eligible band. Local source comparisons found the decision, plot, marker, alert and request sections unchanged as text. Preview state and interaction checks passed in a simplified document model. The new Pine draft has not been compiled or inspected in TradingView. Visual clarity and beginner comprehension remain unverified.
+
+## Original zone signal reference
+
+Compared the current repository module with the multi-timeframe teaching draft. The original uses a single source interval, pivot-ATR bands and mutually exclusive waits. The teaching draft uses multiple lanes and different default boundaries. A separate local signal-only reference retains the original source and band calculations and mirrors key signal expressions. It assumes flat when consuming a valid candidate’s wait, so it can diverge while the original strategy holds a position. Static checks passed. Compilation, chart behavior and runtime parity remain unverified. No strategy or trading test was run. See README_qss_zone_original_reference.md.
--- FILES.sha256
+++ FILES.sha256
@@ -1,19 +1,21 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-a4c78fdf4059bd150d2eb760bafa546f84e23751ca8b845ed3deb7e18ea9cf5f  QSS_START_HERE.html
+0d2a2f3b67d1f04f237469165dbdd66b5078880cff77a1033133c8cf0dd47f46  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
+b744656c589db3967303bdc4f774f4ef9a3d57ed9db7b1d541e85533bf00226d  README_qss_zone_original_reference.md
 f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-7b6b3539676646cc4aefd99af9b8e5e9f35db7e56bc49225d2a654764b7163a2  REVIEW_STATUS.md
+66a8e66eaf1ba945024f29cac695cf47f0fb9a82bb6422a7b93794b505d14e0c  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
 b020b03d13b87f3c21c38e419a8a1870ca5040b857e7bbb09eb2314ff277573b  qss_zone_first_session_guide.html
+9bf6195f80c84457f0cdf146fa242538cd7bdd4305ddfe8dfeca71717a09184a  qss_zone_original_signal_reference.pine
 3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54  qss_zone_selected_band_draft.pine
 8ba799fdef527fac4d331af82ec3abfaba5635bb851a957b2e5723d06dfe2996  qss_zone_selected_band_preview.html
 43f9faa375419aa02e5bea68498d61824e5b18e3b6a6d69c846dd1701c08aaed  qss_zone_transfer_practice.html
```

## Original-band lesson and wait receipt · 2026-12-18

The local signal reference now records last-closed-bar wait changes in an optional panel row, including cancellation when a rejection takes the main panel. Its SHA-256 is `61ee72a6b99b3d756b4972015edece2caba9cb67e6b3a0d30d388dd194105185`. The original repository strategy is unchanged. The reference still assumes flat for valid-candidate wait consumption and can diverge when the strategy holds a position. The new interactive lesson has eight fictional paths and eighteen frames, including same-candle cancellation and rejection. Static source and simplified lesson interaction checks passed. Compilation, chart behavior, runtime parity and uncoached comprehension remain unverified. No strategy, replay, performance test, alert or order was run. The starter contains 23 files. The patch below updates the prior 22-file starter and was checked by applying it locally.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -35,19 +35,19 @@
 <section class="card">
 <p class="tag">Step 2 · Zone Retest</p>
 <h2>Follow a band through a break and later retest</h2>
-<p class="note">The original repository strategy uses one source interval and ATR bands. The separate multi-timeframe lesson below uses different band and wait rules. Compare the <a href="qss_zone_original_signal_reference.pine">original-signal reference draft</a> and <a href="README_qss_zone_original_reference.md">rule comparison</a> before treating their markers as equivalent. The reference assumes flat for wait consumption and remains uncompiled.</p>
-<p>Open the <a href="qss_zone_first_session_guide.html">interactive Zone First Session guide</a>. Move one closed candle at a time. Try the rejection, cancellation and expiry examples too. Then use <a href="qss_zone_transfer_practice.html">Zone practice</a> to check unfamiliar support, resistance and waiting examples.</p>
+<p class="note">Start with the original repository strategy’s single-interval, pivot-ATR band rules. The separate multi-timeframe draft uses different boundaries and waits. Their markers can differ.</p>
+<p>Open the <a href="qss_zone_original_lesson.html">interactive original-band lesson</a>. Try the band calculator and move through the fictional closed candles. Include the cancellation and same-candle rejection example. Then read the <a href="README_qss_zone_original_reference.md">original rule comparison</a> and review the <a href="qss_zone_original_signal_reference.pine">signal reference draft</a>.</p>
 <ol>
-<li>Identify the price band and when its pivot became known.</li>
+<li>Identify the band and when its pivot became known.</li>
 <li>Read the break, then the later wait and possible retest.</li>
-<li>Explain the panel’s candidate and hypothetical preview. A candidate does not establish an order or fill.</li>
+<li>Explain the candidate and hypothetical preview. A candidate does not establish an order or fill.</li>
 </ol>
+<details><summary>Explore the separate multi-timeframe draft</summary>
+<p>Open the <a href="qss_zone_first_session_guide.html">Zone First Session guide</a> and <a href="qss_zone_transfer_practice.html">Zone practice</a>. Review the <a href="qss_zone_first_session_draft.pine">Pine source</a> and <a href="README_qss_zone_first_session.md">design notes</a>. These examples use different band and wait rules.</p>
+</details>
 <details><summary>Optional selected-band display draft</summary>
-<p>The separate <a href="qss_zone_selected_band_preview.html">selected-band preview</a> illustrates a dashed outline for the panel’s band. Review the <a href="qss_zone_selected_band_draft.pine">Pine draft</a> and <a href="README_qss_zone_selected_band.md">notes</a>. This revision remains uncompiled.</p>
+<p>The separate <a href="qss_zone_selected_band_preview.html">selected-band preview</a> illustrates a dashed outline for the multi-timeframe panel’s band. Review the <a href="qss_zone_selected_band_draft.pine">Pine draft</a> and <a href="README_qss_zone_selected_band.md">notes</a>. This revision remains uncompiled.</p>
 </details>
-<details><summary>Review the Pine draft</summary>
-<p>Open <a href="qss_zone_first_session_draft.pine">Zone First Session source</a> in a text editor and read the <a href="README_qss_zone_first_session.md">design notes</a>. The guide uses prewritten examples. It cannot inspect your chart.</p>
-</details>
 </section>
 <section class="card">
 <p class="tag">Step 3 · Optional separate study</p>
--- README_qss_zone_original_reference.md
+++ README_qss_zone_original_reference.md
@@ -11,7 +11,7 @@
 The comparison uses [the repository module at the inspected commit](https://github.com/jshields55/qss-indicators/blob/02ecf9e660d6e51b94a8a489af51f64fd3786ee7/zone_retest_module.pine).
 
 - Repository source Git blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0`, SHA-256 `caceeb769002d66e6568b6029888de4f5473688d48cabb3502db2d5802de388f`.
-- Local signal reference SHA-256 `9bf6195f80c84457f0cdf146fa242538cd7bdd4305ddfe8dfeca71717a09184a`.
+- Local signal reference SHA-256 `61ee72a6b99b3d756b4972015edece2caba9cb67e6b3a0d30d388dd194105185`.
 - The separate [Zone Selected Band draft](qss_zone_selected_band_draft.pine) is based on the multi-timeframe First Session draft. Its source SHA-256 is `3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54`.
 
 ## What the original does
@@ -46,6 +46,12 @@
 
 These are hand-calculated fictional examples of rule differences. They are not market observations, trade simulations or performance results. Choosing Pivot ± ATR in the multi-timeframe draft can align the width for a matched pivot. It leaves the other differences in the table.
 
+## Learn the original band rules
+
+Open [the interactive original-band lesson](qss_zone_original_lesson.html) after extracting the starter folder. It uses eight fictional paths and eighteen closed-candle examples. Change the example pivot, ATR and width to see how the band is calculated. Move through a path one candle at a time, then answer the question about the current state. Examples cover rejection, a break followed by a later retest, cancellation, expiry, an opposite break and a newly confirmed band.
+
+A cancellation can occur on the same candle as a rejection of the original resistance. The panel can show the rejection as its main state while the optional **Wait changes** row records the cancellation. A break starts a wait on its own candle and cannot also be its later retest. The row records changes on the last closed chart candle, including consumption under the flat assumption. It does not store a history or show a fill. The fictional lesson isolates the stated conditions and is not a market replay or a substitute for the original strategy.
+
 ## Review order
 
 1. Read the original strategy and this signal reference together. Decide whether the product should teach the original single-interval rule, the multi-timeframe alternative, or both as separately named models.
--- qss_zone_original_signal_reference.pine
+++ qss_zone_original_signal_reference.pine
@@ -42,6 +42,7 @@
 bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5 and timeframe.in_seconds(zoneTf) > timeframe.in_seconds()
 bool showMarks = input.bool(true, "Show candidate marks")
 bool showPanel = input.bool(true, "Show explanation panel")
+bool showWaitReceipt = input.bool(true, "Show wait changes", tooltip="Display only. Explains wait changes on the last closed bar.")
 float resistanceHalfWidth = swingHighAtr * zoneAtrWidth
 float supportHalfWidth = swingLowAtr * zoneAtrWidth
 float resistanceBottom = swingHigh - resistanceHalfWidth
@@ -81,6 +82,7 @@
 var string nextText = "Wait for a confirmed source pivot."
 var string previewText = "No candidate preview"
 var string closeText = "Unavailable"
+var string waitChangeText = "No wait change on the last closed bar"
 
 f_price(float p) =>
     na(p) ? "—" : str.tostring(p, format.mintick)
@@ -107,13 +109,22 @@
         result += currentLine
     result
 
+f_note(string current, string addition) =>
+    current == "" ? addition : current + "\n" + addition
+
 if usable and barstate.isconfirmed
+    waitChangeText := ""
     closeText := f_time(time_close) + " " + syminfo.timezone
     string ended = ""
     float endedLo = na
     float endedHi = na
     int endedPivot = na
     if useBreakRetest and brokeAboveResistance
+        if waitLongRetest
+            waitChangeText := f_note(waitChangeText, "Long wait replaced · " + f_band(flippedSupportBottom, flippedSupportTop))
+        if waitShortRetest
+            waitChangeText := f_note(waitChangeText, "Short wait cleared by opposite break · " + f_band(flippedResistanceBottom, flippedResistanceTop))
+        waitChangeText := f_note(waitChangeText, "Long wait started · " + f_band(resistanceBottom, resistanceTop))
         waitLongRetest := true
         longBreakBar := bar_index
         flippedSupportBottom := resistanceBottom
@@ -121,6 +132,11 @@
         longPivot := swingHighTime
         waitShortRetest := false
     if useBreakRetest and brokeBelowSupport
+        if waitShortRetest
+            waitChangeText := f_note(waitChangeText, "Short wait replaced · " + f_band(flippedResistanceBottom, flippedResistanceTop))
+        if waitLongRetest
+            waitChangeText := f_note(waitChangeText, "Long wait cleared by opposite break · " + f_band(flippedSupportBottom, flippedSupportTop))
+        waitChangeText := f_note(waitChangeText, "Short wait started · " + f_band(supportBottom, supportTop))
         waitShortRetest := true
         shortBreakBar := bar_index
         flippedResistanceBottom := supportBottom
@@ -132,12 +148,14 @@
         endedLo := flippedSupportBottom
         endedHi := flippedSupportTop
         endedPivot := longPivot
+        waitChangeText := f_note(waitChangeText, ended + " · " + f_band(endedLo, endedHi))
         waitLongRetest := false
     if waitShortRetest and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
         ended := bar_index - shortBreakBar > retestBars ? "Short wait expired" : "Short wait cancelled"
         endedLo := flippedResistanceBottom
         endedHi := flippedResistanceTop
         endedPivot := shortPivot
+        waitChangeText := f_note(waitChangeText, ended + " · " + f_band(endedLo, endedHi))
         waitShortRetest := false
     bool longRetestTouch = waitLongRetest and bar_index > longBreakBar and low <= flippedSupportTop and high >= flippedSupportBottom
     bool shortRetestTouch = waitShortRetest and bar_index > shortBreakBar and high >= flippedResistanceBottom and low <= flippedResistanceTop
@@ -166,8 +184,12 @@
             float target = close + (isLong ? 1 : -1) * risk * targetR
             previewText := "Close " + f_price(close) + " · stop " + f_price(stop) + " · target " + f_price(target) + "\n1R = " + f_price(risk)
             if isLong
+                if waitLongRetest
+                    waitChangeText := f_note(waitChangeText, "Long wait consumed · flat assumed")
                 waitLongRetest := false
             else
+                if waitShortRetest
+                    waitChangeText := f_note(waitChangeText, "Short wait consumed · flat assumed")
                 waitShortRetest := false
         else
             previewText := "Risk distance unavailable or too small"
@@ -176,7 +198,7 @@
         float lo = isLong ? flippedSupportBottom : flippedResistanceBottom
         float hi = isLong ? flippedSupportTop : flippedResistanceTop
         int age = bar_index - (isLong ? longBreakBar : shortBreakBar)
-        statusText := isLong ? "Waiting for a long retest" : "Waiting for a short retest"
+        statusText := age == 0 ? (isLong ? "Close crossed above resistance · long wait started" : "Close crossed below support · short wait started") : (isLong ? "Waiting for a long retest" : "Waiting for a short retest")
         bandText := f_band(lo, hi) + "\nPivot " + f_time(isLong ? longPivot : shortPivot)
         nextText := (isLong ? "Later touch and close above the band and open." : "Later touch and close below the band and open.") + " Age " + str.tostring(age) + "/" + str.tostring(retestBars)
     else if ended != ""
@@ -200,6 +222,9 @@
             bandText := "No confirmed band available"
             nextText := "Wait for enough source bars to confirm a pivot."
 
+    if waitChangeText == ""
+        waitChangeText := "No wait change on this bar"
+
 // Display follows the original source bands and frozen wait bands.
 rTop = plot(usable and showZones ? resistanceTop : na, "Resistance top", color=color.new(color.red, 35), style=plot.style_linebr)
 rBot = plot(usable and showZones ? resistanceBottom : na, "Resistance bottom", color=color.new(color.red, 35), style=plot.style_linebr)
@@ -218,7 +243,7 @@
 plotshape(showMarks and bullishRetest, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny)
 plotshape(showMarks and bearishRetest, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny)
 
-var table panel = table.new(position.bottom_right, 2, 8, border_width=1)
+var table panel = table.new(position.bottom_right, 2, showWaitReceipt ? 9 : 8, border_width=1)
 f_row(int row, string title, string value) =>
     table.cell(panel, 0, row, title, bgcolor=color.rgb(38, 51, 68), text_color=color.white, text_halign=text.align_left)
     table.cell(panel, 1, row, f_wrap(value, 38), bgcolor=color.rgb(20, 29, 40), text_color=color.white, text_halign=text.align_left)
@@ -232,5 +257,7 @@
         f_row(5, "Preview only", usable ? previewText : "Paused")
         f_row(6, "Chart marks", (showMarks ? "Triangle = rejection · circle = retest. Below = long · above = short." : "Candidate marks hidden.") + (showZones ? "" : "\nZone drawings hidden.") + "\nNo orders or broker fills.")
         f_row(7, "Rules", "Rejection " + (useRejections ? "on" : "off") + " · break/retest " + (useBreakRetest ? "on" : "off"))
+        if showWaitReceipt
+            f_row(8, "Wait changes", usable ? waitChangeText : "Paused")
     else
-        table.clear(panel, 0, 0, 1, 7)
+        table.clear(panel, 0, 0, 1, showWaitReceipt ? 8 : 7)
--- /dev/null
+++ qss_zone_original_lesson.html
@@ -0,0 +1,189 @@
+<!doctype html>
+<html lang="en">
+<head>
+<meta charset="utf-8">
+<meta name="viewport" content="width=device-width, initial-scale=1">
+<title>QSS Original Zone Lesson</title>
+<style>
+:root{color-scheme:dark;--bg:#101722;--card:#1b2839;--line:#52687e;--ink:#f4f7fa;--muted:#c4d2df;--accent:#9edcff;--gold:#ffdb89;--up:#72d6b5;--down:#f49ba6}
+*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,sans-serif}main{max-width:940px;margin:auto;padding:24px 16px 48px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(2rem,5vw,3rem);line-height:1.15}a{color:var(--accent)}.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:16px 0}.note{border-left:4px solid var(--gold);padding:10px 14px;background:#29271f;border-radius:5px}.muted,small{color:var(--muted)}.grid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(220px,1fr);gap:16px;align-items:start}svg{width:100%;height:auto;background:#101b29;border:1px solid var(--line);border-radius:9px}select,button,input{font:inherit}select,button{color:var(--ink);background:#26394e;border:1px solid #8298ae;border-radius:8px;padding:8px 12px;max-width:100%}button{cursor:pointer}button:disabled{opacity:.5;cursor:default}input{accent-color:var(--accent)}a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--gold);outline-offset:3px}label{display:block;padding:5px 0}fieldset{border:1px solid var(--line);border-radius:9px;margin:12px 0;padding:12px}legend,dt{font-weight:700}dl{margin:0}dd{margin:0 0 10px;white-space:pre-line}.controls{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:12px}.feedback{border-left:4px solid var(--accent);background:#20374a;padding:10px 12px;margin:12px 0}.key{display:flex;gap:12px;flex-wrap:wrap;font-size:.9rem;color:var(--muted)}.sw{display:inline-block;width:12px;height:12px;border:1px solid white;margin-right:4px}[hidden]{display:none!important}@media(max-width:680px){.grid{grid-template-columns:1fr}.card{padding:13px}}
+</style>
+</head>
+<body><main>
+<p><a href="QSS_START_HERE.html">Study starter</a> · <a href="README_qss_zone_original_reference.md">Original rule notes</a></p>
+<h1>Original zone lesson</h1>
+<p>Learn the single-timeframe ATR band and the original break/retest sequence using fictional prices.</p>
+<p class="note">Each example supplies the known band and previous wait state. This lesson has no market or broker connection. A candidate is a rule match. It does not establish an order or fill.</p>
+<section class="card">
+<h2>See how the band is sized</h2>
+<p>A pivot at 104.0 with a source ATR of 4.0 and a width multiplier of 0.20 has a half-width of 0.8. The band is 103.2–104.8. ATR summarizes recent price movement on the source interval.</p>
+<label for="width">Fictional width multiplier <strong id="width-value">0.20</strong></label>
+<input id="width" type="range" min="0.05" max="0.50" step="0.05" value="0.20">
+<p id="band-value" aria-live="polite"></p>
+<p class="muted">This calculator changes the illustration only. The lessons below keep the original example’s 0.20 setting.</p>
+</section>
+<section class="card">
+<h2>Read a closed candle</h2>
+<label for="path"><strong>Choose an example path</strong></label>
+<select id="path">
+<option value="sequence">A break and later candles</option>
+<option value="cancel">A wait that ends</option>
+<option value="cancelReject">Two things on one candle</option>
+<option value="expire">A two-bar wait limit</option>
+<option value="opposite">A move through the opposite band</option>
+<option value="newbreak">A newly available band</option>
+<option value="reject">A touch on a new band</option>
+<option value="support">A support-band example</option>
+</select>
+<p id="position" class="muted" aria-live="polite"></p>
+<div class="grid">
+<div>
+<svg id="chart" viewBox="0 0 440 260" role="img" aria-labelledby="chart-title chart-desc"><title id="chart-title">Fictional closed candle and bands</title><desc id="chart-desc"></desc></svg>
+<p class="key"><span><i class="sw" style="background:#e36f81"></i>Resistance</span><span><i class="sw" style="background:#48a78e"></i>Support</span><span><i class="sw" style="background:#ffdb89"></i>Frozen wait</span></p>
+</div>
+<div><h3>Known before this check</h3><dl><dt>Band and wait state</dt><dd id="facts"></dd><dt>Candle prices</dt><dd id="prices"></dd></dl></div>
+</div>
+<form id="quiz">
+<fieldset><legend>What does the original rule identify on this candle?</legend><div id="choices"></div></fieldset>
+<button id="check" type="submit">Check explanation</button>
+</form>
+<p id="feedback" class="feedback" role="status" hidden></p>
+<div class="controls"><button id="previous" type="button">Previous</button><span id="count" class="muted"></span><button id="next" type="button">Next candle</button></div>
+</section>
+<section class="card">
+<h2>Use the reference carefully</h2>
+<p>The <a href="qss_zone_original_signal_reference.pine">original signal-reference draft</a> assumes flat when it consumes a wait. The repository strategy also checks its position before accepting an entry. The reference has no order or position tracking.</p>
+<p>The original reference and the multi-timeframe lesson use different band and wait rules. The Pine draft has not been compiled or visually checked. The examples here do not establish profitability.</p>
+</section>
+</main>
+<script id="lesson-core">
+const R=[103.2,104.8],S=[98.2,99.8],limit=20;
+const frame=(prev,bar,expected,why,extra={})=>({prev,bar,expected,why,r:R,s:null,wait:null,limit,...extra});
+const start=frame(104.1,[104.1,105.8,104,105.4],"startLong","The close crossed above 104.8 from at or below that edge. A long wait starts. A retest must be on a later candle.");
+const wait=frame(105.4,[105.4,106,105,105.6],"waiting","The low stayed above 104.8. The long wait continues without a touch.",{wait:{side:"long",age:1,band:R}});
+const paths={
+ sequence:[
+  frame(103.7,[103.7,104.3,103.4,104.1],"none","The close is inside the band. It did not cross above 104.8 or close below the band."),
+  start,wait,
+  frame(105.6,[104.5,105.6,104.1,105.3],"longRetest","The later candle touched the frozen band and closed above 104.8 and its open.",{wait:{side:"long",age:2,band:R}})
+ ],
+ cancel:[start,
+  frame(105.4,[102.9,103.1,102.5,103],"cancelled","The close fell below 103.2, cancelling the long wait. This candle did not touch the band.",{wait:{side:"long",age:1,band:R}})
+ ],
+ cancelReject:[start,
+  frame(105.4,[105.4,105.6,102.7,103],"shortReject","The close cancels the long wait. The candle also touches resistance and closes below the band and its open, creating a short rejection candidate. The panel shows the candidate.",{wait:{side:"long",age:1,band:R}})
+ ],
+ expire:[
+  {...start,why:"A close crossed above 104.8. This example uses a two-bar wait limit.",limit:2},
+  {...wait,limit:2},
+  frame(105.6,[105.6,106.2,105.1,105.8],"waiting","This is the second later candle. The age has not exceeded the two-bar limit.",{wait:{side:"long",age:2,band:R},limit:2}),
+  frame(105.8,[104.4,105.5,104,105.2],"expired","The age is three and the limit is two. Expiry is checked before the possible retest.",{wait:{side:"long",age:3,band:R},limit:2})
+ ],
+ opposite:[
+  {...start,s:S},
+  frame(105.4,[100.5,101.2,97.6,98],"startShort","After a gap below resistance, the close crossed below 98.2. The short wait starts and clears the long wait.",{s:S,wait:{side:"long",age:1,band:R}}),
+  frame(98,[98,99,97.3,97.6],"shortRetest","This later candle touched the frozen support band and closed below 98.2 and its open.",{s:S,wait:{side:"short",age:1,band:S}})
+ ],
+ newbreak:[frame(104.4,[104.4,105.6,104.2,105.2],"none","A newly replaced resistance band does not start a break wait on its first chart candle.",{newR:true})],
+ reject:[frame(104,[104,104.3,102.6,102.9],"shortReject","The candle touched the resistance band and closed below 103.2 and its open. Rejection can occur on a newly available band.",{newR:true})],
+ support:[frame(99.5,[99.5,100.5,99,100.2],"longReject","The candle touched support and closed above 99.8 and its open.",{r:null,s:S})]
+};
+const choices=[
+ ["longReject","Long rejection candidate"],["shortReject","Short rejection candidate"],
+ ["startLong","A new long wait starts"],["startShort","A new short wait starts"],
+ ["longRetest","Long retest candidate"],["shortRetest","Short retest candidate"],
+ ["waiting","The existing wait continues"],["cancelled","The wait is cancelled"],
+ ["expired","The wait expires"],["none","No candidate or new wait"]
+];
+// Each fictional frame supplies its prior state. This checks one rule illustration only.
+function classify(e){
+ const [o,h,l,c]=e.bar, touch=b=>b&&l<=b[1]&&h>=b[0];
+ let w=e.wait?{...e.wait}:null,started="",ended="";
+ const up=!!e.r&&!e.newR&&c>e.r[1]&&e.prev<=e.r[1];
+ const down=!!e.s&&!e.newS&&c<e.s[0]&&e.prev>=e.s[0];
+ if(up){w={side:"long",age:0,band:e.r};started="startLong";}
+ if(down){w={side:"short",age:0,band:e.s};started="startShort";}
+ if(w){
+  const cancel=w.side==="long"?c<w.band[0]:c>w.band[1];
+  if(w.age>e.limit){ended="expired";w=null;}
+  else if(cancel){ended="cancelled";w=null;}
+ }
+ const lr=w&&w.side==="long"&&w.age>0&&touch(w.band)&&c>w.band[1]&&c>o;
+ const sr=w&&w.side==="short"&&w.age>0&&touch(w.band)&&c<w.band[0]&&c<o;
+ const lj=touch(e.s)&&c>e.s[1]&&c>o;
+ const sj=touch(e.r)&&c<e.r[0]&&c<o;
+ if(lr||sr||lj||sj)return lr?"longRetest":sr?"shortRetest":lj?"longReject":"shortReject";
+ if(started)return started;
+ if(ended)return ended;
+ return w?"waiting":"none";
+}
+</script>
+<script id="lesson-ui">
+const $=id=>document.getElementById(id),ns="http://www.w3.org/2000/svg";
+let index=0,checked=false;
+function add(tag,attrs,value){
+ const n=document.createElementNS(ns,tag);
+ for(const [k,v] of Object.entries(attrs))n.setAttribute(k,String(v));
+ if(value!==undefined)n.textContent=value;$("chart").append(n);
+}
+function draw(e){
+ const svg=$("chart");while(svg.children.length>2)svg.lastChild.remove();
+ const [o,h,l,c]=e.bar,levels=[e.prev,o,h,l,c,...(e.r||[]),...(e.s||[])];
+ const min=Math.floor(Math.min(...levels)-.5),max=Math.ceil(Math.max(...levels)+.5);
+ const y=p=>220-(p-min)/(max-min)*195;
+ for(let i=0;i<=4;i++){
+  const p=min+(max-min)*i/4,yy=y(p);
+  add("line",{x1:46,x2:425,y1:yy,y2:yy,stroke:"#34495c"});
+  add("text",{x:42,y:yy+4,fill:"#c4d2df","text-anchor":"end","font-size":13},p.toFixed(1));
+ }
+ function band(b,color){if(b)add("rect",{x:46,y:y(b[1]),width:379,height:y(b[0])-y(b[1]),fill:color,"fill-opacity":.20,stroke:color});}
+ band(e.r,"#e36f81");band(e.s,"#48a78e");if(e.wait)band(e.wait.band,"#ffdb89");
+ add("line",{x1:77,x2:119,y1:y(e.prev),y2:y(e.prev),stroke:"#c4d2df","stroke-width":3});
+ const col=c>=o?"#72d6b5":"#f49ba6";
+ add("line",{x1:245,x2:245,y1:y(h),y2:y(l),stroke:col,"stroke-width":3});
+ add("rect",{x:229,y:Math.min(y(o),y(c)),width:32,height:Math.max(2,Math.abs(y(o)-y(c))),fill:col,rx:2});
+ add("text",{x:98,y:246,fill:"#c4d2df","text-anchor":"middle","font-size":13},"Prior close");
+ add("text",{x:245,y:246,fill:"#c4d2df","text-anchor":"middle","font-size":13},"Closed candle");
+ $("chart-desc").textContent="Fictional candle. Exact prices and bands are listed beside the chart.";
+}
+const fmt=b=>b[0].toFixed(1)+"–"+b[1].toFixed(1);
+function render(focus=false){
+ const path=paths[$("path").value],e=path[index], [o,h,l,c]=e.bar;
+ checked=false;draw(e);
+ $("position").textContent="Example candle "+(index+1)+" of "+path.length;
+ const facts=[];
+ if(e.r)facts.push("Resistance "+fmt(e.r)+(e.newR?" · newly available":""));
+ if(e.s)facts.push("Support "+fmt(e.s)+(e.newS?" · newly available":""));
+ facts.push(e.wait?e.wait.side+" wait · age "+e.wait.age+" of "+e.limit+" · "+fmt(e.wait.band):"No active wait");
+ $("facts").textContent=facts.join("\n");
+ $("prices").textContent="Prior close "+e.prev.toFixed(1)+"\nOpen "+o.toFixed(1)+" · High "+h.toFixed(1)+" · Low "+l.toFixed(1)+" · Close "+c.toFixed(1);
+ $("choices").replaceChildren();
+ for(const [value,label] of choices){
+  const row=document.createElement("label"),input=document.createElement("input");
+  input.type="radio";input.name="answer";input.value=value;
+  row.append(input,document.createTextNode(" "+label));$("choices").append(row);
+ }
+ $("feedback").hidden=true;$("check").disabled=false;
+ $("previous").disabled=index===0;$("next").disabled=index===path.length-1;
+ $("count").textContent=(index+1)+" / "+path.length;
+ if(focus)$("position").focus();
+}
+function width(){
+ const w=Number($("width").value),half=4*w;
+ $("width-value").textContent=w.toFixed(2);
+ $("band-value").textContent="Half-width "+half.toFixed(2)+" · band "+(104-half).toFixed(2)+"–"+(104+half).toFixed(2);
+}
+$("position").tabIndex=-1;
+$("width").addEventListener("input",width);
+$("path").addEventListener("change",()=>{index=0;render();});
+$("previous").addEventListener("click",()=>{if(index>0){index--;render(true);}});
+$("next").addEventListener("click",()=>{if(index<paths[$("path").value].length-1){index++;render(true);}});
+$("quiz").addEventListener("submit",event=>{
+ event.preventDefault();
+ const a=document.querySelector('input[name="answer"]:checked'),e=paths[$("path").value][index];
+ $("feedback").textContent=!a?"Choose an answer first.":(a.value===e.expected?"That matches the rule. ":"Review the prices and state. ")+e.why;
+ $("feedback").hidden=false;checked=!!a;
+});
+width();render();
+</script>
+</body></html>
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -67,3 +67,7 @@
 ## Original zone signal reference
 
 Compared the current repository module with the multi-timeframe teaching draft. The original uses a single source interval, pivot-ATR bands and mutually exclusive waits. The teaching draft uses multiple lanes and different default boundaries. A separate local signal-only reference retains the original source and band calculations and mirrors key signal expressions. It assumes flat when consuming a valid candidate’s wait, so it can diverge while the original strategy holds a position. Static checks passed. Compilation, chart behavior and runtime parity remain unverified. No strategy or trading test was run. See README_qss_zone_original_reference.md.
+
+## Original-band lesson and wait changes
+
+The original-band lesson adds eight fictional paths and eighteen closed-candle frames. Local checks verified the stated rules, continuity and interaction handlers in a simplified document model. The lesson includes a cancellation and rejection on the same candle. The signal reference now offers a last-closed-bar wait-change row so a cancellation can remain visible when the rejection takes priority in the main panel. The change affects the explanation only. The original reference still assumes flat when consuming a valid candidate’s wait. The revised source has not been compiled or inspected in TradingView. No live chart, replay, strategy, performance test, alert or order was run for this revision. Reader comprehension remains unmeasured.
--- FILES.sha256
+++ FILES.sha256
@@ -1,21 +1,22 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-0d2a2f3b67d1f04f237469165dbdd66b5078880cff77a1033133c8cf0dd47f46  QSS_START_HERE.html
+5c1d66bff9861916fba44648f4db0a4eacf480c001355994e302f97873903433  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
-b744656c589db3967303bdc4f774f4ef9a3d57ed9db7b1d541e85533bf00226d  README_qss_zone_original_reference.md
+14f3f68a6b98c86305b2b28377e5e225b0ec2f997dc362491e5653068e982f03  README_qss_zone_original_reference.md
 f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-66a8e66eaf1ba945024f29cac695cf47f0fb9a82bb6422a7b93794b505d14e0c  REVIEW_STATUS.md
+d8ad79e28b4ae28397bb7dcaa276d2a2f59c32c6d72bedd5613dd91d6523d0f5  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
 b020b03d13b87f3c21c38e419a8a1870ca5040b857e7bbb09eb2314ff277573b  qss_zone_first_session_guide.html
-9bf6195f80c84457f0cdf146fa242538cd7bdd4305ddfe8dfeca71717a09184a  qss_zone_original_signal_reference.pine
+8a433cd1dc5a072e04d0ed24a00b49c011b1112fa8e75b14756ec315d16a4eab  qss_zone_original_lesson.html
+61ee72a6b99b3d756b4972015edece2caba9cb67e6b3a0d30d388dd194105185  qss_zone_original_signal_reference.pine
 3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54  qss_zone_selected_band_draft.pine
 8ba799fdef527fac4d331af82ec3abfaba5635bb851a957b2e5723d06dfe2996  qss_zone_selected_band_preview.html
 43f9faa375419aa02e5bea68498d61824e5b18e3b6a6d69c846dd1701c08aaed  qss_zone_transfer_practice.html
```

## Original-zone pivot confirmation timing · 2026-12-18

The local signal reference now displays the pivot time and the confirming source bar’s close, including for frozen waits. A separate one-source-bar-offset request records confirmation timestamps. The original source and band blocks remain unchanged. New reference SHA-256 `83ca9267fb625cd40a92875afb2f0716af93b30a3a7ce12bb645529bcfb50ddd`. The fictional lesson adds editable pivot and ATR values and a source-bar timeline. Local source and interaction checks passed. Browser policy blocked opening the local file, so visual and assistive-technology review remain unverified. The Pine revision is uncompiled and uninspected in TradingView. No trading test, replay, alert or order was run. The reference assumes flat for wait consumption. The patch below updates the previous 23-file starter and was verified locally.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -36,7 +36,7 @@
 <p class="tag">Step 2 · Zone Retest</p>
 <h2>Follow a band through a break and later retest</h2>
 <p class="note">Start with the original repository strategy’s single-interval, pivot-ATR band rules. The separate multi-timeframe draft uses different boundaries and waits. Their markers can differ.</p>
-<p>Open the <a href="qss_zone_original_lesson.html">interactive original-band lesson</a>. Try the band calculator and move through the fictional closed candles. Include the cancellation and same-candle rejection example. Then read the <a href="README_qss_zone_original_reference.md">original rule comparison</a> and review the <a href="qss_zone_original_signal_reference.pine">signal reference draft</a>.</p>
+<p>Open the <a href="qss_zone_original_lesson.html">interactive original-band lesson</a>. Try the band calculator, move the source timeline to see when a pivot becomes known, then work through the fictional closed candles. Include the cancellation and same-candle rejection example. Then read the <a href="README_qss_zone_original_reference.md">original rule comparison</a> and review the <a href="qss_zone_original_signal_reference.pine">signal reference draft</a>.</p>
 <ol>
 <li>Identify the band and when its pivot became known.</li>
 <li>Read the break, then the later wait and possible retest.</li>
--- README_qss_zone_original_reference.md
+++ README_qss_zone_original_reference.md
@@ -11,7 +11,7 @@
 The comparison uses [the repository module at the inspected commit](https://github.com/jshields55/qss-indicators/blob/02ecf9e660d6e51b94a8a489af51f64fd3786ee7/zone_retest_module.pine).
 
 - Repository source Git blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0`, SHA-256 `caceeb769002d66e6568b6029888de4f5473688d48cabb3502db2d5802de388f`.
-- Local signal reference SHA-256 `61ee72a6b99b3d756b4972015edece2caba9cb67e6b3a0d30d388dd194105185`.
+- Local signal reference SHA-256 `83ca9267fb625cd40a92875afb2f0716af93b30a3a7ce12bb645529bcfb50ddd`.
 - The separate [Zone Selected Band draft](qss_zone_selected_band_draft.pine) is based on the multi-timeframe First Session draft. Its source SHA-256 is `3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54`.
 
 ## What the original does
@@ -50,6 +50,8 @@
 
 Open [the interactive original-band lesson](qss_zone_original_lesson.html) after extracting the starter folder. It uses eight fictional paths and eighteen closed-candle examples. Change the example pivot, ATR and width to see how the band is calculated. Move through a path one candle at a time, then answer the question about the current state. Examples cover rejection, a break followed by a later retest, cancellation, expiry, an opposite break and a newly confirmed band.
 
+The source timeline separates the pivot bar, the right-side bars and the next source interval. The panel shows the pivot bar’s opening time and the closing time of the source bar that confirmed it, in the symbol’s exchange time zone. A frozen wait retains the confirmation time of its own band. The request uses a one-source-bar offset with lookahead enabled, following [TradingView’s confirmed higher-timeframe pattern](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/). The source close is distinct from the next available chart bar, which may be delayed by a session gap. TradingView documents [time and time_close](https://www.tradingview.com/pine-script-docs/concepts/time/) and [pivot confirmation delay](https://www.tradingview.com/pine-script-docs/faq/visuals/). Confirm the regular candle style manually because the standard-chart flag does not establish the visual style.
+
 A cancellation can occur on the same candle as a rejection of the original resistance. The panel can show the rejection as its main state while the optional **Wait changes** row records the cancellation. A break starts a wait on its own candle and cannot also be its later retest. The row records changes on the last closed chart candle, including consumption under the flat assumption. It does not store a history or show a fill. The fictional lesson isolates the stated conditions and is not a market replay or a substitute for the original strategy.
 
 ## Review order
@@ -61,4 +63,4 @@
 
 ## Local checks and limits
 
-The original input, higher-timeframe source and band-calculation blocks match the reference as text. Local checks also compared key break, wait, retest and stop expressions and checked basic lexical balance. They cannot establish compilation, chart appearance, runtime equivalence or profitability. The repository strategy and the existing multi-timeframe drafts remain unchanged.
+The original input, higher-timeframe source and band-calculation blocks match the reference as text. A separate display-only request records confirmation times for matching source pivots, with both returned fields offset by one source bar. Local checks also compared key break, wait, retest and stop expressions and checked basic lexical balance. They cannot establish compilation, chart appearance, runtime equivalence or profitability. The repository strategy and the existing multi-timeframe drafts remain unchanged.
--- qss_zone_original_signal_reference.pine
+++ qss_zone_original_signal_reference.pine
@@ -39,6 +39,19 @@
      gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
 
 
+// Confirmation timestamps are recorded on the source bar that confirms each pivot.
+// The one-bar offset exposes completed source values.
+f_confirmTimes() =>
+    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
+    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
+    int highAt = ta.valuewhen(not na(ph), time_close, 0)
+    int lowAt = ta.valuewhen(not na(pl), time_close, 0)
+    [highAt[1], lowAt[1]]
+
+[highConfirmed, lowConfirmed] = request.security(
+     syminfo.tickerid, zoneTf, f_confirmTimes(),
+     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
+
 bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5 and timeframe.in_seconds(zoneTf) > timeframe.in_seconds()
 bool showMarks = input.bool(true, "Show candidate marks")
 bool showPanel = input.bool(true, "Show explanation panel")
@@ -72,6 +85,8 @@
 var float flippedResistanceTop = na
 var int longPivot = na
 var int shortPivot = na
+var int longConfirmed = na
+var int shortConfirmed = na
 
 float longStopCandidate = ta.lowest(low, stopLookback) - chartAtr * stopAtrPad
 float shortStopCandidate = ta.highest(high, stopLookback) + chartAtr * stopAtrPad
@@ -90,6 +105,20 @@
     f_price(lo) + "–" + f_price(hi)
 f_time(int t) =>
     na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)
+f_source(int pivot, int confirmed) =>
+    "Pivot " + f_time(pivot) + "\nConfirmed at source close " + f_time(confirmed)
+f_tf() =>
+    float minutes = str.tonumber(zoneTf)
+    string tfText = zoneTf
+    if not na(minutes)
+        tfText := minutes >= 60 and minutes % 60 == 0 ? str.tostring(minutes / 60, "#") + " h" : str.tostring(minutes, "#") + " min"
+    else if zoneTf == "D" or zoneTf == "1D"
+        tfText := "1 day"
+    else if zoneTf == "W" or zoneTf == "1W"
+        tfText := "1 week"
+    else if zoneTf == "M" or zoneTf == "1M"
+        tfText := "1 month"
+    tfText
 
 f_wrap(string value, int limit) =>
     string result = ""
@@ -119,6 +148,7 @@
     float endedLo = na
     float endedHi = na
     int endedPivot = na
+    int endedConfirmed = na
     if useBreakRetest and brokeAboveResistance
         if waitLongRetest
             waitChangeText := f_note(waitChangeText, "Long wait replaced · " + f_band(flippedSupportBottom, flippedSupportTop))
@@ -130,6 +160,7 @@
         flippedSupportBottom := resistanceBottom
         flippedSupportTop := resistanceTop
         longPivot := swingHighTime
+        longConfirmed := highConfirmed
         waitShortRetest := false
     if useBreakRetest and brokeBelowSupport
         if waitShortRetest
@@ -142,12 +173,14 @@
         flippedResistanceBottom := supportBottom
         flippedResistanceTop := supportTop
         shortPivot := swingLowTime
+        shortConfirmed := lowConfirmed
         waitLongRetest := false
     if waitLongRetest and (bar_index - longBreakBar > retestBars or close < flippedSupportBottom)
         ended := bar_index - longBreakBar > retestBars ? "Long wait expired" : "Long wait cancelled"
         endedLo := flippedSupportBottom
         endedHi := flippedSupportTop
         endedPivot := longPivot
+        endedConfirmed := longConfirmed
         waitChangeText := f_note(waitChangeText, ended + " · " + f_band(endedLo, endedHi))
         waitLongRetest := false
     if waitShortRetest and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
@@ -155,6 +188,7 @@
         endedLo := flippedResistanceBottom
         endedHi := flippedResistanceTop
         endedPivot := shortPivot
+        endedConfirmed := shortConfirmed
         waitChangeText := f_note(waitChangeText, ended + " · " + f_band(endedLo, endedHi))
         waitShortRetest := false
     bool longRetestTouch = waitLongRetest and bar_index > longBreakBar and low <= flippedSupportTop and high >= flippedSupportBottom
@@ -175,10 +209,11 @@
         float lo = isRetest ? (isLong ? flippedSupportBottom : flippedResistanceBottom) : (isLong ? supportBottom : resistanceBottom)
         float hi = isRetest ? (isLong ? flippedSupportTop : flippedResistanceTop) : (isLong ? supportTop : resistanceTop)
         int pivot = isRetest ? (isLong ? longPivot : shortPivot) : (isLong ? swingLowTime : swingHighTime)
+        int confirmed = isRetest ? (isLong ? longConfirmed : shortConfirmed) : (isLong ? lowConfirmed : highConfirmed)
         float stop = isLong ? longStopCandidate : shortStopCandidate
         float risk = isLong ? close - stop : stop - close
         statusText := (isLong ? "Long " : "Short ") + (isRetest ? "retest candidate" : "rejection candidate")
-        bandText := f_band(lo, hi) + "\nPivot " + f_time(pivot)
+        bandText := f_band(lo, hi) + "\n" + f_source(pivot, confirmed)
         nextText := "A rule matched. This study assumes flat for wait consumption."
         if not na(risk) and risk > syminfo.mintick
             float target = close + (isLong ? 1 : -1) * risk * targetR
@@ -199,11 +234,11 @@
         float hi = isLong ? flippedSupportTop : flippedResistanceTop
         int age = bar_index - (isLong ? longBreakBar : shortBreakBar)
         statusText := age == 0 ? (isLong ? "Close crossed above resistance · long wait started" : "Close crossed below support · short wait started") : (isLong ? "Waiting for a long retest" : "Waiting for a short retest")
-        bandText := f_band(lo, hi) + "\nPivot " + f_time(isLong ? longPivot : shortPivot)
+        bandText := f_band(lo, hi) + "\n" + f_source(isLong ? longPivot : shortPivot, isLong ? longConfirmed : shortConfirmed)
         nextText := (isLong ? "Later touch and close above the band and open." : "Later touch and close below the band and open.") + " Age " + str.tostring(age) + "/" + str.tostring(retestBars)
     else if ended != ""
         statusText := ended
-        bandText := f_band(endedLo, endedHi) + "\nPivot " + f_time(endedPivot)
+        bandText := f_band(endedLo, endedHi) + "\n" + f_source(endedPivot, endedConfirmed)
         nextText := "A new break is needed for another wait."
     else
         statusText := "No candidate on the last closed bar"
@@ -213,10 +248,10 @@
         float sGap = hasS ? math.max(math.max(supportBottom - close, close - supportTop), 0.0) : na
         bool chooseR = hasR and (not hasS or rGap <= sGap)
         if chooseR
-            bandText := "Resistance " + f_band(resistanceBottom, resistanceTop) + "\nPivot " + f_time(swingHighTime)
+            bandText := "Resistance " + f_band(resistanceBottom, resistanceTop) + "\n" + f_source(swingHighTime, highConfirmed)
             nextText := useRejections and useBreakRetest ? "Rejection needs a touch and close below the band and open. A close crossing above starts a wait." : useRejections ? "Rejection needs a touch and close below the band and open." : useBreakRetest ? "A close crossing above the band starts a wait." : "Both signal types are off."
         else if hasS
-            bandText := "Support " + f_band(supportBottom, supportTop) + "\nPivot " + f_time(swingLowTime)
+            bandText := "Support " + f_band(supportBottom, supportTop) + "\n" + f_source(swingLowTime, lowConfirmed)
             nextText := useRejections and useBreakRetest ? "Rejection needs a touch and close above the band and open. A close crossing below starts a wait." : useRejections ? "Rejection needs a touch and close above the band and open." : useBreakRetest ? "A close crossing below the band starts a wait." : "Both signal types are off."
         else
             bandText := "No confirmed band available"
@@ -249,14 +284,14 @@
     table.cell(panel, 1, row, f_wrap(value, 38), bgcolor=color.rgb(20, 29, 40), text_color=color.white, text_halign=text.align_left)
 if barstate.islast
     if showPanel
-        f_row(0, "QSS Zone reference", "Signal only · assumes flat")
+        f_row(0, "QSS Zone reference", "Signal only · assumes flat\nVerify regular candles")
         f_row(1, "Bar closed", usable ? closeText : "Paused")
         f_row(2, "Now", usable ? statusText : "Select standard 5-minute candles and a higher source timeframe.")
         f_row(3, "Which band", usable ? bandText : "Paused")
         f_row(4, "Next check", usable ? nextText : "Paused")
         f_row(5, "Preview only", usable ? previewText : "Paused")
         f_row(6, "Chart marks", (showMarks ? "Triangle = rejection · circle = retest. Below = long · above = short." : "Candidate marks hidden.") + (showZones ? "" : "\nZone drawings hidden.") + "\nNo orders or broker fills.")
-        f_row(7, "Rules", "Rejection " + (useRejections ? "on" : "off") + " · break/retest " + (useBreakRetest ? "on" : "off"))
+        f_row(7, "Rules", "Source " + f_tf() + " · " + str.tostring(pivotRight) + " source bars to confirm\nRejection " + (useRejections ? "on" : "off") + " · break/retest " + (useBreakRetest ? "on" : "off"))
         if showWaitReceipt
             f_row(8, "Wait changes", usable ? waitChangeText : "Paused")
     else
--- qss_zone_original_lesson.html
+++ qss_zone_original_lesson.html
@@ -7,6 +7,7 @@
 <style>
 :root{color-scheme:dark;--bg:#101722;--card:#1b2839;--line:#52687e;--ink:#f4f7fa;--muted:#c4d2df;--accent:#9edcff;--gold:#ffdb89;--up:#72d6b5;--down:#f49ba6}
 *{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.55 system-ui,sans-serif}main{max-width:940px;margin:auto;padding:24px 16px 48px}h1,h2,h3,p{margin:0 0 12px}h1{font-size:clamp(2rem,5vw,3rem);line-height:1.15}a{color:var(--accent)}.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin:16px 0}.note{border-left:4px solid var(--gold);padding:10px 14px;background:#29271f;border-radius:5px}.muted,small{color:var(--muted)}.grid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(220px,1fr);gap:16px;align-items:start}svg{width:100%;height:auto;background:#101b29;border:1px solid var(--line);border-radius:9px}select,button,input{font:inherit}select,button{color:var(--ink);background:#26394e;border:1px solid #8298ae;border-radius:8px;padding:8px 12px;max-width:100%}button{cursor:pointer}button:disabled{opacity:.5;cursor:default}input{accent-color:var(--accent)}a:focus-visible,button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--gold);outline-offset:3px}label{display:block;padding:5px 0}fieldset{border:1px solid var(--line);border-radius:9px;margin:12px 0;padding:12px}legend,dt{font-weight:700}dl{margin:0}dd{margin:0 0 10px;white-space:pre-line}.controls{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:12px}.feedback{border-left:4px solid var(--accent);background:#20374a;padding:10px 12px;margin:12px 0}.key{display:flex;gap:12px;flex-wrap:wrap;font-size:.9rem;color:var(--muted)}.sw{display:inline-block;width:12px;height:12px;border:1px solid white;margin-right:4px}[hidden]{display:none!important}@media(max-width:680px){.grid{grid-template-columns:1fr}.card{padding:13px}}
+.inputs{display:flex;gap:12px;flex-wrap:wrap;margin:10px 0}.inputs label{display:grid;gap:4px}.inputs input{width:140px}.pivot-bars{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0}.pivot-bars li{border:1px solid var(--line);border-radius:7px;padding:6px 9px;margin:0}.pivot-bars .closed{background:#263b4f}.pivot-bars .pivot{border:2px solid var(--gold)}.pivot-bars .future{opacity:.65}
 </style>
 </head>
 <body><main>
@@ -17,12 +18,25 @@
 <section class="card">
 <h2>See how the band is sized</h2>
 <p>A pivot at 104.0 with a source ATR of 4.0 and a width multiplier of 0.20 has a half-width of 0.8. The band is 103.2–104.8. ATR summarizes recent price movement on the source interval.</p>
+<div class="inputs">
+<label for="pivot-price">Pivot price <input id="pivot-price" type="number" step="any" value="104"></label>
+<label for="atr-value">Source ATR <input id="atr-value" type="number" min="0.01" step="any" value="4"></label>
+</div>
 <label for="width">Fictional width multiplier <strong id="width-value">0.20</strong></label>
 <input id="width" type="range" min="0.05" max="0.50" step="0.05" value="0.20">
 <p id="band-value" aria-live="polite"></p>
 <p class="muted">This calculator changes the illustration only. The lessons below keep the original example’s 0.20 setting.</p>
 </section>
 <section class="card">
+<h2>When was the pivot known?</h2>
+<p>These fictional four-hour bars use three bars on each side of a high pivot. The pivot is on bar 4. The three bars to its right must close before it can be confirmed.</p>
+<label for="pivot-step">Source timeline <strong id="pivot-count"></strong></label>
+<input id="pivot-step" type="range" min="0" max="8" step="1" value="0">
+<p id="pivot-status" role="status"></p>
+<ol id="pivot-bars" class="pivot-bars" aria-label="Source candle highs"></ol>
+<p class="muted">The reference requests completed source values. In this example the confirmed pivot is available from the next source interval. Session gaps can delay the next chart bar.</p>
+</section>
+<section class="card">
 <h2>Read a closed candle</h2>
 <label for="path"><strong>Choose an example path</strong></label>
 <select id="path">
@@ -95,6 +109,13 @@
  ["waiting","The existing wait continues"],["cancelled","The wait is cancelled"],
  ["expired","The wait expires"],["none","No candidate or new wait"]
 ];
+const sourceHighs=[100,101,102,104,103,102,101];
+function pivotStage(step){
+ if(step<4)return "The possible pivot bar has not closed.";
+ if(step<7)return "The pivot bar has closed. "+(7-step)+" right-side "+(7-step===1?"bar remains":"bars remain")+" to close.";
+ if(step===7)return "The third right-side bar has closed. The source confirms the high at 104.";
+ return "The next source interval has begun. The reference can show the confirmed pivot on the next available chart bar.";
+}
 // Each fictional frame supplies its prior state. This checks one rule illustration only.
 function classify(e){
  const [o,h,l,c]=e.bar, touch=b=>b&&l<=b[1]&&h>=b[0];
@@ -169,12 +190,31 @@
  if(focus)$("position").focus();
 }
 function width(){
- const w=Number($("width").value),half=4*w;
+ const w=Number($("width").value),p=Number($("pivot-price").value),atr=Number($("atr-value").value);
  $("width-value").textContent=w.toFixed(2);
- $("band-value").textContent="Half-width "+half.toFixed(2)+" · band "+(104-half).toFixed(2)+"–"+(104+half).toFixed(2);
+ if(!$("pivot-price").value.trim()||!$("atr-value").value.trim()||!Number.isFinite(p)||!Number.isFinite(atr)||atr<=0){
+  $("band-value").textContent="Enter a pivot price and a positive ATR.";return;
+ }
+ const half=atr*w;
+ $("band-value").textContent="Half-width "+half.toFixed(2)+" · band "+(p-half).toFixed(2)+"–"+(p+half).toFixed(2);
 }
+function timeline(){
+ const step=Number($("pivot-step").value),closed=Math.min(step,7);
+ $("pivot-count").textContent=step===8?"Next interval":closed+" of 7 bars closed";
+ $("pivot-status").textContent=pivotStage(step);
+ $("pivot-bars").replaceChildren();
+ sourceHighs.forEach((high,i)=>{
+  const item=document.createElement("li");
+  item.className=(i<closed?"closed":"future")+(i===3?" pivot":"");
+  item.textContent="Bar "+(i+1)+" · "+(i<closed?"high "+high:"not closed")+(i===3?" · possible pivot":"");
+  $("pivot-bars").append(item);
+ });
+}
 $("position").tabIndex=-1;
 $("width").addEventListener("input",width);
+$("pivot-price").addEventListener("input",width);
+$("atr-value").addEventListener("input",width);
+$("pivot-step").addEventListener("input",timeline);
 $("path").addEventListener("change",()=>{index=0;render();});
 $("previous").addEventListener("click",()=>{if(index>0){index--;render(true);}});
 $("next").addEventListener("click",()=>{if(index<paths[$("path").value].length-1){index++;render(true);}});
@@ -184,6 +224,6 @@
  $("feedback").textContent=!a?"Choose an answer first.":(a.value===e.expected?"That matches the rule. ":"Review the prices and state. ")+e.why;
  $("feedback").hidden=false;checked=!!a;
 });
-width();render();
+width();timeline();render();
 </script>
 </body></html>
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -71,3 +71,7 @@
 ## Original-band lesson and wait changes
 
 The original-band lesson adds eight fictional paths and eighteen closed-candle frames. Local checks verified the stated rules, continuity and interaction handlers in a simplified document model. The lesson includes a cancellation and rejection on the same candle. The signal reference now offers a last-closed-bar wait-change row so a cancellation can remain visible when the rejection takes priority in the main panel. The change affects the explanation only. The original reference still assumes flat when consuming a valid candidate’s wait. The revised source has not been compiled or inspected in TradingView. No live chart, replay, strategy, performance test, alert or order was run for this revision. Reader comprehension remains unmeasured.
+
+## Pivot confirmation and source timing
+
+The original-zone reference now shows both the pivot time and the close of its confirming source bar. Frozen waits retain their own confirmation time. A separate fictional timeline demonstrates the three right-side bars and the next source interval. The band calculator accepts a pivot price, ATR and width. Static source and simplified interaction checks passed. A local browser attempt was blocked by the browser’s file-URL policy, so visual layout and assistive-technology behavior remain unverified. The Pine revision remains uncompiled and uninspected in TradingView. No trading test, replay, alert or order was run.
--- FILES.sha256
+++ FILES.sha256
@@ -1,22 +1,22 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-5c1d66bff9861916fba44648f4db0a4eacf480c001355994e302f97873903433  QSS_START_HERE.html
+918cdbadbe3cd97dc12cb2c4b3d2b0eabbb4d628e7f3541759ce45bc4f690453  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
-14f3f68a6b98c86305b2b28377e5e225b0ec2f997dc362491e5653068e982f03  README_qss_zone_original_reference.md
+1e0d2537a488234a5903673cc0bb84b352207f5d6646871733cecacad569d157  README_qss_zone_original_reference.md
 f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-d8ad79e28b4ae28397bb7dcaa276d2a2f59c32c6d72bedd5613dd91d6523d0f5  REVIEW_STATUS.md
+f77171f3529372d6a072561eca6e129e164133a80fc547b24b3cdab34d535501  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
 b020b03d13b87f3c21c38e419a8a1870ca5040b857e7bbb09eb2314ff277573b  qss_zone_first_session_guide.html
-8a433cd1dc5a072e04d0ed24a00b49c011b1112fa8e75b14756ec315d16a4eab  qss_zone_original_lesson.html
-61ee72a6b99b3d756b4972015edece2caba9cb67e6b3a0d30d388dd194105185  qss_zone_original_signal_reference.pine
+ac83b79782d1258cf1a9dc686c1b35da4aa3fed5b0e5300a31dcbd04db65c8be  qss_zone_original_lesson.html
+83ca9267fb625cd40a92875afb2f0716af93b30a3a7ce12bb645529bcfb50ddd  qss_zone_original_signal_reference.pine
 3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54  qss_zone_selected_band_draft.pine
 8ba799fdef527fac4d331af82ec3abfaba5635bb851a957b2e5723d06dfe2996  qss_zone_selected_band_preview.html
 43f9faa375419aa02e5bea68498d61824e5b18e3b6a6d69c846dd1701c08aaed  qss_zone_transfer_practice.html
```

## Pivot methods and systematic-model evidence · 2026-12-18

Reviewed two official TradingView tutorial transcripts and help pages. Swing pivots require right-side confirmation, while Standard Pivot Points uses period-price formulas. The original reference now labels its pivot as a swing pivot. New SHA-256 `c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860`. The lesson adds a worked comparison. The new report also describes the scope of the New York Fed’s historical FX level study and the AQR Managed Futures Strategy Fund’s SEC-filed results. Neither validates QSS profitability. The label change is text-only. Static source, lesson, archive and patch checks passed. The Pine revision remains uncompiled and uninspected in TradingView. No trading test, replay, alert or order was run. The starter contains 24 files. The patch below updates the previous starter.

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -67,7 +67,7 @@
 </section>
 <section class="card">
 <h2>For the project reviewer</h2>
-<p>Read the <a href="REVIEW_STATUS.md">review status and evidence checklist</a>, then the <a href="README_qss_zone_tutorial_comparison.md">tutorial comparison</a> and <a href="README_qss_luxalgo_mtf_source_comparison.md">LuxAlgo source comparison</a>. Broader research is in <a href="TRADINGVIEW_AI_RESEARCH.md">TradingView and AI research</a> and the <a href="README_jooviers_gems_five_video_review.md">Jooviers review</a>.</p>
+<p>Read the <a href="REVIEW_STATUS.md">review status and evidence checklist</a> and the <a href="README_qss_model_evidence.md">pivot and systematic-model evidence review</a>, then the <a href="README_qss_zone_tutorial_comparison.md">tutorial comparison</a> and <a href="README_qss_luxalgo_mtf_source_comparison.md">LuxAlgo source comparison</a>. Broader research is in <a href="TRADINGVIEW_AI_RESEARCH.md">TradingView and AI research</a> and the <a href="README_jooviers_gems_five_video_review.md">Jooviers review</a>.</p>
 <p class="muted">All included guides work locally. Research links open external pages when selected. The package contains indicators and documentation, with no broker connection.</p>
 </section>
 </main></body></html>
--- README_qss_zone_original_reference.md
+++ README_qss_zone_original_reference.md
@@ -11,7 +11,7 @@
 The comparison uses [the repository module at the inspected commit](https://github.com/jshields55/qss-indicators/blob/02ecf9e660d6e51b94a8a489af51f64fd3786ee7/zone_retest_module.pine).
 
 - Repository source Git blob `2a0728db2ae9bbbb152b9c9f6879cdb392d717f0`, SHA-256 `caceeb769002d66e6568b6029888de4f5473688d48cabb3502db2d5802de388f`.
-- Local signal reference SHA-256 `83ca9267fb625cd40a92875afb2f0716af93b30a3a7ce12bb645529bcfb50ddd`.
+- Local signal reference SHA-256 `c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860`.
 - The separate [Zone Selected Band draft](qss_zone_selected_band_draft.pine) is based on the multi-timeframe First Session draft. Its source SHA-256 is `3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54`.
 
 ## What the original does
@@ -46,6 +46,10 @@
 
 These are hand-calculated fictional examples of rule differences. They are not market observations, trade simulations or performance results. Choosing Pivot ± ATR in the multi-timeframe draft can align the width for a matched pivot. It leaves the other differences in the table.
 
+## Distinguish pivot methods
+
+The panel calls the source a swing pivot. TradingView’s Standard Pivot Points uses a different formula and source period. See [the model evidence review](README_qss_model_evidence.md) for worked values, tutorial timestamps, the scope of the New York Fed study and a disclosed systematic fund example. None establishes QSS profitability.
+
 ## Learn the original band rules
 
 Open [the interactive original-band lesson](qss_zone_original_lesson.html) after extracting the starter folder. It uses eight fictional paths and eighteen closed-candle examples. Change the example pivot, ATR and width to see how the band is calculated. Move through a path one candle at a time, then answer the question about the current state. Examples cover rejection, a break followed by a later retest, cancellation, expiry, an opposite break and a newly confirmed band.
--- qss_zone_original_signal_reference.pine
+++ qss_zone_original_signal_reference.pine
@@ -106,7 +106,7 @@
 f_time(int t) =>
     na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)
 f_source(int pivot, int confirmed) =>
-    "Pivot " + f_time(pivot) + "\nConfirmed at source close " + f_time(confirmed)
+    "Swing pivot " + f_time(pivot) + "\nConfirmed at source close " + f_time(confirmed)
 f_tf() =>
     float minutes = str.tonumber(zoneTf)
     string tfText = zoneTf
--- qss_zone_original_lesson.html
+++ qss_zone_original_lesson.html
@@ -16,6 +16,13 @@
 <p>Learn the single-timeframe ATR band and the original break/retest sequence using fictional prices.</p>
 <p class="note">Each example supplies the known band and previous wait state. This lesson has no market or broker connection. A candidate is a rule match. It does not establish an order or fill.</p>
 <section class="card">
+<h2>Two meanings of pivot</h2>
+<p><strong>Swing pivot</strong> looks for a high or low with surrounding bars. QSS waits for the bars on the right to close, then sizes a band around the swing using source ATR.</p>
+<p><strong>Standard Pivot Points</strong> calculates levels from a previous period. With fictional high 104, low 96 and close 100, the Traditional method gives P = 100, R1 = 104 and S1 = 96. A separate QSS swing high of 104 with ATR 4 and width 0.20 gives a band of 103.2–104.8.</p>
+<details><summary>Check the difference</summary><p>Which method needs later bars to confirm the swing? The QSS swing method. The Standard example uses the previous period’s prices.</p></details>
+<p><a href="README_qss_model_evidence.md">Read the source comparison</a> for the tutorial and evidence limits.</p>
+</section>
+<section class="card">
 <h2>See how the band is sized</h2>
 <p>A pivot at 104.0 with a source ATR of 4.0 and a width multiplier of 0.20 has a half-width of 0.8. The band is 103.2–104.8. ATR summarizes recent price movement on the source interval.</p>
 <div class="inputs">
--- /dev/null
+++ README_qss_model_evidence.md
@@ -0,0 +1,75 @@
+# QSS model evidence and pivot terminology
+
+## Main finding
+
+A useful beginner indicator needs a traceable explanation of its levels, the time those levels became known, and the difference between a rule match and an execution. Public tutorials teach several different meanings of “pivot.” QSS’s original Zone Retest uses confirmed swing highs and lows with an ATR band. The Standard Pivot Points tool uses formulas based on the selected period’s prices. The two can produce different levels even with the same symbol and interval.
+
+This review adds two official TradingView tutorials, an empirical study of published foreign-exchange levels, and a real systematic fund’s filed performance disclosure. These sources answer different questions. None establishes that the QSS draft is profitable or that a particular public TradingView indicator has a verified profitable live record.
+
+## What the tutorials teach
+
+### Pivot Points High Low Indicator
+
+[TradingView’s tutorial](https://www.youtube.com/watch?v=XLVBBLpt1nk) was published in July 2026. The English auto-generated captions were retrieved on December 18, 2026. They can misrecognize speech. The review used the captions and public help text. The visual sequence was not independently viewed.
+
+- Around 0:00–0:52 the presenter introduces the indicator and adds it through the indicator menu.
+- Around 0:52–2:05 the presenter explains separate left and right lengths for highs and lows. The example uses ten bars on each side. Shorter settings identify more short-term swings, while longer settings require more surrounding bars.
+- Around 2:05–3:00 the presenter changes label appearance and discusses visibility settings. Around 3:00–4:45 the presenter uses swing sequences as market-structure references and explains that the pivot is confirmed after the turning point.
+- The [official High Low help page](https://www.tradingview.com/support/solutions/43000589195-pivot-points-high-low/) describes lower highs on either side of a high pivot and higher lows on either side of a low pivot.
+
+QSS uses this kind of swing concept. Its original default uses three source bars to the right. On a continuous four-hour example, those three bars span twelve hours after the pivot bar closes. A session gap can make the elapsed clock time longer. The source request uses completed values, so the next available chart bar can arrive later still. A marker plotted back on the pivot bar would not make the information available at that earlier time.
+
+### Standard Pivot Points
+
+[TradingView’s Standard Pivot Points tutorial](https://www.youtube.com/watch?v=pnITIxt9ZTQ) was published in July 2025. The English auto-generated captions were retrieved on December 18, 2026. The review used captions and the [official calculation guide](https://www.tradingview.com/support/solutions/43000521824-pivot-points-standard/).
+
+- Around 0:00–2:00 the presenter opens the Standard tool and points to its calculation documentation.
+- Around 2:00–5:30 the presenter illustrates P, R and S levels and cautions that price can move through levels.
+- Around 5:30–10:00 the presenter changes pivot type and source period. Around 10:00–12:30 the presenter discusses daily-based values and labels. Around 12:30–end the presenter adjusts visibility and the number of levels.
+- The official Traditional formula uses the previous source period’s high, low and close to calculate P. R1 and S1 are then derived from P and the previous low and high. Other calculation types use different formulas. The tool’s daily-based setting and the session can affect inputs.
+
+For a fictional previous period with high 104, low 96 and close 100, Traditional P is 100, R1 is 104 and S1 is 96. Separately, suppose a confirmed swing high is 104 and its source ATR is 4. The QSS original band at width 0.20 is 103.2–104.8. The matching value of 104 is coincidental. These calculations use different inputs and confirmation rules. Neither example predicts the next price.
+
+## Evidence from an empirical level study
+
+Carol Osler’s [New York Fed Economic Policy Review article](https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf) studied levels published by six firms from January 1996 through March 1998. It used one-minute indicative quotes for the dollar against the German mark, Japanese yen and British pound during the New York day. The study compared observed trend interruptions at published levels with outcomes at 10,000 sets of artificial levels.
+
+The author reported more interruptions at published levels than at the comparison levels, with differences across firms and currencies. The published strength rankings did not consistently predict which levels would interrupt trends. The study did not establish the net return of a QSS break-and-retest strategy. Its levels, period, currencies, quote data and outcome definition differ from QSS. An interruption can be too small or too late to cover costs.
+
+A separate [New York Fed staff report](https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf) examined conditional currency orders from one bank and proposed an explanation involving the clustering of stop and take-profit orders. That evidence does not reveal the order book behind a present-day QSS chart. Avoid labeling a candle as proof of institutional orders.
+
+## A real systematic strategy with disclosed results
+
+The [AQR Managed Futures Strategy Fund summary prospectus filed with the SEC](https://www.sec.gov/Archives/edgar/data/1444822/000119312526198087/d24166d497k.htm), dated May 1, 2026, describes a proprietary systematic process using price and fundamental data across commodities, currencies, equities and fixed income. It may take long and short exposures through futures, forwards, swaps and other instruments. The filing describes leverage, model and data risk, trading costs and high turnover.
+
+The Class I shares, AQMIX, reported the following returns before investor taxes for periods ending December 31, 2025. The five- and ten-year figures are annualized. The prospectus states its table includes applicable fees and sales charges.
+
+| Period | AQMIX | ICE BofA US 3-Month Treasury Bill Index |
+| --- | ---: | ---: |
+| One year | 14.63% | 4.18% |
+| Five years | 11.13% | 3.17% |
+| Ten years | 3.58% | 2.18% |
+
+The comparison index excludes fees and taxes and has different risks. The filing’s annual-return table also shows negative calendar years, including −8.88% in 2018. These are historical fund-share returns, not the return of a single signal. The [SEC filing’s annual-return table](https://www.sec.gov/Archives/edgar/data/1444822/000119312526185725/R142.htm) provides the calendar-year figures.
+
+The fund is evidence that a systematic process has a disclosed operating history. Its rules are proprietary, and the disclosure does not provide a reproducible Pine strategy or prove a TradingView indicator’s profitability. An SEC filing is a disclosure, not an endorsement. The reported performance cannot be transferred to a five-minute QSS setup.
+
+The [CMT Association’s due-diligence discussion](https://cmtassociation.org/technically_speaking/technically-speaking-january-2016/) explains why independent account records and separated model records matter. A signal timestamp alone cannot verify a fill or net return. This report has not independently audited the fund’s underlying trades.
+
+## What QSS should carry forward
+
+| Finding | Product change | Evidence needed |
+| --- | --- | --- |
+| Pivot terminology can refer to distinct algorithms. | Label the QSS band as a swing band and show its pivot and confirmation times. Keep the source interval visible. | Inspect the exact draft on a standard five-minute chart and ask readers to explain the distinction. |
+| A source can be confirmed after the point shown on a chart. | Show the source close and explain the next available chart bar. Keep the frozen band’s original source time. | Review session gaps and a replacement while a wait is active. |
+| Published levels showed some predictive information in an older FX study. | Treat rejection and later retest as separate hypotheses. Explain that a level can fail. | If separately authorized, predefine hit, bounce and retest outcomes, compare matched arbitrary levels, then evaluate net results with costs. |
+| A real systematic fund uses multiple markets and risk controls. | Keep portfolio, execution and data assumptions visible in any future performance report. | Require reproducible rules, cost assumptions, exposure, drawdown, sample period and untouched evaluation data. |
+| A published performance number has a specific scope. | Label model candidates, hypothetical previews, modeled fills and actual broker records separately. | Reconcile source events and costs before making claims about a particular model. |
+
+## Immediate decision
+
+Keep the original single-source Zone Retest and the multi-timeframe teaching draft separately named. The original reference now calls its pivot a swing pivot. The lesson compares the two pivot methods using fictional prices. The change leaves signal expressions unchanged as text. It has not been compiled or inspected in TradingView.
+
+The prior QSS training summary reported weak net results for the original mechanical zone variants and stronger results for C2a under its stated assumptions. Those historical reports do not validate either current draft. The underlying ledgers were not reproduced in this review. The zone remains the user’s chosen learning foundation. Evaluate any economic hypothesis separately under an authorized plan.
+
+No market backtest, replay, alert or order was run for this review. Public tutorial coverage is selective. No profitability claim is made for the current QSS indicator or strategy.
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -75,3 +75,7 @@
 ## Pivot confirmation and source timing
 
 The original-zone reference now shows both the pivot time and the close of its confirming source bar. Frozen waits retain their own confirmation time. A separate fictional timeline demonstrates the three right-side bars and the next source interval. The band calculator accepts a pivot price, ATR and width. Static source and simplified interaction checks passed. A local browser attempt was blocked by the browser’s file-URL policy, so visual layout and assistive-technology behavior remain unverified. The Pine revision remains uncompiled and uninspected in TradingView. No trading test, replay, alert or order was run.
+
+## Pivot methods and systematic-model evidence
+
+Two TradingView tutorial transcripts and official help pages distinguish swing pivots from formula-based Standard Pivot Points. The local reference now labels its source “Swing pivot.” The original lesson compares fictional calculations. The new evidence review also covers the scope of the New York Fed’s historical FX study and the AQR Managed Futures Strategy Fund’s SEC-filed performance disclosure. Fund results do not establish a QSS or TradingView indicator’s profitability. The exact Pine revision remains uncompiled. No trading test, replay, alert or order was run. See README_qss_model_evidence.md for sources and limitations.
--- FILES.sha256
+++ FILES.sha256
@@ -1,22 +1,23 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-918cdbadbe3cd97dc12cb2c4b3d2b0eabbb4d628e7f3541759ce45bc4f690453  QSS_START_HERE.html
+cb1b937049bfe764d19c68e4e66f327398557b30f9c0666158bc007f5ccafe72  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
+1a5325c01b5bb87a801831e659cfb1a6371152b92b5e2c692e10a761b290b0c2  README_qss_model_evidence.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
-1e0d2537a488234a5903673cc0bb84b352207f5d6646871733cecacad569d157  README_qss_zone_original_reference.md
+58be618c18a3e7eb799506350b734b42503e3015f79dde497d8332cfce0172ce  README_qss_zone_original_reference.md
 f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-f77171f3529372d6a072561eca6e129e164133a80fc547b24b3cdab34d535501  REVIEW_STATUS.md
+fa5cb32ca5cee174c0eecb974f5d453d8f120fbedf9dbb5ad52c6084fac5921d  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
 b020b03d13b87f3c21c38e419a8a1870ca5040b857e7bbb09eb2314ff277573b  qss_zone_first_session_guide.html
-ac83b79782d1258cf1a9dc686c1b35da4aa3fed5b0e5300a31dcbd04db65c8be  qss_zone_original_lesson.html
-83ca9267fb625cd40a92875afb2f0716af93b30a3a7ce12bb645529bcfb50ddd  qss_zone_original_signal_reference.pine
+a210172d6658048d7ccee8568ecad66b21962c121b050a633b2c22b1f4d3cac5  qss_zone_original_lesson.html
+c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860  qss_zone_original_signal_reference.pine
 3ea76d1d3fe751e89ad27355ed6cb23ac0f30e15772b6f17ae4dfcbd35facf54  qss_zone_selected_band_draft.pine
 8ba799fdef527fac4d331af82ec3abfaba5635bb851a957b2e5723d06dfe2996  qss_zone_selected_band_preview.html
 43f9faa375419aa02e5bea68498d61824e5b18e3b6a6d69c846dd1701c08aaed  qss_zone_transfer_practice.html
```


## Zone chart review portable patch

```diff
--- README_qss_zone_original_reference.md
+++ README_qss_zone_original_reference.md
@@ -4,7 +4,7 @@
 
 The repository’s original zone module and the newer multi-timeframe teaching drafts describe related ideas with materially different rules. A reader could reasonably assume the newer chart is showing the original strategy’s signals. This reference makes the original band and signal rules easier to inspect while preserving that distinction.
 
-`qss_zone_original_signal_reference.pine` is a local, signal-only draft. It does not submit orders, simulate a position, create alerts or report performance. Its wait consumption assumes the original strategy is flat whenever a candidate with a valid risk distance appears. The original strategy checks its position before accepting an entry. The two can diverge after a position would have opened. This draft has not been compiled or inspected in TradingView.
+`qss_zone_original_signal_reference.pine` is a local, signal-only draft. It does not submit orders, simulate a position, create alerts or report performance. Its wait consumption assumes the original strategy is flat whenever a candidate with a valid risk distance appears. The original strategy checks its position before accepting an entry. The two can diverge after a position would have opened. The exact draft compiled and displayed on one temporary TradingView chart on December 18, 2026. See the chart observation below.
 
 ## Source identity
 
@@ -61,10 +61,18 @@
 ## Review order
 
 1. Read the original strategy and this signal reference together. Decide whether the product should teach the original single-interval rule, the multi-timeframe alternative, or both as separately named models.
-2. With separate authorization, compile the signal reference in a fresh unsaved TradingView editor and inspect its panel and marks on standard 5-minute candles. Record symbol, feed, session, source interval, settings and exact source hash.
+2. The exact signal reference was compiled and inspected on one temporary standard 5-minute chart. See the chart observation below. Further symbols, sessions and display sizes remain unreviewed.
 3. With separate authorization for behavioral comparison, compare the original strategy and reference on matched data. Record event times, band edges, direction, wait transitions and risk eligibility. Include cases where a position is open, since the reference assumes flat. Keep any unexplained difference open.
 4. Observe first-time readers explaining the original band, break, later retest and no-candidate state. Check whether they understand that a candidate and a preview do not establish a fill. Evaluate costs, execution and performance only under a separately authorized plan.
 
 ## Local checks and limits
 
 The original input, higher-timeframe source and band-calculation blocks match the reference as text. A separate display-only request records confirmation times for matching source pivots, with both returned fields offset by one source bar. Local checks also compared key break, wait, retest and stop expressions and checked basic lexical balance. They cannot establish compilation, chart appearance, runtime equivalence or profitability. The repository strategy and the existing multi-timeframe drafts remain unchanged.
+
+## TradingView chart observation — December 18, 2026
+
+The approved source with SHA-256 `c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860` was pasted into a fresh, unsaved Pine editor and added to a temporary chart. TradingView displayed the indicator and its panel without a visible compiler error. The chart was FX:SPX500 (FXCM), five-minute regular candles, with the default 4-hour source and three right-side source bars for confirmation. The market was shown as closed. The panel displayed the last closed bar as 2026-12-18 16:45 America/New_York and “No candidate on the last closed bar.”
+
+The panel showed a resistance band of 7198.10–7220.80, its swing-pivot time of 2026-12-17 14:00 and confirmation at the source close of 2026-12-18 06:00. Historical marks included a red triangle and a cyan circle near the band. The panel explained the triangle as a rejection and the circle as a retest, with direction determined by placement. It also stated that it assumes flat and has no orders or broker fills. The panel occupied a substantial part of the lower-right chart in this desktop view. Existing chart drawings were also visible.
+
+The temporary tab was closed without choosing Save, and autosave was restored to on in the original QSS layout. No script was saved or published, and no alert, strategy run, replay, order or performance test was initiated for this check. One static, closed-market view does not verify live behavior, exact event parity, other symbols or screen sizes, beginner comprehension or profitability.
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -70,12 +70,18 @@
 
 ## Original-band lesson and wait changes
 
-The original-band lesson adds eight fictional paths and eighteen closed-candle frames. Local checks verified the stated rules, continuity and interaction handlers in a simplified document model. The lesson includes a cancellation and rejection on the same candle. The signal reference now offers a last-closed-bar wait-change row so a cancellation can remain visible when the rejection takes priority in the main panel. The change affects the explanation only. The original reference still assumes flat when consuming a valid candidate’s wait. The revised source has not been compiled or inspected in TradingView. No live chart, replay, strategy, performance test, alert or order was run for this revision. Reader comprehension remains unmeasured.
+The original-band lesson adds eight fictional paths and eighteen closed-candle frames. Local checks verified the stated rules, continuity and interaction handlers in a simplified document model. The lesson includes a cancellation and rejection on the same candle. The signal reference now offers a last-closed-bar wait-change row so a cancellation can remain visible when the rejection takes priority in the main panel. The change affects the explanation only. The original reference still assumes flat when consuming a valid candidate’s wait. The original-signal revision was subsequently compiled and inspected on one temporary chart, as recorded below. No replay, strategy, performance test, alert or order was run for that check. Reader comprehension remains unmeasured.
 
 ## Pivot confirmation and source timing
 
-The original-zone reference now shows both the pivot time and the close of its confirming source bar. Frozen waits retain their own confirmation time. A separate fictional timeline demonstrates the three right-side bars and the next source interval. The band calculator accepts a pivot price, ATR and width. Static source and simplified interaction checks passed. A local browser attempt was blocked by the browser’s file-URL policy, so visual layout and assistive-technology behavior remain unverified. The Pine revision remains uncompiled and uninspected in TradingView. No trading test, replay, alert or order was run.
+The original-zone reference now shows both the pivot time and the close of its confirming source bar. Frozen waits retain their own confirmation time. A separate fictional timeline demonstrates the three right-side bars and the next source interval. The band calculator accepts a pivot price, ATR and width. Static source and simplified interaction checks passed. A local browser attempt was blocked by the browser’s file-URL policy, so visual layout and assistive-technology behavior remain unverified. The original-signal revision was subsequently compiled and inspected on one temporary chart. No trading test, replay, alert or order was run.
 
 ## Pivot methods and systematic-model evidence
 
-Two TradingView tutorial transcripts and official help pages distinguish swing pivots from formula-based Standard Pivot Points. The local reference now labels its source “Swing pivot.” The original lesson compares fictional calculations. The new evidence review also covers the scope of the New York Fed’s historical FX study and the AQR Managed Futures Strategy Fund’s SEC-filed performance disclosure. Fund results do not establish a QSS or TradingView indicator’s profitability. The exact Pine revision remains uncompiled. No trading test, replay, alert or order was run. See README_qss_model_evidence.md for sources and limitations.
+Two TradingView tutorial transcripts and official help pages distinguish swing pivots from formula-based Standard Pivot Points. The local reference now labels its source “Swing pivot.” The original lesson compares fictional calculations. The new evidence review also covers the scope of the New York Fed’s historical FX study and the AQR Managed Futures Strategy Fund’s SEC-filed performance disclosure. Fund results do not establish a QSS or TradingView indicator’s profitability. The exact original-signal revision was subsequently compiled and inspected as described below. No trading test, replay, alert or order was run. See README_qss_model_evidence.md for sources and limitations.
+
+## Original signal reference — temporary TradingView review
+
+The approved source SHA-256 `c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860` rendered without a visible compiler error on FX:SPX500 (FXCM), standard five-minute candles, default four-hour source, three right-side confirmation bars. The market was closed. The status panel showed no candidate on the last closed bar, a resistance band of 7198.10–7220.80, and separate swing-pivot and source-confirmation times. A historical triangle and circle were visible. The panel took substantial lower-right chart space at the observed desktop size.
+
+The temporary tab was closed, and autosave was confirmed on again in the original QSS layout. No save or publish was selected. No alert, strategy run, replay, order or performance test was initiated. This observation covers one chart state. Live updates, other displays, event parity, novice comprehension and profitability remain unverified. See README_qss_zone_original_reference.md for the details.
--- FILES.sha256
+++ FILES.sha256
@@ -7,10 +7,10 @@
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
-58be618c18a3e7eb799506350b734b42503e3015f79dde497d8332cfce0172ce  README_qss_zone_original_reference.md
+8cfb88c9fc30172a307dae19b1873ba613422daac062b7184d1eaaff3acca13d  README_qss_zone_original_reference.md
 f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-fa5cb32ca5cee174c0eecb974f5d453d8f120fbedf9dbb5ad52c6084fac5921d  REVIEW_STATUS.md
+b2d039a7294f01c8845543ce71d018a6f89efae95913b04a478a59b5c7cd7ca5  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
```


## Compact display portable patch

```diff
--- QSS_START_HERE.html
+++ QSS_START_HERE.html
@@ -13,7 +13,7 @@
 <p class="tag">QSS study starter</p>
 <h1>Start with the chart</h1>
 <p class="muted">Extract the complete starter folder first, then open this page. Follow the Zone Retest path or explore the separate C2a study.</p>
-<p class="note"><strong>Draft status.</strong> These exact Pine revisions still need TradingView compilation and visual review. The examples are fictional. No model here establishes a profitable trade or confirms a broker fill.</p>
+<p class="note"><strong>Draft status.</strong> The First Session and Compact drafts still need TradingView compilation and visual review. The original signal reference was viewed on one temporary chart. The examples are fictional. No model here establishes a profitable trade or confirms a broker fill.</p>
 <section class="card">
 <p class="tag">Step 1 · Chart basics</p>
 <h2>Read one five-minute candle</h2>
@@ -42,6 +42,9 @@
 <li>Read the break, then the later wait and possible retest.</li>
 <li>Explain the candidate and hypothetical preview. A candidate does not establish an order or fill.</li>
 </ol>
+<details><summary>Try the compact original-zone display</summary>
+<p>Open the <a href="qss_zone_compact_preview.html">fictional compact and detail preview</a>. Compare a break, a later retest, and a cancellation. The separate <a href="qss_zone_compact_reference_draft.pine">Pine draft</a> preserves the original reference’s decision rules. Read the <a href="README_qss_zone_compact_reference.md">design notes</a> for limits and review steps.</p>
+</details>
 <details><summary>Explore the separate multi-timeframe draft</summary>
 <p>Open the <a href="qss_zone_first_session_guide.html">Zone First Session guide</a> and <a href="qss_zone_transfer_practice.html">Zone practice</a>. Review the <a href="qss_zone_first_session_draft.pine">Pine source</a> and <a href="README_qss_zone_first_session.md">design notes</a>. These examples use different band and wait rules.</p>
 </details>
--- REVIEW_STATUS.md
+++ REVIEW_STATUS.md
@@ -85,3 +85,7 @@
 The approved source SHA-256 `c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860` rendered without a visible compiler error on FX:SPX500 (FXCM), standard five-minute candles, default four-hour source, three right-side confirmation bars. The market was closed. The status panel showed no candidate on the last closed bar, a resistance band of 7198.10–7220.80, and separate swing-pivot and source-confirmation times. A historical triangle and circle were visible. The panel took substantial lower-right chart space at the observed desktop size.
 
 The temporary tab was closed, and autosave was confirmed on again in the original QSS layout. No save or publish was selected. No alert, strategy run, replay, order or performance test was initiated. This observation covers one chart state. Live updates, other displays, event parity, novice comprehension and profitability remain unverified. See README_qss_zone_original_reference.md for the details.
+
+## Compact original-zone display proposal
+
+The closed-market chart review showed that the original reference panel occupied substantial chart space. A separate Compact draft keeps the original decision block and adds a shorter default panel, optional Detail view, placement and text-size settings, and L/S text on candidate marks. The source has not been compiled or inspected in TradingView. A fictional preview demonstrates eight situations. Local structural, sample-value and interaction checks passed using a simplified document model. Actual chart fit, accessibility and novice comprehension remain unverified. No strategy, replay, order or alert was run or created. See README_qss_zone_compact_reference.md.
--- FILES.sha256
+++ FILES.sha256
@@ -1,19 +1,22 @@
 9ce07712edeccf67a2787da349a7d893df2950853a9aa8f57647c0e19a2f2a0d  EXECUTION_CONTRACT_DRAFT.md
-cb1b937049bfe764d19c68e4e66f327398557b30f9c0666158bc007f5ccafe72  QSS_START_HERE.html
+bb003892ffc4faa4cb03178dd5feafdc294ccd1ebfa1f5f41fc1f6246020a80b  QSS_START_HERE.html
 32a9f66405bf68c782cb5215421914760427d9eb3b10e1020d1c1ad1aab9d2ec  README_jooviers_gems_five_video_review.md
 e7066026ee6ab4350b0767cf8abfc391102a65854e5097498507a3e67a939888  README_qss_first_session.md
 5bcbee0c7b5916ed096cf7eb641c184f9c46e4f9db28e35525ef15941f85aba5  README_qss_luxalgo_mtf_source_comparison.md
 1a5325c01b5bb87a801831e659cfb1a6371152b92b5e2c692e10a761b290b0c2  README_qss_model_evidence.md
 99e8e9be39e9618fc3e7f68d0a72f7f73af890f89b5b8b73f06c600ad9bf1ebd  README_qss_novice_research.md
 de5028f53e501d5b71c82e2641467b825baf1cefc1fdf2e07f2ec10d780c2888  README_qss_public_model_comparison.md
+fe3bfb03a01b4c7cc40a58230059048150091d9402713c6a773fe6a97267288a  README_qss_zone_compact_reference.md
 9d251a707ec1ca4252ec86b59ee7112a7b5b82391fb440855a8de8ef54e95f0c  README_qss_zone_first_session.md
 8cfb88c9fc30172a307dae19b1873ba613422daac062b7184d1eaaff3acca13d  README_qss_zone_original_reference.md
 f8c0ed7678b95d48a02735658751ac6270444e4ff57bebd9521c2d61b88fe235  README_qss_zone_selected_band.md
 3c6a7683b4f84fac21e655a533ddf39688b87c3bc59ea9a7e9dc654a4cab65f3  README_qss_zone_tutorial_comparison.md
-b2d039a7294f01c8845543ce71d018a6f89efae95913b04a478a59b5c7cd7ca5  REVIEW_STATUS.md
+d76bda28afce6ddf4fea8e7f10304e543c0de311fd039a6f989f6256d6846204  REVIEW_STATUS.md
 4df79bd447597b7d1d138c4c2c4956091bd45a966d45e4a86235d511c8da0f9e  TRADINGVIEW_AI_RESEARCH.md
 aa610c317aed4a1183a7d10df3de744015b1bacb596bc2f6e135bc3ad7578886  qss_first_session_guide.html
 0d4e3b2320c1300b58d18226de054e9ebab289afa46eda14c7077419bb5e847e  qss_fvg_first_session_draft.pine
+81c8855427ed44371dc515c67431beacae9c215e6d88b49e70a7b85c1eaf2b78  qss_zone_compact_preview.html
+751db86b75f8d9099e92a61ccae4d3522f8755b18326cb260042d0eaa4019388  qss_zone_compact_reference_draft.pine
 cde69abec1a74160fe7bcc56f8bbb22f9e9b56470105fbf09c3b814e234af39a  qss_zone_first_session_draft.pine
 b020b03d13b87f3c21c38e419a8a1870ca5040b857e7bbb09eb2314ff277573b  qss_zone_first_session_guide.html
 a210172d6658048d7ccee8568ecad66b21962c121b050a633b2c22b1f4d3cac5  qss_zone_original_lesson.html
--- /dev/null
+++ qss_zone_compact_reference_draft.pine
@@ -0,0 +1,314 @@
+//@version=6
+indicator("QSS Zone Compact Reference [Draft]", shorttitle="Zone Compact", overlay=true)
+
+// Local signal-only reference. It cannot know a broker or strategy position.
+// Wait consumption assumes the original strategy is flat on each candidate bar.
+// ── Inputs ────────────────────────────────────────────────────────────────
+string zoneTf       = input.timeframe("240", "Zone source timeframe")
+int pivotLeft       = input.int(3, "Pivot bars left", minval=1)
+int pivotRight      = input.int(3, "Pivot confirmation bars right", minval=1)
+int atrLength       = input.int(14, "Zone ATR length", minval=1)
+float zoneAtrWidth  = input.float(0.20, "Zone half-width (source ATR multiple)", minval=0.01, step=0.01)
+int retestBars      = input.int(20, "Maximum bars to wait for retest", minval=1)
+int stopLookback    = input.int(5, "Stop swing lookback", minval=1)
+float stopAtrPad    = input.float(0.10, "Stop padding (chart ATR multiple)", minval=0.0, step=0.01)
+float targetR       = input.float(2.0, "Draft target (R multiple)", minval=0.25, step=0.25)
+bool useRejections  = input.bool(true, "Enable zone rejection candidates")
+bool useBreakRetest = input.bool(true, "Enable break-and-retest candidates")
+bool showZones      = input.bool(true, "Show current zones")
+
+// ── Confirmed higher-timeframe swing levels with frozen bands ────────────
+// A pivot is recognized only after pivotRight source bars confirm it. Store
+// ATR from the pivot bar, then expose the completed source bar's values.
+// This keeps each zone's center and width fixed until a newer pivot replaces it.
+f_latestLevels() =>
+    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
+    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
+    float srcAtr = ta.atr(atrLength)
+    float latestHigh = ta.valuewhen(not na(ph), ph, 0)
+    float latestLow  = ta.valuewhen(not na(pl), pl, 0)
+    float latestHighAtr = ta.valuewhen(not na(ph), srcAtr[pivotRight], 0)
+    float latestLowAtr  = ta.valuewhen(not na(pl), srcAtr[pivotRight], 0)
+    int latestHighTime = ta.valuewhen(not na(ph), time[pivotRight], 0)
+    int latestLowTime  = ta.valuewhen(not na(pl), time[pivotRight], 0)
+    [latestHigh[1], latestHighAtr[1], latestHighTime[1],
+     latestLow[1], latestLowAtr[1], latestLowTime[1]]
+
+[swingHigh, swingHighAtr, swingHighTime, swingLow, swingLowAtr, swingLowTime] = request.security(
+     syminfo.tickerid, zoneTf, f_latestLevels(),
+     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
+
+
+// Confirmation timestamps are recorded on the source bar that confirms each pivot.
+// The one-bar offset exposes completed source values.
+f_confirmTimes() =>
+    float ph = ta.pivothigh(high, pivotLeft, pivotRight)
+    float pl = ta.pivotlow(low, pivotLeft, pivotRight)
+    int highAt = ta.valuewhen(not na(ph), time_close, 0)
+    int lowAt = ta.valuewhen(not na(pl), time_close, 0)
+    [highAt[1], lowAt[1]]
+
+[highConfirmed, lowConfirmed] = request.security(
+     syminfo.tickerid, zoneTf, f_confirmTimes(),
+     gaps=barmerge.gaps_off, lookahead=barmerge.lookahead_on)
+
+bool usable = chart.is_standard and timeframe.isminutes and timeframe.multiplier == 5 and timeframe.in_seconds(zoneTf) > timeframe.in_seconds()
+bool showMarks = input.bool(true, "Show candidate marks")
+bool showPanel = input.bool(true, "Show explanation panel")
+bool showWaitReceipt = input.bool(true, "Show wait changes in detail", tooltip="Display only. Explains wait changes on the last closed bar in Detail mode.")
+string panelMode = input.string("Compact", "Explanation panel", options=["Compact", "Detail"], tooltip="Compact shows the current state and next check. Detail adds source timing, preview and rules.")
+string panelCorner = input.string("Bottom right", "Panel position", options=["Bottom right", "Top right"])
+string panelSize = input.string("Normal", "Panel text size", options=["Small", "Normal", "Large"])
+float resistanceHalfWidth = swingHighAtr * zoneAtrWidth
+float supportHalfWidth = swingLowAtr * zoneAtrWidth
+float resistanceBottom = swingHigh - resistanceHalfWidth
+float resistanceTop    = swingHigh + resistanceHalfWidth
+float supportBottom    = swingLow - supportHalfWidth
+float supportTop       = swingLow + supportHalfWidth
+bool newResistanceZone = not na(swingHighTime) and (na(swingHighTime[1]) or swingHighTime != swingHighTime[1])
+bool newSupportZone = not na(swingLowTime) and (na(swingLowTime[1]) or swingLowTime != swingLowTime[1])
+float chartAtr = ta.atr(atrLength)
+
+
+// Original touch and close conditions. Decisions are recorded on closed bars.
+bool inSupportZone = not na(supportBottom) and low <= supportTop and high >= supportBottom
+bool inResistanceZone = not na(resistanceBottom) and high >= resistanceBottom and low <= resistanceTop
+bool bullishRejection = usable and barstate.isconfirmed and useRejections and inSupportZone and close > supportTop and close > open
+bool bearishRejection = usable and barstate.isconfirmed and useRejections and inResistanceZone and close < resistanceBottom and close < open
+bool brokeAboveResistance = not newResistanceZone and not na(resistanceTop) and close > resistanceTop and close[1] <= resistanceTop
+bool brokeBelowSupport = not newSupportZone and not na(supportBottom) and close < supportBottom and close[1] >= supportBottom
+
+var bool waitLongRetest = false
+var bool waitShortRetest = false
+var int longBreakBar = na
+var int shortBreakBar = na
+var float flippedSupportBottom = na
+var float flippedSupportTop = na
+var float flippedResistanceBottom = na
+var float flippedResistanceTop = na
+var int longPivot = na
+var int shortPivot = na
+var int longConfirmed = na
+var int shortConfirmed = na
+
+float longStopCandidate = ta.lowest(low, stopLookback) - chartAtr * stopAtrPad
+float shortStopCandidate = ta.highest(high, stopLookback) + chartAtr * stopAtrPad
+bool bullishRetest = false
+bool bearishRetest = false
+var string statusText = "Waiting for a closed 5-minute candle"
+var string bandText = "No band selected"
+var string nextText = "Wait for a confirmed source pivot."
+var string previewText = "No candidate preview"
+var string closeText = "Unavailable"
+var string waitChangeText = "No wait change on the last closed bar"
+
+f_price(float p) =>
+    na(p) ? "—" : str.tostring(p, format.mintick)
+f_band(float lo, float hi) =>
+    f_price(lo) + "–" + f_price(hi)
+f_time(int t) =>
+    na(t) ? "unavailable" : str.format_time(t, "yyyy-MM-dd HH:mm", syminfo.timezone)
+f_source(int pivot, int confirmed) =>
+    "Swing pivot " + f_time(pivot) + "\nConfirmed at source close " + f_time(confirmed)
+f_tf() =>
+    float minutes = str.tonumber(zoneTf)
+    string tfText = zoneTf
+    if not na(minutes)
+        tfText := minutes >= 60 and minutes % 60 == 0 ? str.tostring(minutes / 60, "#") + " h" : str.tostring(minutes, "#") + " min"
+    else if zoneTf == "D" or zoneTf == "1D"
+        tfText := "1 day"
+    else if zoneTf == "W" or zoneTf == "1W"
+        tfText := "1 week"
+    else if zoneTf == "M" or zoneTf == "1M"
+        tfText := "1 month"
+    tfText
+
+f_wrap(string value, int limit) =>
+    string result = ""
+    array<string> paragraphs = str.split(value, "\n")
+    for p = 0 to array.size(paragraphs) - 1
+        if p > 0
+            result += "\n"
+        string currentLine = ""
+        array<string> words = str.split(array.get(paragraphs, p), " ")
+        for w = 0 to array.size(words) - 1
+            string word = array.get(words, w)
+            if currentLine != "" and str.length(currentLine) + 1 + str.length(word) > limit
+                result += currentLine + "\n"
+                currentLine := word
+            else
+                currentLine += (currentLine == "" ? "" : " ") + word
+        result += currentLine
+    result
+
+f_note(string current, string addition) =>
+    current == "" ? addition : current + "\n" + addition
+
+if usable and barstate.isconfirmed
+    waitChangeText := ""
+    closeText := f_time(time_close) + " " + syminfo.timezone
+    string ended = ""
+    float endedLo = na
+    float endedHi = na
+    int endedPivot = na
+    int endedConfirmed = na
+    if useBreakRetest and brokeAboveResistance
+        if waitLongRetest
+            waitChangeText := f_note(waitChangeText, "Long wait replaced · " + f_band(flippedSupportBottom, flippedSupportTop))
+        if waitShortRetest
+            waitChangeText := f_note(waitChangeText, "Short wait cleared by opposite break · " + f_band(flippedResistanceBottom, flippedResistanceTop))
+        waitChangeText := f_note(waitChangeText, "Long wait started · " + f_band(resistanceBottom, resistanceTop))
+        waitLongRetest := true
+        longBreakBar := bar_index
+        flippedSupportBottom := resistanceBottom
+        flippedSupportTop := resistanceTop
+        longPivot := swingHighTime
+        longConfirmed := highConfirmed
+        waitShortRetest := false
+    if useBreakRetest and brokeBelowSupport
+        if waitShortRetest
+            waitChangeText := f_note(waitChangeText, "Short wait replaced · " + f_band(flippedResistanceBottom, flippedResistanceTop))
+        if waitLongRetest
+            waitChangeText := f_note(waitChangeText, "Long wait cleared by opposite break · " + f_band(flippedSupportBottom, flippedSupportTop))
+        waitChangeText := f_note(waitChangeText, "Short wait started · " + f_band(supportBottom, supportTop))
+        waitShortRetest := true
+        shortBreakBar := bar_index
+        flippedResistanceBottom := supportBottom
+        flippedResistanceTop := supportTop
+        shortPivot := swingLowTime
+        shortConfirmed := lowConfirmed
+        waitLongRetest := false
+    if waitLongRetest and (bar_index - longBreakBar > retestBars or close < flippedSupportBottom)
+        ended := bar_index - longBreakBar > retestBars ? "Long wait expired" : "Long wait cancelled"
+        endedLo := flippedSupportBottom
+        endedHi := flippedSupportTop
+        endedPivot := longPivot
+        endedConfirmed := longConfirmed
+        waitChangeText := f_note(waitChangeText, ended + " · " + f_band(endedLo, endedHi))
+        waitLongRetest := false
+    if waitShortRetest and (bar_index - shortBreakBar > retestBars or close > flippedResistanceTop)
+        ended := bar_index - shortBreakBar > retestBars ? "Short wait expired" : "Short wait cancelled"
+        endedLo := flippedResistanceBottom
+        endedHi := flippedResistanceTop
+        endedPivot := shortPivot
+        endedConfirmed := shortConfirmed
+        waitChangeText := f_note(waitChangeText, ended + " · " + f_band(endedLo, endedHi))
+        waitShortRetest := false
+    bool longRetestTouch = waitLongRetest and bar_index > longBreakBar and low <= flippedSupportTop and high >= flippedSupportBottom
+    bool shortRetestTouch = waitShortRetest and bar_index > shortBreakBar and high >= flippedResistanceBottom and low <= flippedResistanceTop
+    bullishRetest := useBreakRetest and longRetestTouch and close > flippedSupportTop and close > open
+    bearishRetest := useBreakRetest and shortRetestTouch and close < flippedResistanceBottom and close < open
+
+    bool longSignal = bullishRejection or bullishRetest
+    bool shortSignal = bearishRejection or bearishRetest
+    previewText := "No candidate preview"
+    if longSignal and shortSignal
+        statusText := "Both directions matched"
+        bandText := "No single band selected"
+        nextText := "Read the next closed candle."
+    else if longSignal or shortSignal
+        bool isLong = longSignal
+        bool isRetest = isLong ? bullishRetest : bearishRetest
+        float lo = isRetest ? (isLong ? flippedSupportBottom : flippedResistanceBottom) : (isLong ? supportBottom : resistanceBottom)
+        float hi = isRetest ? (isLong ? flippedSupportTop : flippedResistanceTop) : (isLong ? supportTop : resistanceTop)
+        int pivot = isRetest ? (isLong ? longPivot : shortPivot) : (isLong ? swingLowTime : swingHighTime)
+        int confirmed = isRetest ? (isLong ? longConfirmed : shortConfirmed) : (isLong ? lowConfirmed : highConfirmed)
+        float stop = isLong ? longStopCandidate : shortStopCandidate
+        float risk = isLong ? close - stop : stop - close
+        statusText := (isLong ? "Long " : "Short ") + (isRetest ? "retest candidate" : "rejection candidate")
+        bandText := f_band(lo, hi) + "\n" + f_source(pivot, confirmed)
+        nextText := "A rule matched. This study assumes flat for wait consumption."
+        if not na(risk) and risk > syminfo.mintick
+            float target = close + (isLong ? 1 : -1) * risk * targetR
+            previewText := "Close " + f_price(close) + " · stop " + f_price(stop) + " · target " + f_price(target) + "\n1R = " + f_price(risk)
+            if isLong
+                if waitLongRetest
+                    waitChangeText := f_note(waitChangeText, "Long wait consumed · flat assumed")
+                waitLongRetest := false
+            else
+                if waitShortRetest
+                    waitChangeText := f_note(waitChangeText, "Short wait consumed · flat assumed")
+                waitShortRetest := false
+        else
+            previewText := "Risk distance unavailable or too small"
+    else if waitLongRetest or waitShortRetest
+        bool isLong = waitLongRetest
+        float lo = isLong ? flippedSupportBottom : flippedResistanceBottom
+        float hi = isLong ? flippedSupportTop : flippedResistanceTop
+        int age = bar_index - (isLong ? longBreakBar : shortBreakBar)
+        statusText := age == 0 ? (isLong ? "Close crossed above resistance · long wait started" : "Close crossed below support · short wait started") : (isLong ? "Waiting for a long retest" : "Waiting for a short retest")
+        bandText := f_band(lo, hi) + "\n" + f_source(isLong ? longPivot : shortPivot, isLong ? longConfirmed : shortConfirmed)
+        nextText := (isLong ? "Later touch and close above the band and open." : "Later touch and close below the band and open.") + " Age " + str.tostring(age) + "/" + str.tostring(retestBars)
+    else if ended != ""
+        statusText := ended
+        bandText := f_band(endedLo, endedHi) + "\n" + f_source(endedPivot, endedConfirmed)
+        nextText := "A new break is needed for another wait."
+    else
+        statusText := "No candidate on the last closed bar"
+        bool hasR = not na(resistanceBottom) and not na(resistanceTop)
+        bool hasS = not na(supportBottom) and not na(supportTop)
+        float rGap = hasR ? math.max(math.max(resistanceBottom - close, close - resistanceTop), 0.0) : na
+        float sGap = hasS ? math.max(math.max(supportBottom - close, close - supportTop), 0.0) : na
+        bool chooseR = hasR and (not hasS or rGap <= sGap)
+        if chooseR
+            bandText := "Resistance " + f_band(resistanceBottom, resistanceTop) + "\n" + f_source(swingHighTime, highConfirmed)
+            nextText := useRejections and useBreakRetest ? "Rejection needs a touch and close below the band and open. A close crossing above starts a wait." : useRejections ? "Rejection needs a touch and close below the band and open." : useBreakRetest ? "A close crossing above the band starts a wait." : "Both signal types are off."
+        else if hasS
+            bandText := "Support " + f_band(supportBottom, supportTop) + "\n" + f_source(swingLowTime, lowConfirmed)
+            nextText := useRejections and useBreakRetest ? "Rejection needs a touch and close above the band and open. A close crossing below starts a wait." : useRejections ? "Rejection needs a touch and close above the band and open." : useBreakRetest ? "A close crossing below the band starts a wait." : "Both signal types are off."
+        else
+            bandText := "No confirmed band available"
+            nextText := "Wait for enough source bars to confirm a pivot."
+
+    if waitChangeText == ""
+        waitChangeText := "No wait change on this bar"
+
+// Display follows the original source bands and frozen wait bands.
+rTop = plot(usable and showZones ? resistanceTop : na, "Resistance top", color=color.new(color.red, 35), style=plot.style_linebr)
+rBot = plot(usable and showZones ? resistanceBottom : na, "Resistance bottom", color=color.new(color.red, 35), style=plot.style_linebr)
+sTop = plot(usable and showZones ? supportTop : na, "Support top", color=color.new(color.green, 35), style=plot.style_linebr)
+sBot = plot(usable and showZones ? supportBottom : na, "Support bottom", color=color.new(color.green, 35), style=plot.style_linebr)
+lTop = plot(usable and showZones and waitLongRetest ? flippedSupportTop : na, "Long wait top", color=color.aqua, linewidth=2, style=plot.style_linebr)
+lBot = plot(usable and showZones and waitLongRetest ? flippedSupportBottom : na, "Long wait bottom", color=color.aqua, linewidth=2, style=plot.style_linebr)
+tTop = plot(usable and showZones and waitShortRetest ? flippedResistanceTop : na, "Short wait top", color=color.orange, linewidth=2, style=plot.style_linebr)
+tBot = plot(usable and showZones and waitShortRetest ? flippedResistanceBottom : na, "Short wait bottom", color=color.orange, linewidth=2, style=plot.style_linebr)
+fill(rTop, rBot, color=color.new(color.red, 93))
+fill(sTop, sBot, color=color.new(color.green, 93))
+fill(lTop, lBot, color=color.new(color.aqua, 91))
+fill(tTop, tBot, color=color.new(color.orange, 91))
+plotshape(showMarks and bullishRejection, title="Long rejection candidate", style=shape.triangleup, location=location.belowbar, color=color.lime, size=size.tiny, text="L", textcolor=chart.fg_color)
+plotshape(showMarks and bearishRejection, title="Short rejection candidate", style=shape.triangledown, location=location.abovebar, color=color.red, size=size.tiny, text="S", textcolor=chart.fg_color)
+plotshape(showMarks and bullishRetest, title="Long retest candidate", style=shape.circle, location=location.belowbar, color=color.aqua, size=size.tiny, text="L", textcolor=chart.fg_color)
+plotshape(showMarks and bearishRetest, title="Short retest candidate", style=shape.circle, location=location.abovebar, color=color.orange, size=size.tiny, text="S", textcolor=chart.fg_color)
+
+// Display only. Both modes read the same closed-bar state and use the same rules above.
+string panelPosition = panelCorner == "Top right" ? position.top_right : position.bottom_right
+string panelTextSize = panelSize == "Large" ? size.large : panelSize == "Small" ? size.small : size.normal
+var table panel = table.new(panelPosition, 2, 9, border_width=1)
+f_row(int row, string title, string value) =>
+    table.cell(panel, 0, row, title, bgcolor=color.rgb(38, 51, 68), text_color=color.white, text_halign=text.align_left, text_size=panelTextSize)
+    table.cell(panel, 1, row, f_wrap(value, 34), bgcolor=color.rgb(20, 29, 40), text_color=color.white, text_halign=text.align_left, text_size=panelTextSize)
+f_bandSummary(string value) =>
+    array<string> lines = str.split(value, "\n")
+    array.get(lines, 0)
+if barstate.islast
+    table.clear(panel, 0, 0, 1, 8)
+    if showPanel
+        if panelMode == "Compact"
+            f_row(0, "Last close", usable ? closeText : "Paused · check chart settings")
+            f_row(1, "Now", usable ? statusText : "Select regular 5-minute candles and a higher source timeframe.")
+            f_row(2, "Band", usable ? f_bandSummary(bandText) : "Paused")
+            f_row(3, "Next check", usable ? nextText : "Check chart settings first.")
+            f_row(4, "Marks", showMarks ? "Triangle = rejection · circle = retest. L = long · S = short." : "Candidate marks hidden.")
+            f_row(5, "Limits", "Study only · assumes flat. No orders or broker fills." + (showZones ? "" : "\nZone drawings hidden."))
+        else
+            f_row(0, "QSS Zone reference", "Signal only · assumes flat\nVerify regular candles")
+            f_row(1, "Bar closed", usable ? closeText : "Paused")
+            f_row(2, "Now", usable ? statusText : "Select standard 5-minute candles and a higher source timeframe.")
+            f_row(3, "Which band", usable ? bandText : "Paused")
+            f_row(4, "Next check", usable ? nextText : "Paused")
+            f_row(5, "Preview only", usable ? previewText : "Paused")
+            f_row(6, "Chart marks", (showMarks ? "Triangle = rejection · circle = retest. L = long · S = short." : "Candidate marks hidden.") + (showZones ? "" : "\nZone drawings hidden.") + "\nNo orders or broker fills.")
+            f_row(7, "Rules", "Source " + f_tf() + " · " + str.tostring(pivotRight) + " source bars to confirm\nRejection " + (useRejections ? "on" : "off") + " · break/retest " + (useBreakRetest ? "on" : "off"))
+            if showWaitReceipt
+                f_row(8, "Wait changes", usable ? waitChangeText : "Paused")
--- /dev/null
+++ qss_zone_compact_preview.html
@@ -0,0 +1,75 @@
+<!doctype html>
+<html lang="en">
+<head>
+<meta charset="utf-8">
+<meta name="viewport" content="width=device-width, initial-scale=1">
+<title>QSS Zone Compact — fictional display preview</title>
+<style>
+:root{color-scheme:dark;--bg:#101923;--card:#1c2937;--line:#52677c;--text:#f3f7fb;--muted:#c2d1df;--accent:#85d5ff}
+*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:1rem/1.55 system-ui,sans-serif}main{max-width:1080px;margin:auto;padding:clamp(16px,3vw,36px)}h1,h2,p{margin:0 0 .7rem}h1{font-size:clamp(1.8rem,4vw,2.8rem)}h2{font-size:1.3rem}a{color:var(--accent)}.controls,.card{border:1px solid var(--line);border-radius:12px;padding:16px;background:var(--card);margin:16px 0}.controls{display:flex;flex-wrap:wrap;gap:16px;align-items:end}label{display:block;font-weight:650}select,button{font:inherit;color:var(--text);background:#101923;border:1px solid #8096ac;border-radius:6px;padding:8px 12px}select{max-width:100%}button[aria-pressed=true]{background:#c4ebff;color:#102333;border-color:#c4ebff}button:focus-visible,select:focus-visible,a:focus-visible{outline:3px solid var(--accent);outline-offset:3px}.modes{display:flex;gap:6px;flex-wrap:wrap}.grid{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(290px,1fr);gap:16px}.card{margin:0;min-width:0}.note{color:var(--muted);font-size:.93rem}svg{display:block;width:100%;height:auto;background:#111c28;border:1px solid var(--line);border-radius:7px}.readout{width:100%;border-collapse:collapse;overflow-wrap:anywhere}th,td{border:1px solid var(--line);padding:8px;text-align:left;vertical-align:top}th{background:#263344;width:29%}td{background:#141d28;white-space:pre-line}.legend{display:flex;gap:12px;flex-wrap:wrap;margin-top:10px}.badge{border:1px solid var(--line);padding:3px 8px;border-radius:6px}.section{margin-top:20px}.values{font-variant-numeric:tabular-nums}.limit{border-left:4px solid var(--accent);padding-left:12px;margin-top:18px}
+@media(max-width:760px){.grid{grid-template-columns:1fr}}
+</style>
+</head>
+<body><main>
+<h1>Zone Compact display preview</h1>
+<p>Explore the proposed panel using fictional candles. Choose a situation and switch between Compact and Detail.</p>
+<div class="controls">
+<div><label for="case">Situation</label><select id="case"></select></div>
+<div><span id="mode-label">Panel view</span><div class="modes" role="group" aria-labelledby="mode-label"><button id="compact" aria-pressed="true">Compact</button><button id="detail" aria-pressed="false">Detail</button></div></div>
+</div>
+<div class="grid">
+<section class="card" aria-labelledby="chart-title"><h2 id="chart-title">Fictional chart</h2>
+<p class="note">The shaded band runs from 103.20 to 104.80. Each candle shows open, high, low and close.</p>
+<svg id="chart" viewBox="0 0 600 260" role="img" aria-labelledby="chart-svg-title chart-svg-desc"><title id="chart-svg-title">Fictional candles</title><desc id="chart-svg-desc"></desc><g id="drawing"></g></svg>
+<p id="ohlc" class="values"></p><p id="context" class="note"></p>
+<div class="legend"><span class="badge">Triangle = rejection</span><span class="badge">Circle = retest</span><span class="badge">L = long · S = short</span></div></section>
+<section class="card" aria-labelledby="panel-title"><h2 id="panel-title">Proposed panel</h2><table class="readout"><caption class="note">Illustrative text, with sample values</caption><tbody id="rows"></tbody></table></section>
+</div>
+<div class="limit"><strong>Study only.</strong> These examples are hand-authored. The preview has no market connection, order placement, fills, performance calculation or strategy replay. The Pine draft has its own rendering and must be checked in TradingView.</div>
+</main>
+<script>
+const band="103.20–104.80";
+const source="Swing pivot 2026-06-04 14:00\nConfirmed at source close 2026-06-05 06:00";
+const common=[[101.0,102.0,100.7,101.8],[101.8,103.0,101.5,102.7],[102.7,104.3,102.5,104.2]];
+const cases=[
+ {name:"No candidate",bars:[[100.8,101.6,100.5,101.3],[101.3,102.1,101.0,101.8],[101.8,102.6,101.5,102.0],[102.0,102.7,101.8,102.3]],status:"No candidate on the last closed bar",band:"Resistance "+band,next:"Rejection needs a touch and close below the band and open. A close crossing above starts a wait.",preview:"No candidate preview",wait:"No wait change on this bar",context:"The last candle remains below the band. No candidate is shown."},
+ {name:"Short rejection",bars:[...common,[104.4,104.6,102.7,103.0]],status:"Short rejection candidate",band:band,next:"A rule matched. This study assumes flat for wait consumption.",preview:"Close 103.00 · stop 105.00 · target 99.00\n1R = 2.00",wait:"No wait change on this bar",mark:"S ▽",context:"The last candle touches the band and closes below it and its open."},
+ {name:"Break starts a wait",bars:[...common,[104.3,105.5,104.2,105.2]],status:"Close crossed above resistance · long wait started",band:band,next:"Later touch and close above the band and open. Age 0/20",preview:"No candidate preview",wait:"Long wait started · "+band,context:"The close crosses above the band. A later candle is needed for a retest."},
+ {name:"Waiting without a touch",bars:[...common,[104.3,105.5,104.2,105.2],[105.2,106.0,105.0,105.8]],status:"Waiting for a long retest",band:band,next:"Later touch and close above the band and open. Age 1/20",preview:"No candidate preview",wait:"No wait change on this bar",context:"The last candle stays above the band. The wait remains open."},
+ {name:"Later long retest",bars:[...common,[104.3,105.5,104.2,105.2],[105.2,106.0,105.0,105.8],[104.9,105.8,104.1,105.5]],status:"Long retest candidate",band:band,next:"A rule matched. This study assumes flat for wait consumption.",preview:"Close 105.50 · stop 102.00 · target 112.50\n1R = 3.50",wait:"Long wait consumed · flat assumed",mark:"L ○",context:"The later candle touches the frozen band and closes above it and its open."},
+ {name:"Cancellation and rejection",bars:[...common,[104.3,105.5,104.2,105.2],[105.2,106.0,105.0,105.8],[105.0,105.2,102.5,102.9]],status:"Short rejection candidate",band:band,next:"A rule matched. This study assumes flat for wait consumption.",preview:"Close 102.90 · stop 106.50 · target 95.70\n1R = 3.60",wait:"Long wait cancelled · "+band,mark:"S ▽",context:"The close cancels the long wait and also meets the separate short rejection rule. Detail shows the cancellation."},
+ {name:"Wait expires",bars:[...common,[104.3,105.5,104.2,105.2],[105.5,106.0,105.2,105.6]],status:"Long wait expired",band:band,next:"A new break is needed for another wait.",preview:"No candidate preview",wait:"Long wait expired · "+band,context:"The example assumes more than 20 bars have elapsed since the break. Intermediate bars are omitted."},
+ {name:"Chart settings paused",bars:[],status:"Select regular 5-minute candles and a higher source timeframe.",band:"Paused",next:"Check chart settings first.",preview:"Paused",wait:"Paused",context:"The study pauses its decision display when the chart or source timeframe is ineligible.",paused:true}
+];
+const $=id=>document.getElementById(id);
+let mode="compact";
+const ns="http://www.w3.org/2000/svg";
+function svgEl(tag,attrs,text){const e=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,String(v));if(text!==undefined)e.textContent=text;return e}
+function draw(c){
+ const g=$("drawing");g.replaceChildren();
+ if(c.paused){g.append(svgEl("text",{x:30,y:55,fill:"#f3f7fb","font-size":18},"Chart display paused"));$("chart-svg-desc").textContent="Chart display paused.";return}
+ const y=v=>223-(v-100)*27;
+ g.append(svgEl("rect",{x:25,y:y(104.8),width:492,height:y(103.2)-y(104.8),fill:"#684252",opacity:.7}));
+ for(const v of [100,102,103.2,104.8,106]){g.append(svgEl("line",{x1:25,y1:y(v),x2:517,y2:y(v),stroke:"#52677c","stroke-dasharray":"4 4"}));g.append(svgEl("text",{x:523,y:y(v)+4,fill:"#f3f7fb","font-size":13},v.toFixed(2)))}
+ c.bars.forEach(([o,h,l,cl],i)=>{const x=65+i*77;const col=cl>=o?"#85d5ff":"#ffb198";g.append(svgEl("line",{x1:x,y1:y(h),x2:x,y2:y(l),stroke:col,"stroke-width":2}));g.append(svgEl("rect",{x:x-11,y:Math.min(y(o),y(cl)),width:22,height:Math.max(2,Math.abs(y(o)-y(cl))),fill:col,stroke:"#101923"}));if(i===c.bars.length-1)g.append(svgEl("text",{x,y:250,fill:"#f3f7fb","font-size":13,"text-anchor":"middle"},"Last"))});
+ if(c.mark){const last=c.bars[c.bars.length-1],x=65+(c.bars.length-1)*77;const labelY=c.mark.startsWith("S")?Math.max(15,y(last[1])-12):Math.min(238,y(last[2])+18);g.append(svgEl("text",{x,y:labelY,fill:"#ffffff","font-size":15,"font-weight":"bold","text-anchor":"middle"},c.mark))}
+ $("chart-svg-desc").textContent=c.context;
+}
+function row(k,v){const tr=document.createElement("tr"),th=document.createElement("th"),td=document.createElement("td");th.scope="row";th.textContent=k;td.textContent=v;tr.append(th,td);return tr}
+function render(){
+ const c=cases[Number($("case").value)],last=c.bars[c.bars.length-1];draw(c);
+ $("ohlc").textContent=last?"Last candle · Open "+last[0].toFixed(2)+" · High "+last[1].toFixed(2)+" · Low "+last[2].toFixed(2)+" · Close "+last[3].toFixed(2):"No eligible candle shown.";
+ $("context").textContent=c.context;
+ const close=c.paused?"Paused":"2026-06-05 10:05 America/New_York";
+ const rows=mode==="compact"?[["Last close",close],["Now",c.status],["Band",c.band],["Next check",c.next],["Marks","Triangle = rejection · circle = retest. L = long · S = short."],["Limits","Study only · assumes flat. No orders or broker fills."]]:
+ [["QSS Zone reference","Signal only · assumes flat\nVerify regular candles"],["Bar closed",close],["Now",c.status],["Which band",c.paused?"Paused":c.band+"\n"+source],["Next check",c.next],["Preview only",c.preview],["Chart marks","Triangle = rejection · circle = retest. L = long · S = short.\nNo orders or broker fills."],["Rules","Source 4 h · 3 source bars to confirm\nRejection on · break/retest on"],["Wait changes",c.wait]];
+ $("rows").replaceChildren(...rows.map(([k,v])=>row(k,v)));
+ $("compact").setAttribute("aria-pressed",String(mode==="compact"));$("detail").setAttribute("aria-pressed",String(mode==="detail"));
+}
+cases.forEach((c,i)=>{const o=document.createElement("option");o.value=String(i);o.textContent=c.name;$("case").append(o)});
+$("case").addEventListener("change",render);
+$("compact").addEventListener("click",()=>{mode="compact";render()});
+$("detail").addEventListener("click",()=>{mode="detail";render()});
+render();
+</script>
+</body></html>
--- /dev/null
+++ README_qss_zone_compact_reference.md
@@ -0,0 +1,45 @@
+# QSS Zone Compact Reference
+
+## Purpose
+
+This is a separate, local Pine v6 display draft derived from `qss_zone_original_signal_reference.pine`. It addresses a concrete issue seen in the December 18 temporary TradingView review. The original explanation panel conveyed useful information but occupied a substantial part of the lower-right chart. The new default gives a shorter reading path while keeping a detailed view available in settings.
+
+The compact draft is **uncompiled and uninspected in TradingView**. It is a signal study, assumes flat for wait consumption, and has no order, alert or broker integration. The original repository strategy and all existing drafts remain unchanged.
+
+## What changed
+
+- **Compact** shows the last closed bar time, current state, band, next check, mark legend and study limits. The band summary uses the first line of the existing band text. Choose **Detail** for the pivot time, confirmation time, hypothetical risk preview, rules and last-bar wait changes.
+- **Panel position** offers bottom-right and top-right placement. **Panel text size** offers Small, Normal and Large. Normal is the default. The actual chart space and overlap still need inspection. TradingView warns that an oversized table can extend beyond the visible pane.
+- Candidate marks retain their existing shapes and positions and add **L** or **S**. A triangle denotes rejection and a circle denotes retest. A mark below the candle is long and a mark above is short. Text and position carry direction alongside color. Labels may add clutter on dense charts, so inspect them before adopting the display.
+- The two rule switches now say “Enable … candidates.” They affect which rules participate. The show/hide switches for marks, zones and the panel affect their display.
+
+## What stays the same
+
+The higher-timeframe source requests, pivot-ATR bands, confirmed-bar decision block, wait transitions, risk preview calculation and original plot series are preserved as text. The default source is four hours and the chart must be a standard five-minute chart with a higher source timeframe. Confirm regular candles manually. The draft tracks the latest high and low and assumes flat when consuming a valid candidate’s wait. It can differ from the original strategy when a position is open.
+
+The display reports the last closed bar. A break starts a wait, a later touch and directional close can produce a retest candidate, and a wait can cancel or expire. A same-bar rejection can coexist with cancellation. Detail exposes the wait change. No candidate, preview or mark establishes a broker fill. The script provides no performance evidence.
+
+## Try the fictional preview
+
+Open [the local preview](qss_zone_compact_preview.html). Select a situation and switch between Compact and Detail. The chart, text and prices are hand-authored illustrations. The preview does not run Pine, connect to market data or simulate trades. The cancellation example shows a short rejection and the cancellation receipt together. The expiry example omits intermediate candles. The preview is a design aid and its layout does not reproduce TradingView’s rendering.
+
+## Evidence and next checks
+
+The source comparison checks that the decision section remains unchanged. Local checks cover source structure and the preview’s controls and sample values. They cannot establish compilation, runtime equivalence, usability or profitability.
+
+With separate approval to share this exact draft with TradingView, compile it in an unsaved editor and inspect a temporary five-minute regular-candle chart. Preserve the layout and restore autosave. Compare Compact and Detail at both positions and text sizes. Check dense marks, hidden zones, a wait, an ended wait and the paused state where available. Record the feed, session, settings and exact source hash. Further event comparisons or trading tests require a separate plan and authorization.
+
+Ask a first-time reader to explain the last close, band, next check, mark direction and study limits without coaching. Record errors and help needed. A single visual review cannot establish comprehension or accessibility. TradingView’s chart tables have platform constraints and this draft has no verified screen-reader support.
+
+## Design sources
+
+- [W3C Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html) recommends additional cues such as shape or text. This informed the L/S marks.
+- [W3C Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) describes text contrast. The panel uses light text on dark cells. No formal accessibility conformance is claimed.
+- [W3C Complex Images](https://www.w3.org/WAI/tutorials/images/complex/) describes textual alternatives for complex charts. The preview includes candle values and a written explanation.
+- [TradingView tables](https://www.tradingview.com/pine-script-docs/visuals/tables/) describes table sizing and clipping. [Text and shapes](https://www.tradingview.com/pine-script-docs/visuals/text-and-shapes/) documents plot text and sizes.
+- [SEC performance claims bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-47) explains the limits of hypothetical performance. This draft makes no return claim.
+
+## Source identity
+
+Original reference SHA-256 `c36790479e999eb14b176c7f658727e3ae18bdb183127c51c1f8b9d768d18860`.
+Compact draft SHA-256 `751db86b75f8d9099e92a61ccae4d3522f8755b18326cb260042d0eaa4019388`.
```
