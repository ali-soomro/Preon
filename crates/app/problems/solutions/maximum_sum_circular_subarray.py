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
# Press Cmd+B to run the tests.


def best_circle(numbers):
    high = low = 0; best, worst = numbers[0], numbers[0]
    for n in numbers:
        high = max(high, 0) + n; best = max(best, high)
        low = min(low, 0) + n; worst = min(worst, low)
    return max(best, sum(numbers) - worst) if best > 0 else best


# ---- Tests ----


def test_example():
    assert best_circle([5, -3, 5]) == 10


def test_no_need_to_go_round():
    assert best_circle([1, -2, 3, -2]) == 3


def test_all_negative():
    assert best_circle([-3, -2, -3]) == -2


def test_three_numbers_round_the_end():
    assert best_circle([3, -1, 2, -1]) == 4


def test_all_of_them():
    assert best_circle([1, 2, 3]) == 6


def test_one_number():
    assert best_circle([-5]) == -5


def test_in_the_middle():
    assert best_circle([-9, 4, 4, -9]) == 8


def test_long_circle():
    assert best_circle([1, -1] * 15_000) == 1


def test_across_the_smallest():
    assert best_circle([10, -5, 10, -4, -4]) == 15
