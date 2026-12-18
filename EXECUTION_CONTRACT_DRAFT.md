# QSS C2a Execution Contract — Draft

**Status:** Proposed working contract; not yet approved by TradingView compile/replay or event-by-event parity.  
**Scope:** The current C2a 1h FVG + RVOL setup tracked on standard 5m OHLC. This document does not change the signal hypothesis or establish profitability. The separate zone-retest module is out of scope.

## Purpose

The indicator, Strategy Tester, and Python lab must describe the same trade with the same event timestamps, prices, risk unit, and exit result when given the same symbol/feed, bars, and settings. If a behavior cannot be made identical, the difference must be named and reported before performance is compared.

## Proposed shared conventions

### 1. Data and signal timing

- Use the exchange-prefixed symbol/feed recorded for the run. Use standard OHLC prices even if the chart is displayed in a synthetic style.
- A 1h signal is eligible only after its 1h candle is complete. Its first eligible 5m bar is the bar that begins after that completed 1h candle.
- The arm decision is made at the close of the eligible 5m bar. A new setup cannot fill on its arm bar; the earliest fill is the next 5m bar.
- Historical/realtime equivalence must be checked after chart reload. A signal that appears only because an unfinished higher-timeframe candle later changes is invalid.
- The Strategy Tester may use only its documented standard-OHLC broker-emulator model for this work. Do not depend on Bar Magnifier.

### 2. Pending setup and entry

- Only one setup/trade may be active at a time under the selected overlap setting. The run record must state whether a new signal replaces an existing pending setup.
- For a passive limit, the planned entry is the effective limit price saved when the setup arms.
- The intended model currently treats a favorable opening gap through a passive limit as a fill at the open (price improvement), and an ordinary intrabar touch as a fill at the limit. This is only a proposed rule until the implementation differences below are resolved.
- Do not claim that pending invalidation wins or loses based on the first intrabar event until the scripts implement and verify that rule. The Strategy Tester submits a resting limit at setup time and its Pine code checks pending invalidation at bar close. If the broker emulator has already filled the entry during that bar, the open-position branch takes precedence over the pending-cancel branch. The indicator instead checks an opening invalidation before its limit fill; a bar opening beyond both the limit and invalidation can therefore disagree.
- Any same-bar entry/invalidation rule must be written to match what the selected implementation can actually observe. TradingView's standard broker emulator infers an OHLC path (open→high→low→close or open→low→high→close based on which extreme is nearer). This is an emulator assumption, not observed tick history. Limit orders crossed favorably can fill at a better price, including at the bar open. The current QSS code does not cancel a resting order at the intrabar instant an invalidation level is crossed.
- The contract must select one of these before implementation: (A) define entry fill during a bar as taking precedence over any pending invalidation elsewhere in that same bar, then change the indicator/Python and disclose this coarse-bar rule; (B) redesign entry timing so the setup is confirmed on a completed bar and entry is modeled on a later bar, avoiding a resting limit whose cancellation order is unknowable from OHLC; or (C) keep the current behavior but flag overlapping/gap-through cases as ambiguous and exclude them from parity/performance claims. No option has been approved or replay-verified. Exact ties between inferred path distances also remain a replay case.

### 3. Bracket prices and risk unit

**Unresolved design choice — do not treat this as approved:** The Strategy Tester submits its stop/target exits and sizes quantity from the planned limit price at setup time. The chart indicator instead recomputes the stop distance and targets around the realized modeled fill. A favorable opening fill can change actual entry-to-stop risk in either direction relative to the plan, depending on side and structure; it can also change realized reward relative to the planned R unit. The current dashboard does not present these two risk measures side by side.

Before matching results, choose whether the canonical R denominator and bracket levels use (a) the planned limit/stop at arm time or (b) actual fill/structural stop after fill. Then implement the same choice in all three versions and disclose any residual size mismatch: the strategy's order quantity is already submitted before the actual fill is known. The planned-level convention is operationally simpler for the current strategy code but is not inherently more realistic or safer. No convention is approved or replay-verified.

### 4. Open position and same-bar exits

- Once an entry fills, the stop and target bracket is active. Continue through the remainder of that bar using the same inferred OHLC path.
- If the path reaches TP1 before the stop, apply the selected partial-close rule and move-to-breakeven rule at that event. If the stop is first, exit at the stop (or at the open if a gap crossed it).
- If the path reaches TP2 first, exit the remaining quantity at TP2. If TP1, stop, and/or TP2 all lie within the bar, resolve them in path order; do not automatically award the favorable outcome.
- A stop gapped through between bars is modeled at the next bar open, subject to the Strategy Tester’s configured slippage. A limit target crossed favorably at the open may receive the better open price under the broker-emulator model. These are simulated fills, not guaranteed real fills.
- Once flat by an exit, do not arm a replacement signal on the same 5m bar unless that behavior is explicitly added to this contract and implemented in all three versions.

### 5. Expiry, invalidation, and event labels

- Count setup age only in completed signal-timeframe intervals after arming. The configured mitigation/expiry count is applied the same way in all three versions.
- At a bar where expiry and a price event coincide, traverse the bar's price path first; if neither fill nor invalidation occurs, expire at the confirmed bar close when the count reaches the configured limit. Record the bar index and reason.
- Every run and alert must distinguish: setup armed, pending, modeled fill, invalidated, expired, stop/target event, and broker order. A Pine event is never a broker confirmation.

### 6. Cost and run identity

Record the exact script revision, Python revision, exchange-prefixed symbol, feed, chart timeframe/type, signal timeframe, date range, all inputs, account currency/capital, quantity settings, margin, commission, slippage, limit-fill verification, order delay, and whether the run was previously viewed.
Costs are part of the run assumptions. Zero commission/slippage must be labeled as zero-cost simulation, never treated as a realistic default.

## Current source-level conflicts to resolve

These are static source observations, not measured historical mismatches:

| Behavior | Current indicator / Python source | Current Strategy Tester source | Required resolution |
|---|---|---|---|
| Pending bar touches entry and invalidation | Indicator and `m5_mtf_c2a_lab.py` test the limit touch before later intrabar invalidation checks; they do not traverse the full inferred OHLC path. | The strategy submits a resting limit with bracket orders at arm time, but its later pending-state check cancels on any bar-range invalidation. A fill may already have occurred under the emulator's intrabar path before the close-time cancellation code runs. | Implement and replay one shared event order. |
| Better-price opening fill | Indicator/Python use the opening price when a valid gap crosses the limit. Their stop/target distance is recalculated around that fill. | The order quantity and bracket levels are calculated from the planned limit when the setup arms. A better fill does not visibly rebase those levels. | Adopt the proposed planned-level bracket basis in all three, or redesign all three for fill-price rebasing. |
| Same-bar stop and target | Indicator checks whether the stop was touched on the fill bar; Python's `_resolve_trade()` checks stop before targets on each bar. Neither uses TradingView's inferred intrabar path. | The broker emulator uses its inferred OHLC path unless lower-timeframe detail is enabled. | Traverse the same documented path and compare exact event prices. |
| Reclaim mode | Uses a confirmed touch/reclaim then next-bar market order; its pre-entry bracket is based on the reclaim bar close. | A market order created at the confirmed close can fill at the next bar open, so the bracket may not match the actual fill. | Keep experimental and excluded from parity claims until its separate timing contract is fixed. |

## Required replay matrix before calling this contract implemented

At minimum, record both long and short cases for:

1. Arm at a confirmed 1h boundary; prove no arm-bar fill and first eligible next-bar behavior.
2. Favorable opening gap through the entry; ordinary intrabar limit touch; opening gap beyond pending invalidation.
3. One bar touching both entry and invalidation, with entry first on inferred path; repeat with invalidation first.
4. A tie between open-to-high and open-to-low distances.
5. Fill bar touches stop; fill bar touches target; fill bar reaches both in each path order.
6. A later bar reaches TP1 then breakeven stop; a later bar reaches TP2; gap through stop; favorable gap through target.
7. Expiry at the exact configured HTF count; price touch on the same bar as expiry.
8. Reload after observing realtime HTF data and confirm historical signals do not move or appear retroactively.

For each case compare Pine indicator, Strategy Tester, and Python: event type, bar/time, fill price, stop/target prices, quantity, planned R denominator, realized R, and close reason. Any unexplained mismatch blocks use of the Strategy Tester report as evidence for the indicator.

## Source references

- [TradingView Pine strategies and broker-emulator assumptions](https://www.tradingview.com/pine-script-docs/concepts/strategies/)
- [TradingView strategy FAQ: repainting and historical/realtime behavior](https://www.tradingview.com/pine-script-docs/faq/strategies/)
- [TradingView broker-emulator settings](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/)

**Verification state:** No compile, replay, backtest, or parity run was performed while drafting this contract. The contract and its proposed planned-level bracket convention remain unverified.
