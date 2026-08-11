import pytest

from calculator.collections_utils import chunk, flatten, frequencies, unique


def test_unique():
    assert unique([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert unique([]) == []
    assert unique(["a", "b", "a"]) == ["a", "b"]


def test_chunk():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert chunk([1, 2, 3], 3) == [[1, 2, 3]]
    assert chunk([], 2) == []


def test_chunk_invalid_size_raises():
    with pytest.raises(ValueError):
        chunk([1, 2, 3], 0)
    with pytest.raises(ValueError):
        chunk([1, 2, 3], -1)


def test_flatten():
    assert flatten([[1, 2], [3], []]) == [1, 2, 3]
    assert flatten([]) == []


def test_frequencies():
    assert frequencies("aabbbc") == {"a": 2, "b": 3, "c": 1}
    assert frequencies([]) == {}
