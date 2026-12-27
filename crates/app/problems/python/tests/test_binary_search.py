# Tests for binary_search.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from binary_search import search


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
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_not_there():
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_first():
    assert search([1, 2, 3], 1) == 0


def test_last():
    assert search([1, 2, 3], 3) == 2


def test_one_number():
    assert search([5], -5) == -1


def test_few_looks():
    numbers = Counted(list(range(100_000)))
    assert search(numbers, 77_777) == 77_777
    assert numbers.looks < 100, f"looked at {numbers.looks} numbers"


def test_too_big():
    assert search([1, 2, 3], 4) == -1


def test_empty_list():
    assert search([], 5) == -1


def test_too_small():
    assert search([1, 2, 3], 0) == -1


def test_two_numbers():
    assert search([1, 3], 3) == 1


def test_between_two():
    assert search([1, 3], 2) == -1


def test_every_one():
    assert [search([2, 4, 6, 8, 10, 12], n) for n in [2, 4, 6, 8, 10, 12]] == [0, 1, 2, 3, 4, 5]


def test_random_1():
    assert search([-22], -31) == -1


def test_random_2():
    assert search([6, 33], 33) == 1


def test_random_3():
    assert search([-26, -21, -20, -18], 10) == -1


def test_random_4():
    assert search([-40, -36, -13, -3, -2, 0, 5, 17], -40) == 0


def test_random_5():
    assert search([-32, -17, -14, 0, 2, 14, 22, 29, 37], -6) == -1


def test_random_6():
    assert search([-33, -31, -27, -19, -14, -9, -5, 3, 5, 19], 5) == 8


def test_random_7():
    assert search([-40, -35, -28, -24, -14, -10, 8, 23, 24, 27], 23) == 7


def test_random_8():
    assert search([-35, -18, -6, -4, 4, 22, 26, 27, 39], 7) == -1


def test_random_9():
    assert search([-1, 0, 2, 10, 16, 40], 6) == -1


def test_random_10():
    assert search([-39, -33, 5, 9, 11, 24, 29, 33], 24) == 5


def test_random_11():
    assert search([-28, -14, -9], -28) == 0


def test_random_12():
    assert search([-39, -36, -15, 26, 40], 40) == 4


def test_random_13():
    assert search([-1, 13], -1) == 0


def test_random_14():
    assert search([-22, -12, -11, 3, 5, 14, 27, 28, 36, 37], 5) == 4


def test_random_15():
    assert search([-30, 0, 39], 39) == 2


def test_random_16():
    assert search([-12, -4, 4, 13, 18, 28, 37, 40], 40) == 7


def test_random_17():
    assert search([-34, -30, -3, 25], -34) == 0


def test_random_18():
    assert search([-40, -26, -25, -19, -8, 34, 36], -8) == 4


def test_random_19():
    assert search([-23, 28, 40], 40) == 2


def test_random_20():
    assert search([-28, -25, -12], -25) == 1


def test_random_21():
    assert search([-15], -15) == 0


def test_random_22():
    assert search([-34, -8, 6, 10], 6) == 2


def test_random_23():
    assert search([-38, -23, -18, -16, -12, -5, -2, 21, 34, 40], -23) == 1


def test_random_24():
    assert search([-35, -21, -11, -9, 1, 20], -9) == 3


def test_random_25():
    assert search([0, 4], 4) == 1


def test_every_call_starts_fresh():
    tests = [test_example, test_not_there, test_first, test_last, test_one_number, test_too_big,
             test_empty_list, test_too_small, test_two_numbers, test_between_two, test_every_one,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
