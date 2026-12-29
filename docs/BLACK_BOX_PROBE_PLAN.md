# Black-box probe plan

I am using the compiled EA as an observable reference, not as source code. Each probe should be short, isolated, and designed to distinguish between two plausible rule interpretations.

## Required MT5 evidence per probe

- Tester symbol and broker
- Timeframe and modeling mode
- Date range
- Spread setting
- Initial balance and leverage
- All EA inputs
- Trade list with open time, close time, direction, volume, price, stop, swap, commission, and profit
- Tester journal entries relevant to order placement or rejection

## Evidence labels

- `Observed`: directly visible in a tester trade or journal.
- `Inferred`: the simplest rule consistent with observed behavior.
- `Unresolved`: multiple rules remain possible.
- `Validated`: Python and MT5 agree on the same probe cases.

No large historical replica run should be treated as validated until the relevant rule is supported by probe evidence.
