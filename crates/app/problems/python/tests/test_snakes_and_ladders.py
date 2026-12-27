# Tests for snakes_and_ladders.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from snakes_and_ladders import fewest_rolls


def test_example():
    assert fewest_rolls([[-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1], [-1, -1, -1, -1, -1, -1], [-1, 35, -1, -1, 13, -1], [-1, -1, -1, -1, -1, -1], [-1, 15, -1, -1, -1, -1]]) == 4


def test_small_board():
    assert fewest_rolls([[-1, -1], [-1, 3]]) == 1


def test_no_snakes_or_ladders():
    assert fewest_rolls([[-1] * 5 for _ in range(5)]) == 4


def test_ladder_to_the_end():
    assert fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1], [-1, 16, -1, -1]]) == 1


def test_always_back_to_the_start():
    assert fewest_rolls([[1, -1, -1], [1, 1, 1], [-1, 1, 1]]) == -1


def test_one_ladder_per_roll():
    assert fewest_rolls([[-1, -1, -1, -1], [16, -1, -1, -1], [-1, -1, -1, -1], [-1, 9, -1, -1]]) == 2


def test_second_row_goes_left():
    assert fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, 16], [-1, -1, -1, -1]]) == 1


def test_odd_number_of_rows():
    assert fewest_rolls([[-1, -1, -1], [-1, -1, -1], [-1, -1, 9]]) == 1


def test_down_a_snake_is_quickest():
    assert fewest_rolls([[-1] * 7, [-1] * 7, [17] + [-1] * 6, [-1] * 6 + [49], [-1] * 7, [-1] * 7, [-1, 25, -1, -1, -1, -1, -1]]) == 3


def test_two_by_two():
    assert fewest_rolls([[-1, -1], [-1, -1]]) == 1


def test_three_by_three():
    assert fewest_rolls([[-1] * 3 for _ in range(3)]) == 2


def test_ladder_just_too_far():
    assert fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [16, -1, -1, -1], [-1, -1, -1, -1]]) == 2


def test_over_a_wall_of_snakes():
    assert fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, -1], [1, 1, 1, 1], [-1, -1, -1, -1]]) == 3


def test_six_snakes_in_a_row():
    assert fewest_rolls([[-1, -1, -1, -1], [1, 1, -1, -1], [1, 1, 1, 1], [-1, -1, -1, -1]]) == -1


def test_random_1():
    assert fewest_rolls([[6, -1, -1], [3, 3, -1], [-1, 7, 4]]) == 2


def test_random_2():
    assert fewest_rolls([[-1, -1, -1, -1, -1], [-1, -1, 20, -1, -1], [4, 15, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, 23, 18, 13]]) == 2


def test_random_3():
    assert fewest_rolls([[-1, -1, -1, 6, -1], [-1, -1, -1, -1, 19], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]) == 4


def test_random_4():
    assert fewest_rolls([[-1, 7, -1], [-1, 4, 1], [-1, -1, -1]]) == 2


def test_random_5():
    assert fewest_rolls([[-1, 3, -1], [-1, -1, -1], [-1, 9, 1]]) == 1


def test_random_6():
    assert fewest_rolls([[3, 6, -1], [1, 7, 2], [-1, 3, -1]]) == 2


def test_random_7():
    assert fewest_rolls([[-1, -1, -1, -1], [-1, -1, -1, 10], [15, -1, 3, -1], [-1, 3, -1, 15]]) == 2


def test_random_8():
    assert fewest_rolls([[11, -1, -1, 20, -1], [17, -1, 20, 16, -1], [-1, -1, 16, -1, -1], [-1, 12, -1, -1, -1], [-1, -1, -1, 5, -1]]) == 4


def test_random_9():
    assert fewest_rolls([[-1, -1, -1, -1], [12, -1, 5, -1], [-1, -1, -1, -1], [-1, -1, -1, -1]]) == 3


def test_random_10():
    assert fewest_rolls([[-1, 3, -1, -1], [-1, 15, -1, -1], [-1, -1, -1, -1], [-1, 4, -1, 1]]) == 3


def test_random_11():
    assert fewest_rolls([[-1, 4, 13, -1], [-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, 5]]) == 3


def test_random_12():
    assert fewest_rolls([[-1, -1, -1, 25, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, 25], [-1, -1, -1, 23, -1]]) == 1


def test_random_13():
    assert fewest_rolls([[4, -1, 10, 3, -1], [-1, -1, -1, -1, 22], [1, -1, -1, -1, -1], [14, -1, 3, -1, -1], [-1, 17, -1, -1, -1]]) == 3


def test_random_14():
    assert fewest_rolls([[-1, -1, 3, -1], [12, 4, -1, -1], [-1, -1, -1, 16], [-1, 4, -1, -1]]) == 1


def test_random_15():
    assert fewest_rolls([[1, 9, -1], [5, 3, 9], [-1, 6, -1]]) == 1


def test_random_16():
    assert fewest_rolls([[3, 5, -1], [9, 8, 3], [-1, -1, -1]]) == 1


def test_random_17():
    assert fewest_rolls([[-1, -1, 1, -1], [-1, -1, -1, -1], [15, -1, -1, -1], [-1, -1, -1, -1]]) == 3


def test_random_18():
    assert fewest_rolls([[-1, -1, -1, 8, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [4, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]) == 4


def test_random_19():
    assert fewest_rolls([[-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [18, -1, -1, -1, -1], [11, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]) == 4


def test_random_20():
    assert fewest_rolls([[-1, 21, -1, 11, -1], [-1, -1, -1, -1, 4], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]) == 4


def test_random_21():
    assert fewest_rolls([[-1, -1, -1, -1, -1], [-1, 18, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, 1, -1, -1], [-1, -1, -1, -1, -1]]) == 5


def test_random_22():
    assert fewest_rolls([[10, -1, -1, 2, -1], [-1, 3, 17, -1, -1], [-1, -1, 7, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]) == 5


def test_random_23():
    assert fewest_rolls([[-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, 2, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]) == 5


def test_random_24():
    assert fewest_rolls([[17, -1, -1, -1, -1], [-1, 11, -1, -1, -1], [-1, -1, -1, -1, -1], [7, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]) == 5


def test_random_25():
    assert fewest_rolls([[-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, 6, -1], [-1, -1, -1, -1, -1]]) == 5


def test_every_call_starts_fresh():
    tests = [test_example, test_small_board, test_no_snakes_or_ladders, test_ladder_to_the_end,
             test_always_back_to_the_start, test_one_ladder_per_roll, test_second_row_goes_left,
             test_odd_number_of_rows, test_down_a_snake_is_quickest, test_two_by_two,
             test_three_by_three, test_ladder_just_too_far, test_over_a_wall_of_snakes,
             test_six_snakes_in_a_row, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
