# Zone Retest Module — Rough Draft Notes

## Status and intent

This document accompanies **`zone_retest_module.pine`**, an intentionally provisional Pine Script strategy scaffold. The script and these notes capture the concept discussed so far: a price-action module built around higher-timeframe support/resistance zones, reactions at those zones, and break-and-retest role reversals.

This is a working draft for the user to inspect and revise. It is not a finished indicator, a validated strategy, or a claim that the rules reproduce Jooviers Gems’ discretionary trading. The source material was his recent educational videos and trade walkthroughs. Those videos explain the ideas in natural language and show examples; they do not specify every threshold or provide a complete mechanical rulebook. Wherever a precise rule was needed to make a code scaffold, the script uses a visible, configurable placeholder.

The first goal is to make the idea concrete enough to review. The next goal is to agree on definitions. Only after that should the code be refined, checked in TradingView, and evaluated with realistic market data and costs.

## What we are building

The planned module has two related setup types:

1. **Zone rejection:** Price enters a support or resistance area and then closes back out of it in the expected direction.
2. **Break and retest:** Price closes beyond a zone, the old zone changes possible role, price returns to it, and a confirming reaction occurs.

The shared principle is that a zone touch alone is not an entry. The module waits for a reaction or retest confirmation. This reflects the creator’s repeated explanation that price can travel through a level, and that a trader should look for evidence of respect before entering.

This foundation intentionally focuses on zones and retests. It does not implement his separate YM opening-minute breakout checklist.

## Source ideas captured from the videos

### Higher-timeframe support and resistance

In “How To Find Support and Resistance Zones That Actually Work,” he describes support as a floor and resistance as a roof. He frames both as price areas where the market previously rejected. His examples include zones formed by multiple rejections or by one strong move away from an area.

He emphasizes drawing zones instead of exact-price lines, because price may turn slightly before or after a previous price. He also says zones on higher timeframes, such as one-hour, four-hour, and daily charts, tend to matter more to him than zones drawn on very low timeframes. He cautions against filling a chart with a large number of weak or minor zones.

The draft converts that broad idea into a simple mechanical source: confirmed pivot highs and lows from one selected higher timeframe. It uses the latest confirmed pivot high as the current resistance center and the latest confirmed pivot low as the current support center. This is a starter definition, not a claim that pivots are exactly how he draws every zone.

### Rejection and role reversal

The videos describe two ways to trade zones:

- Price reaches a support or resistance zone, shows that it is being respected, and moves away.
- Price breaks through a zone, returns to it, and the previous resistance may act as support—or the previous support may act as resistance.

The code represents the second case with a simple state: a close above resistance arms a possible bullish retest; a close below support arms a possible bearish retest. A later overlap with the old zone followed by a directional close can produce a signal.

### Confirmation examples

In his trade breakdowns, he discusses using lower-timeframe chart behavior and footprint/volume-delta information to judge whether buyers or sellers are active at an area. In one example he describes a negative delta and sellers showing up near a retest. Those are discretionary examples and are not fully encoded here. The current signal uses only OHLC price behavior. It must not be described as footprint confirmation or as a recreation of his private execution process.

## Script walkthrough

### 1. Strategy shell and inputs

The Pine file starts as a `strategy()` rather than an `indicator()` so that it can express draft entries and exits in TradingView’s strategy framework. Pyramiding is disabled and orders are processed on bar close. Commission is currently set to zero as a placeholder; that setting makes any performance report unrealistic until replaced with the appropriate costs for the instrument and venue.

The main inputs are:

- **Zone source timeframe:** defaults to four hours (`240`). This supplies pivot levels and ATR used for zone width.
- **Pivot bars left/right:** controls how many completed bars are required around a pivot. A pivot is only known after the configured right-side bars have elapsed.
- **Zone ATR length and half-width:** determine the width of each zone. The draft creates a band centered on a swing level with half-width equal to source-timeframe ATR multiplied by the chosen factor.
- **Maximum bars to wait for retest:** expires a break/retest setup if price does not return in time.
- **Stop lookback and ATR padding:** use recent chart-timeframe extremes plus a small ATR pad for a draft stop.
- **Target R multiple:** sets a target as a multiple of the distance between entry reference price and stop.
- **Setup toggles:** allow rejection signals and break/retest signals to be switched independently.
- **Show zones:** toggles the four plotted boundaries.

These values are conveniences for experimentation. They have not been optimized or recommended. In particular, ATR-based zone width, a pivot definition, and a fixed R target are coding choices introduced to turn broad prose into a testable placeholder.

### 2. Zone level detection

The helper function calculates pivot highs and lows on the selected source timeframe. It remembers the most recent confirmed pivot of each type and pairs each pivot with the source ATR measured on that pivot bar. The request returns the prior completed source-timeframe values with lookahead_on, so a lower-timeframe chart sees confirmed values rather than a changing unfinished source bar. This follows TradingView's documented confirmed-HTF pattern; it still needs compile/replay review in TradingView. Each active zone's center and width stay fixed until a newer confirmed pivot of that type replaces it. The replacement bar updates the zone reference but is suppressed as a breakout event. The script also stops with a clear error if the selected zone timeframe is not higher than the chart timeframe.

The level from a pivot is treated as a zone center. The script calculates:

- resistance bottom = latest pivot high minus the width;
- resistance top = latest pivot high plus the width;
- support bottom = latest pivot low minus the width;
- support top = latest pivot low plus the width.

Both high and low zones are always based on the most recent confirmed pivot of their respective type. There is no collection of historical zones, zone ranking, overlap merging, or selection of the nearest/strongest zone in this draft. That is an important simplification. The displayed active zones may not match the zones a discretionary trader would keep on a chart.

### 3. Zone overlap and rejection

A candle is considered to overlap a zone if its high-low range intersects the zone band. The draft’s bullish rejection rule requires a support-zone overlap, a close above the top boundary, and a green candle (`close > open`). The bearish rule mirrors this at resistance: overlap, close below the lower boundary, and a red candle.

This rule is deliberately legible, but it is only one possible definition. It does not require a previous candle to have touched the zone, a multi-candle pattern, a minimum wick, a volume condition, or a close on a lower timeframe. Because overlap and close-out happen on the same candle, this may be stricter than some intended setups and may miss reactions that unfold across multiple bars.

### 4. Break-and-retest state

The script arms a possible bullish retest when price crosses from at/below resistance top to a close above it. The former resistance boundaries are saved as a potential support band. It arms a possible bearish retest when price crosses from at/above support bottom to a close below it, saving those boundaries as a potential resistance band.

The setup is cleared if:

- more than the configured number of chart bars pass; or
- price closes beyond the far side of the saved zone, invalidating the role-reversal idea.

While a setup is armed, only a bar after the break bar can qualify. That later bar must overlap the saved band and close beyond the expected edge with matching candle direction. The order is therefore: break close, at least one later bar, then retest overlap and confirmation close. The breakout bar is excluded even if its wick crosses back into the zone. The Python port uses the same later-bar guard.

This is a small state machine, but it still omits several practical decisions: whether a wick through a zone counts as a break, whether multiple closes are required, whether a zone remains valid after multiple retests, and how to handle a new break while another setup is armed.

### 5. Entry and risk placeholders

The draft enters at the signal bar’s close reference, subject to TradingView’s strategy execution model and the `process_orders_on_close` setting. It only enters while flat. If both directions signal on the same bar, it skips the entry to avoid choosing arbitrarily between conflicting signals.

For a long, the stop candidate is below the lowest low over the stop lookback plus the configured ATR padding. For a short, it is above the highest high plus padding. The target is the entry reference plus or minus a configured multiple of the risk distance.

This is not yet the same as the creator’s described discretionary risk placement. In his walkthroughs he discusses stops beyond a protection/high-volume area and targets at another support/resistance zone. The draft’s swing stop and R-multiple target are provisional execution rules, selected so the scaffold can place exits. A later version should consider invalidation at the retested zone and target selection at the next opposing zone, with explicit handling when no suitable target exists.

### 6. Chart drawings

The four zone-boundary plots show the current active pivot-derived support and resistance bands. Shape markers distinguish the two signal families:

- `ZR+` / `ZR-`: bullish or bearish zone rejection;
- `RT+` / `RT-`: bullish or bearish break-and-retest.
- Cyan/orange thicker bands: the frozen pending zone being watched after a break; the matching `WAIT RT+` / `WAIT RT-` badge appears on the latest bar while the retest is pending.

These drawings are intended to make the rule path reviewable on a chart, not to imply that the levels are objectively correct or historically available before confirmation.

## Known limitations and review points

1. **Only the latest high and low pivots are tracked.** A useful system may need to keep multiple historical zones, merge nearby levels, rank them, and retire invalid ones.
2. **Pivot confirmation is delayed by design.** A pivot needs the right-side bars to complete. This avoids using an unconfirmed pivot, but the resulting zone appears after the pivot itself.
3. **Higher-timeframe behavior should be reviewed on the intended chart timeframe.** The Pine source offsets the returned HTF expressions by one source bar inside f_latestLevels() and uses barmerge.lookahead_on in request.security(). This is TradingView's documented confirmed-HTF pattern, not lookahead_off. Static source reading supports that design, but compile/replay and historical-versus-realtime checks are still outstanding. See [TradingView's HTF request guidance](https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data/).
4. **The zone width is ATR based and centered on a pivot.** The creator’s videos describe zones visually and do not prescribe this formula.
5. **The signal is OHLC-only.** It does not use footprint charts, bid/ask imbalance, volume delta, order flow, or cross-market context.
6. **The timeframe and market are unspecified.** The four-hour default is only a starting point. The videos mention futures examples, but the zone concepts are broader. Symbol, chart timeframe, and session need to be chosen for serious review.
7. **Stops, targets, and fills are simplified.** Zero commission, no slippage, and a close-based model can materially distort results.
8. **One position at a time.** This is a draft control to avoid overlapping orders. Scale-ins, opposite-signal exits, and same-zone re-entry behavior are not specified.
9. **No claim of profitability.** The reported trade outcomes in the videos are the creator’s claims and examples. They do not establish how this mechanical approximation will perform.

## Where we are trying to go

The intended path is to turn the high-level discretionary concept into an auditable system in stages:

### Stage A — Agree on definitions

Decide exactly what creates a zone, what timeframe hierarchy to use, how to measure zone thickness, when a zone expires, and how a zone changes role after a break. Decide whether the preferred zone source is confirmed pivots, visually selected price areas, session highs/lows, or a combination.

### Stage B — Make signals inspectable

Keep an indicator view that displays the zones and each setup state. A chart reviewer should be able to see why a candidate setup is waiting, why a signal occurred, and what invalidated it. Labels or a small status panel can make this easier.

### Stage C — Specify entries and invalidation

Choose whether confirmation means a candle close outside the band, a reclaim/loss of the center, a multi-bar pattern, a lower-timeframe trigger, or optional volume evidence. Define whether stops belong past the zone, past the retest swing, or at another structural point. Define whether the target should be the next opposing zone, an R multiple, or an optional choice.

### Stage D — Add realistic strategy mechanics

Set the intended market, chart timeframe, session/timezone, position sizing, costs, slippage, and order timing. Define behavior for repeated touches, overlapping zones, simultaneous signals, gap-throughs, and opposite signals while a trade is open.

### Stage E — Review and evaluate

Inspect historical examples manually first. Then check that signals do not rely on future information, compare the plot with the intended zone logic, and evaluate across varied periods and market conditions with realistic costs. Adjusting parameters until a historical report looks attractive is not enough; the definitions should make sense before tuning.



### Beginner-first next milestone

Before adding more signals or filters, turn the chart into a guided decision aid. A first-time user should be able to answer, from the chart and the short guide: what market/timeframe the script expects; which stage it is in (waiting, setup armed, retest seen, entry/invalidated); what condition is still missing; what price cancels the setup; what the proposed risk and target mean; and what an alert does and does not do. Keep the chart uncluttered and use one plain-language status explanation for each state.

After that UX contract is written down, validate the existing rules and order assumptions before showing performance. A user-facing release should not imply profitability from a green Strategy Tester cell, a creator's example, or a parameter search. Show symbol/feed, chart timeframe, sample count, costs, trade direction, drawdown, benchmark, and out-of-sample status beside any result. The Strategy Tester is a hypothetical chart-symbol simulation; alerts and external execution are separate steps.

## Important framing

This draft is a starting artifact to review together with the user’s own judgment. It captures the zone-retest concept discussed so far and makes its assumptions visible. It does not establish that Jooviers Gems uses these exact formulas, and it is not financial advice or a recommendation to trade. Any future performance conclusions depend on the chosen market, data, execution assumptions, and testing process.


### Pending retest visualization still needed

At a break, the strategy saves the old zone's top and bottom as the role-reversal band. The current zone plots show the latest support/resistance bands, while separate cyan/orange plots now show the frozen band watched by a pending retest. A WAIT RT+ or WAIT RT- badge appears on the latest bar while that state is active. Expiry age and invalidation level are still not displayed. These visuals are review aids and do not change the underlying trigger/expiry rules.


## Same-bar retest correction and pending-band display (2026-12-18)

Static review found that the original state machine armed a retest on the breakout bar and immediately evaluated the retest condition on that same bar. A normal breakout candle can overlap the zone and close beyond it, so one candle could count as both break and retest, contrary to the documented break-then-later-retest sequence. The Pine script and Python port now both require the retest bar index to be strictly greater than the saved breakout bar index.

The chart now plots the four frozen boundaries the pending state actually tests and shows a WAIT RT+ or WAIT RT- badge on the latest bar while waiting. In the current source revision, active pivot zones also keep their pivot-bar ATR width until a new confirmed pivot replaces them. These are draft review aids. They do not add confirmation rules or change the expiry/invalidation thresholds.

This changes which bars qualify and invalidates direct comparison with the previous zone_retest_lab results. Treat those previous draft metrics as historical records of the old implementation only. Re-run the exact-draft and upgraded variants after the rule is frozen before drawing any performance conclusion. No compile, replay, or backtest was run for this edit.


## Static audit: moving zone boundary and Python-port alignment (2026-12-18)

This section records the earlier moving-boundary audit and the mismatch it found: Pine compared the previous close with the current bar's zone edge, while the Python port used the prior bar's edge. That was corrected in the port. The next source revision then resolved the design question by freezing each confirmed pivot zone's width from ATR on the pivot bar and suppressing break detection on a bar that installs a new pivot. The current-boundary expression remains in both Pine and Python, but the edge stays fixed between pivot replacements. This is source-level alignment only; compile/replay parity remains unverified. Historical metrics from before the frozen-band revision do not describe the current draft.

## Beginner-readiness audit: sizing, costs, state, and timeframe (2026-12-18)

The Pine declaration leaves `default_qty_type` and `default_qty_value` unspecified. TradingView documents the defaults as `strategy.fixed` and a quantity of 1, so this draft's entry orders represent one chart instrument unit (share, lot, or contract) unless the user overrides Strategy Properties. The declaration sets commission to 0%; slippage is not specified and TradingView's default is zero ticks. Margin is also not specified; the current Pine v6 default is 100% (1:1), not unlimited leverage. These are simulator defaults, not broker-specific risk settings.

The script also has no risk-based quantity calculation, no on-chart status table that explains the setup stage and cancel price, and no explicit 5-minute chart guard. Its only timeframe guard checks that the selected zone source is higher than the chart. The plot shapes and frozen-band plots are useful review aids, but they do not tell a first-time user the intended chart timeframe, modeled quantity/risk, why a setup is waiting, or whether an alert is an order.

**This module is a research scaffold, not a beginner-ready tool.** Before a novice-facing trial, define a market-specific sizing method and minimum-size behavior; select and label realistic costs/slippage; state the intended chart timeframe; provide plain-language waiting/armed/retest/invalidated/expired/entered states and cancellation levels; and verify the rendered layout and fills in TradingView. Avoid describing a one-unit trade as a fixed risk amount. The defaults are documented here without changing the Pine draft.

Sources: [TradingView Pine declaration defaults for quantity and commission](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#default_qty_type-and-default_qty_value), [margin and leverage defaults](https://www.tradingview.com/pine-script-docs/language/declaration-statements/#margin_long-and-margin_short), [slippage default](https://www.tradingview.com/pine-script-docs/concepts/strategies/#slippage-and-unfilled-limits).


## Frozen-pivot zone lifecycle implemented in the current draft (2026-12-18)

The current Pine and Python drafts now create a zone from a confirmed pivot, capture source-timeframe ATR from the pivot bar, and keep that center and half-width fixed until a newer pivot of the same type replaces it. The higher-timeframe value becomes available only after its source bar has completed. A replacement bar updates the reference but cannot by itself qualify as a close-through breakout. At breakout, the role-reversal retest continues to save and test the same frozen band.

This is a mechanical rule chosen for stable, reviewable levels; it is not proven more profitable or equivalent to a discretionary trader's zone selection. The code has not been compiled or replayed in TradingView, and the Python event/ATR series have not been compared bar by bar against the platform. All result cells produced before this frozen-band source change are stale for the current draft. The next useful step is compile and replay boundary cases, then reconcile signals and only afterward regenerate a named, matched experiment.

## Lab-to-Strategy sizing boundary (2026-12-18)

The Python zone lab reports outcomes in R and deducts modeled round-trip cost as a point-cost-to-stop-distance ratio. It does not model TradingView's default one-unit order quantity, the $10,000 strategy account, broker contract value/point value, quantity increments, or capital/margin rejection. Therefore, an R result from the Python lab does not establish that the current Strategy Tester would accept the same order or have the same return in account currency. Before claiming Pine/Python trade parity, compare whether every order is eligible and what quantity is simulated under one named symbol/feed and account configuration. Resolve risk sizing, min size/step, costs, and capital constraints together; keep per-trade R as a separate normalized analysis.


## Zone lab outcome-parity caveats (2026-12-18)

The Pine signal state-machine port and the Python trade outcome model are not yet a complete Strategy Tester replica:

- **Same-bar exits:** `zone_retest_lab.py` calls the shared `_resolve_trade`, which checks the active stop before any target whenever both price ranges are touched on the same bar. TradingView's standard broker emulator instead infers whether the path was open→high→low→close or open→low→high→close based on the open's distance from each extreme. When the same bar reaches both stop and target, exit ordering may differ. These code-defined R results are a conservative stop-first approximation, not Strategy Tester parity. See [TradingView broker emulator rules](https://www.tradingview.com/pine-script-docs/concepts/strategies/#broker-emulator).
- **Minimum stop distance:** Pine submits orders only if stop distance is greater than `syminfo.mintick`; the Python variant presently requires only a positive distance. Without the exact chart symbol/feed minimum tick, the lab can include a sub-tick stop that Pine would skip.
- **Order acceptance and P&L units:** The Python lab is R-normalized and does not model the Strategy Tester's fixed one-unit order, account balance, contract/point value, quantity increments, or capital/margin rejection (see the sizing caveat above).

The lab's "Pine draft" group should therefore be read as a signal-port comparison with a conservative R outcome model and explicit cost sensitivities. Before using it as an exact-draft performance result, resolve these cases with symbol-specific metadata and event-level comparison against a compiled/replayed TradingView Strategy Tester. No backtest or Pine replay was run for this static audit.


## Pine ATR warm-up alignment (2026-12-18)

The frozen-zone revision stores the ATR measured at the pivot bar, and the stop pad also uses chart-timeframe ATR. Pine's `ta.rma`/`ta.atr` use an initial simple-average seed before Wilder recursion. The shared Python helper `qb.rma` starts its EWM recursion from the first value, so using it here could produce different ATR values during warm-up. The zone lab now has a local SMA-seeded RMA for source-timeframe zone width and 5m/15m ATR inputs. This aligns the formula's seed more closely; no runtime parity is established until identical feed bars, timestamps, and Pine values are compared in TradingView. The zone results from before this change are stale for the revised draft.


## Python port: independent support/resistance availability (2026-12-18)

Static comparison found that run_pine_draft_signals skipped a 5-minute bar unless both the latest support and resistance pivot series were already populated. Pine evaluates support-side rejection and break rules whenever the support band exists, resistance-side rules whenever the resistance band exists, and pending retest expiry/invalidation on each chart bar. The Python port therefore could omit valid early one-sided signals and delay state expiry when only one pivot side was available.

The port now evaluates each side independently and advances pending-state logic even if an active pivot is missing on the other side. This is a source-level correction, not event-parity proof. It changes the event set relative to prior lab runs; all previous zone metrics remain stale for the current code. No compile, replay, test, or backtest was run.


## Python/Pine pending-state clearing mismatch (2026-12-18)

A further static comparison found a remaining difference after a retest or rejection signal is formed. In Pine, the waitLongRetest / waitShortRetest flag is cleared only inside the entry branch after strategy.position_size == 0 and after the planned stop distance exceeds syminfo.mintick. In run_pine_draft_signals, the matching wait flag is cleared as soon as a one-sided signal is emitted, because the port has no Strategy Tester position state or minimum-tick order-eligibility input. Thus a signal while a position is open, or a candidate whose stop is too tight, can leave Pine waiting while Python clears the setup; later retest events may diverge.

This is a source-level mismatch, not an observed TradingView event discrepancy. Do not treat the current Python signal port as event-parity evidence. Resolve it with a defined state/entry-eligibility model and exact replay cases before regenerating metrics. No Pine logic, tests, compile, replay, or backtest changed or ran.

## TradingView compile evidence (2026-12-18)

The current main-branch Pine draft (blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0) was pasted into a fresh unsaved TradingView editor and added to a standard-candle 5-minute BATS:AAPL chart, using the default 240-minute zone source. TradingView displayed the strategy title and active zone plots, with no compile or runtime error shown. The source was not saved or published, and the chart layout was not saved. This is compile plus a basic visual render check only: no tester metrics were interpreted, no replay was run, and no Pine/Python event parity has been demonstrated. The Python pending-state clearing mismatch described above remains unresolved.

## Zone retest manual Bar Replay check (2026-12-18)

The user approved order-free, unsaved Bar Replay inspection on a temporary 5-minute OANDA:XAUUSD standard-candle chart. The current zone script (main blob 2a0728db2ae9bbbb152b9c9f6879cdb392d717f0; 240-minute zones; default inputs) was already compiled/rendered in the separate unsaved BATS:AAPL check recorded above. In replay, visible ZR+ zone-rejection markers appeared in the sampled Dec 18 morning window and again around Dec 16's 09:00–11:20 UTC window. This confirms those rejection markers render during the sampled replay; it does not confirm signal/Python parity or execution outcomes.

The Dec 16 snapshot showed the active support band from 3,644.193 to 3,660.677. The sampled decline reached a displayed low of 3,648.060, which stayed above the band's far edge, so the source's close-below-support breakout condition was not demonstrated. No RT+ / RT- marker or a qualifying pending break-and-retest sequence was observed in the inspected windows. The stop-distance guard (risk > syminfo.mintick) was not deliberately exercised at or below one tick; min-tick order blocking remains unverified. The Strategy Tester report was not opened, no orders were placed, and neither script nor chart layout was saved or published.

Treat this as a narrow visual Bar Replay observation only. Next, select a historical window where price first closes beyond a frozen zone edge, then inspect each following bar for pending-band state, expiry/invalidation, and a later retest; separately arrange a controlled stop-distance case around the symbol's tick size. Reconcile those observed state changes with Python before drawing performance conclusions. Keep the draft separate from C2a.


### Temporary input sensitivity follow-up

A separate, unsaved sensitivity pass on the same Dec 16 replay used zone half-width 0.01, stop lookback 1, and zero ATR stop padding to make the zone/stop conditions easier to reach. The inspected later-bar snapshot still showed no pending-band series (the pending plots were empty). This does not establish that the branch can never trigger; the sample did not yield a confirmed and followed-through breakout. The script inputs were restored to their original defaults afterward, and no layout or source was saved.
