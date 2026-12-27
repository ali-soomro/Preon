# Tests for find_minimum_in_rotated_sorted_array.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from find_minimum_in_rotated_sorted_array import smallest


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
