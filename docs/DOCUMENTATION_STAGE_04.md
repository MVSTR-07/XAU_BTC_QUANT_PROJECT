# Stage 04 — Read-only MT5 data export

## What I did

I installed the MetaTrader5 Python package inside the project-local `.venv` and connected to the already-running terminal using read-only calls.

I confirmed that the terminal currently has one open position on `XAUUSDc`. I did not send an order, modify the position, attach or remove an EA, change an input, or alter the terminal configuration.

I searched the broker's available symbols for XAU, gold, BTC, Bitcoin, crypto, coin, and XBT. The terminal exposes `XAUUSDc` but no BTC-related symbol.

I exported the maximum practical bar history available through the terminal in two timeframes:

- `XAUUSDc` M5: 100,000 bars from 2025-07-31 to 2026-12-29.
- `XAUUSDc` M15: 100,000 bars from 2022-10-03 to 2026-12-29.

The raw CSV files are compressed and ignored by Git. They will not be uploaded to the public repository.

## What this gives us

The M15 export is enough to begin an inexpensive first-pass Matrix Breakout study. The M5 export gives a more detailed view for breakout timing and ambiguous candles. Broker-specific spread and symbol metadata were captured locally for cost modeling.

## Limitation

This is not tick history, and it is not BTC data. We will use the M15/M5 bars for the initial research pass, then use a short tick window only when we need to resolve intrabar order sequencing or calibrate slippage.

## Next stage

I will adapt the Python replica to this MT5 bar schema, add broker-aware spread and lot-sizing inputs, and run a lightweight sanity check before any large Colab backtest.
