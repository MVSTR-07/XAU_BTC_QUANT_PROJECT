"""Read-only MT5 inventory and historical-bar export.

This script deliberately contains no order, position-modification, or EA-control
calls. It reads symbol metadata, counts current positions, and exports bars.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import MetaTrader5 as mt5
import pandas as pd


SYMBOLS = ["XAUUSDc", "BTCUSD", "BTCUSDc", "BTCUSDT"]
TIMEFRAMES = [(mt5.TIMEFRAME_M5, "M5"), (mt5.TIMEFRAME_M15, "M15")]
CHUNK_SIZE = 75_000


def export() -> None:
    if not mt5.initialize():
        raise RuntimeError(f"MT5 initialize failed: {mt5.last_error()}")
    try:
        available = {s.name: s for s in (mt5.symbols_get() or ())}
        selected = [name for name in SYMBOLS if name in available]
        out_dir = Path("data/raw/mt5")
        out_dir.mkdir(parents=True, exist_ok=True)
        results = {}
        for symbol in selected:
            for timeframe, name in TIMEFRAMES:
                chunks = []
                for start in (0, CHUNK_SIZE):
                    rates = mt5.copy_rates_from_pos(symbol, timeframe, start, CHUNK_SIZE)
                    if rates is None:
                        break
                    chunks.append(pd.DataFrame(rates))
                    if len(rates) < CHUNK_SIZE:
                        break
                if not chunks:
                    continue
                frame = pd.concat(chunks, ignore_index=True).drop_duplicates("time")
                frame = frame.sort_values("time")
                frame["time"] = pd.to_datetime(frame["time"], unit="s", utc=True)
                path = out_dir / f"{symbol}_{name}_terminal_history.csv.gz"
                frame.to_csv(path, index=False, compression="gzip")
                results[f"{symbol}_{name}"] = {
                    "rows": len(frame),
                    "first": str(frame["time"].iloc[0]),
                    "last": str(frame["time"].iloc[-1]),
                    "path": str(path),
                }
        positions = mt5.positions_get()
        manifest = {
            "source": "MetaTrader 5 terminal",
            "read_only": True,
            "exported_at": datetime.now(timezone.utc).isoformat(),
            "available_requested_symbols": selected,
            "missing_requested_symbols": [name for name in SYMBOLS if name not in available],
            "current_position_count": 0 if positions is None else len(positions),
            "results": results,
        }
        Path("reports").mkdir(exist_ok=True)
        Path("reports/mt5_export_manifest.json").write_text(
            json.dumps(manifest, indent=2), encoding="utf-8"
        )
    finally:
        mt5.shutdown()


if __name__ == "__main__":
    export()
