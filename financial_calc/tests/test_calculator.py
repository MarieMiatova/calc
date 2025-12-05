import pytest
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax



def test_simple():
    assert calculate_simple_interest(1000, 10, 2) == 200.0
    assert calculate_simple_interest(5000, 5, 4) == 1000.0
    assert calculate_simple_interest(0, 10, 5) == 0.0
    assert calculate_simple_interest(1000, 0, 10) == 0.0

    with pytest.raises(ValueError, match="неотрицательными"):
        calculate_simple_interest(-1000, 10, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(1000, -5, 2)
        calculate_simple_interest(1000, 5, -1)



def test_compound():
    assert abs(calculate_compound_interest(1000, 100, 1) - 2000) < 1e-6
    assert abs(calculate_compound_interest(1000, 20, 5, n=12) - 2695.97013933) < 1e-6
    assert calculate_compound_interest(1000, 0, 10) == 1000.0
    assert calculate_compound_interest(0, 20, 5) == 0.0

    
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=0)
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, n=3.14)
    with pytest.raises(ValueError):
        calculate_compound_interest(-1000, 5, 2)



def test_tax():
    assert calculate_tax(50_000, 13) == 6500.0
    assert calculate_tax(100_000, 20) == 20_000.0
    assert calculate_tax(10_000, 0) == 0.0
    assert calculate_tax(0, 20) == 0.0

    with pytest.raises(ValueError, match="от 0 до 100"):
        calculate_tax(1000, 101)
    with pytest.raises(ValueError, match="от 0 до 100"):
        calculate_tax(1000, -5)
    with pytest.raises(ValueError, match="неотрицательной"):
        calculate_tax(-5000, 20)