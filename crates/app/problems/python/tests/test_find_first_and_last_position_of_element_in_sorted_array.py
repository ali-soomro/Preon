# Tests for find_first_and_last_position_of_element_in_sorted_array.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from find_first_and_last_position_of_element_in_sorted_array import positions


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


def test_few_looks_near_the_end():
    numbers = Counted(range(100_000))
    first, last = positions(numbers, 99_998)
    assert (first, last) == (99_998, 99_998)
    first, last = positions(numbers, 200_000)
    assert (first, last) == (-1, -1)
    assert numbers.looks <= 400, f"you looked at the list {numbers.looks} times"


def test_at_the_start():
    assert plain(positions([3, 3, 4], 3)) == [0, 1]


def test_too_small():
    assert plain(positions([1, 2], 0)) == [-1, -1]


def test_one_number():
    assert plain(positions([5], 5)) == [0, 0]


def test_one_other_number():
    assert plain(positions([5], 4)) == [-1, -1]


def test_negative_numbers():
    assert plain(positions([-3, -3, -3, 0], -3)) == [0, 2]


def test_biggest_number():
    assert plain(positions([1, 2_147_483_647, 2_147_483_647], 2_147_483_647)) == [1, 2]


def test_random_1():
    assert plain(positions([1, 2, 3, 3, 3, 4, 4, 4, 5, 5, 6], 5)) == [8, 9]


def test_random_2():
    assert plain(positions([1, 1, 3, 5, 5, 5, 6, 6], 8)) == [-1, -1]


def test_random_3():
    assert plain(positions([1, 1, 1, 1, 3, 4, 4, 4], 1)) == [0, 3]


def test_random_4():
    assert plain(positions([0, 0, 1, 1, 2, 2, 2, 3, 3, 5, 5, 6], 1)) == [2, 3]


def test_random_5():
    assert plain(positions([1, 4, 5, 6, 6], 1)) == [0, 0]


def test_random_6():
    assert plain(positions([3, 3, 5], 5)) == [2, 2]


def test_random_7():
    assert plain(positions([0, 1, 2, 2, 2, 5, 5, 5, 6, 6], 2)) == [2, 4]


def test_random_8():
    assert plain(positions([0, 1, 1, 2, 3, 3, 6], 0)) == [0, 0]


def test_random_9():
    assert plain(positions([0, 2, 5], 0)) == [0, 0]


def test_random_10():
    assert plain(positions([0, 2, 3, 4, 4, 4, 5, 6, 6], 6)) == [7, 8]


def test_random_11():
    assert plain(positions([1], 1)) == [0, 0]


def test_random_12():
    assert plain(positions([0, 2, 2, 3, 4, 6, 6, 6], 2)) == [1, 2]


def test_random_13():
    assert plain(positions([1, 1, 2, 2, 4, 4, 6], 1)) == [0, 1]


def test_random_14():
    assert plain(positions([3], 3)) == [0, 0]


def test_random_15():
    assert plain(positions([3, 5, 5], 5)) == [1, 2]


def test_random_16():
    assert plain(positions([0, 0, 0, 1, 2, 5, 6], 1)) == [3, 3]


def test_random_17():
    assert plain(positions([1, 1, 1, 5, 6, 6], 1)) == [0, 2]


def test_random_18():
    assert plain(positions([0, 1, 1, 3, 4], 3)) == [3, 3]


def test_random_19():
    assert plain(positions([3, 5, 6, 6], 6)) == [2, 3]


def test_random_20():
    assert plain(positions([0, 0, 3, 4, 4], 3)) == [2, 2]


def test_random_21():
    assert plain(positions([0, 1, 1, 1, 2, 3, 4, 4], 4)) == [6, 7]


def test_random_22():
    assert plain(positions([0, 0, 1, 2, 2, 2, 3, 3, 4, 4, 5, 6], 1)) == [2, 2]


def test_random_23():
    assert plain(positions([0, 0, 1, 2, 2, 2, 2, 3, 5, 5, 5, 6], 0)) == [0, 1]


def test_random_24():
    assert plain(positions([0, 1, 2, 2, 4, 4, 5, 5, 5, 6, 6, 6], 4)) == [4, 5]


def test_random_25():
    assert plain(positions([4], 8)) == [-1, -1]


def test_every_call_starts_fresh():
    tests = [test_example, test_not_there, test_empty_list, test_only_once, test_all_equal,
             test_at_the_end, test_too_big, test_at_the_start, test_too_small, test_one_number,
             test_one_other_number, test_negative_numbers, test_biggest_number, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
