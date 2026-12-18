# TradingView Strategy Run Record

Copy this file for each frozen Strategy Tester run. Record what was actually used; leave unknown fields as "Not recorded" instead of guessing. This file is a research log, not a trading recommendation.

Do not commit account identifiers, broker credentials, private account screenshots, or any other sensitive information. The trade-list CSV can contain account-specific data; store or share it only if appropriate.

## 1. Run identity

- Run ID:
- Date recorded (UTC):
- Reviewer:
- Strategy/script:
- Git commit or file revision:
- Pine version:
- Mode: Strategy Tester / indicator observation / Bar Replay / paper forward
- Status: Draft / compile verified / historical simulation / out-of-sample / paper forward / verified account / audited
- Research hypothesis in one sentence:
- Rule set frozen before this run? Yes / No
- If no, what changed and why?
- Freeze timestamp (UTC) and rule-spec revision/link:
- Candidate/family ID:
- Number of candidates/variants tried in this search before this run:
- How was this candidate selected? (pre-registered / chosen after reviewing results / other):
- Has this test window or its results influenced earlier design/selection? Yes / No / Unknown
- Evaluation role for this period: Development / Validation / Sealed holdout / Paper forward

## 2. Market and chart

- Exchange-prefixed symbol (EXCHANGE:SYMBOL):
- Data provider/feed:
- Instrument type and contract:
- Chart timeframe:
- Signal/source timeframe:
- Chart type: Standard OHLC / Heikin Ashi / Other
- Session and timezone:
- Tested start/end (include timezone):
- Split role and exact data boundary (train / validation / holdout / forward):
- Was this period viewed during prior strategy development? Yes / No / Unknown
- Warmup period:
- Data gaps, unavailable volume, or other feed issues:

## 3. Exact configuration

Record all signal, entry, exit, sizing, and display settings that can affect this run. Attach or paste the settings list if available.

- Entry mode:
- Exit mode:
- Stop and target rules:
- Risk sizing method and broker multiplier/minimum/step:
- Date filter:
- Any custom inputs from defaults:

### Strategy Properties / broker-emulator assumptions

- Initial capital and account currency:
- Order sizing:
- Long/short margin:
- Commission, including unit and whether charged per side:
- Slippage:
- Limit-order fill assumption:
- Order execution delay:
- Standard OHLC / synthetic-chart fill behavior:
- Pyramiding:
- Other changed Properties:

## 4. Evidence saved

Mark what exists and where it is stored. A chart image alone is not enough to reconstruct a run.

- [ ] Compiled in TradingView; compiler result recorded:
- [ ] Exact Pine source revision saved:
- [ ] Strategy Properties and inputs recorded:
- [ ] TradingView List of Trades CSV exported:
- [ ] Strategy Report summary recorded (Overview / Performance / Trades):
- [ ] Chart/replay examples include winners, losers, cancellations, and no-trade windows:
- [ ] Matching Python run/version and data source recorded:
- [ ] Alert or paper-forward log, if relevant:
- Evidence locations (avoid private credentials/account IDs):

## 5. Results

Do not report a win rate alone. Keep gross and net values distinct and state whether costs were applied.

- Number of trades:
- Net profit after configured costs:
- Profit factor:
- Maximum drawdown (amount and percent):
- Average trade / expectancy (currency and/or R):
- Win rate:
- Average win / average loss:
- Long versus short:
- Trades per month or tested period:
- Largest trade as a share of total profit:
- Top 1% / top 5% trade contribution to net result (state ranking and calculation method):
- Net result with the top 1% / top 5% of trades excluded (sensitivity, not a replacement result):
- Median trade R:
- Longest losing streak:
- Longest time below a prior equity high (duration, dates, and equity-curve source):
- Results by year/regime:
- Results by symbol/feed:
- Comparison baseline/control:
- Missing metrics:

| Symbol/feed | Timeframe | Dates | Trades | Costs applied | Net result / R | Max drawdown | Control | Notes |
| --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
|  |  |  |  |  |  |  |  |  |

## 6. Execution and parity review

- Any unexplained entry, exit, cancellation, size, or alert?
- Same-bar stop/target cases and the rule applied:
- Gap-through entries/stops and assumed fill:
- Higher-timeframe confirmation timing checked:
- Indicator/Python/Strategy Tester event differences:
- Pine/Python parity status:
- Realtime behavior checked after reload:
- Paper-forward comparison status:

## 7. Interpretation

Choose one and explain why:

- [ ] Reject this rule/version
- [ ] Redesign and retest (new hypothesis required)
- [ ] Continue validation without changing rules
- [ ] Eligible only for paper-forward observation
- [ ] Insufficient evidence to decide

Separate:
- Observed facts:
- Interpretations/inferences:
- Unverified assumptions:
- Next single action:

### Skeptical review prompt

> Review only the recorded source, configuration, exported trade list, and report values. First identify missing evidence. Separate facts from inferences; do not infer hidden settings or invent costs. Check for zero-cost assumptions, small or clustered samples, one-trade concentration, long/short and symbol differences, unrealistic fills, repaint/lookahead risk, and changes made after inspecting results. Do not optimize parameters during this review. End with Reject, Redesign and retest, Continue validation, Paper-forward only, or Insufficient evidence.
