# Stage 05 — XAUUSDc data-quality audit

## What I did

I audited the locally exported `XAUUSDc` M15 bars before running any Matrix Breakout result. The audit checked timestamp uniqueness, OHLC consistency, null values, gaps, tick volume, and the broker-reported spread field.

## Findings

- Rows: 100,000
- Range: 2022-10-03 16:30 UTC to 2026-12-29 14:15 UTC
- Duplicate timestamps: 0
- Invalid OHLC rows: 0
- Rows containing nulls: 0
- Gaps greater than 15 minutes: 1,095
- Gaps greater than one day: 224
- Largest gap: 4,710 minutes
- Mean reported spread: 27.61 broker points
- Median reported spread: 28 broker points
- Maximum reported spread: 69 broker points
- Zero tick-volume rows: 1

## Interpretation

The exported bars are structurally clean. The gaps are expected to include weekends, scheduled market closures, and broker session breaks, but I will not assume that without checking the broker session calendar. The backtester must avoid opening a session box across a market closure and must not treat a large time gap as continuous price movement.

The reported spread field is broker points, not necessarily the same unit as the Matrix Breakout PDF's USDJPY pip examples. I will convert it using the symbol's point size and preserve the original field in the data contract.

## What I have not done

I have not calculated strategy returns, optimized parameters, or inferred a broker timezone. I have not touched the live position.

## Next stage

I will add explicit broker timezone/session handling and broker-point cost conversion to the Python replica, then run a baseline Matrix Breakout pass without trailing stops or parameter optimization.
