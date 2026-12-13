from retail_utils import final_order_total


def test_discount_over_100():
    assert final_order_total(120) == 129.60


def test_delivery_under_50():
    assert final_order_total(30) == 42.00


def test_middle_band_unchanged():
    assert final_order_total(75) == 90.00


def test_exactly_100_gets_no_discount():
    assert final_order_total(100) == 120.00


def test_custom_vat_rate():
    assert final_order_total(75, 0.0) == 75.00
