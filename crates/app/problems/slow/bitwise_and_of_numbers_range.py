# Bitwise AND of Numbers Range
#
# Combine all the numbers from left to right, both included, with & (bitwise and): a
# binary digit of the answer is only 1 if it's 1 in every one of them. Return the
# result. There can be billions of numbers.
#
# 5 and 7 -> 4, because 101 & 110 & 111 is 100
#
# https://leetcode.com/problems/bitwise-and-of-numbers-range
# Press Cmd+B to run the tests.


def and_range(left, right):
    answer = left
    for n in range(left, right + 1):
        answer &= n
        if not answer: break
    return answer


# ---- Tests ----


def test_example():
    assert and_range(5, 7) == 4


def test_zero():
    assert and_range(0, 0) == 0


def test_one_number():
    assert and_range(6, 6) == 6


def test_nothing_in_common():
    assert and_range(1, 2_147_483_647) == 0


def test_two_numbers():
    assert and_range(12, 13) == 12


def test_longer_start():
    assert and_range(26, 30) == 24


def test_billions():
    assert and_range(2 ** 30, 2 ** 31 - 1) == 2 ** 30


def test_just_over_a_power_of_two():
    assert and_range(3, 4) == 0
