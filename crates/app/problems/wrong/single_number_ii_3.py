# Single Number II
#
# Every number is in the list exactly three times, except for one that's there once.
# Return that one. Can you do it with only a few extra variables? The list can be very
# long, so counting each number separately is too slow.
#
# [2, 2, 3, 2] -> 3
#
# https://leetcode.com/problems/single-number-ii
# Press Cmd+B to run the tests.


def find_single(n):
    r=0
    for i in range(32):
        if sum(x>>i&1 for x in n)%3: r|=1<<i
    return r


# ---- Tests ----


def test_example():
    assert find_single([2, 2, 3, 2]) == 3


def test_at_the_end():
    assert find_single([0, 1, 0, 1, 0, 1, 99]) == 99


def test_negative_numbers():
    assert find_single([-2, -2, 1, -2]) == 1


def test_negative_answer():
    assert find_single([5, 5, -7, 5]) == -7


def test_one_number():
    assert find_single([4]) == 4


def test_zero():
    assert find_single([3, 0, 3, 3]) == 0


def test_long_list():
    assert find_single(list(range(1, 20_001)) * 3 + [77_777]) == 77_777
