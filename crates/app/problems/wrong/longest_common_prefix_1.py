# Longest Common Prefix
#
# Return the longest start that all the words share. It's an empty text if they don't
# share any.
#
# ["flower", "flow", "flight"] -> "fl"
#
# https://leetcode.com/problems/longest-common-prefix
# Press Cmd+B to run the tests, which are in tests/test_longest_common_prefix.py.


def common_prefix(words):
    return ''.join(c[0] for c in zip(*words) if len(set(c)) == 1)
