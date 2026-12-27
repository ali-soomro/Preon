# Longest Common Prefix
#
# Return the longest start that all the words share. It's an empty text if they don't
# share any.
#
# ["flower", "flow", "flight"] -> "fl"
#
# https://leetcode.com/problems/longest-common-prefix
# Press Cmd+B to run the tests, which are in tests/test_longest_common_prefix.py.


def common_prefix(w):
    a,b=w[0],w[-1]; i=0
    while i<min(len(a),len(b)) and a[i]==b[i]: i+=1
    return a[:i]
