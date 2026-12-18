# QSS FVG C2a — Full User Reference

> Start with [START_HERE.md](START_HERE.md) for the short first-session route. This file keeps the full explanations, assumptions, and learning references for readers who want details.

## What this script is

QSS FVG C2a is a chart indicator that marks a researched 1-hour price-gap setup and tracks a possible entry, stop, and target on the chart. Its purpose is to make the setup easier to observe and study. It is not a broker, an order-entry system, a promise of profit, or a substitute for learning how trading risk works.

The indicator can show a modeled fill when its price rules say an entry would have filled. That is a chart calculation, not proof that a broker accepted an order or that you could have received the same price. Alerts send messages; they do not place orders.

Historical chart candles show only open, high, low, and close, so the true order of price touches inside a candle is unknown. In this indicator's model, if both the stop and main target are touched in the same chart candle, it counts the stop first. It also checks the stop on the modeled fill candle but does not count a target until a later chart candle. This is a stated OHLC modeling convention, not a claim about the actual intrabar path or broker execution.

Use `qss_fvg.pine` for the chart indicator. `qss_fvg_strategy.pine` is a separate TradingView strategy script for Strategy Tester research. The two scripts have different jobs; do not read an indicator marker as a Strategy Tester trade or broker fill.

## If this is your first time looking at a chart

A chart is a picture of past price movement. The **left-to-right axis** is time; the **up-and-down axis** is price. Each candle summarizes one time interval: its body shows the opening and closing prices, and its thin wick shows the highest and lowest prices during that interval. A five-minute candle summarizes five minutes; a one-hour candle summarizes an hour. Candle colors can depend on the chart theme, so use the QSS labels and dashboard text rather than assuming a color means a signal.

For the intended QSS setup, the chart is set to **5 minutes** while the indicator looks for its larger setup on **1 hour**. The hourly setup is checked only after that hourly candle is confirmed. The smaller chart then tracks whether the marked entry condition happens. That is why a triangle or zone can appear before there is a modeled fill.

Use these chart labels as a sequence:

1. **No active setup:** Nothing is currently waiting for an entry. This is a normal state, not a buy or sell instruction.
2. **Long/Short setup waiting:** A pattern passed the configured checks and is armed. Price has not yet met the entry condition.
3. **Entry level:** The price the model is watching. A line touching this level does not confirm that a broker order filled.
4. **Modeled fill:** The indicator's chart-price rules count an entry. It is still not a broker fill.
5. **Stop / TP1 / TP2:** The model's exit reference levels. TP1 is informational in the C2a default; TP2 is the main target. These levels do not cap the loss or guarantee an exit price.

### The basic state path

```mermaid
flowchart LR
    A[No active setup] -->|confirmed setup checks pass| B[Setup waiting]
    B -->|entry condition happens| C[Modeled fill<br/>not a broker order]
    B -->|cancelled or expired first| A
    C -->|stop or main target reached| D[Model ended]
    D -->|next scan| A
```

This is a simplified map of the dashboard labels. The detailed rules below explain the exact cancellation, fill, and candle-priority assumptions.

If the chart shows no setup, read **What is happening?** and **Next condition** in the dashboard. The latest confirmed signal-timeframe checks label each up/down gap as passing, below minimum, or absent; show whether the middle candle has the required green/red direction; and label RVOL as passing, below minimum, off, or unavailable. This is a diagnostic of the latest completed candle, not a prediction; all enabled checks must pass for a setup. Do not change settings just to make a marker appear.

After completing **First chart setup** below, rehearse at least one complete example using the no-order Bar Replay routine. Create alerts only after this practice; an alert is only a notification and does not place or manage an order.

## First chart setup

1. Open a TradingView chart and choose the exact market feed you intend to study. The QSS dashboard header shows the exchange-prefixed ticker identity (for example, `EXCHANGE:SYMBOL`) so you can tell which data feed the chart uses. This identifies the chart feed; it does not mean that feed has been validated for QSS.
2. Set the chart to **5 minutes**. The default setup is evaluated on a **1-hour** signal timeframe and processed on the chart timeframe.
3. Use regular candles while learning. The script calculates with standard OHLC prices even if the chart is displayed as Heikin Ashi, so a smoothed candle can look different from the prices used by the script.
4. Open Pine Editor, paste or open `qss_fvg.pine`, save it, and add it to the chart.
5. Keep the default C2a settings for a first look. Hover or tap the setting labels to read the new explanations before changing anything. Changing a signal rule, timeframe, entry, stop, target, or volume filter changes the banner to CUSTOM; baseline research may not apply. Display-only changes do not alter the model. Sizing inputs change the quantity estimate and must be checked against your broker.
6. Read the dashboard before acting. If volume is unavailable, the default fail-closed filter pauses new setups. A market feed can report different volume from another broker, especially for CFDs and other markets where volume is tick-based.
7. First complete the no-order Bar Replay exercise below. Paper Trading is a separate live-data practice session, not a way to place orders against historical replay candles; QSS does not send Paper Trading or broker orders. Before interpreting a size estimate, confirm the chart symbol, timeframe, price feed, volume, contract value, multiplier, minimum unit, and order increment.

The research project has data for NAS100, US30, SPX500, DAX, XAUUSD, XAGUSD, USDJPY, GBPUSD, and BTCUSD. This is a list of researched markets, not a guarantee that every broker symbol, feed, contract, or timeframe is supported. The dashboard flags a custom profile when the chart is not 5 minutes, the signal timeframe is not 1 hour, or a research-relevant setting changes. The script stops with an error if the chart timeframe is equal to or higher than the signal timeframe. Other custom lower chart intervals still calculate but are unverified. Use the 5-minute chart and 1-hour signal timeframe for the intended setup.

## Practice one setup in Bar Replay (no orders)

Bar Replay reveals historical candles one step at a time. It is a learning exercise, not a live alert test and not proof of a broker fill. TradingView says new server-side alerts cannot be created during replay, while orders in Paper Trading or connected brokers use real-time data. Do not place orders during this walkthrough. TradingView's **Replay Trading** is a separate feature for manually simulating orders on historical data; it is separate from Paper Trading and session results are not saved as Paper Trading history. This QSS exercise uses chart-only Bar Replay, not Replay Trading. [Bar Replay guide](https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/), [Replay Trading guide](https://www.tradingview.com/support/solutions/43000691889-learn-to-trade-on-historical-data/), [Bar Replay order behavior](https://www.tradingview.com/support/solutions/43000474024-how-do-i-turn-bar-replay-on/)

1. Open a standard candle chart for the exact exchange-prefixed symbol you want to study. Use the intended **5-minute chart** and keep the QSS defaults in place. Make sure the indicator dashboard identifies the same symbol/feed.
2. Select **Bar Replay** from the chart toolbar. Choose a historical starting bar far enough before the first setup you want to observe, then start playback. For careful learning, pause playback and advance one candle at a time with the **Forward** control. TradingView also documents **Shift + Right Arrow** as one-bar advancement.
3. Before revealing more candles, write down what the dashboard currently says: no setup, setup waiting, modeled fill, or completed/invalidated. Record any visible entry, zone edge, extension cancellation level, stop-if-filled, target, and expiry count. Do not infer an event from candle color alone.
4. Advance one 5-minute candle at a time. After each candle, record only what became visible on that candle. Note whether the setup armed, price touched the entry, a cancellation level or expiry ended it, or a modeled fill/stop/target occurred. The candle does not disclose the order of intrabar touches; apply the indicator's stated OHLC convention when both relevant prices lie inside one candle.
5. Stop at the first terminal outcome for that setup: cancelled/expired before entry, modeled stop, or modeled main target. Record the outcome and any ambiguity. Then repeat from another historical window, including examples that do not produce a setup. Avoid choosing only clean-looking winners.
6. When finished, use **Jump to real-time chart** to leave replay. Replay cannot validate server-side alert delivery. If you later observe alerts or use paper trading, treat those as a separate live-data exercise and reconcile each notification with the chart and account activity.

Use this compact log for each example:

| Date/time shown | Exchange:symbol | Chart / signal timeframe | Starting dashboard state | Event and candle | Model outcome | Ambiguity / notes |
| --- | --- | --- | --- | --- | --- | --- |
|  |  | 5m / 1h |  |  |  |  |

A single replay example teaches the state labels; it does not estimate performance. To assess performance, use a defined sample and record every eligible setup, including missed, cancelled, losing, and ambiguous cases, with the same feed and cost assumptions.

## Read the dashboard

- **No active setup:** The script is waiting for a confirmed setup. This does not predict which way price will move.
- **No setup — volume data unavailable:** The default volume filter is fail-closed. Check whether the selected feed has usable volume.
- **No setup — volume below threshold:** The latest confirmed signal-timeframe RVOL is below the configured minimum. A qualifying price gap is also required; passing the volume check by itself does not create a setup.
- **Long setup waiting / Short setup waiting:** A setup is armed and waiting for its entry condition. It is not a market order.
- **Entry level:** The price line used by the chosen entry mode.
- **Modeled fill (not broker):** The script's price rules detected a possible fill. Confirm any real order separately with your broker.
- **Setup expired / invalidated before entry:** The setup ended without the modeled entry. The next signal is a new setup.
- **Stop reached / Main target reached:** The chart model detected one of its exit levels. A real trade can differ because of gaps, spread, slippage, fees, and execution.

The **Next condition** row explains what the model is waiting for:
- With the default passive-limit mode, price must touch or cross the marked entry level. The pending setup expires after 16 signal-timeframe bars by default. At a 1-hour signal timeframe, that is up to 16 hours, not 16 five-minute candles. The dashboard also shows two pre-fill cancellation prices: the zone edge and the price extension. If price reaches one before the model counts a fill, the setup is invalidated. The **Stop if filled** row is a separate planned trade stop; it may not match the zone-edge cancellation price.
- The model checks the candle open first. If a candle opens beyond a cancellation price, the setup is cancelled. If it opens inside the cancellation levels and then touches both the entry and a cancellation price during that candle, the model gives the entry touch priority; its stop/target rules then apply. This is an OHLC convention because historical candles do not show the order of intrabar touches.
- With the optional reclaim mode, price must touch the level and a chart bar must close back to the trade side. The following chart bar must open inside the allowed band for the script to count a fill. This mode is more complex; leave it unchanged while learning the default. The dashboard shows the same pre-fill cancellation prices while it waits.

The chart drawings show a setup zone, entry area/level, stop, a TP1 reference target, and a TP2 main target. A target or stop line is a planned/model level, not a guarantee that the market will execute there.

## Key terms

- **FVG (Fair Value Gap):** In this script, a three-candle price gap that meets the configured size and direction rules on the signal timeframe.
- **RVOL (relative volume):** Current volume compared with its 20-bar average. The default requires the larger of the current and previous signal-bar readings to reach 1.5 times that average.
- **ATR (Average True Range):** A measure of recent price movement used to scale gap and stop rules. It is not a prediction of future movement.
- **1R:** The distance from the modeled entry to the stop. A 2.5R target is 2.5 times that distance from entry; it does not mean a 2.5% return or a 2.5% chance of winning.
- **TP1 / TP2:** TP1 is a reference level. TP2 is the main target used by the C2a baseline.
- **Standard OHLC:** Open, high, low, and close prices from regular candles. The script uses these values for its calculations, including when viewed on Heikin Ashi.

## Risk-size estimate

The indicator estimates units from the example USD account size and risk percentage, the modeled stop distance, TradingView's symbol point value, an automatic conversion from the symbol currency to USD using TradingView's daily currency rate when available, and the contract/lot multiplier, minimum, and increment in the script settings. If the currency conversion is unavailable, the indicator disables the size estimate. The Strategy Tester converts point-value risk to its selected account currency. These calculations still depend on correct broker contract settings. Estimated stop loss excludes spread, commissions, slippage, gaps, and other costs; displayed size is never a guaranteed maximum loss.

Before using any size:
1. Confirm the market's contract value or point value with your broker; the contract/lot multiplier is separate from the FX conversion.
2. Confirm whether the broker's minimum size and size increment match the script inputs.
3. Confirm the account currency and compare the platform's daily conversion rate with your broker's conversion.
4. Check that the displayed estimate makes sense for one unit on that exact symbol.
5. If any item is unclear, treat the size as unavailable and do not use it to place an order.

The default account and risk inputs are example settings, not personal advice or a recommendation.

## Alerts

Create alerts separately in TradingView from the chart's alert control. Choose the QSS FVG C2a script and the event you need, such as a model setup being armed, a modeled fill, the model detecting TP2, or the model detecting a stop. The named conditions and dynamic messages now say **MODEL** or **MODELED FILL (NOT BROKER)** so the notification is not mistaken for a broker execution. Messages include the exchange and symbol so you can identify the chart feed. An **armed** alert means a setup is waiting; it does not mean an entry happened. For one alert containing the detailed dynamic messages for arm, fill, TP2/stop, expiry, and invalidation events, choose **Any alert() function call**. The named alert conditions provide shorter event-specific messages. Avoid enabling both paths for the same event unless you want duplicate notifications.

TradingView alerts use a server-side snapshot of the script, its inputs, and chart context from when the alert was created. Recreate relevant alerts after changing the script, its settings, symbol, or timeframe. Existing alerts keep their creation-time snapshot and may continue using older message wording until recreated. Strategy order-fill alerts are generated only in realtime when TradingView's broker emulator simulates a fill; they are not historical notifications or confirmation from your broker. Pine strategies do not directly place orders through TradingView's integrated brokers or built-in paper trading. Treat the chain as separate steps: QSS signal/model event → TradingView notification → any separately configured automation → broker or paper-account acknowledgement. Check the alert message and confirm the full path in paper/replay before relying on notifications.

## Strategy Tester settings

`qss_fvg_strategy.pine` appears in TradingView as **QSS FVG C2a Strategy Tester [Simulation Only]** (short name **QSS Sim**). It is a historical simulation and does not submit orders to a broker. Its default starting balance is 10,000 USD and its default margin is 100% (1:1 leverage). Strategy Properties can change the starting amount, account currency, and margin. The dashboard labels P&L and capital in the selected account currency, and the sizing calculation converts the point-value risk to that currency using TradingView's available daily conversion rate; that rate may differ from your broker's. The script does not set broker commission or slippage, so those costs are zero unless you enter them in Strategy Settings → Properties. Set realistic values before interpreting profit, drawdown, or trade results, and repeat the same assumptions when comparing symbols. These simulated fills are not broker orders or guaranteed execution. The Strategy Tester also skips a setup by default when the risk-based quantity is below the configured broker minimum; forcing the minimum lot can exceed the intended risk budget. The dashboard's last-event row reports this skip.

Before reading a result, open Strategy Settings → Properties and record the assumptions used for that chart run:

- Account currency, initial capital, and long/short margin (leverage).
- Commission and slippage for the exact market/feed and order size. This script defaults both to zero until you set them, so an untouched report omits those costs.
- Limit-order fill mode (requested price or a stricter one-tick-through setting, if available) and order execution delay. These choices change which orders fill and when. A stricter limit assumption is a stress case, not proof that a broker would fill you.
- Standard OHLC execution. The script requests standard OHLC for Heikin Ashi charts, but use regular candles while learning and keep the chart type in your notes.

TradingView's broker emulator lets users set commissions, slippage, limit-order execution assumptions, execution delay, and Heikin Ashi fill behavior. Use the same documented settings when comparing symbols, then repeat the simulation with plausible higher costs. [TradingView broker emulator guide](https://www.tradingview.com/support/solutions/43000786181-broker-emulator/)

For a reproducible run you can carry into another chat, copy [BACKTEST_RUN_TEMPLATE.md](BACKTEST_RUN_TEMPLATE.md) and record the exact source revision, symbol/feed, chart and signal timeframes, date range, inputs, Strategy Properties, report metrics, and any missing evidence. A List of Trades CSV is useful when available; do not guess at details that are not shown.

Its dashboard now adds a sample-context label: fewer than 100 closed trades is marked a small sample; 100 or more is still labeled simulation, not proof of edge. TradingView’s publishing guidance describes 100 or more as ideal for a report, not a universal statistical pass threshold. The Strategy Tester display labels the trade count and net P&L as simulated and repeats the assumptions reminder. Pine/Python timing and fill parity remains pending, so current Strategy Tester results are not evidence that the indicator's model matches the broker or the Python research. A report covers the current chart symbol/feed and chart timeframe at a time; it is not a pooled multi-market result. Compare instruments separately with the same documented assumptions. Read the trade count, net profit after costs, profit factor, and drawdown together. Win rate alone can be misleading: a high percentage of winning trades can still lose money if losses are larger than wins, while a lower win rate can be profitable only if average wins compensate for losses and costs. Also ask how much of the net result came from the best 1% or 5% of trades, what the result looks like when those trades are excluded, and how long the equity stayed below its prior high. A backtest can be positive while depending on a few rare winners and long stretches of drawdown. A small trade sample is inconclusive, even if every tested market ended green.

In this draft, **Passive Limit** is the C2a research default. The optional **5m Reclaim Confirm** Strategy Tester mode is experimental: it calculates the stop and target from the signal bar's close, while its market entry can fill at the next bar's open. A gap can therefore change the risk and target distances from the actual fill. Do not rely on results from that mode until its bracket is based on the actual simulated fill and the behavior is replay-checked.


## Evidence and limits

The C2a profile is a research baseline with a relatively low hit rate and a larger target: prior results were around 33–36% winners at 2.5R. That is a historical research snapshot, not a forecast. It can have multiple losses in a row and can lose money. Results depend on symbol, feed, costs, execution, and market conditions. The indicator panel therefore labels the evidence as historical simulation only; Pine/Python parity and live results are unverified. Detailed prior results and their scope are documented here and in the research report.

The Pine drafts now request the previous completed signal-timeframe values with a one-bar offset and lookahead_on, and stop if the chart timeframe is not lower than the signal timeframe. This follows TradingView's documented approach for stable higher-timeframe values, but the updated scripts have not been compiled or replay-checked. The Python parent-entry lab has also been changed to skip the arming bar; its saved metrics have not yet been regenerated. Treat Pine/Python timing, alerts, broker sizing, and forward performance as unverified. Do not rely on live alerts or fills until the scripts compile and the event/price behavior is checked. A “ready for beginners” claim also requires paper-forward comparison. The 5-minute zone-retest module is a separate research idea and is not part of this C2a engine.

For the project's current decisions, research sources, exact metrics, and next verification tasks, read [HANDOFF.md](HANDOFF.md) and [PROGRESS.md](PROGRESS.md).

## More learning

- TradingView: [The Technical Analysis Essentials with TradingView](https://www.youtube.com/watch?v=x9-2Nq8adek)
- The Art of Trading: [The only video about REPAINTING in Pine Script you need to see](https://www.youtube.com/watch?v=3c4SpLElJBQ)
- TradingView Pine docs: [Strategies](https://www.tradingview.com/pine-script-docs/concepts/strategies/), [Repainting](https://www.tradingview.com/pine-script-docs/concepts/repainting/), and [Alerts](https://www.tradingview.com/pine-script-docs/concepts/alerts/)
