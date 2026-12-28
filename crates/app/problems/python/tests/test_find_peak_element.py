# Tests for find_peak_element.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from find_peak_element import find_peak


def check(numbers):
    i = find_peak(list(numbers))
    assert isinstance(i, int) and 0 <= i < len(numbers), f"{i} isn't a position in the list"
    near = numbers[max(0, i - 1):i] + numbers[i + 1:i + 2]
    assert all(numbers[i] > other for other in near), f"the {numbers[i]} at position {i} isn't a peak"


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


def test_two_falling_numbers():
    check([2, 1])


def test_valley():
    check([5, 1, 6])


def test_only_the_last():
    check([4, 5, 6, 7, 9])


def test_smallest_possible_number():
    check([-2_147_483_648])


def test_smallest_numbers():
    check([-2_147_483_648, -2_147_483_647, -2_147_483_648])


def test_biggest_at_the_end():
    check([1, 0, 2_147_483_647])


def test_random_1():
    check([1, 2, 12, -5, 16, 20, 5])


def test_random_2():
    check([-5, -8])


def test_random_3():
    check([20, -1, 15, 20, 14, 17, 10, 7, 19, 13])


def test_random_4():
    check([9, 16])


def test_random_5():
    check([-2, 15, -1])


def test_random_6():
    check([-8, 13, 4, 14, 2, 7, -1, 12])


def test_random_7():
    check([6, 12, 11, -7])


def test_random_8():
    check([10, 11, -7, 2, 19, 12, -3, 2, 7])


def test_random_9():
    check([11, 6])


def test_random_10():
    check([-4, 5, -5, 7, 5, 8, 15, 20, -5])


def test_random_11():
    check([-8, 18, 0, 11, 3, 15, 10])


def test_random_12():
    check([10, -6, 2])


def test_random_13():
    check([10, 4, -7, 20])


def test_random_14():
    check([3, 14, 19, 13, 20, 5, 14, 7])


def test_random_15():
    check([-6, -9])


def test_random_16():
    check([4, 18, 19])


def test_random_17():
    check([19, -8])


def test_random_18():
    check([0, -5, -2, -4, 0, 8, 5])


def test_random_19():
    check([4, 6, 17, 7, 8, 3])


def test_random_20():
    check([8, 13])


def test_random_21():
    check([-3, 12, -2, 11, 7, 8, 17, 19])


def test_random_22():
    check([-4, 0, 15, -1, 8, -4])


def test_random_23():
    check([13, 14, 8, -8, -6])


def test_random_24():
    check([14, 0, -2, 11, 15, -5, 14])


def test_random_25():
    check([-6, 1, -4, -2, 18, 19, -3, 20])


def test_every_call_starts_fresh():
    tests = [test_example, test_two_peaks, test_one_number, test_rising, test_falling, test_two_numbers,
             test_up_and_down, test_two_falling_numbers, test_valley, test_only_the_last,
             test_smallest_possible_number, test_smallest_numbers, test_biggest_at_the_end,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
