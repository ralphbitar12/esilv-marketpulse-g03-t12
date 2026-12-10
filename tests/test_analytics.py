import pytest

from analytics import (
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def make_prices(closes):
    return [
        {"date": f"2026-09-{i + 1:02d}", "ticker": "AAPL", "close": str(close)}
        for i, close in enumerate(closes)
    ]


def test_calculate_relative_performance_nominal():
    assert calculate_relative_performance(6.48, 2.15) == pytest.approx(4.33)


def test_calculate_period_return_known_value():
    assert calculate_period_return(make_prices([250.0, 266.20])) == pytest.approx(6.48)


def test_calculate_base_100_single_observation():
    assert calculate_base_100(make_prices([250.0])) == [
        {"date": "2026-09-01", "ticker": "AAPL", "value": 100.0}
    ]


def test_calculate_period_return_empty_series_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])
