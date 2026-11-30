import re

import pytest

from textutils import slugify


def test_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_umlauts_and_surrounding_whitespace():
    assert slugify("  Grüße aus Köln  ") == "gruesse-aus-koeln"


@pytest.mark.parametrize(
    ("text", "expected"),
    [("Ä Ö Ü", "ae-oe-ue"), ("Straße", "strasse"), ("Café Crème", "cafe-creme")],
)
def test_transliteration_and_accents(text, expected):
    assert slugify(text) == expected


@pytest.mark.parametrize("text", ["", "!!!", "   ", "---"])
def test_empty_results(text):
    assert slugify(text) == ""


def test_no_double_hyphens():
    assert slugify("a -- b___c!!!d") == "a-b-c-d"
    assert "--" not in slugify("x  -  y")


def test_no_leading_or_trailing_hyphen():
    assert slugify("-!-abc-!-") == "abc"


def test_only_safe_characters():
    result = slugify("Ünïcödé ☃ 日本語 / ../etc\\passwd \x00 İstanbul ﬁ ①")
    assert re.fullmatch(r"[a-z0-9-]*", result)


def test_digits_kept():
    assert slugify("Version 2.0") == "version-2-0"


@pytest.mark.parametrize("value", [None, 123, b"abc", ["a"]])
def test_non_str_raises_type_error(value):
    with pytest.raises(TypeError):
        slugify(value)
