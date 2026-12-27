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
    s = []
    for c in text:
        if c in "([{": s.append(c)
        elif not s or s.pop() + c not in ("()", "[]", "{}"): return False
    return not s
