# Rotate Array
#
# Move every number k places to the right. Numbers that fall off the end come back at
# the start. Change the list itself, without returning anything. k can be more than
# the length of the list.
#
# [1, 2, 3, 4, 5, 6, 7] and 3 becomes [5, 6, 7, 1, 2, 3, 4]
#
# https://leetcode.com/problems/rotate-array
# Press Cmd+B to run the tests, which are in tests/test_rotate_array.py.


def rotate(numbers, k):
    for _ in range(k % len(numbers)):
        last = numbers[-1]
        for i in range(len(numbers) - 1, 0, -1): numbers[i] = numbers[i - 1]
        numbers[0] = last
