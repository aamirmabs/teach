from exam_utils import get_grade


def test_distinction_boundary():
    assert get_grade(70) == "Distinction"


def test_merit_boundary():
    assert get_grade(60) == "Merit"


def test_pass_boundary():
    assert get_grade(50) == "Pass"


def test_fail_just_below_pass():
    assert get_grade(49) == "Fail"


def test_typical_scores():
    assert get_grade(72) == "Distinction"
    assert get_grade(65) == "Merit"
