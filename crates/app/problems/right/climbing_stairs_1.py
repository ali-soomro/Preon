# Climbing Stairs
#
# You climb a staircase, taking 1 or 2 steps at a time. Return how many different ways
# there are to get exactly to the top. It must be quick for many steps too.
#
# 3 steps -> 3 ways: 1+1+1, 1+2 and 2+1
#
# https://leetcode.com/problems/climbing-stairs
# Press Cmd+B to run the tests.


def ways(steps):
    a, b = 1, 1
    for _ in range(steps - 1):
        a, b = b, a + b
    return b


# ---- Tests ----


def test_example():
    assert ways(3) == 3


def test_one_step():
    assert ways(1) == 1


def test_two_steps():
    assert ways(2) == 2


def test_five_steps():
    assert ways(5) == 8


def test_many_steps():
    assert ways(45) == 1_836_311_903
