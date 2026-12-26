# Rotate Array
#
# Move every number k places to the right. Numbers that fall off the end come back at
# the start. Change the list itself, without returning anything. k can be more than
# the length of the list.
#
# [1, 2, 3, 4, 5, 6, 7] and 3 becomes [5, 6, 7, 1, 2, 3, 4]
#
# https://leetcode.com/problems/rotate-array
# Press Cmd+B to run the tests.


def rotate(numbers, k):
    for _ in range(k % len(numbers)):
        last = numbers[-1]
        for i in range(len(numbers) - 1, 0, -1): numbers[i] = numbers[i - 1]
        numbers[0] = last


# ---- Tests ----


def after(numbers, k):
    rotate(numbers, k)
    return numbers


def test_example():
    assert after([1, 2, 3, 4, 5, 6, 7], 3) == [5, 6, 7, 1, 2, 3, 4]


def test_half_way():
    assert after([-1, -100, 3, 99], 2) == [3, 99, -1, -100]


def test_more_than_the_length():
    assert after([1, 2, 3], 4) == [3, 1, 2]


def test_two_numbers():
    assert after([1, 2], 1) == [2, 1]


def test_full_circle():
    assert after([1, 2, 3], 5) == [2, 3, 1]
    assert after([1, 2, 3], 3) == [1, 2, 3]
    assert after([1, 2, 3], 0) == [1, 2, 3]


def test_long_list():
    assert after(list(range(60_000)), 30_000) == list(range(30_000, 60_000)) + list(range(30_000))
