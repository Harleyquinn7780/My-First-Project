import pytest

from calculator.stats import mean, median, std_dev, variance


def test_mean():
    assert mean([1, 2, 3, 4]) == 2.5
    assert mean([5]) == 5.0


def test_median_odd():
    assert median([3, 1, 2]) == 2.0


def test_median_even():
    assert median([4, 1, 3, 2]) == 2.5


def test_variance():
    assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0


def test_std_dev():
    assert std_dev([2, 4, 4, 4, 5, 5, 7, 9]) == 2.0


@pytest.mark.parametrize("func", [mean, median, variance, std_dev])
def test_empty_raises(func):
    with pytest.raises(ValueError):
        func([])


@pytest.mark.parametrize("func", [mean, median, variance, std_dev])
@pytest.mark.parametrize("bad", [None, 5, "123", [1, "2"], [1, None]])
def test_non_numeric_values_raise_type_error(func, bad):
    with pytest.raises(TypeError):
        func(bad)


@pytest.mark.parametrize("func", [mean, median, variance, std_dev])
def test_empty_generator_raises_value_error(func):
    with pytest.raises(ValueError):
        func(x for x in [])


@pytest.mark.parametrize("func", [mean, median, variance, std_dev])
def test_accepts_generators(func):
    assert func(x for x in [2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(
        func([2, 4, 4, 4, 5, 5, 7, 9])
    )


@pytest.mark.parametrize("func", [mean, median, variance, std_dev])
@pytest.mark.parametrize("bad", [b"12", bytearray(b"12"), memoryview(b"12")])
def test_bytes_like_values_raise_type_error(func, bad):
    with pytest.raises(TypeError):
        func(bad)
