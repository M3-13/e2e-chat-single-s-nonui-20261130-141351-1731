from typing import Any

import pytest

from textutils import word_count


def test_spaces() -> None:
    assert word_count("one two  three") == 3


def test_single_word() -> None:
    assert word_count("hello") == 1


def test_tabs_and_newlines_separate() -> None:
    assert word_count("a\tb\nc\r\nd") == 4


def test_empty() -> None:
    assert word_count("") == 0


def test_whitespace_only() -> None:
    assert word_count("   ") == 0
    assert word_count(" \t\n ") == 0


def test_leading_trailing_whitespace() -> None:
    assert word_count("  hi there  ") == 2


@pytest.mark.parametrize("value", [None, 5, 1.5, b"a b", ["a"]])
def test_non_str_raises_type_error(value: Any) -> None:
    with pytest.raises(TypeError):
        word_count(value)
