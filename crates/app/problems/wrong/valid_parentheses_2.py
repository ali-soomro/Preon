# Valid Parentheses
#
# The text contains only the brackets ( ) [ ] { }. Return True if every bracket is
# closed by the same kind, in the right order. It must be quick for long texts too.
#
# "([])" -> True, but "([)]" -> False
#
# https://leetcode.com/problems/valid-parentheses
# Press Cmd+B to run the tests, which are in tests/test_valid_parentheses.py.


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
