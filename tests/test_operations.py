import math

import pytest

from calculator.operations import add, divide, multiply, power, subtract


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(2.5, 0.5) == 3.0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 4) == -4


def test_multiply():
    assert multiply(4, 3) == 12
    assert multiply(-2, 3) == -6
    assert multiply(5, 0) == 0


def test_divide():
    assert divide(10, 2) == 5
    assert divide(3, 2) == 1.5


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_power():
    assert power(2, 3) == 8
    assert power(9, 0.5) == 3.0
    assert power(5, 0) == 1


@pytest.mark.parametrize(
    "func", [add, subtract, multiply, divide, power]
)
@pytest.mark.parametrize("bad", ["3", None, True, [1], 2 + 3j])
def test_non_numeric_arguments_raise_type_error(func, bad):
    with pytest.raises(TypeError):
        func(bad, 1)
    with pytest.raises(TypeError):
        func(1, bad)


def test_zero_to_negative_power_raises():
    with pytest.raises(ZeroDivisionError):
        power(0, -1)


def test_negative_base_with_fractional_exponent_raises():
    with pytest.raises(ValueError):
        power(-8, 0.5)
    assert power(-2, 3) == -8


def test_non_finite_exponent_with_negative_base_is_allowed():
    assert power(-1, float("inf")) == 1.0
    assert power(-2, float("inf")) == float("inf")
    assert math.isnan(power(-1, float("nan")))
