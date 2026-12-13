from leap_utils import is_leap_year


def test_century_is_not_leap():
    assert is_leap_year(1900) is False


def test_400_year_is_leap():
    assert is_leap_year(2000) is True


def test_ordinary_leap_year():
    assert is_leap_year(2024) is True


def test_ordinary_year():
    assert is_leap_year(2025) is False
