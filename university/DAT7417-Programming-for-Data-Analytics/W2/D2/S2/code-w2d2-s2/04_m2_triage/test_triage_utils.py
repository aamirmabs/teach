from triage_utils import classify_triage


def test_urgent_temperature_boundary():
    assert classify_triage(39.0, 1) == "Urgent"


def test_urgent_pain_boundary():
    assert classify_triage(36.8, 8) == "Urgent"


def test_standard_temperature_boundary():
    assert classify_triage(37.5, 1) == "Standard"


def test_standard_pain_boundary():
    assert classify_triage(36.8, 5) == "Standard"


def test_low_priority():
    assert classify_triage(37.4, 4) == "Low Priority"
