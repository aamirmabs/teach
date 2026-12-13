from fx_utils import gbp_to_eur


def test_default_rate():
    assert gbp_to_eur(100) == 117.00


def test_custom_rate():
    assert gbp_to_eur(50, 1.20) == 60.00


def test_zero_amount():
    assert gbp_to_eur(0) == 0.0


def test_rounds_to_two_places():
    assert gbp_to_eur(19.99) == 23.39
