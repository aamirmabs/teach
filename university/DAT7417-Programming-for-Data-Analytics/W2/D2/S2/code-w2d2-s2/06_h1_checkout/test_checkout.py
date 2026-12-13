from checkout_app import apply_discount, delivery_fee, add_vat, final_total


def test_discount_over_100():
    assert apply_discount(120) == 108.0


def test_no_discount_at_100():
    assert apply_discount(100) == 100


def test_delivery_fee_under_50():
    assert delivery_fee(30) == 5.0
    assert delivery_fee(50) == 0.0


def test_add_vat():
    assert add_vat(100) == 120.0


def test_final_total_wires_it_together():
    assert final_total(30) == 42.0
    assert final_total(120) == 129.6
