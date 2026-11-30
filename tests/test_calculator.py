"""Test cases for the calculator program."""

import pytest

from calculator import add, average, divide, multiply, subtract


def test_add_returns_sum_of_two_numbers() -> None:
    """Confirm that add returns the sum of two numbers."""
    assert add(6, 3) == 9


def test_add_handles_negative_numbers() -> None:
    """Confirm that add returns the correct sum with a negative number."""
    assert add(-6, 3) == -3


def test_subtract_returns_difference_of_two_numbers() -> None:
    """Confirm that subtract returns the difference of two numbers."""
    assert subtract(6, 3) == 3


def test_divide_returns_quotient_of_two_numbers() -> None:
    """Confirm that divide returns the quotient of two numbers."""
    assert divide(6, 3) == 2


def test_divide_by_zero_raises_value_error() -> None:
    """Confirm that divide raises a ValueError when dividing by zero."""
    with pytest.raises(ValueError):
        divide(6, 0)


def test_multiply_returns_product_of_two_numbers() -> None:
    """Confirm that multiply returns the product of two numbers."""
    assert multiply(6, 3) == 18


def test_multiply_by_zero_returns_zero() -> None:
    """Confirm that multiply returns zero when one number is zero."""
    assert multiply(6, 0) == 0


def test_average_returns_mean_of_numbers() -> None:
    """Confirm that average returns the mean of a list of numbers."""
    assert average([6, 3, 9]) == 6


def test_average_of_one_number_returns_that_number() -> None:
    """Confirm that average returns the only number in a one-item list."""
    assert average([4]) == 4


def test_average_of_empty_list_raises_value_error() -> None:
    """Confirm that average raises a ValueError for an empty list."""
    with pytest.raises(ValueError):
        average([])
