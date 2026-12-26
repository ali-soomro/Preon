# Median of Two Sorted Arrays
#
# Both lists are in order, and one of them can be empty. Return the median of all the
# numbers together: the one in the middle, or the average of the two in the middle.
# Don't look at every number. Taking a slice counts as looking at everything in it.
#
# [1, 3] and [2] -> 2, and [1, 2] and [3, 4] -> 2.5
#
# https://leetcode.com/problems/median-of-two-sorted-arrays
# Press Cmd+B to run the tests.


def median(a,b):
    m,n=len(a),len(b); half=(m+n+1)//2; lo,hi=0,m; inf=float('inf')
    while lo<=hi:
        i=(lo+hi)//2; j=half-i
        al=a[i-1] if i>0 else -inf; ar=a[i] if i<m else inf
        bl=b[j-1] if j>0 else -inf; br=b[j] if j<n else inf
        if al<=br and bl<=ar:
            if (m+n)%2: return max(al,bl)
            return (max(al,bl)+min(ar,br))/2
        if al>br: hi=i-1
        else: lo=i+1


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
    assert median([1, 3], [2]) == 2


def test_between_two():
    assert median([1, 2], [3, 4]) == 2.5


def test_one_is_empty():
    assert median([], [1]) == 1


def test_the_other_is_empty():
    assert median([2, 3], []) == 2.5


def test_all_equal():
    assert median([0, 0], [0, 0]) == 0


def test_very_different_lengths():
    assert median([1], [2, 3, 4, 5, 6]) == 3.5


def test_far_apart():
    assert median([100, 200], [1, 2, 3]) == 3


def test_negative_numbers():
    assert median([-5, -1], [-3]) == -3


def test_few_looks():
    first, second = Counted(range(0, 100_000, 2)), Counted(range(1, 100_000, 2))
    assert median(first, second) == 49_999.5
    looks = first.looks + second.looks
    assert looks <= 2_000, f"you looked at the lists {looks} times"


def test_first_is_much_longer():
    assert median([1, 2, 3, 4, 5, 6], [100]) == 4
