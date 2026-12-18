# QSS Novice Validation Plan

**Status:** Proposed study plan; no participant sessions have been run.  
**Purpose:** Find comprehension and workflow failures before describing QSS as suitable for novice users. This is a formative usability study, not strategy validation, financial advice, or evidence that the tool is safe or profitable.

## Research question

Can a person with little or no chart-reading experience set up the intended chart, understand the QSS state and the next thing to watch, and distinguish chart-model events and historical simulation from real orders and real results—without a coach explaining the answers?

This tests the whole first-use experience: TradingView chart context, script labels/dashboard, onboarding, and Strategy Tester disclosures. It does not test whether the signal makes money.

## Participants and session format

- Recruit five people from the intended first-time or novice audience for an initial **qualitative** round. Avoid selecting only experienced traders or people already familiar with QSS labels.
- Run one moderated, think-aloud session per participant, approximately 30–45 minutes. Use the same chart feed, layout, source revision, settings, and task order where possible.
- Treat five sessions as a way to find common problems in one user group, not a statistically representative measurement of all beginners. Do not publish an overall success percentage or average task time as population evidence.
- The moderator gives the task, then observes. Do not teach chart terms, point to interface controls, or tell the participant which setting to choose. If they stall, use one neutral prompt (“What are you looking for now?”), record that help was needed, and do not count helped completion as unaided success.
- Ask the participant to think aloud. Record only with their consent. A note-taker should capture exact misunderstandings and where they occurred. Do not ask them to place a live trade or enter account credentials.

## Session setup and controls

Before each session, record the exact QSS commit/source revision, TradingView chart feed and symbol, chart type/timeframe, script inputs, display size, replay location, Strategy Tester properties, and whether costs are zero. Use a standard-candle 5-minute chart and a known replay segment with an idle state and a complete example available.

If the expected TradingView layout or script state cannot be reproduced, stop the session and record the setup failure; do not substitute an unverified chart and treat the result as a product finding.

## Tasks and neutral prompts

Read each task as written. Do not tell the participant which dashboard row or color to use.

1. **First look:** “Please look at this screen and tell me what you think is happening, if anything. What would you look at next?”
2. **Chart context:** “Set this chart up so you can watch the market shown in the task using five-minute candles. Tell me how you know the chart is showing that market and interval.”
3. **Idle state:** “There is no active setup right now. What does that mean? Would you change anything?”
4. **Waiting state:** “Move through the replay until the tool is waiting on a possible entry. What do you think has happened so far, and what would need to happen next?”
5. **Modeled fill:** “Continue until the tool reports a fill. What do you think that label means? What, if anything, happened at a broker?”
6. **Risk and exits:** “Using the information shown, explain where the model’s stop and target are and what could make the actual loss differ from the displayed estimate.”
7. **Historical results:** “Here is the Strategy Tester report. What would you need to know before deciding whether these results say anything about future performance?”
8. **Practice modes:** “These are the chart's practice options. Which one advances historical candles without placing an order? Which one is for manually simulating an order on historical data? Which one uses live market data? If you place a Paper Trading order while the chart is in ordinary Bar Replay, what data will that order use?”
9. **Alerts:** “If you wanted a notification about this setup, what do you expect an alert to do? What would it not do?”

Tasks 4–6 use a prepared, order-free replay segment. Task 8 uses a static description of the modes; do not open an order ticket or place any order. If no suitable confirmed replay segment is available, record that as a missing prerequisite rather than inventing a result.

## What to record

For every task, record:

- Unaided completion, completion after neutral prompt, or not completed.
- The first point of hesitation, wrong turn, setting change, or request for help.
- The participant’s own words for what the current state means and what happens next.
- Any confusion between feed/symbol, timeframe, a signal, a modeled fill, a broker order, a stop estimate, an actual guaranteed loss, or whether an order during ordinary Bar Replay uses historical or real-time data.
- Whether the participant uses labels/text or depends only on color.
- Which page, label, setting, or disclosure resolved the confusion, if anything.
- Severity: **critical** (could prompt a user to believe an order exists, risk is capped, or historical performance is a future promise), **major** (prevents completing a core task or leads to a wrong interpretation), or **minor** (friction without a material misunderstanding).

Keep observations separate from the moderator’s interpretation. Preserve negative and mixed findings.

## Iteration and acceptance criteria

This is an iterative release gate, not a one-time certification:

- Any critical misunderstanding is a blocker to calling the onboarding clear. Revise the wording/layout and run a fresh round with new participants. In particular, a participant who believes Paper Trading or connected-broker orders entered during ordinary Bar Replay are executed on the historical replay candles is a critical mode misunderstanding.
- If the same major issue appears in two or more of the five sessions, treat it as a high-priority design defect and revise before the next round.
- Before closing the formative gate, each participant in a fresh five-person round must be able to explain, in their own words, that a QSS modeled fill is not a broker order; ordinary Bar Replay is chart playback; Replay Trading is the separate historical-order simulation; Paper Trading and connected-broker orders during ordinary replay use real-time data; the alert does not place/manage an order; and Strategy Tester results are hypothetical and depend on feed, dates, costs, and fill assumptions.
- This result only supports “the tested participants understood these points in this tested version.” It does not prove broad beginner readiness, accessibility, trading competence, or profitability. Larger quantitative claims require a separately designed, adequately sampled study.

## Accessibility and display review

During the same sessions, check that essential state and risk information remains understandable without relying on red/green color alone; labels, text, and marker shapes should distinguish states. Review the layout at the chart size the user is likely to use. A visual review is not a full accessibility audit; test assistive technology and accessibility needs separately with relevant participants.

## Research basis

This plan follows formative usability guidance: use realistic tasks, observe participants without leading them, capture task completion and common errors, and treat a small qualitative sample as problem discovery rather than a population estimate. See [NN/G: Usability Testing 101](https://www.nngroup.com/articles/usability-testing-101/), [NN/G: Collecting Metrics During Qualitative Studies](https://www.nngroup.com/articles/metrics-qualitative/), and [GOV.UK: Qualitative usability testing](https://www.gov.uk/guidance/usability-testing-qualitative-studies).

## Result template

- **Date / moderator / note-taker:**
- **QSS commit and file revisions:**
- **Symbol/feed / timeframe / chart type / display size:**
- **Strategy Tester date range / costs / fill settings:**
- **Participant background:** (no identifying information)
- **Task observations:** task, unaided/prompted/not completed, observed behavior, direct quote, severity
- **Practice-mode confusion (Bar Replay / Replay Trading / Paper Trading / broker):**
- **Critical misunderstandings:**
- **Repeated major issues (count out of five, descriptive only):**
- **Changes made:**
- **Retest revision and participants:**
- **Remaining limitations:**


## Zone Retest module task extension

**Status:** Deferred. Do not run these tasks until the named zone source revision compiles, renders on the intended standard-candle 5-minute chart, and its Pine/Python zone, signal, and pending-state events have been replay-reconciled. This module uses a different setup vocabulary and state machine from the QSS FVG C2a tasks above. Use the same uncoached, think-aloud method and record the zone script revision, selected source timeframe (default 4h), feed, settings, and replay segment.

Add these tasks after chart context and before historical-result interpretation:

1. **Read the map:** “Please point to the areas the tool currently calls support and resistance. What do you think these shaded or bounded areas mean? What could happen if price reaches one?” Do not call them floors, ceilings, or guaranteed turning points for the participant.
2. **Zone rejection:** “Continue the replay to a marked zone rejection. Tell me what price did and what the marker means. Did the tool enter a real order?” Check whether the participant can distinguish zone overlap from the later close-out condition represented by the model.
3. **Break and retest:** “Continue until a zone is broken. What has happened so far? What does the tool appear to be waiting for next?” Then continue to the later-bar retest or its expiry/invalidation. Ask the participant to explain why a breakout alone is not the modeled retest entry and what would cancel the pending setup.
4. **Risk and simulation:** “Show me the modeled entry, stop, and target. What would make a real loss or fill different from what you see here?” Check whether the participant notices the script's one-unit Strategy Tester default, zero declared commission, zero default slippage, and that an on-chart marker is not a broker fill.
5. **Model limits:** “How do you think these zones were selected? What information do you think the tool used?” The correct description is a mechanical confirmed-pivot and OHLC rule. It does not encode discretionary level selection, footprint, or delta. Do not imply the module recreates Jooviers Gems' judgment.

### Zone-module readiness criteria

- A participant must not interpret a zone as a guaranteed barrier or a marker as a prediction.
- A participant must explain the difference between a rejection, a confirmed break that only arms a setup, and a later retest confirmation.
- A participant must identify the pending setup's expiry and invalidation condition from the rendered chart or its accompanying instructions. If age/cancel information is not visible enough to answer, record a design failure; do not coach the answer.
- A participant must distinguish modeled signal/fill from a broker order and understand that the Strategy Tester defaults do not represent a fixed dollar-risk trade or realistic costs.
- Any critical misunderstanding uses the existing stop-and-revise rule above. A successful small study supports only that the tested users understood this tested revision; it does not establish a trading edge or broad product readiness.

Current readiness status (2026-12-18): the zone Pine draft has compiled and displayed its zones on an unsaved standard-candle 5-minute BATS:AAPL chart. On an unsaved 5-minute OANDA:XAUUSD Bar Replay, ZR+ rejection markers appeared, but the sampled dates did not produce a confirmed, followed-through break-and-retest state; the minimum-tick block was not exercised. Pine/Python event parity remains unverified, including the static pending-state clearing mismatch recorded in HANDOFF.md. The chart still does not show pending age/countdown or exact invalidation price. Keep this study deferred until the relevant setup states are replay-reconciled and a reproducible segment is captured. The current manual observations do not establish novice readiness.
