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
    pair = {"(": ")", "[": "]", "{": "}"}
    def group(i):
        while i < len(text) and text[i] in pair:
            j = group(i + 1)
            if j < 0 or j >= len(text) or text[j] != pair[text[i]]: return -1
            i = j + 1
        return i
    return group(0) == len(text)
