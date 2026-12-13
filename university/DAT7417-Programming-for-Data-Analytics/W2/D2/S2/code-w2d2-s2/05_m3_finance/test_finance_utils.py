from finance_utils import calc_margin


def test_normal_case():
    assert calc_margin(2500, 1249.5) == (1250.5, 50.0)


def test_break_even():
    assert calc_margin(1000, 1000) == (0, 0.0)


def test_loss():
    assert calc_margin(200, 250) == (-50, -25.0)


def test_zero_revenue_does_not_crash():
    assert calc_margin(0, 100) == (-100, 0.0)
