# Contains Duplicate II
#
# Return True if the same number is at two different positions that are at most k
# apart. The list can be very long, so comparing every pair is too slow.
#
# [1, 2, 3, 1] and 3 -> True
#
# https://leetcode.com/problems/contains-duplicate-ii
# Press Cmd+B to run the tests, which are in tests/test_contains_duplicate_ii.py.


def nearby_duplicate(numbers, k):
    for i in range(len(numbers)):
        for j in range(i + 1, min(len(numbers), i + k + 1)):
            if numbers[i] == numbers[j]: return True
    return False
