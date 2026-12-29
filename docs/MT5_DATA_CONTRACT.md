# MT5 data contract

I export historical bars from the connected MetaTrader 5 terminal using read-only Python calls. Raw exports are stored under `data/raw/mt5/`, ignored by Git, and must not be committed to the public repository.

## Bar fields

- `time` — UTC bar-open timestamp
- `open`, `high`, `low`, `close` — broker bar prices
- `tick_volume` — terminal tick volume
- `spread` — broker-reported spread field where available
- `real_volume` — broker-reported real volume where available

## Current broker availability

The connected terminal exposes `XAUUSDc` (`Gold Spot (Cent)`). No symbol containing BTC, Bitcoin, crypto, coin, or XBT was found, so BTC data must come from another connected broker/data source later.

The terminal supplied:

- `XAUUSDc` M5: 100,000 bars, from 2025-07-31 13:55 UTC to 2026-12-29 14:20 UTC.
- `XAUUSDc` M15: 100,000 bars, from 2022-10-03 16:30 UTC to 2026-12-29 14:15 UTC.

The M15 history is long enough for an initial Matrix Breakout research pass. M5 is shorter and will be used for more precise breakout and ambiguity checks.

## Safety

The exporter contains no order-send or position-modification calls. It does not attach an EA, change inputs, select symbols, or modify the live position.
