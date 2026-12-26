# Find First and Last Position of Element in Sorted Array
#
# The numbers are in order. Return the first and the last position of the target, or
# [-1, -1] if it isn't there. Halve what's left to search each time, instead of
# looking at every number. Taking a slice counts as looking at everything in it.
#
# [5, 7, 7, 8, 8, 10] and 8 -> [3, 4]
#
# https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array
# Press Cmd+B to run the tests.


def positions(numbers, target):
    def first(value):
        low, high = 0, len(numbers)
        while low < high:
            middle = (low + high) // 2
            if numbers[middle] < value: low = middle + 1
            else: high = middle
        return low
    a, b = first(target), first(target + 1)
    return [a, b - 1] if a < b else [-1, -1]


# ---- Tests ----


class Counted(list):
    # A list that counts how often you look at its numbers.
    looks = 0

    def __getitem__(self, i):
        self.looks += len(range(*i.indices(len(self)))) if isinstance(i, slice) else 1
        return list.__getitem__(self, i)

    def __iter__(self):
        return (self[i] for i in range(len(self)))

    def __contains__(self, number):
        return any(number == other for other in self)

    def index(self, number, *between):
        self.looks += len(self)
        return list.index(self, number, *between)

    def __add__(self, other):
        return list(iter(self)) + list(iter(other))

    def __radd__(self, other):
        return list(iter(other)) + list(iter(self))

    def __reversed__(self):
        return iter(list(iter(self))[::-1])

    def copy(self):
        return list(iter(self))

    def count(self, number):
        return list(iter(self)).count(number)


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(positions([5, 7, 7, 8, 8, 10], 8)) == [3, 4]


def test_not_there():
    assert plain(positions([5, 7, 7, 8, 8, 10], 6)) == [-1, -1]


def test_empty_list():
    assert plain(positions([], 0)) == [-1, -1]


def test_only_once():
    assert plain(positions([1, 2, 3], 2)) == [1, 1]


def test_all_equal():
    assert plain(positions([2, 2, 2], 2)) == [0, 2]


def test_at_the_end():
    assert plain(positions([1, 4, 4], 4)) == [1, 2]


def test_too_big():
    assert plain(positions([1, 2], 9)) == [-1, -1]


def test_few_looks():
    numbers = Counted([1] + [7] * 99_998 + [9])
    first, last = positions(numbers, 7)
    assert (first, last) == (1, 99_998)
    assert numbers.looks <= 200, f"you looked at the list {numbers.looks} times"
