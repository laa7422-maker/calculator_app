"""
tests/test_operations.py

Unit tests for the four arithmetic functions in app.operations.
Each function is tested with positive, negative, and edge-case inputs.
"""

import pytest
from app.operations import addition, subtraction, multiplication, division


# --- Addition Tests ---

def test_addition_two_positives():
    assert addition(3, 5) == 8

def test_addition_with_zero():
    assert addition(0, 0) == 0

def test_addition_negative_and_positive():
    assert addition(-1, 1) == 0

def test_addition_two_negatives():
    assert addition(-2, -3) == -5

def test_addition_floats():
    assert addition(1.5, 2.5) == pytest.approx(4.0)


# --- Subtraction Tests ---

def test_subtraction_basic():
    assert subtraction(5, 3) == 2

def test_subtraction_zero():
    assert subtraction(0, 0) == 0

def test_subtraction_result_negative():
    assert subtraction(3, 5) == -2

def test_subtraction_two_negatives():
    assert subtraction(-5, -3) == -2

def test_subtraction_floats():
    assert subtraction(10.0, 4.5) == pytest.approx(5.5)


# --- Multiplication Tests ---

def test_multiplication_two_positives():
    assert multiplication(2, 3) == 6

def test_multiplication_by_zero():
    assert multiplication(0, 10) == 0

def test_multiplication_two_negatives():
    assert multiplication(-2, -3) == 6

def test_multiplication_positive_negative():
    assert multiplication(2, -3) == -6

def test_multiplication_floats():
    assert multiplication(2.5, 4.0) == pytest.approx(10.0)


# --- Division Tests ---

def test_division_basic():
    assert division(6, 3) == 2

def test_division_two_negatives():
    assert division(-6, -3) == 2

def test_division_result_negative():
    assert division(6, -3) == -2

def test_division_float_result():
    assert division(7, 2) == pytest.approx(3.5)

def test_division_by_zero_raises():
    with pytest.raises(ValueError, match="Division by zero is not allowed."):
        division(10, 0)
