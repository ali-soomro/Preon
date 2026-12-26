# Search in Rotated Sorted Array
#
# The numbers were in order, and then some from the start were moved to the end: [0,
# 1, 2, 4, 5] could be [4, 5, 0, 1, 2]. They're all different. Return the target's
# position, or -1. Look at as few numbers as you can.
#
# [4, 5, 6, 7, 0, 1, 2] and 0 -> 4
#
# https://leetcode.com/problems/search-in-rotated-sorted-array
# Press Cmd+B to run the tests.


def search(numbers, target):
    n = len(numbers)
    lo, hi = 0, n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if numbers[mid] > numbers[hi]: lo = mid + 1
        else: hi = mid
    k = lo
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if numbers[(mid + k) % n] < target: lo = mid + 1
        else: hi = mid
    i = (lo + k) % n
    return i if numbers[i] == target else -1


# ---- Tests ----


class Counted:
    """Like a list, but it counts how many numbers are looked at."""

    def __init__(self, items):
        self.items, self.looks = items, 0

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        self.looks += len(self.items[i]) if isinstance(i, slice) else 1
        return self.items[i]


def test_example():
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4


def test_not_there():
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_one_number():
    assert search([1], 1) == 0


def test_not_moved():
    assert search([1, 2, 3, 4], 4) == 3


def test_two_numbers():
    assert search([3, 1], 1) == 1


def test_every_one():
    numbers = [6, 7, 9, 1, 2, 3, 5]
    assert [search(numbers, n) for n in numbers] == [0, 1, 2, 3, 4, 5, 6]


def test_few_looks():
    numbers = Counted(list(range(50_000, 100_000)) + list(range(50_000)))
    assert search(numbers, 40_000) == 90_000
    assert numbers.looks < 200, f"looked at {numbers.looks} numbers"
