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
    high = low = 0; best, worst = numbers[0], numbers[0]
    for n in numbers:
        high = max(high, 0) + n; best = max(best, high)
        low = min(low, 0) + n; worst = min(worst, low)
    return max(best, sum(numbers) - worst) if best > 0 else best
