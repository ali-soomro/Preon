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
    half, odd = divmod(sum(numbers), 2)
    if odd: return False
    sums = {0}
    for n in numbers: sums |= {s + n for s in sums if s + n <= half}
    return half in sums
