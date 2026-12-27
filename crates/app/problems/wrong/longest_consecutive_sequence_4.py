# Longest Consecutive Sequence
#
# Find the longest run of numbers that follow each other, such as 1, 2, 3, 4. They can
# be anywhere in the list. Return how long the run is. Try it without sorting, so that
# the time only grows with the length of the list.
#
# [100, 4, 200, 1, 3, 2] -> 4
#
# https://leetcode.com/problems/longest-consecutive-sequence
# Press Cmd+B to run the tests, which are in tests/test_longest_consecutive_sequence.py.


def longest_run(a):
    a=sorted(a); b=r=1 if a else 0
    for x,y in zip(a,a[1:]): r=r+1 if y==x+1 else 1; b=max(b,r)
    return b
