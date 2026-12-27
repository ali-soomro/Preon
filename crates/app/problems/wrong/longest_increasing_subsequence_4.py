# Longest Increasing Subsequence
#
# Leave out as many numbers as you like, without changing the order of the rest, so
# that what's left keeps getting bigger. Return the most numbers that can be left.
#
# [10, 9, 2, 5, 3, 7, 101, 18] -> 4, for example 2, 3, 7, 18
#
# https://leetcode.com/problems/longest-increasing-subsequence
# Press Cmd+B to run the tests, which are in tests/test_longest_increasing_subsequence.py.


def longest_rise(n):
    d=[]
    for i,x in enumerate(n): d.append(1+max((d[j] for j in range(i) if n[j]<x),default=0))
    return d[-1]
