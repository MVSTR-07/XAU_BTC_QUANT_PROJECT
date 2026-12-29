import pandas as pd

from quant.matrix_breakout import simulate


def bars():
    timestamps = pd.date_range("2026-01-05 01:00", "2026-01-05 20:00", freq="1h", tz="UTC")
    rows = []
    for ts in timestamps:
        if ts.hour < 8:
            rows.append((ts, 101.0, 99.0, 100.0))
        elif ts.hour == 9:
            rows.append((ts, 103.0, 100.0, 102.0))
        else:
            rows.append((ts, 102.0, 101.0, 101.5))
    return pd.DataFrame(rows, columns=["timestamp", "high", "low", "close"])


def test_matrix_breakout_long_and_time_exit():
    result = simulate(bars())
    assert len(result) == 1
    assert result.iloc[0].side == "long"
    assert result.iloc[0].entry_price == 101.0
    assert result.iloc[0].exit_reason == "time_exit"


def test_ambiguous_bar_is_not_assigned_a_favorable_path():
    data = bars()
    data.loc[data["timestamp"].dt.hour == 9, ["high", "low"]] = [103.0, 99.0]
    assert simulate(data).empty


def test_server_offset_changes_session_clock():
    result = simulate(bars(), config=__import__("quant.matrix_breakout", fromlist=["MatrixConfig"]).MatrixConfig(server_utc_offset_hours=2))
    assert len(result) == 1
