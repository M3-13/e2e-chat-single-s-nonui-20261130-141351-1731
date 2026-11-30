import pytest

from textutils import reverse_words


def test_basic():
    assert reverse_words("one two three") == "three two one"


def test_extra_whitespace():
    assert reverse_words("  a   b ") == "b a"


@pytest.mark.parametrize("text", ["", "   ", "\n\t"])
def test_empty_or_blank(text):
    assert reverse_words(text) == ""


def test_any_whitespace_and_single_word():
    assert reverse_words("a\tb\nc") == "c b a"
    assert reverse_words("solo") == "solo"


@pytest.mark.parametrize("bad", [None, 5, b"a b", ["a"], 1.5])
def test_non_str_raises_type_error(bad):
    with pytest.raises(TypeError):
        reverse_words(bad)
