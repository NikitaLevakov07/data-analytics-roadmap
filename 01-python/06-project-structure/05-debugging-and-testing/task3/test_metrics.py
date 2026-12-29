import pytest

from metrics import average, conversion, profit


@pytest.mark.parametrize(
    "data, expected",
    [
        ([100, 200, 300], 200),
        ([500], 500),
        ([-100, 100], 0),
        ([0, 0, 0], 0),
    ],
)
def test_average(data, expected):
    assert average(data) == expected


@pytest.mark.parametrize(
    "revenue, costs, expected",
    [
        (10000, 3000, 7000),
        (5000, 8000, -3000),
        (5000, 5000, 0),
    ],
)
def test_profit(revenue, costs, expected):
    assert profit(revenue, costs) == expected


def test_empty_data():
    with pytest.raises(ValueError):
        average([])


def test_null_visitors():
    with pytest.raises(ValueError):
        conversion(0, 10)


def test_negative_visitors():
    with pytest.raises(ValueError):
        conversion(-100, 10)


def test_float_conversion():
    assert conversion(3, 1) == pytest.approx(33.333333333333336)
