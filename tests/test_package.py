"""Tests for the package surface."""

import fun_hangman_words
from fun_hangman_words import greet


def test_greet_empty_name():
    assert greet("") == "hello, "


def test_greet_preserves_unicode_and_spacing():
    assert greet("  Élodie  ") == "hello,   Élodie  "


def test_all_exports_are_importable():
    for name in fun_hangman_words.__all__:
        assert hasattr(fun_hangman_words, name)


def test_version_is_a_dotted_numeric_string():
    parts = fun_hangman_words.__version__.split(".")
    assert len(parts) == 3
    assert all(part.isdigit() for part in parts)
