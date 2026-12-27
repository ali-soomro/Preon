# First Bad Version
#
# Versions are numbered 1 to n. From one version on, all of them are bad.
# is_bad(version) tells you whether one is. Return the first bad version, asking as
# few times as you can.
#
# n = 5 with 4 and 5 bad -> 4
#
# https://leetcode.com/problems/first-bad-version
# Press Cmd+B to run the tests, which are in tests/test_first_bad_version.py.


def first_bad(n, is_bad):
    low, high = 1, n
    while low < high:
        middle = (low + high) // 2
        if is_bad(middle): high = middle
        else: low = middle + 1
    return low
