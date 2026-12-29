# Stage 06 — Broker-time and spread-aware Matrix baseline

## What I did

I updated the Matrix Breakout replica so that the broker server-time offset is explicit rather than silently assuming UTC. I also applied the MT5 `spread` field using the XAUUSDc point size when estimating entry and time-exit prices.

I ran a lightweight baseline on the local XAUUSDc M15 export under three explicit scenarios: UTC+0, UTC+2, and UTC+3. These are sensitivity checks, not final performance claims, because the exact broker tester/server-time convention has not yet been confirmed.

## Baseline results

The baseline output is recorded below and should be compared only after the server-time convention is verified. The result is expressed in price units rather than account currency because lot sizing, margin, swap, and exact stop execution are not yet finalized.

| Server offset | Trades | Win rate | Price-unit PnL | Profit factor | Stops | Time exits |
|---|---:|---:|---:|---:|---:|---:|
| UTC+0 | 1,061 | 44.39% | 2,951.410 | 1.3234 | 401 | 660 |
| UTC+2 | 1,064 | 43.70% | 3,186.765 | 1.3689 | 439 | 625 |
| UTC+3 | 1,064 | 41.35% | 2,170.725 | 1.2403 | 478 | 586 |

These numbers are diagnostic only. They are not account returns and are not evidence that the compiled EA or the strategy is profitable.

## Important limitations

- M15 bars cannot always determine which side broke first inside a candle.
- The implementation skips candles that touch both breakout sides.
- The broker's DST/server-time rule is not yet confirmed.
- This pass has no trailing stop.
- This pass is not an exact `.ex5` match.
- No parameters were optimized.

## Next stage

I will compare the baseline's session boundaries and trades with a short, safe MT5 Strategy Tester report, then freeze the broker-time convention before running a larger Colab backtest.
