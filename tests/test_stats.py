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
