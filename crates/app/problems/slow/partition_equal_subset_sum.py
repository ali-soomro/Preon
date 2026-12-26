# Partition Equal Subset Sum
#
# Return True if the numbers can be divided into two groups with the same sum. Every
# number must be in one of them. They're all positive. Working out the same thing
# again and again is too slow.
#
# [1, 5, 11, 5] -> True: 11 and 1 + 5 + 5
#
# https://leetcode.com/problems/partition-equal-subset-sum
# Press Cmd+B to run the tests.


def can_partition(numbers):
    def go(i, a, b):
        if i == len(numbers): return a == b
        return go(i + 1, a + numbers[i], b) or go(i + 1, a, b + numbers[i])
    return go(0, 0, 0)


# ---- Tests ----


def test_example():
    assert can_partition([1, 5, 11, 5]) == True


def test_impossible():
    assert can_partition([1, 2, 3, 5]) == False


def test_two_equal():
    assert can_partition([4, 4]) == True


def test_one_number():
    assert can_partition([2]) == False


def test_even_but_impossible():
    assert can_partition([1, 1, 4]) == False


def test_biggest_first_is_wrong():
    assert can_partition([2, 2, 2, 2, 3, 3]) == True


def test_many_numbers():
    assert can_partition([100] * 99 + [98]) == False


def test_not_by_the_biggest_first():
    assert can_partition([3, 3, 2, 2, 2]) == True


def test_several_small_ones():
    assert can_partition([5, 4, 3, 2, 2, 2, 2]) == True
