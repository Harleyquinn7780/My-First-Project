import pytest

from calculator.string_utils import (
    capitalize_words,
    is_palindrome,
    reverse,
    word_count,
)


def test_reverse():
    assert reverse("abc") == "cba"
    assert reverse("") == ""


def test_is_palindrome():
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("hello")


def test_word_count():
    assert word_count("hello world") == 2
    assert word_count("   ") == 0
    assert word_count("one") == 1


def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("") == ""


@pytest.mark.parametrize("func", [reverse, is_palindrome, word_count, capitalize_words])
@pytest.mark.parametrize("bad", [None, 123, ["a"], b"abc"])
def test_non_string_input_raises_type_error(func, bad):
    with pytest.raises(TypeError):
        func(bad)
