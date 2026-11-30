import pytest

from textutils import is_palindrome


def test_sentence_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_not_palindrome():
    assert is_palindrome("hello") is False


def test_empty_is_palindrome():
    assert is_palindrome("") is True


def test_punctuation_only_is_palindrome():
    assert is_palindrome(" ,.!") is True


def test_single_char_and_case():
    assert is_palindrome("x") is True
    assert is_palindrome("Racecar") is True


def test_digits_count():
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


@pytest.mark.parametrize("value", [None, 123, 1.5, b"abba", ["a"]])
def test_non_str_raises_type_error(value):
    with pytest.raises(TypeError):
        is_palindrome(value)
