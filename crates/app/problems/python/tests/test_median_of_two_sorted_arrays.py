# Tests for median_of_two_sorted_arrays.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from median_of_two_sorted_arrays import median


class Counted(list):
    # A list that counts how often you look at its numbers. Comparing them inside of it counts
    # too, which is how sort, index and heapify do it.
    def __init__(self, numbers):
        class Number(int):
            def __lt__(number, other):
                self.looks += 1
                return int.__lt__(number, other)

            def __eq__(number, other):
                self.looks += 1
                return int.__eq__(number, other)

            __hash__ = int.__hash__

        self.looks = 0
        list.__init__(self, map(Number, numbers))

    def __getitem__(self, i):
        found = list.__getitem__(self, i)
        self.looks += len(found) if isinstance(i, slice) else 1
        return list(map(self.bare, found)) if isinstance(i, slice) else self.bare(found)

    def bare(self, item):
        # You can put anything else in, such as infinity.
        return int(item) if isinstance(item, int) else item

    def __iter__(self):
        return (self[i] for i in range(len(self)))

    def __reversed__(self):
        return iter(self[::-1])

    def __add__(self, other):
        return self[:] + list(other)

    def __radd__(self, other):
        return list(other) + self[:]

    def __mul__(self, times):
        return self[:] * times

    __rmul__ = __mul__

    def copy(self):
        return self[:]

    def after(self, i):
        # What comes after it has to move.
        return len(range(len(self))[i:]) if i >= 0 else min(-i, len(self))

    def pop(self, i=-1):
        self.looks += self.after(i)
        return self.bare(list.pop(self, i))

    def __delitem__(self, i):
        # Cutting off the end moves nothing.
        start, stop, step = i.indices(len(self)) if isinstance(i, slice) else (0, 0, 0)
        self.looks += self.after(i) if not step else len(self) - max(start, stop) if step == 1 else len(self)
        list.__delitem__(self, i)

    def __setitem__(self, i, items):
        if isinstance(i, slice):
            items = list(items)
            start, stop, step = i.indices(len(self))
            self.looks += len(items) + (len(self) - max(start, stop) if len(items) != len(range(start, stop, step)) else 0)
        list.__setitem__(self, i, items)

    def remove(self, item):
        del self[self.index(item)]

    def append(self, item):
        self.looks += 1
        list.append(self, item)

    def extend(self, items):
        items = list(items)
        self.looks += len(items)
        list.extend(self, items)

    def __iadd__(self, items):
        self.extend(items)
        return self

    def __imul__(self, times):
        self[:] = self * times
        return self

    def insert(self, i, item):
        self.looks += 1 + self.after(i)
        list.insert(self, i, item)

    def reverse(self):
        self.looks += len(self)
        list.reverse(self)

    def sort(self, **how):
        self.looks += len(self)
        list.sort(self, **how)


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


def test_one_each():
    assert median([1], [2]) == 1.5


def test_all_of_the_second_is_smaller():
    assert median([5, 6, 7], [1, 2]) == 5


def test_inside_the_other():
    assert median([1, 9], [4, 5]) == 4.5


def test_negative_average():
    assert median([-3], [-2]) == -2.5


def test_around_zero():
    assert median([-1], [2]) == 0.5


def test_very_big_numbers():
    assert median([2_147_483_647], [2_147_483_645]) == 2_147_483_646


def test_random_1():
    assert median([-9, -5, 10, 21, 28], [-14, -13, 0, 13, 22]) == 5.0


def test_random_2():
    assert median([-10, 10, 18, 24, 28], [-3, 0, 2, 3, 19]) == 6.5


def test_random_3():
    assert median([8, 11, 16, 16, 22, 26], [-12, -5, 0, 11, 21, 29, 30]) == 16


def test_random_4():
    assert median([17], [-10, -3, 1, 8, 11, 25, 26]) == 9.5


def test_random_5():
    assert median([-4, 0, 3], [-19, -17, -11, 0, 15, 17, 26]) == 0.0


def test_random_6():
    assert median([], [1, 18]) == 9.5


def test_random_7():
    assert median([-16, -16, 4, 7, 20], [-14, -14, 6, 12, 23]) == 5.0


def test_random_8():
    assert median([-16, -2, 1, 11, 26, 27, 29], [-11, -5, 16, 19, 29, 30]) == 16


def test_random_9():
    assert median([], [-6, -2, 6]) == -2


def test_random_10():
    assert median([6, 19], [-18, 17]) == 11.5


def test_random_11():
    assert median([], [-20, -5, 26]) == -5


def test_random_12():
    assert median([-16, -10, 5, 25, 26], [-2, 7, 14, 15, 19]) == 10.5


def test_random_13():
    assert median([-15, 9, 27], [-17, -14]) == -14


def test_random_14():
    assert median([-7, 4], [-7, -2]) == -4.5


def test_random_15():
    assert median([-13, -6, -6, 1, 3, 8], [-13, 3, 4, 5, 11]) == 3


def test_random_16():
    assert median([-14, -11], [-7]) == -11


def test_random_17():
    assert median([-6, 7, 9, 11], [-13]) == 7


def test_random_18():
    assert median([24], [-13, -5, 15, 24, 30]) == 19.5


def test_random_19():
    assert median([-19, 3, 4, 12, 21, 26], [9, 18]) == 10.5


def test_random_20():
    assert median([-14, 24], [-17, 1, 9, 18, 21, 23, 30]) == 18


def test_random_21():
    assert median([26], [-17, -13, -9, 0, 5, 13, 20]) == 2.5


def test_random_22():
    assert median([26], [-15, 27]) == 26


def test_random_23():
    assert median([], [-18, 8, 20, 21, 23, 29]) == 20.5


def test_random_24():
    assert median([-3, 1, 12], []) == 1


def test_random_25():
    assert median([19], [3, 24]) == 19


def test_every_call_starts_fresh():
    tests = [test_example, test_between_two, test_one_is_empty, test_the_other_is_empty, test_all_equal,
             test_very_different_lengths, test_far_apart, test_negative_numbers,
             test_first_is_much_longer, test_one_each, test_all_of_the_second_is_smaller,
             test_inside_the_other, test_negative_average, test_around_zero, test_very_big_numbers,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
