# Stage 01 — Research PDF review

## What I reviewed

I reviewed the Matrix Breakout specification, the DSI10 study, the academic opening-range breakout paper by Holmberg, Lonnbark, and Lundstrom, the intraday FX seasonality paper by Ito and Hashimoto, and the 2024 ORB study by Zarattini, Barbon, and Aziz.

## My overall conclusion

I do not yet have evidence that either EA will perform on XAUUSD or BTC. I do have a coherent research direction: breakout and momentum signals may be more useful when they are conditional on volatility, liquidity, and active market-session conditions.

The documents support hypotheses. They do not, by themselves, establish a tradable edge for our instruments, broker, spread, execution model, or current market regime.

## Matrix Breakout

The Matrix Breakout hypothesis is clear and testable. It builds a quiet-hours box from server time 01:00-08:00, places buy and sell stops at 08:00, puts the stop at the opposite edge, closes at 20:00, and risks 1% of balance. It deliberately uses no take-profit and no trailing stop.

The supplied report shows a USDJPY backtest with 1,726 trades, profit factor 1.23, 46.3% win rate, and 15.9% balance drawdown. Its random-entry comparison is useful because it keeps the same days, stops, exits, and risk while randomizing direction and entry timing. However, it is still a strategy-specific randomization rather than a complete null model, and the report does not provide a clean train/test split.

My view is that Matrix Breakout is the strongest candidate for a direct replication study. Its logic is simple enough to reproduce exactly, and its claimed edge can be tested without a large model. The key risks are broker-server time, daylight-saving handling, symbol-specific volatility, spread/slippage at stop entry, and the possibility that the result is specific to USDJPY and the tested period.

## DSI10 study

The DSI10 document is unusually honest about its weaknesses. It reports a two-state HMM with GJR-GARCH volatility, an 80% signal threshold, a three-hour hold, spread-aware entry and exit waits, a 2.75 ATR stop, and position sizing up to 6% risk per trade.

The headline result is +267.2% over 68 days after reported costs, but the same document reports 27.6% maximum drawdown, a -6.7% worst trade, a seven-trade losing run, no margin check, and no daily or drawdown halt. The lower-risk 1% version returned +28.2% over the same sample. The new-data segment returned +44.4% over 26.5 days, but the report says a random run matched it in about 5% of tests and that the stop was still selected using that data.

My view is that DSI10 is a useful model-risk case study, not evidence for XAUUSD or BTC. DSI10 is a synthetic Deriv instrument with its own regime process, spread, contract, and trading behavior. The most valuable part is the research discipline: explicit costs, random-signal tests, period breakdowns, and a recommendation to forward-test unchanged at 1% risk.

## Holmberg, Lonnbark, and Lundstrom

This paper provides academic support for a volatility-based opening-range breakout hypothesis on U.S. crude oil futures. It uses a threshold derived from the distribution of daily returns and a bootstrap procedure to test whether post-breakout returns differ from a fair-game benchmark.

The important limitation is that the full-sample result is not stable across subperiods. The paper says the most recent and more volatile period drives much of the profitability. It also assumes perfect threshold fills and zero bid-ask spread and commission, and daily OHLC data cannot reconstruct the exact intraday path. It does not test trailing stops.

My view is that this paper supports testing breakout edges conditional on volatility, but it does not justify copying the reported returns into an EA.

## Ito and Hashimoto

This paper studies 1999-2001 EBS data for USDJPY and EURUSD. It finds strong intraday seasonality: activity is high around market opens and regional overlaps, activity falls during quieter periods, and spreads are generally narrower when activity is higher. It also finds that New York does not show the same end-of-day activity rise as equity markets.

My view is that this is useful background for Matrix's time-window logic and for execution-cost modeling. It does not show that price direction is predictable, and the old interbank sample is not a substitute for current broker-level XAUUSD or BTC data.

## Zarattini, Barbon, and Aziz

This paper studies opening-range breakouts across more than 7,000 U.S. stocks from 2016-2023. The base ORB is weak in aggregate, while filtering for high relative opening volume and trading only the top 20 stocks in play produces much stronger reported results. Their implementation uses direction from the first five-minute candle, a 10% daily ATR stop, end-of-day exit, 1% risk, and a 4x leverage cap.

My view is that the important result is the conditioning variable, not the headline return. Breakout performance appears strongly dependent on abnormal activity and selection. That idea may translate into volatility/session filters for XAUUSD and BTC, but stock relative volume, news catalysts, and U.S. equity market hours cannot be transferred directly to 24-hour CFDs or crypto.

## What I believe now

1. Matrix Breakout should be replicated first because it is simple, explicit, and closest to a directly testable EA rule set.
2. DSI10 should be treated as a separate model-risk study and not mixed into the XAUUSD/BTC evidence base.
3. The strongest cross-document hypothesis is conditional breakout momentum during active, high-volatility periods.
4. Trailing stops must be compared against the original no-trailing exit, with identical entries and costs. They should not be introduced as an automatic improvement.
5. Every claimed edge must be tested with broker-specific data, realistic bid/ask execution, slippage, time-zone rules, and a clean untouched test period.

## Next stage

I will document the exact results schema and acceptance rules, then reverse-engineer the available EA artifacts and compare their actual behavior with the written hypotheses.
