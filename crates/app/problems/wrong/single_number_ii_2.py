# Single Number II
#
# Every number is in the list exactly three times, except for one that's there once.
# Return that one. Can you do it with only a few extra variables? The list can be very
# long, so counting each number separately is too slow.
#
# [2, 2, 3, 2] -> 3
#
# https://leetcode.com/problems/single-number-ii
# Press Cmd+B to run the tests, which are in tests/test_single_number_ii.py.


def find_single(numbers):
    answer = 0
    for bit in range(32):
        if sum(n >> bit & 1 for n in numbers) % 3: answer |= 1 << bit
    return answer
