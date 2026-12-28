# Tests for search_insert_position.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from search_insert_position import insert_position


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


def test_after_the_only_one():
    assert insert_position([4], 9) == 1


def test_before_the_only_one():
    assert insert_position([4], 1) == 0


def test_just_before_the_last():
    assert insert_position([1, 3, 5], 4) == 2


def test_biggest_number():
    assert insert_position([1, 3, 2_147_483_647], 2_147_483_647) == 2


def test_every_place():
    assert [insert_position([2, 4, 6, 8], n) for n in [1, 2, 3, 4, 5, 6, 7, 8, 9]] == [0, 0, 1, 1, 2, 2, 3, 3, 4]


def test_random_1():
    assert insert_position([-26, -23, -22, -18, -17, 5, 22, 26], -25) == 1


def test_random_2():
    assert insert_position([-9, -6, 1, 7, 18, 39, 40], 7) == 3


def test_random_3():
    assert insert_position([-35, -29, -28, -16, -9, 0, 12, 15, 34], 23) == 8


def test_random_4():
    assert insert_position([-29, -19, -15, -4, -2, 8, 9, 12, 15, 23], -4) == 3


def test_random_5():
    assert insert_position([-19], -3) == 1


def test_random_6():
    assert insert_position([-39, -23, -11, 5, 9, 13, 15, 31, 33, 36], 36) == 9


def test_random_7():
    assert insert_position([-39, -16, -6, -5, 6, 8, 9, 20, 28], -32) == 1


def test_random_8():
    assert insert_position([-16, -15, -12], -15) == 1


def test_random_9():
    assert insert_position([-26, -19, 3, 4, 6, 9, 11, 39], 29) == 7


def test_random_10():
    assert insert_position([-19, -14, 3, 4, 7, 10, 18, 21, 36, 40], 40) == 9


def test_random_11():
    assert insert_position([-15, -9, 9, 18, 26, 28], 26) == 4


def test_random_12():
    assert insert_position([-35, -29, -28, -22, 20, 21], 38) == 6


def test_random_13():
    assert insert_position([-27, -5, 1, 14], 42) == 4


def test_random_14():
    assert insert_position([-28, -18, 21, 24, 27, 31], 32) == 6


def test_random_15():
    assert insert_position([-35, -31, -17, 11, 29], 29) == 4


def test_random_16():
    assert insert_position([27], -29) == 0


def test_random_17():
    assert insert_position([-18, -10], -10) == 1


def test_random_18():
    assert insert_position([-18, 4, 10, 30, 31], 31) == 4


def test_random_19():
    assert insert_position([-30, -29, -2, 10, 17, 21, 25, 36, 37], -2) == 2


def test_random_20():
    assert insert_position([-35, 22, 24], 29) == 3


def test_random_21():
    assert insert_position([-40, -39, -6, 13, 21, 22, 29, 30, 36, 40], -45) == 0


def test_random_22():
    assert insert_position([-28, -27, -5, -3, 10, 31, 40], -31) == 0


def test_random_23():
    assert insert_position([25], 8) == 0


def test_random_24():
    assert insert_position([-32, -1, 0], 40) == 3


def test_random_25():
    assert insert_position([-40, -34], 21) == 2


def test_every_call_starts_fresh():
    tests = [test_example, test_in_between, test_at_the_end, test_at_the_start, test_one_number,
             test_the_last, test_after_the_only_one, test_before_the_only_one,
             test_just_before_the_last, test_biggest_number, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
