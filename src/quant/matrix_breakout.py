"""Transparent, bar-based Matrix Breakout replica.

This is a research replica of the written specification, not the internal code
of the compiled EA. Ambiguous bars are skipped by default rather than assigned
a favorable intrabar path.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import time

import pandas as pd


@dataclass(frozen=True)
class MatrixConfig:
    box_start: time = time(1, 0)
    entry_time: time = time(8, 0)
    exit_time: time = time(20, 0)
    risk_fraction: float = 0.01
    point: float = 0.001
    spread_price: float = 0.0
    spread_column: str = "spread"
    server_utc_offset_hours: int = 0
    both_sides: str = "skip"


@dataclass(frozen=True)
class Trade:
    session: pd.Timestamp
    side: str
    entry_time: pd.Timestamp
    exit_time: pd.Timestamp
    entry_price: float
    exit_price: float
    stop_price: float
    pnl_price: float
    exit_reason: str


def _required_columns(frame: pd.DataFrame) -> None:
    missing = {"timestamp", "high", "low", "close"} - set(frame.columns)
    if missing:
        raise ValueError(f"missing columns: {sorted(missing)}")


def simulate(frame: pd.DataFrame, config: MatrixConfig = MatrixConfig()) -> pd.DataFrame:
    """Simulate one trade per session using OHLC bars.

    ``timestamp`` is interpreted as the bar-open time and must be timezone-aware.
    The box uses ``box_start <= timestamp < entry_time``. Entry, stop, and exit
    prices are mid-price approximations until bid/ask data are supplied.
    """
    _required_columns(frame)
    if frame.empty:
        return pd.DataFrame(columns=list(Trade.__annotations__))
    if config.both_sides not in {"skip"}:
        raise ValueError("only both_sides='skip' is supported until tick probes define the path")

    data = frame.copy().sort_values("timestamp")
    data["timestamp"] = pd.to_datetime(data["timestamp"], utc=True)
    data["server_timestamp"] = data["timestamp"] + pd.to_timedelta(
        config.server_utc_offset_hours, unit="h"
    )
    data["session"] = data["server_timestamp"].dt.floor("D")
    rows: list[Trade] = []

    for session, day in data.groupby("session", sort=True):
        clock = day["server_timestamp"].dt.time
        box = day[(clock >= config.box_start) & (clock < config.entry_time)]
        after = day[clock >= config.entry_time]
        if box.empty or after.empty:
            continue
        box_high = float(box["high"].max())
        box_low = float(box["low"].min())
        entry_bars = after[clock.loc[after.index] < config.exit_time]
        position = None

        for idx, bar in entry_bars.iterrows():
            hit_buy = float(bar["high"]) >= box_high
            hit_sell = float(bar["low"]) <= box_low
            if hit_buy and hit_sell:
                continue
            if hit_buy:
                spread = config.spread_price
                if config.spread_column in bar and pd.notna(bar[config.spread_column]):
                    spread += float(bar[config.spread_column]) * config.point
                position = ("long", float(box_high + spread / 2), box_low)
            elif hit_sell:
                spread = config.spread_price
                if config.spread_column in bar and pd.notna(bar[config.spread_column]):
                    spread += float(bar[config.spread_column]) * config.point
                position = ("short", float(box_low - spread / 2), box_high)
            if position:
                entry_ts = bar["timestamp"]
                break

        if position is None:
            continue
        side, entry_price, stop_price = position
        later = after[after["timestamp"] >= entry_ts]
        exit_ts = later.iloc[-1]["timestamp"]
        exit_price = float(later.iloc[-1]["close"])
        reason = "time_exit"
        for _, bar in later.iterrows():
            if side == "long" and float(bar["low"]) <= stop_price:
                exit_ts, exit_price, reason = bar["timestamp"], stop_price, "stop"
                break
            if side == "short" and float(bar["high"]) >= stop_price:
                exit_ts, exit_price, reason = bar["timestamp"], stop_price, "stop"
                break
        if reason == "time_exit" and config.spread_column in later.iloc[-1]:
            spread = config.spread_price + float(later.iloc[-1][config.spread_column]) * config.point
            exit_price += -spread / 2 if side == "long" else spread / 2
        pnl = (exit_price - entry_price) if side == "long" else (entry_price - exit_price)
        rows.append(Trade(session, side, entry_ts, exit_ts, entry_price, exit_price, stop_price, pnl, reason))

    return pd.DataFrame([t.__dict__ for t in rows], columns=list(Trade.__annotations__))
