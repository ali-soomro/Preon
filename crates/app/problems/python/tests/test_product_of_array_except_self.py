# Tests for product_of_array_except_self.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from product_of_array_except_self import products


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(products([1, 2, 3, 4])) == [24, 12, 8, 6]


def test_one_zero():
    assert plain(products([-1, 1, 0, -3, 3])) == [0, 0, 9, 0, 0]


def test_two_zeros():
    assert plain(products([0, 4, 0])) == [0, 0, 0]


def test_two_numbers():
    assert plain(products([5, 7])) == [7, 5]


def test_long_list():
    assert plain(products([1, -1] * 25_000)) == [1, -1] * 25_000


def test_very_big_numbers():
    assert plain(products([1_000_000_007, 1_000_000_009, 3])) == [3 * 1_000_000_009, 3 * 1_000_000_007, 1_000_000_007 * 1_000_000_009]


def test_zero_at_the_end():
    assert plain(products([2, 3, 0])) == [0, 0, 6]


def test_all_negative():
    assert plain(products([-1, -2, -3])) == [6, 3, 2]


def test_only_ones():
    assert plain(products([1, 1, 1])) == [1, 1, 1]


def test_random_1():
    assert plain(products([0, -5, 3, -3, 1])) == [45, 0, 0, 0, 0]


def test_random_2():
    assert plain(products([4, -1, 3, 2, 2, 5, -1])) == [60, -240, 80, 120, 120, 48, -240]


def test_random_3():
    assert plain(products([-3, -5, 3, 2, -4, -1])) == [-120, -72, 120, 180, -90, -360]


def test_random_4():
    assert plain(products([-1, -4])) == [-4, -1]


def test_random_5():
    assert plain(products([-4, 4, 6, -2, 2, -4])) == [384, -384, -256, 768, -768, 384]


def test_random_6():
    assert plain(products([-1, -5, -4, 3, -4, 0, -6])) == [0, 0, 0, 0, 0, -1440, 0]


def test_random_7():
    assert plain(products([1, 2])) == [2, 1]


def test_random_8():
    assert plain(products([-1, 1])) == [1, -1]


def test_random_9():
    assert plain(products([-4, -5, 5, -4, 4, -2])) == [-800, -640, 640, -800, 800, -1600]


def test_random_10():
    assert plain(products([-2, -6, 3])) == [-18, -6, 12]


def test_random_11():
    assert plain(products([-3, 4, -2, 1, -1])) == [8, -6, 12, -24, 24]


def test_random_12():
    assert plain(products([6, -6])) == [-6, 6]


def test_random_13():
    assert plain(products([-2, -6])) == [-6, -2]


def test_random_14():
    assert plain(products([4, 0, -6, 4])) == [0, -96, 0, 0]


def test_random_15():
    assert plain(products([2, 1, 4, 0, 3, 6, -2])) == [0, 0, 0, -288, 0, 0, 0]


def test_random_16():
    assert plain(products([-4, -2, 4, -4, 2, 5, 2])) == [640, 1280, -640, 640, -1280, -512, -1280]


def test_random_17():
    assert plain(products([2, -6, -1])) == [6, -2, -12]


def test_random_18():
    assert plain(products([3, -2, 5, 3])) == [-30, 45, -18, -30]


def test_random_19():
    assert plain(products([4, 4, 0, 0])) == [0, 0, 0, 0]


def test_random_20():
    assert plain(products([1, 1, 0, -6, -5, -4])) == [0, 0, -120, 0, 0, 0]


def test_random_21():
    assert plain(products([1, 5, -5, -3, 0])) == [0, 0, 0, 0, 75]


def test_random_22():
    assert plain(products([1, 4, -2, -3, 3, -6, -2])) == [864, 216, -432, -288, 288, -144, -432]


def test_random_23():
    assert plain(products([-3, 0])) == [0, -3]


def test_random_24():
    assert plain(products([-5, 6])) == [6, -5]


def test_random_25():
    assert plain(products([3, -4, -1, 6, -6, -3, 3])) == [1296, -972, -3888, 648, -648, -1296, 1296]


def test_every_call_starts_fresh():
    tests = [test_example, test_one_zero, test_two_zeros, test_two_numbers, test_zero_at_the_end,
             test_all_negative, test_only_ones, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
