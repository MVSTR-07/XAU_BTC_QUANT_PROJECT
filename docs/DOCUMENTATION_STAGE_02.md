# Stage 02 — EA artifact inventory and black-box test preparation

## What I did

I inspected the canonical workspace and the external research folder. The workspace contains the project documentation from Stages 00 and 01, but no trading code or market data yet.

The external folder contains two compiled MetaTrader 5 EA files:

- `MatrixBreakout.ex5`
- `DSI10_HMM_EA.ex5`

I found no `.mq5` source files in that folder. I will therefore treat both `.ex5` files as black-box artifacts. I will not attempt to alter, decompile, or reverse-engineer them through unsafe means.

## What this means

I cannot claim to know the exact internal code. I can create a rules-based replica from the written specification and validate its observable behavior against short MT5 Strategy Tester runs.

For Matrix Breakout, the written specification is sufficiently explicit to create a first replica. For DSI10, I need the actual EA input values and a documented data/execution setup before attempting replication.

## Probe plan for Matrix Breakout

I will use the shortest possible test windows to answer one question at a time:

1. Which clock and daylight-saving convention defines the box and exit?
2. Which candles are included in the 01:00-08:00 box?
3. Are both pending orders placed at the exact box edges?
4. Is the stop exactly at the opposite edge, and is it adjusted for spread?
5. What happens when both sides are touched in one candle?
6. Is the unused pending order cancelled immediately after a fill?
7. Is the exit executed at 20:00 server time, and what happens to pending orders?
8. How are lot size, tick value, minimum volume, and rounding handled?
9. Does the EA use a trailing stop or any hidden management rule?

## Guardrails

I will not attach, remove, or modify the EA on the live account. Any MT5 validation must use the Strategy Tester, a demo account, or exported tester reports. Live-terminal inspection, if needed later, will be read-only and limited to account/symbol metadata and historical records.

## Next stage

I will create the Python replica from the Matrix Breakout written rules and a small synthetic test suite. After that, we will compare its expected trades with a minimal set of MT5 tester observations.
