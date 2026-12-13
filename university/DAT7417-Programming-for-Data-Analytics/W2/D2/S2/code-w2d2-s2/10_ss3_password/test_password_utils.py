from password_utils import is_strong_password


def test_too_short():
    assert is_strong_password("abc123") is False


def test_no_digit():
    assert is_strong_password("abcdefghij") is False


def test_strong():
    assert is_strong_password("abcdefg1") is True


def test_exactly_eight_with_digit_at_start():
    assert is_strong_password("1abcdefg") is True
