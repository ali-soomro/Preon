# Generate Parentheses
#
# Return every text with n opening and n closing round brackets in which each one is
# closed properly. Any order is fine, but each text only once.
#
# 2 -> "(())" and "()()"
#
# https://leetcode.com/problems/generate-parentheses
# Press Cmd+B to run the tests, which are in tests/test_generate_parentheses.py.


def brackets(n):
    found = []
    def grow(text, opened, closed):
        if closed == n: found.append(text)
        if opened < n: grow(text + "(", opened + 1, closed)
        if closed < opened: grow(text + ")", opened, closed + 1)
    grow("", 0, 0)
    return found
