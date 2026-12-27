# Longest Increasing Subsequence
#
# Leave out as many numbers as you like, without changing the order of the rest, so
# that what's left keeps getting bigger. Return the most numbers that can be left.
#
# [10, 9, 2, 5, 3, 7, 101, 18] -> 4, for example 2, 3, 7, 18
#
# https://leetcode.com/problems/longest-increasing-subsequence
# Press Cmd+B to run the tests, which are in tests/test_longest_increasing_subsequence.py.


def longest_rise(numbers):
    def best(i, last):
        if i == len(numbers): return 0
        skip = best(i + 1, last)
        return max(skip, 1 + best(i + 1, numbers[i])) if last is None or numbers[i] > last else skip
    return best(0, None)
