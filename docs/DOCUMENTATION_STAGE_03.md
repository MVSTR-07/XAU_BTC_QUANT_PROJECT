# Stage 03 — First Matrix Breakout replica

## What I did

I created a small, transparent Python implementation of the written Matrix Breakout rules. It builds the 01:00-08:00 box, waits for the first breakout after the entry time, uses the opposite box edge as the stop, and exits on a stop or the last available bar before the session ends.

I added unit tests for a normal long breakout and for an ambiguous candle that touches both sides. Ambiguous candles are skipped because OHLC data cannot prove which side occurred first.

## Explicit limitations

This is not claimed to be an exact copy of the compiled `.ex5`. It currently uses mid-price OHLC data, a configurable spread approximation, UTC timestamps, one trade per session, and no lot-sizing or swap calculation. These assumptions will be replaced or validated through MT5 probe results.

## Why this is useful

The implementation gives us a deterministic baseline that can run cheaply on large datasets in Colab. We can now compare its trade decisions against short MT5 Strategy Tester observations before trusting any large historical result.

## Next stage

I will run the local unit tests, then prepare the data contract for MT5-exported bars/ticks and broker-specific cost fields.
