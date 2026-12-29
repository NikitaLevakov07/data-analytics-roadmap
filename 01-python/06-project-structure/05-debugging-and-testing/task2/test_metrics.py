from metrics import revenue, profit, conversion


def test_revenue():
    assert revenue(2000, 5) == 10000
    assert revenue(1500, 0) == 0


def test_profit():
    assert profit(15000, 10000) == 5000
    assert profit(5000, 8000) == -3000


def test_conversion():
    assert conversion(200, 30) == 15
    assert conversion(500, 0) == 0
