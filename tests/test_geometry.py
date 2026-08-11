import math

import pytest

from calculator.geometry import (
    circle_area,
    hypotenuse,
    rectangle_area,
    triangle_area,
)


def test_circle_area():
    assert circle_area(0) == 0
    assert circle_area(1) == pytest.approx(math.pi)
    assert circle_area(2) == pytest.approx(4 * math.pi)


def test_circle_area_negative_raises():
    with pytest.raises(ValueError):
        circle_area(-1)


def test_rectangle_area():
    assert rectangle_area(3, 4) == 12
    assert rectangle_area(0, 5) == 0


def test_rectangle_area_negative_raises():
    with pytest.raises(ValueError):
        rectangle_area(-1, 2)
    with pytest.raises(ValueError):
        rectangle_area(2, -1)


def test_triangle_area():
    assert triangle_area(4, 3) == 6.0


def test_triangle_area_negative_raises():
    with pytest.raises(ValueError):
        triangle_area(-1, 2)
    with pytest.raises(ValueError):
        triangle_area(2, -1)


def test_hypotenuse():
    assert hypotenuse(3, 4) == 5.0


def test_hypotenuse_negative_raises():
    with pytest.raises(ValueError):
        hypotenuse(-3, 4)
    with pytest.raises(ValueError):
        hypotenuse(3, -4)


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), float("-inf")])
def test_non_finite_input_raises(bad):
    with pytest.raises(ValueError):
        circle_area(bad)
    with pytest.raises(ValueError):
        rectangle_area(bad, 1)
    with pytest.raises(ValueError):
        triangle_area(1, bad)
    with pytest.raises(ValueError):
        hypotenuse(bad, 1)


def test_areas_return_floats():
    assert isinstance(rectangle_area(3, 4), float)
    assert isinstance(triangle_area(3, 4), float)
    assert rectangle_area(3, 4) == 12.0
