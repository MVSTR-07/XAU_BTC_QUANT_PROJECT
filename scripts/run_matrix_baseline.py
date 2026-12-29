"""Run a lightweight, explicitly provisional Matrix Breakout baseline."""

from pathlib import Path

import pandas as pd

from quant.matrix_breakout import MatrixConfig, simulate


DATA = Path("data/raw/mt5/XAUUSDc_M15_terminal_history.csv.gz")


def summarize(trades: pd.DataFrame) -> dict:
    if trades.empty:
        return {"trades": 0, "pnl_price": 0.0}
    wins = trades[trades.pnl_price > 0].pnl_price
    losses = trades[trades.pnl_price < 0].pnl_price
    return {
        "trades": int(len(trades)),
        "wins": int((trades.pnl_price > 0).sum()),
        "win_rate": round(float((trades.pnl_price > 0).mean()), 4),
        "pnl_price": round(float(trades.pnl_price.sum()), 4),
        "profit_factor_price": round(float(wins.sum() / abs(losses.sum())), 4)
        if not losses.empty
        else None,
        "stops": int((trades.exit_reason == "stop").sum()),
        "time_exits": int((trades.exit_reason == "time_exit").sum()),
    }


def main() -> None:
    frame = pd.read_csv(DATA)
    frame = frame.rename(columns={"time": "timestamp"})
    results = {}
    for offset in (0, 2, 3):
        config = MatrixConfig(point=0.01, server_utc_offset_hours=offset)
        trades = simulate(frame, config)
        results[f"UTC{offset:+d}"] = summarize(trades)
    for name, result in results.items():
        print(name, result)


if __name__ == "__main__":
    main()
