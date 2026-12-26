# Search Insert Position
#
# The numbers are in order and all different. Return the target's position, or the
# position where it would have to go to keep them in order. Halve what's left to
# search each time, instead of looking at every number. Taking a slice counts as
# looking at everything in it.
#
# [1, 3, 5, 6] and 2 -> 1
#
# https://leetcode.com/problems/search-insert-position
# Press Cmd+B to run the tests.


def insert_position(numbers, target):
    low, high = 0, len(numbers) - 1
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < target: low = middle + 1
        else: high = middle
    return low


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


def test_example():
    assert insert_position([1, 3, 5, 6], 5) == 2


def test_in_between():
    assert insert_position([1, 3, 5, 6], 2) == 1


def test_at_the_end():
    assert insert_position([1, 3, 5, 6], 7) == 4


def test_at_the_start():
    assert insert_position([1, 3, 5, 6], 0) == 0


def test_one_number():
    assert insert_position([4], 4) == 0


def test_the_last():
    assert insert_position([1, 3], 3) == 1


def test_few_looks():
    numbers = Counted(range(0, 200_000, 2))
    assert insert_position(numbers, 150_001) == 75_001
    assert numbers.looks <= 100, f"you looked at the list {numbers.looks} times"
