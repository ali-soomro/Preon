# Tests for search_a_2d_matrix.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from search_a_2d_matrix import contains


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
    assert contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3) == True


def test_not_there():
    assert contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 13) == False


def test_between_two_rows():
    assert contains([[1, 3], [10, 11]], 8) == False


def test_the_first():
    assert contains([[1, 3], [10, 11]], 1) == True


def test_the_last():
    assert contains([[1, 3], [10, 11]], 11) == True


def test_too_big():
    assert contains([[1, 3], [10, 11]], 12) == False


def test_one_number():
    assert contains([[1]], 1) == True


def test_few_looks():
    for target, there in [(249_998, True), (1, True), (-1, False)]:
        rows = [Counted(range(row * 500, row * 500 + 500)) for row in range(500)]
        assert contains(list(rows), target) == there
        looks = sum(row.looks for row in rows)
        assert looks <= 20_000, f"you looked at {looks} numbers"


def test_last_of_a_wide_grid():
    assert contains([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 60) == True


def test_one_row():
    assert contains([[1, 3, 5]], 5) == True


def test_one_column():
    assert contains([[1], [3], [5]], 3) == True


def test_one_column_not_there():
    assert contains([[1], [3], [5]], 4) == False


def test_too_small():
    assert contains([[1, 3], [10, 11]], 0) == False


def test_last_in_its_row():
    assert contains([[1, 3, 5], [10, 11, 16], [23, 30, 34]], 16) == True


def test_first_in_its_row():
    assert contains([[1, 3, 5], [10, 11, 16], [23, 30, 34]], 23) == True


def test_random_1():
    assert contains([[-9], [25], [35]], 35) == True


def test_random_2():
    assert contains([[-20, -7, 1, 44]], -20) == True


def test_random_3():
    assert contains([[-20, -19, -8, -2], [4, 6, 15, 25]], 18) == False


def test_random_4():
    assert contains([[-14, 0, 3, 10], [36, 46, 49, 54]], 41) == False


def test_random_5():
    assert contains([[-14, -13, -11, -9], [3, 5, 7, 15], [24, 33, 41, 44]], 16) == False


def test_random_6():
    assert contains([[-9, 0], [1, 20], [41, 46], [57, 58]], 29) == False


def test_random_7():
    assert contains([[-20, -2], [12, 26], [53, 58]], 53) == True


def test_random_8():
    assert contains([[-18, -4, -2, -1], [6, 12, 18, 31], [37, 42, 51, 59]], 42) == True


def test_random_9():
    assert contains([[-14, -7, -5, -1], [1, 8, 12, 13], [15, 22, 25, 30], [40, 41, 45, 51]], 52) == False


def test_random_10():
    assert contains([[46]], 54) == False


def test_random_11():
    assert contains([[-18, -8, 32, 50]], 40) == False


def test_random_12():
    assert contains([[13, 38]], 38) == True


def test_random_13():
    assert contains([[-9], [37], [47]], -9) == True


def test_random_14():
    assert contains([[-14], [-8]], -14) == True


def test_random_15():
    assert contains([[-5, 0], [2, 4], [10, 27], [37, 44]], -1) == False


def test_random_16():
    assert contains([[-5, -4, -1], [2, 13, 15], [16, 17, 22], [23, 36, 46]], -16) == False


def test_random_17():
    assert contains([[-16, -2, 2], [10, 19, 30], [35, 51, 52]], -6) == False


def test_random_18():
    assert contains([[-2], [31]], -2) == True


def test_random_19():
    assert contains([[-13, 19]], 37) == False


def test_random_20():
    assert contains([[34]], 12) == False


def test_random_21():
    assert contains([[-17, -10, -6, -4], [3, 5, 9, 15], [16, 17, 21, 44]], 9) == True


def test_random_22():
    assert contains([[42]], -15) == False


def test_random_23():
    assert contains([[4, 14], [20, 28], [49, 52]], 28) == True


def test_random_24():
    assert contains([[-12, 5], [6, 38], [52, 56]], 38) == True


def test_random_25():
    assert contains([[-19, -17, -15, -6], [-3, 3, 8, 9], [11, 20, 31, 32], [47, 50, 55, 58]], -3) == True


def test_every_call_starts_fresh():
    tests = [test_example, test_not_there, test_between_two_rows, test_the_first, test_the_last,
             test_too_big, test_one_number, test_last_of_a_wide_grid, test_one_row, test_one_column,
             test_one_column_not_there, test_too_small, test_last_in_its_row, test_first_in_its_row,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
