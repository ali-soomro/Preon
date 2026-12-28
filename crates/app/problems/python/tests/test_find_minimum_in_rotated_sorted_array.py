# Tests for find_minimum_in_rotated_sorted_array.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from find_minimum_in_rotated_sorted_array import smallest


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


def test_two_in_order():
    assert smallest([1, 2]) == 1


def test_three_numbers():
    assert smallest([3, 1, 2]) == 1


def test_smallest_in_the_middle():
    assert smallest([5, 6, 1, 2, 3]) == 1


def test_negative_numbers():
    assert smallest([-1, 4, -9, -5]) == -9


def test_biggest_and_smallest_numbers():
    assert smallest([0, 2_147_483_647, -2_147_483_648]) == -2_147_483_648


def test_random_1():
    assert smallest([-6, 23, 26, 30, -20, -16]) == -20


def test_random_2():
    assert smallest([5, 21, 22, 24, 35, -9]) == -9


def test_random_3():
    assert smallest([-20, -19, -15, -9, 1, 15, 16, 19, 27, 30, 34]) == -20


def test_random_4():
    assert smallest([10, 34, 38, -13, -11, -4, 2, 3, 4]) == -13


def test_random_5():
    assert smallest([-16, -12, 10]) == -16


def test_random_6():
    assert smallest([37, 40, 11, 26, 33]) == 11


def test_random_7():
    assert smallest([23, 28, 36, -19, 20]) == -19


def test_random_8():
    assert smallest([24, -19, -18, -4, -2, 0, 17, 19]) == -19


def test_random_9():
    assert smallest([-9, 25]) == -9


def test_random_10():
    assert smallest([-6, -1, 7, 17, 35, 39, -9]) == -9


def test_random_11():
    assert smallest([23, 31, -6, -5, 14, 21]) == -6


def test_random_12():
    assert smallest([3, 11, 18, -6]) == -6


def test_random_13():
    assert smallest([19, 23, 29, 40, -19, -12, -4, -2, 5, 12]) == -19


def test_random_14():
    assert smallest([14, 32, 34, 36, -6, -4, -1, 12]) == -6


def test_random_15():
    assert smallest([11, 18, 19, 21, 27, 29, -20, -13, -1, 0, 2]) == -20


def test_random_16():
    assert smallest([-8, 5, 7, 11, 25, 37]) == -8


def test_random_17():
    assert smallest([13, 22, 29, 30, 31, 34, 40, 4, 7, 12]) == 4


def test_random_18():
    assert smallest([-15, -11, -5, -20, -17]) == -20


def test_random_19():
    assert smallest([29, 38, -10, -6, -3]) == -10


def test_random_20():
    assert smallest([37, -9, -8, -6, 21, 22, 26, 31]) == -9


def test_random_21():
    assert smallest([4, 5, 7, 19, 27, 33, -18, -16, -14, -6, 3]) == -18


def test_random_22():
    assert smallest([-13, -4, -1, 7]) == -13


def test_random_23():
    assert smallest([37, -13, 8, 24, 31, 33, 35]) == -13


def test_random_24():
    assert smallest([-3, 0, 3, 15, 34, 38, 40, -16, -15]) == -16


def test_random_25():
    assert smallest([39, 38]) == 38


def test_every_call_starts_fresh():
    tests = [test_example, test_moved_further, test_nothing_moved, test_one_number, test_two_numbers,
             test_smallest_comes_last, test_smallest_comes_second, test_two_in_order,
             test_three_numbers, test_smallest_in_the_middle, test_negative_numbers,
             test_biggest_and_smallest_numbers, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
