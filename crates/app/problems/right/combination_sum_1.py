# Combination Sum
#
# Find every group of numbers that adds up to the target. The numbers are different
# and positive, and each can be used as often as you like. Return each group once, in
# any order.
#
# [2, 3, 6, 7] and 7 -> [[2, 2, 3], [7]]
#
# https://leetcode.com/problems/combination-sum
# Press Cmd+B to run the tests, which are in tests/test_combination_sum.py.


def combinations(numbers, target):
    out = []
    def go(start, left, group):
        if left == 0:
            out.append(group[:])
            return
        for i in range(start, len(numbers)):
            if numbers[i] <= left:
                group.append(numbers[i])
                go(i, left - numbers[i], group)
                group.pop()
    go(0, target, [])
    return out
