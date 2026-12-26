# Valid Parentheses
#
# The text contains only the brackets ( ) [ ] { }. Return True if every bracket is
# closed by the same kind, in the right order. It must be quick for long texts too.
#
# "([])" -> True, but "([)]" -> False
#
# https://leetcode.com/problems/valid-parentheses
# Press Cmd+B to run the tests.


def is_valid(text):
    n = {"()": 0, "[]": 0, "{}": 0}
    for i, c in enumerate(text):
        for k in n:
            if c == k[0]: n[k] += 1
            if c == k[1]:
                n[k] -= 1
                if n[k] < 0: return False
                if text[i - 1] in "([{" and text[i - 1] != k[0]: return False
    return not any(n.values())


# ---- Tests ----


def test_example():
    assert is_valid("()[]{}") == True


def test_nested():
    assert is_valid("([{}])") == True


def test_crossed():
    assert is_valid("([)]") == False


def test_wrong_kind():
    assert is_valid("(]") == False


def test_never_closed():
    assert is_valid("(((") == False


def test_closed_too_early():
    assert is_valid(")(") == False


def test_long_text():
    assert is_valid("(" * 4_000 + ")" * 4_000) == True


def test_only_a_closing_one():
    assert is_valid(")") == False


def test_crossed_further_apart():
    assert is_valid("([())]") == False
