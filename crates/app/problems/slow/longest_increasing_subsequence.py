# Longest Increasing Subsequence
#
# Leave out as many numbers as you like, without changing the order of the rest, so
# that what's left keeps getting bigger. Return the most numbers that can be left.
#
# [10, 9, 2, 5, 3, 7, 101, 18] -> 4, for example 2, 3, 7, 18
#
# https://leetcode.com/problems/longest-increasing-subsequence
# Press Cmd+B to run the tests.


def longest_rise(numbers):
    def best(i, last):
        if i == len(numbers): return 0
        skip = best(i + 1, last)
        return max(skip, 1 + best(i + 1, numbers[i])) if last is None or numbers[i] > last else skip
    return best(0, None)


# ---- Tests ----


def test_example():
    assert longest_rise([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def test_with_repeats():
    assert longest_rise([0, 1, 0, 3, 2, 3]) == 4


def test_all_equal():
    assert longest_rise([7, 7, 7]) == 1


def test_falling():
    assert longest_rise([3, 2, 1]) == 1


def test_one_number():
    assert longest_rise([4]) == 1


def test_a_big_start_isnt_best():
    assert longest_rise([4, 10, 4, 3, 8, 9]) == 3


def test_rising():
    assert longest_rise(list(range(500))) == 500


def test_best_one_ends_early():
    assert longest_rise([1, 2, 0]) == 2
