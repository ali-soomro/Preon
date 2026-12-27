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
    if n == 1: return ['()']
    return list({t for old in brackets(n - 1) for t in ('(' + old + ')', '()' + old, old + '()')})
