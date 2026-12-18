# QSS FVG C2a — Start Here

QSS is a chart study for learning and research. On the intended 5-minute chart, it looks for a confirmed 1-hour price-gap setup and shows what the model is waiting for. It does not place orders or promise profit.

## First session

1. In the symbol search, choose the exact source of prices (the **feed**) for your market. For example, `OANDA:XAUUSD` means XAUUSD prices from OANDA. Different sources can show different prices.
2. Set the chart to **5-minute regular candles**. Each candle summarizes five minutes.
3. Add `qss_fvg.pine` and leave its default settings unchanged. `qss_fvg_strategy.pine` is listed as **QSS FVG C2a Strategy Tester [Simulation Only]**; it does not send broker orders.
4. Read the dashboard. **No active setup** is normal. **Long/Short setup waiting** means the model is waiting for another condition.
5. Practice a complete example in [Bar Replay](QSS_REFERENCE.md#practice-one-setup-in-bar-replay-no-orders) before creating alerts. Do not place orders during this practice.

## What the dashboard states mean

- **No active setup:** Nothing is waiting; this is not a buy or sell instruction.
- **Setup waiting:** The checks passed, but the modeled entry condition has not happened.
- **Modeled fill:** The indicator's chart-price rules counted a possible entry. This is not a broker fill.
- **Stop or target:** The model detected an exit level; a real order can differ.
- **Next condition checks:** These describe the latest completed signal-timeframe candle, not a forecast. For each direction, **pass** means the gap meets the configured minimum; **below min** means a gap exists but is too small; **no gap** means that candle pattern did not form. The green/red check says whether the middle candle had the required direction. RVOL says whether volume passes, is below the minimum, is off, or unavailable. All enabled checks must pass before a setup can arm. A volume warning may be the headline status while the next-condition row still shows the other checks.

```mermaid
flowchart LR
    A[No active setup] -->|confirmed setup checks pass| B[Setup waiting]
    B -->|entry condition happens| C[Modeled fill<br/>not a broker order]
    B -->|cancelled or expired first| A
    C -->|stop or main target reached| D[Model ended]
    D -->|next scan| A
```

## Limits to know before using results

- Alerts are notifications only; they do not place or manage orders.
- The Strategy Tester is a historical simulation. Commission and slippage default to zero until set in TradingView's Strategy Properties.
- The on-chart size is an estimate, not a maximum-loss guarantee. Broker contract settings, costs, and gaps can change actual loss.
- Current Pine/Python parity and live results are unverified. Treat QSS as a research/learning draft.

## Know which practice mode you are using

These TradingView modes serve different purposes. For this first session, use the QSS chart and no-order Bar Replay only.

| Mode | What it shows | What it does not prove |
| --- | --- | --- |
| QSS indicator | The chart model's setup, waiting state, modeled fill, and exit levels. | That an order was sent or filled by a broker. |
| Strategy Tester | Historical results from a Pine strategy and TradingView's broker emulator. | That the indicator matches every strategy fill, or that results will repeat live. QSS parity is still unverified. |
| Bar Replay (this guide) | Historical candles revealed step by step so you can learn to read the QSS states. | Live alerts or order fills. Keep this walkthrough order-free. |
| Replay Trading | A separate TradingView mode for manually simulating orders on historical data. | Live-market performance; the session results are separate and are not retained as Paper Trading history. |
| Paper Trading | Manually placed simulated orders using live market data. | A QSS order: QSS alerts do not place paper orders, and simulated fills do not prove live broker execution. |
| Broker account | Real orders and account activity. | Nothing in QSS confirms or guarantees broker acceptance, fill, or loss limits. |

**Replay caution:** While the chart is in ordinary Bar Replay, orders placed through Paper Trading or a connected broker still execute using real-time data, not the historical replay candles. Do not use the order panel during this guide's replay exercise. TradingView documents [Bar Replay behavior](https://www.tradingview.com/support/solutions/43000474024-how-do-i-turn-bar-replay-on/), [Replay Trading](https://www.tradingview.com/support/solutions/43000691889-learn-to-trade-on-historical-data/), and [Paper Trading](https://www.tradingview.com/support/solutions/43000516466-paper-trading-main-functionality/) as separate features.

## Full guide and project notes

- [Chart basics and first-use states](QSS_REFERENCE.md#if-this-is-your-first-time-looking-at-a-chart)
- [Set up the chart](QSS_REFERENCE.md#first-chart-setup)
- [Replay one setup](QSS_REFERENCE.md#practice-one-setup-in-bar-replay-no-orders)
- [Read the complete dashboard guide](QSS_REFERENCE.md#read-the-dashboard)
- [Terms and risk-size estimate](QSS_REFERENCE.md#key-terms), [risk sizing details](QSS_REFERENCE.md#risk-size-estimate)
- [Alerts and Strategy Tester assumptions](QSS_REFERENCE.md#alerts), [Strategy Tester settings](QSS_REFERENCE.md#strategy-tester-settings)
- [Evidence and limitations](QSS_REFERENCE.md#evidence-and-limits)
- [Record a reproducible run](BACKTEST_RUN_TEMPLATE.md)
- [Project handoff and current next steps](HANDOFF.md), [progress log](PROGRESS.md)
