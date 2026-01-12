import pytest
from src.calculator import add, divide

def test_add_two_numbers():
    result = add(2,3)
    assert result == 5


def test_add_negative_numbers():
    result = add(-2,-3)
    assert result == -5


def test_divide_two_numbers():
    result = divide(10,2)
    assert result == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10,0)