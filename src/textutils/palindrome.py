"""Palindrome check."""


def is_palindrome(text: str) -> bool:
    """Return True if ``text`` reads the same forwards and backwards.

    Comparison is case-insensitive and ignores every non-alphanumeric
    character. An empty (or punctuation-only) string is a palindrome.

    Raises TypeError if ``text`` is not a str.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    cleaned = [ch for ch in text.casefold() if ch.isalnum()]
    return cleaned == cleaned[::-1]
