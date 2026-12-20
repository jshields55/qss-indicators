# QSS C2a Execution Contract — Draft

**Status:** Approved v1 Parity Contract (`1A + 2a + TV OHLC Path + Passive Limit Only`, approved 2026-12-19); TradingView compile, 8-case replay matrix, and event-by-event parity run remain **pending** before live reliance.  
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
- **Approved Selection — Option (A):** Entry fill during a bar takes precedence over any pending invalidation elsewhere in that same bar, matching TradingView's live resting limit broker emulator. Both indicator and Python match this precedence, and any fill bar whose OHLC also touches a pending invalidation (`inv_sl_px` or `inv_tp_px`) is explicitly flagged `"intrabar order assumed"`. Exact ties between inferred path distances (`|O - H| == |O - L|`) are flagged `"equal-distance tie"` and resolved conservatively stop-first.

### 3. Bracket prices and risk unit

**Unresolved design choice — do not treat this as approved:** The Strategy Tester submits its stop/target exits and sizes quantity from the planned limit price at setup time. The chart indicator instead recomputes the stop distance and targets around the realized modeled fill. A favorable opening fill can change actual entry-to-stop risk in either direction relative to the plan, depending on side and structure; it can also change realized reward relative to the planned R unit. The current dashboard does not present these two risk measures side by side.

**Approved Selection — Option (a) Planned-Level Bracket Basis:** Canonical stop/target levels (`sl_px`, `tp1_px`, `tp2_px`) and the `1R` risk unit remain fixed at the **planned limit/stop** computed when the setup arms, matching the Strategy Tester's pre-sized attached exits. A favorable opening fill (`fill_px != limit_px`) improves realized P&L relative to that fixed bracket/denominator, and UI/reports disclose both planned `1R` and actual fill-to-stop distance (`|fill_px - sl_px|`). Still pending TradingView replay verification.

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
| Reclaim mode | On the touch bar, indicator arms reclaim on any close back past the entry; it checks the distance band on the next bar's open and only expires while reclaim is not armed. After arming, it can remain pending past the configured expiry count until the next open qualifies or invalidates. | Strategy requires the touch-bar close itself to be within the reclaim band; it then submits a market order and computes the bracket from that close, although the order fills on a later tick/open. If not yet entered, it can expire at the configured HTF count when the current bar does not touch. | **Static mismatch beyond bracket timing.** Choose one shared touch/close/open rule, expiry behavior, and bracket/actual-fill basis, or remove reclaim mode from parity and novice-facing use until separately corrected and replayed. |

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

## Current TradingView documentation check (2026-12-18)

A fresh read of TradingView's current Pine v6 strategy documentation and broker-emulator settings page confirms these documented simulation behaviors:

- On historical bars without Bar Magnifier, the emulator assumes open → nearer extreme → farther extreme → close. The documentation describes strict closer-than cases but does not specify how to break an exact open-to-high/open-to-low distance tie; retain that as an explicit replay/ambiguity case.
- Price-based orders can fill at any level inside a bar's range under the inferred path. If a price-based order level is crossed in the gap between bars, the emulator fills at the next bar's open rather than at the order price.
- A limit order can fill at its requested price or a better favorable price. The Properties setting can require one tick beyond the requested price, which TradingView describes as a conservative limit-fill simulation.
- Strategies on non-standard charts normally simulate on synthetic prices. TradingView recommends standard charts; `fill_orders_on_standard_ohlc = true` provides actual OHLC fills when a chart is Heikin Ashi.

This confirms the cited emulator mechanics only. It does **not** verify QSS code, prove that the indicator/Python reproduce every emulator state, define a missing tie-break, or show that modeled fills match live execution. The recommendation below remains a proposed contract until compile/replay and event-level comparison.

## Source references

- [TradingView Pine strategies and broker-emulator assumptions](https://www.tradingview.com/pine-script-docs/concepts/strategies/)
- [TradingView strategy FAQ: repainting and historical/realtime behavior](https://www.tradingview.com/pine-script-docs/faq/strategies/)
- [TradingView broker-emulator settings](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/)

**Verification state (2026-12-19):** Contract rules (**1A + 2a + TV OHLC Path + Passive Limit Only**) are approved and implemented in draft code (`qss_fvg.pine`, `qss_fvg_strategy.pine`, `m5_mtf_c2a_lab.py --contract v1`). TradingView compile, 8-case Bar Replay, and event-level parity verification remain **pending**.

## Recommended first parity contract (proposed, not frozen)

The least disruptive first pass is to preserve the C2a signal hypothesis and passive-limit entry, and make the indicator and Python reference the same **TradingView broker-emulator simulation** as the Strategy Tester. This would establish software parity for a named simulation model; it would not prove the inferred OHLC path matches real intrabar prices or live fills.

1. **Use standard 5m OHLC and the default emulator path.** The strategy uses fill_orders_on_standard_ohlc=true and does not enable Bar Magnifier. Mirror the emulator's documented open-to-nearest-extreme path in the indicator and Python. Record any equal-distance tie as a special case because the public path description does not specify a tie-break.
2. **Represent same-bar entry/invalidation honestly.** Since the strategy's resting limit is already live before the next bar, its bar-close code cannot cancel it at the exact intrabar moment an invalidation is crossed. For parity, if the emulator reports an entry fill on that bar, process that filled position and its bracket; separately flag any bar whose OHLC also crosses a pending invalidation as "intrabar order assumed." Do not claim that this proves entry chronologically preceded invalidation. If this assumption is unacceptable for a user-facing signal, the strategy needs a different entry design, not a dashboard wording change.
3. **Keep planned bracket levels for the first parity pass, but expose the risk distinction.** This matches the strategy's attached exits and pre-sized quantity. On every modeled fill, report both the planned risk basis used for sizing/R and the actual fill-to-stop distance implied by the fill price. Do not describe planned risk as a guaranteed maximum loss; a marketable limit and gaps can change the actual distance.
4. **Measure limit-fill verification separately.** TradingView permits a nonzero backtest_fill_limits_assumption/Properties override that requires price to move beyond the limit before the emulator fills it. Run the existing default and a 1-tick verification sensitivity as separately identified configurations before selecting a release default. Do not mix them or silently override user Properties.
5. **Exclude reclaim mode from this parity pass.** Its market-entry timing and bracket basis differ. Keep it experimental until its own contract and replay cases are complete.

This recommendation is deliberately limited to semantic alignment. It does not choose the more profitable variant, endorse TradingView's simulated fills as live truth, or authorize changing C2a's researched signal rules. Evidence for emulator path and limit verification is in [TradingView's strategy documentation](https://www.tradingview.com/pine-script-docs/concepts/strategies/) and [broker-emulator settings](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/).


## Reclaim-mode source mismatch detail (static audit, 2026-12-18)

The reclaim comparison above identifies three independent semantic differences; these are source observations, not measured replay results:

1. **Which price must be inside the band:** `qss_fvg.pine` first arms reclaim when a touched bar closes back beyond the limit (no reclaim-distance bound on that close), then checks whether the *next bar's open* is within `reclaim_band` of the limit and models the fill at that open. `qss_fvg_strategy.pine` instead requires the *touch bar's close* to be inside the band before submitting the market entry.
2. **What happens after reclaim arms but before a qualifying open:** the indicator's expiry clause is explicitly gated by `not reclaim_armed`; after arming, it does not expire merely because the configured HTF wait count is reached. The Strategy Tester can expire an unfilled reclaim watcher once the wait count is reached and the current bar does not touch the limit.
3. **Bracket basis:** the Strategy Tester calculates reclaim stop/target levels using the touch/reclaim bar close, while the market order can fill at the next available tick/open. The indicator models its reclaim fill at the next standard open and derives its bracket from that modeled fill.

Until one common definition is chosen and replayed, these branches are different strategy variants. The shared 5m reclaim label and similar defaults do not establish behavioral parity. Keep the setting visibly experimental and exclude its trades from shared performance or beginner-use claims.
