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
    pair = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in text:
        if c not in pair: stack.append(c)
        elif stack and stack.pop() != pair[c]: return False
    return not stack
