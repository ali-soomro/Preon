# Remove Duplicates from Sorted Array
#
# The list is in order. Keep each number once, and return how many different ones
# there are. They must be at the start of the same list, still in order. What comes
# after them doesn't matter.
#
# [1, 1, 2] -> 2, and the list starts with [1, 2]
#
# https://leetcode.com/problems/remove-duplicates-from-sorted-array
# Press Cmd+B to run the tests.


def remove_duplicates(numbers):
    k = 0
    for n in numbers:
        if not k or numbers[k - 1] != n: numbers[k] = n; k += 1
    return k


# ---- Tests ----


def after(numbers):
    count = remove_duplicates(numbers)
    assert isinstance(count, int), "return how many are left"
    assert count <= len(numbers), "that's more than there were"
    return numbers[:count]


def test_example():
    assert after([1, 1, 2]) == [1, 2]


def test_several():
    assert after([0, 0, 1, 1, 1, 2, 2, 3, 3, 4]) == [0, 1, 2, 3, 4]


def test_nothing_twice():
    assert after([1, 2, 3]) == [1, 2, 3]


def test_all_equal():
    assert after([5, 5, 5, 5]) == [5]


def test_one_number():
    assert after([9]) == [9]


def test_negative_numbers():
    assert after([-3, -3, -1, 0, 0]) == [-3, -1, 0]


def test_long_list():
    assert after(sorted(list(range(30_000)) * 3)) == list(range(30_000))
