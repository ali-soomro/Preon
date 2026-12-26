# Remove Element
#
# Remove every copy of the value from the list, and return how many numbers are left.
# The ones that are left must be at the start of the same list, in any order. What
# comes after them doesn't matter.
#
# [3, 2, 2, 3] without 3 -> 2, and the list starts with [2, 2]
#
# https://leetcode.com/problems/remove-element
# Press Cmd+B to run the tests.


def remove_element(numbers, value):
    k = 0
    for n in numbers:
        if n != value: numbers[k] = n; k += 1
    return k


# ---- Tests ----


def after(numbers, value):
    count = remove_element(numbers, value)
    assert isinstance(count, int), "return how many are left"
    assert count <= len(numbers), "that's more than there were"
    return sorted(numbers[:count])


def test_example():
    assert after([3, 2, 2, 3], 3) == [2, 2]


def test_in_between():
    assert after([0, 1, 2, 2, 3, 0, 4, 2], 2) == [0, 0, 1, 3, 4]


def test_not_there():
    assert after([1, 2], 5) == [1, 2]


def test_all_of_them():
    assert after([7, 7, 7], 7) == []


def test_at_the_end():
    assert after([4, 5], 5) == [4]


def test_empty_list():
    assert after([], 1) == []
