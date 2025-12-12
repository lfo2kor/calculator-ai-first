"""Tests for calculator.py"""

import pytest
from calculator import calculate


def test_add():
    """Test addition operation."""
    assert calculate("add", 5, 3) == 8
    assert calculate("add", -1, 1) == 0
    assert calculate("add", 0, 0) == 0


def test_subtract():
    """Test subtraction operation."""
    assert calculate("subtract", 10, 3) == 7
    assert calculate("subtract", 5, 5) == 0
    assert calculate("subtract", 0, 5) == -5


def test_multiply():
    """Test multiplication operation."""
    assert calculate("multiply", 4, 3) == 12
    assert calculate("multiply", -2, 3) == -6
    assert calculate("multiply", 0, 100) == 0


def test_divide():
    """Test division operation."""
    assert calculate("divide", 10, 2) == 5
    assert calculate("divide", 9, 3) == 3
    assert calculate("divide", -6, 2) == -3


def test_divide_by_zero():
    """Test that division by zero raises ValueError."""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        calculate("divide", 10, 0)


def test_invalid_operation():
    """Test that invalid operation raises ValueError."""
    with pytest.raises(ValueError, match="Unknown operation"):
        calculate("power", 2, 3)
