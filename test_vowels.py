import pytest
from vowels import count_vowels

def test_only_vowels():
    assert count_vowels("aeiou") == 5

def test_no_vowels():
    assert count_vowels("bcdfg") == 0

def test_mixed_case():
    assert count_vowels("Hello World") == 3
    assert count_vowels("PYTHON") == 1
    assert count_vowels("AaEeIiOoUu") == 10

    