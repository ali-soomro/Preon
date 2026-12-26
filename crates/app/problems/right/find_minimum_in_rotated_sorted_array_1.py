# Find Minimum in Rotated Sorted Array
#
# A list of different numbers was in order, and then some of them were moved from the
# start to the end, or none. Return the smallest number. Halve what's left to search
# each time, instead of looking at every number. Taking a slice counts as looking at
# everything in it.
#
# [3, 4, 5, 1, 2] -> 1
#
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array
# Press Cmd+B to run the tests.


def smallest(a):
    lo,hi=0,len(a)-1
    if a[lo]<=a[hi]: return a[lo]
    while lo<=hi:
        m=(lo+hi)//2
        if a[m]>a[m+1]: return a[m+1]
        if a[m-1]>a[m]: return a[m]
        if a[m]>a[0]: lo=m+1
        else: hi=m-1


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
    assert smallest([3, 4, 5, 1, 2]) == 1


def test_moved_further():
    assert smallest([4, 5, 6, 7, 0, 1, 2]) == 0


def test_nothing_moved():
    assert smallest([11, 13, 15, 17]) == 11


def test_one_number():
    assert smallest([1]) == 1


def test_two_numbers():
    assert smallest([2, 1]) == 1


def test_smallest_comes_last():
    assert smallest([2, 3, 4, 5, -1]) == -1


def test_smallest_comes_second():
    assert smallest([9, 1, 2, 3, 4]) == 1


def test_few_looks():
    numbers = Counted(list(range(60_000, 100_000)) + list(range(60_000)))
    assert smallest(numbers) == 0
    assert numbers.looks <= 100, f"you looked at the list {numbers.looks} times"
