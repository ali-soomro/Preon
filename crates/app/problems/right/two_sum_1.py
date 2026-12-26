# Two Sum
#
# Find the two numbers in the list that add up to the target. Return their positions,
# in any order. There's always exactly one answer, and one position can't be used
# twice. It must be quick for long lists too.
#
# [2, 7, 11, 15] and 9 -> [0, 1], because 2 + 7 = 9
#
# https://leetcode.com/problems/two-sum
# Press Cmd+B to run the tests.


def two_sum(numbers, target):
    a = sorted(numbers); l, r = 0, len(a) - 1
    while a[l] + a[r] != target:
        if a[l] + a[r] < target: l += 1
        else: r -= 1
    i = numbers.index(a[l]); j = numbers.index(a[r])
    return [i, j] if i != j else [i, numbers.index(a[r], i + 1)]


# ---- Tests ----


def test_example():
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]


def test_not_at_the_start():
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2]


def test_same_number_twice():
    assert sorted(two_sum([3, 3], 6)) == [0, 1]


def test_negative_numbers():
    assert sorted(two_sum([-1, -2, -3, -4, -5], -8)) == [2, 4]


def test_zeros():
    assert sorted(two_sum([0, 4, 3, 0], 0)) == [0, 3]


def test_long_list():
    numbers = list(range(150_000)) + [1_000_000, 2_000_000]
    assert sorted(two_sum(numbers, 3_000_000)) == [150_000, 150_001]
