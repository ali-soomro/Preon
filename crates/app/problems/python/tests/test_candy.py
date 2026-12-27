# Tests for candy.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from candy import fewest_sweets


def test_example():
    assert fewest_sweets([1, 0, 2]) == 5


def test_equal_neighbours():
    assert fewest_sweets([1, 2, 2]) == 4


def test_one_child():
    assert fewest_sweets([3]) == 1


def test_falling():
    assert fewest_sweets([5, 4, 3, 2, 1]) == 15


def test_all_equal():
    assert fewest_sweets([2, 2, 2]) == 3


def test_up_and_then_down():
    assert fewest_sweets([1, 3, 4, 5, 2]) == 11


def test_two_hills():
    assert fewest_sweets([1, 2, 87, 87, 87, 2, 1]) == 13


def test_many_children():
    assert fewest_sweets(list(range(5_000, 0, -1)) * 10) == 125_025_000


def test_both_sides_equally_long():
    assert fewest_sweets([1, 2, 1]) == 4


def test_two_children():
    assert fewest_sweets([4, 9]) == 3


def test_a_valley():
    assert fewest_sweets([3, 2, 1, 2, 3]) == 11


def test_longer_way_down():
    assert fewest_sweets([1, 2, 4, 3, 2, 1]) == 13


def test_longer_way_up():
    assert fewest_sweets([1, 2, 3, 4, 2, 1]) == 13


def test_equal_at_the_top():
    assert fewest_sweets([1, 3, 3, 1]) == 6


def test_equal_on_the_way_down():
    assert fewest_sweets([4, 3, 3, 2]) == 6


def test_rising():
    assert fewest_sweets([1, 2, 3, 4]) == 10


def test_random_1():
    assert fewest_sweets([3, 5]) == 3


def test_random_2():
    assert fewest_sweets([0, 3, 3, 1, 1, 1, 3]) == 10


def test_random_3():
    assert fewest_sweets([5, 1, 1, 2, 4]) == 9


def test_random_4():
    assert fewest_sweets([4, 6, 6, 4, 6, 5]) == 9


def test_random_5():
    assert fewest_sweets([5, 4]) == 3


def test_random_6():
    assert fewest_sweets([4, 4, 2, 6, 2, 0, 5, 6, 6]) == 16


def test_random_7():
    assert fewest_sweets([1, 5, 5, 6, 5]) == 7


def test_random_8():
    assert fewest_sweets([4, 3, 4, 6, 5, 1, 0, 4]) == 17


def test_random_9():
    assert fewest_sweets([2, 4, 1, 1, 4, 1]) == 8


def test_random_10():
    assert fewest_sweets([2, 4, 5]) == 6


def test_random_11():
    assert fewest_sweets([6, 1, 0, 6, 5, 5, 5, 6]) == 13


def test_random_12():
    assert fewest_sweets([4, 5, 1, 4]) == 6


def test_random_13():
    assert fewest_sweets([3, 5, 6]) == 6


def test_random_14():
    assert fewest_sweets([2, 6, 3, 1, 5, 4]) == 10


def test_random_15():
    assert fewest_sweets([6, 3, 4, 5, 2, 5, 5]) == 12


def test_random_16():
    assert fewest_sweets([4, 5, 2, 4, 5, 0, 4, 2]) == 13


def test_random_17():
    assert fewest_sweets([2, 2, 4, 4, 6, 5, 2, 4]) == 13


def test_random_18():
    assert fewest_sweets([6, 6, 3, 0, 3, 3, 6, 5, 1]) == 16


def test_random_19():
    assert fewest_sweets([2, 6, 0, 2, 4, 5, 1]) == 14


def test_random_20():
    assert fewest_sweets([0, 3, 4, 5, 0, 5]) == 13


def test_random_21():
    assert fewest_sweets([5, 5, 0, 1, 3, 5]) == 13


def test_random_22():
    assert fewest_sweets([5, 6, 5, 0, 0, 4, 5, 5, 4]) == 16


def test_random_23():
    assert fewest_sweets([3, 4, 1, 2, 3, 4, 6]) == 18


def test_random_24():
    assert fewest_sweets([0, 3, 5, 1, 4, 3, 6]) == 12


def test_random_25():
    assert fewest_sweets([6, 1]) == 3


def test_every_call_starts_fresh():
    tests = [test_example, test_equal_neighbours, test_one_child, test_falling, test_all_equal,
             test_up_and_then_down, test_two_hills, test_both_sides_equally_long, test_two_children,
             test_a_valley, test_longer_way_down, test_longer_way_up, test_equal_at_the_top,
             test_equal_on_the_way_down, test_rising, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
