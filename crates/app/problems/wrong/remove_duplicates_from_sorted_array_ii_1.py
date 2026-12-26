# Remove Duplicates from Sorted Array II
#
# The list is in order. Keep each number at most twice, and return how many are left.
# They must be at the start of the same list, still in order. What comes after them
# doesn't matter. Try it without making a second list.
#
# [1, 1, 1, 2, 2, 3] -> 5, and the list starts with [1, 1, 2, 2, 3]
#
# https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii
# Press Cmd+B to run the tests.


def remove_extras(numbers):
    k = 0
    for i, n in enumerate(numbers):
        if i < 2 or numbers[i - 2] != n: numbers[k] = n; k += 1
    return k


# ---- Tests ----


def after(numbers):
    count = remove_extras(numbers)
    assert isinstance(count, int), "return how many are left"
    assert count <= len(numbers), "that's more than there were"
    return numbers[:count]


def test_example():
    assert after([1, 1, 1, 2, 2, 3]) == [1, 1, 2, 2, 3]


def test_four_times():
    assert after([0, 0, 1, 1, 1, 1, 2, 3, 3]) == [0, 0, 1, 1, 2, 3, 3]


def test_all_equal():
    assert after([4, 4, 4, 4, 4]) == [4, 4]


def test_one_number():
    assert after([1]) == [1]


def test_just_two():
    assert after([6, 6]) == [6, 6]


def test_nothing_twice():
    assert after([1, 2, 3, 4]) == [1, 2, 3, 4]
