# Maximum Sum Circular Subarray
#
# The numbers stand in a circle, so the first comes after the last. Choose a run of
# neighbouring numbers with the biggest sum, and return that sum. The run has at least
# one number, and uses none of them twice. The list can be very long, so going through
# it again for every number is too slow.
#
# [5, -3, 5] -> 10, for the last and the first number
#
# https://leetcode.com/problems/maximum-sum-circular-subarray
# Press Cmd+B to run the tests, which are in tests/test_maximum_sum_circular_subarray.py.


def best_circle(numbers):
    best = numbers[0]
    for i in range(len(numbers)):
        total = 0
        for j in range(len(numbers)):
            total += numbers[(i + j) % len(numbers)]
            if total > best: best = total
    return best
