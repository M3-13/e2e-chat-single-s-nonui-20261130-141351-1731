"""Shorten text to a maximum length."""


def truncate(text: str, max_len: int, suffix: str = "...") -> str:
    """Return ``text`` shortened to at most ``max_len`` characters."""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    raise NotImplementedError
