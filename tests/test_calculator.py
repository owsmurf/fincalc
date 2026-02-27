import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

def test_simple_basic():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(5000, 10, 3) == 1500.0

def test_simple_zero():
    assert calculate_simple_interest(0, 5, 2) == 0.0

def test_simple_negative():
    with pytest.raises(ValueError):
        calculate_simple_interest(-1000, 5, 2)

def test_compound_basic():
    assert calculate_compound_interest(1000, 10, 1) == pytest.approx(1100.0)
    assert calculate_compound_interest(1000, 10, 2, n=2) == pytest.approx(1215.50625, rel=1e-4)

def test_compound_zero():
    assert calculate_compound_interest(0, 10, 2) == 0.0

def test_compound_negative():
    with pytest.raises(ValueError):
        calculate_compound_interest(-1000, 10, 2)

def test_tax_basic():
    assert calculate_tax(1000, 20) == 200.0
    assert calculate_tax(5000, 13) == 650.0

def test_tax_zero():
    assert calculate_tax(0, 20) == 0.0

def test_tax_invalid_rate():
    with pytest.raises(ValueError):
        calculate_tax(1000, -5)
    with pytest.raises(ValueError):
        calculate_tax(1000, 101)