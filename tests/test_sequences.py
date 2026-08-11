import pytest

from calculator.sequences import factorial, fibonacci, gcd, is_prime


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120


def test_factorial_negative_raises():
    with pytest.raises(ValueError):
        factorial(-1)


def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(10) == 55


def test_fibonacci_negative_raises():
    with pytest.raises(ValueError):
        fibonacci(-1)


@pytest.mark.parametrize(
    "n,expected",
    [
        (-4, False),
        (0, False),
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (9, False),
        (17, True),
        (18, False),
        (25, False),
    ],
)
def test_is_prime(n, expected):
    assert is_prime(n) is expected


def test_gcd():
    assert gcd(12, 8) == 4
    assert gcd(0, 5) == 5
    assert gcd(-12, 8) == 4
    assert gcd(0, 0) == 0


@pytest.mark.parametrize("bad", [2.5, "3", None, True])
@pytest.mark.parametrize("func", [factorial, fibonacci, is_prime])
def test_non_int_input_raises(func, bad):
    with pytest.raises(TypeError):
        func(bad)


@pytest.mark.parametrize("args", [(12.5, 5), (5, 12.5), (True, 5)])
def test_gcd_non_int_input_raises(args):
    with pytest.raises(TypeError):
        gcd(*args)
