import textutils

NAMES = ["slugify", "truncate", "word_count", "is_palindrome", "reverse_words"]


def test_package_exports_all_five_functions():
    for name in NAMES:
        assert callable(getattr(textutils, name))


def test_all_lists_exactly_the_five_names():
    assert sorted(textutils.__all__) == sorted(NAMES)
