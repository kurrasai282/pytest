"""Unit tests for calculator operations."""

import pytest

from backend_toolkit.calculator import add, subtract


def test_add_positive_numbers():
    """Test addition of positive numbers."""
    assert add(10, 20) == 30


def test_add_negative_numbers():
    """Test addition of negative numbers."""
    assert add(-10, -20) == -30


def test_add_zero():
    """Test addition with zero."""
    assert add(10, 0) == 10


def test_subtract_positive_numbers():
    """Test subtraction of positive numbers."""
    assert subtract(30, 10) == 20


def test_subtract_negative_result():
    """Test subtraction resulting in a negative number."""
    assert subtract(10, 20) == -10


def test_subtract_zero():
    """Test subtraction with zero."""
    assert subtract(10, 0) == 10