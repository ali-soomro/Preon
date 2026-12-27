# Climbing Stairs
#
# You climb a staircase, taking 1 or 2 steps at a time. Return how many different ways
# there are to get exactly to the top. It must be quick for many steps too.
#
# 3 steps -> 3 ways: 1+1+1, 1+2 and 2+1
#
# https://leetcode.com/problems/climbing-stairs
# Press Cmd+B to run the tests, which are in tests/test_climbing_stairs.py.


def ways(steps):
    return 1 if steps < 2 else ways(steps - 1) + ways(steps - 2)
