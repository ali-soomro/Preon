# Find Peak Element
#
# A peak is a number that's bigger than those next to it. The first and last number
# only need to be bigger than their one neighbour. Neighbours are never equal. Return
# the position of a peak. If there are several, any one is fine. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# [1, 2, 3, 1] -> 2
#
# https://leetcode.com/problems/find-peak-element
# Press Cmd+B to run the tests.


def find_peak(a):
    n=len(a)
    if n==1: return 0
    if a[0]>a[1]: return 0
    if a[n-1]>a[n-2]: return n-1
    lo,hi=1,n-2
    while lo<=hi:
        m=(lo+hi)//2
        if a[m]>a[m-1] and a[m]>a[m+1]: return m
        elif a[m]<a[m+1]: lo=m+1
        else: hi=m-1


# ---- Tests ----


def check(numbers):
    i = find_peak(numbers)
    assert isinstance(i, int) and 0 <= i < len(numbers), f"{i} isn't a position in the list"
    near = numbers[max(0, i - 1):i] + numbers[i + 1:i + 2]
    assert all(numbers[i] > other for other in near), f"the {numbers[i]} at position {i} isn't a peak"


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
    check([1, 2, 3, 1])


def test_two_peaks():
    check([1, 2, 1, 3, 5, 6, 4])


def test_one_number():
    check([1])


def test_rising():
    check([1, 2, 3])


def test_falling():
    check([3, 2, 1])


def test_two_numbers():
    check([1, 2])


def test_up_and_down():
    check([5, 1, 5, 1, 5, 1])


def test_few_looks():
    numbers = Counted(list(range(70_000)) + list(range(30_000)))
    assert find_peak(numbers) in (69_999, 99_999)
    assert numbers.looks <= 100, f"you looked at the list {numbers.looks} times"
