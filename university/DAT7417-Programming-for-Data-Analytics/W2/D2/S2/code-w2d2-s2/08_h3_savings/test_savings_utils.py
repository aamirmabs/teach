from savings_utils import years_to_target


def test_four_years():
    assert years_to_target(1000, 5, 1200) == 4


def test_already_at_target():
    assert years_to_target(1000, 5, 1000) == 0


def test_never_reaches_target():
    assert years_to_target(1000, 0, 2000) == -1


def test_max_years_limit():
    assert years_to_target(100, 50, 1000, max_years=3) == -1
