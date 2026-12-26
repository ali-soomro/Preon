# Valid Palindrome
#
# Return True if the text reads the same forwards and backwards. Only letters and
# digits count, and capitals don't matter.
#
# "A man, a plan, a canal: Panama" -> True
#
# https://leetcode.com/problems/valid-palindrome
# Press Cmd+B to run the tests.


def is_palindrome(text):
    kept = [c.lower() for c in text if c.isalnum()]
    return kept == kept[::-1]


# ---- Tests ----


def test_example():
    assert is_palindrome("A man, a plan, a canal: Panama") == True


def test_not_one():
    assert is_palindrome("race a car") == False


def test_nothing_counts():
    assert is_palindrome(" ,.") == True


def test_digits_count():
    assert is_palindrome("0P") == False


def test_one_letter():
    assert is_palindrome("a") == True


def test_even_length():
    assert is_palindrome("No on!") == True


def test_underscore_doesnt_count():
    assert is_palindrome("ab_a") == True
