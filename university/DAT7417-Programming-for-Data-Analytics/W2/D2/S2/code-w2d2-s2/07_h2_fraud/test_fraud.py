from fraud_utils import is_suspicious, risk_label


def test_1000_international_is_not_suspicious():
    assert is_suspicious(1000, True) is False


def test_just_over_1000_international_is_suspicious():
    assert is_suspicious(1000.01, True) is True


def test_5000_domestic_is_not_suspicious():
    assert is_suspicious(5000, False) is False


def test_just_over_5000_domestic_is_suspicious():
    assert is_suspicious(5000.01, False) is True


def test_labels():
    assert risk_label(6000, False) == "Review"
    assert risk_label(500, True) == "OK"
