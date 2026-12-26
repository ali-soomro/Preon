# Longest Consecutive Sequence
#
# Find the longest run of numbers that follow each other, such as 1, 2, 3, 4. They can
# be anywhere in the list. Return how long the run is. Try it without sorting, so that
# the time only grows with the length of the list.
#
# [100, 4, 200, 1, 3, 2] -> 4
#
# https://leetcode.com/problems/longest-consecutive-sequence
# Press Cmd+B to run the tests.


def longest_run(numbers):
    if not numbers: return 0
    numbers = sorted(numbers); best = run = 1
    for a, b in zip(numbers, numbers[1:]):
        run = run + 1 if b == a + 1 else 1
        best = max(best, run)
    return best


# ---- Tests ----


def test_example():
    assert longest_run([100, 4, 200, 1, 3, 2]) == 4


def test_longer():
    assert longest_run([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


def test_empty_list():
    assert longest_run([]) == 0


def test_the_same_number_twice():
    assert longest_run([1, 2, 0, 1]) == 3


def test_negative_numbers():
    assert longest_run([-2, 5, 0, -1]) == 3


def test_one_number():
    assert longest_run([9]) == 1


def test_nothing_follows():
    assert longest_run([10, 5, 1]) == 1


def test_long_list():
    assert longest_run(list(range(60_000, 0, -1))) == 60_000
