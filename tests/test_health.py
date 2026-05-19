import pytest
from src.health_app.health import Health


def test_health_creation():
    h = Health("Ali", 70, 1.75)
    assert h.name == "Ali"


def test_invalid_inputs():
    with pytest.raises(ValueError):
        Health("", 70, 1.75)

    with pytest.raises(ValueError):
        Health("Ali", -1, 1.75)

    with pytest.raises(ValueError):
        Health("Ali", 70, 0)


def test_bmi_calculation():
    h = Health("Ali", 70, 1.75)
    assert round(h.bmi, 2) == round(70 / (1.75 ** 2), 2)


def test_categories():
    assert Health("A", 50, 1.8).get_category() == "Underweight"
    assert Health("A", 70, 1.75).get_category() == "Normal"
    assert Health("A", 85, 1.75).get_category() == "Overweight"
    assert Health("A", 110, 1.75).get_category() == "Obese"


def test_ideal_weight():
    h = Health("Ali", 70, 1.75)
    assert h.get_ideal_weight() == round(22 * (1.75 ** 2), 1)
