# Binary Search
#
# The numbers are in order and all different. Return the target's position, or -1 if
# it isn't there. Halve what's left to search each time, instead of looking at every
# number. Taking a slice counts as looking at everything in it.
#
# [-1, 0, 3, 5, 9, 12] and 9 -> 4
#
# https://leetcode.com/problems/binary-search
# Press Cmd+B to run the tests.


def search(numbers, target):
    lo, hi = 0, len(numbers) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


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
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_not_there():
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_first():
    assert search([1, 2, 3], 1) == 0


def test_last():
    assert search([1, 2, 3], 3) == 2


def test_one_number():
    assert search([5], -5) == -1


def test_few_looks():
    numbers = Counted(list(range(100_000)))
    assert search(numbers, 77_777) == 77_777
    assert numbers.looks < 100, f"looked at {numbers.looks} numbers"


def test_too_big():
    assert search([1, 2, 3], 4) == -1


def test_empty_list():
    assert search([], 5) == -1
