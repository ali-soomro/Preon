# Tests for search_in_rotated_sorted_array.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from search_in_rotated_sorted_array import search


class Counted:
    """Like a list, but it counts how many numbers are looked at."""

    def __init__(self, items):
        self.items, self.looks = items, 0

    def __len__(self):
        return len(self.items)

    def __getitem__(self, i):
        self.looks += len(self.items[i]) if isinstance(i, slice) else 1
        return self.items[i]


def test_example():
    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4


def test_not_there():
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1


def test_one_number():
    assert search([1], 1) == 0


def test_not_moved():
    assert search([1, 2, 3, 4], 4) == 3


def test_two_numbers():
    assert search([3, 1], 1) == 1


def test_every_one():
    numbers = [6, 7, 9, 1, 2, 3, 5]
    assert [search(numbers, n) for n in numbers] == [0, 1, 2, 3, 4, 5, 6]


def test_few_looks():
    numbers = Counted(list(range(50_000, 100_000)) + list(range(50_000)))
    assert search(numbers, 40_000) == 90_000
    assert numbers.looks < 200, f"looked at {numbers.looks} numbers"


def test_one_number_not_there():
    assert search([1], 0) == -1


def test_the_smallest():
    assert search([5, 6, 1, 2, 3], 1) == 2


def test_the_biggest():
    assert search([5, 6, 1, 2, 3], 6) == 1


def test_between_the_ends():
    assert search([5, 6, 1, 2, 3], 4) == -1


def test_random_1():
    assert search([12, 24, -18, -13, -11], 24) == 1


def test_random_2():
    assert search([34, -9, -3, -2, 12, 23], -2) == 3


def test_random_3():
    assert search([33, -20, -19, -15, -6, 20, 25, 26], -20) == 1


def test_random_4():
    assert search([21, 29, -11, -1, 11, 16], 29) == 1


def test_random_5():
    assert search([19, -13, -1, 2, 11], -9) == -1


def test_random_6():
    assert search([11, 15, 39, -14, -12, 9], -22) == -1


def test_random_7():
    assert search([38, -12, -10, -7, -4, 14, 29, 31], -4) == 4


def test_random_8():
    assert search([5, 17, 30, 35, -9, 4], -9) == 4


def test_random_9():
    assert search([8, -13, -10], -20) == -1


def test_random_10():
    assert search([35, -12, -2, 4, 11, 20, 26, 32], 39) == -1


def test_random_11():
    assert search([-2, 13, 39], 29) == -1


def test_random_12():
    assert search([24, -3], -3) == 1


def test_random_13():
    assert search([4, 29, -14, -6], 4) == 0


def test_random_14():
    assert search([-7, 4, 25, 35, 37, -15], -15) == 5


def test_random_15():
    assert search([37, -16, -5, -1, 3, 17, 30], -16) == 1


def test_random_16():
    assert search([40, -10, 20, 33, 36, 37], 36) == 4


def test_random_17():
    assert search([-8, 16, 22, 34, 37, -12], 37) == 4


def test_random_18():
    assert search([0, 5, 37, -6, -5], -6) == 3


def test_random_19():
    assert search([21, 29, 1, 6, 17], 17) == 4


def test_random_20():
    assert search([39, 40, 11, 25, 37], 25) == 3


def test_random_21():
    assert search([13, 34, 39, -13], 13) == 0


def test_random_22():
    assert search([34, 3, 9], 9) == 2


def test_random_23():
    assert search([1, 26, -6, 0], -6) == 2


def test_random_24():
    assert search([30, 31, -18, -5, 6, 10, 23, 26], 23) == 6


def test_random_25():
    assert search([22, 30, 31, 38, -14], 22) == 0


def test_every_call_starts_fresh():
    tests = [test_example, test_not_there, test_one_number, test_not_moved, test_two_numbers,
             test_one_number_not_there, test_the_smallest, test_the_biggest, test_between_the_ends,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
