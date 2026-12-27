# Partition Equal Subset Sum
#
# Return True if the numbers can be divided into two groups with the same sum. Every
# number must be in one of them. They're all positive. Working out the same thing
# again and again is too slow.
#
# [1, 5, 11, 5] -> True: 11 and 1 + 5 + 5
#
# https://leetcode.com/problems/partition-equal-subset-sum
# Press Cmd+B to run the tests, which are in tests/test_partition_equal_subset_sum.py.


def can_partition(numbers):
    if sum(numbers) % 2: return False
    half = sum(numbers) // 2
    xs = sorted(numbers, reverse=True)
    for i in range(len(xs)):
        t = 0
        for x in xs[i:]:
            if t + x <= half: t += x
        if t == half: return True
    return False
