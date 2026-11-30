import pytest

from textutils import truncate


def test_unchanged_when_short():
    assert truncate("Hello World", 20) == "Hello World"
    assert truncate("Hello", 5) == "Hello"


def test_cut_with_suffix():
    result = truncate("Hello World", 8)
    assert result == "Hello..."
    assert len(result) == 8


def test_max_len_smaller_than_suffix():
    assert len(truncate("Hello", 2)) == 2
    assert truncate("Hello", 0) == ""


def test_custom_suffix():
    assert truncate("Hello World", 7, "~") == "Hello ~"


def test_negative_raises_value_error():
    with pytest.raises(ValueError):
        truncate("abc", -1)


@pytest.mark.parametrize("bad", ["5", None, 1.5, True])
def test_bad_max_len_raises_type_error(bad):
    with pytest.raises(TypeError):
        truncate("abc", bad)


@pytest.mark.parametrize("bad", [None, 1, b"x"])
def test_non_str_text_raises_type_error(bad):
    with pytest.raises(TypeError):
        truncate(bad, 3)
