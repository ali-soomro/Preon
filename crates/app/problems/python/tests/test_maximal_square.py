# Tests for maximal_square.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from maximal_square import biggest_square


def test_example():
    assert biggest_square(["10100", "10111", "11111", "10010"]) == 4


def test_only_single_ones():
    assert biggest_square(["01", "10"]) == 1


def test_no_ones():
    assert biggest_square(["0"]) == 0


def test_one_cell():
    assert biggest_square(["1"]) == 1


def test_three_by_three():
    assert biggest_square(["0111", "1111", "0111"]) == 9


def test_a_wide_block():
    assert biggest_square(["1111", "1111"]) == 4


def test_a_hole_in_the_middle():
    assert biggest_square(["111", "101", "111"]) == 1


def test_big_grid():
    assert biggest_square(["1" * 200] * 200) == 40_000


def test_a_hole_at_the_side():
    assert biggest_square(["111", "110", "111"]) == 4


def test_one_row():
    assert biggest_square(["1111"]) == 1


def test_one_column():
    assert biggest_square(["1", "1", "1"]) == 1


def test_bottom_right_corner():
    assert biggest_square(["000", "011", "011"]) == 4


def test_top_left_corner():
    assert biggest_square(["110", "110", "000"]) == 4


def test_a_step_missing():
    assert biggest_square(["0111", "1111", "1110"]) == 4


def test_all_but_the_first():
    assert biggest_square(["011", "111", "111"]) == 4


def test_random_1():
    assert biggest_square(['0111011', '0011111']) == 4


def test_random_2():
    assert biggest_square(['0111', '1111', '1101', '1111', '1111', '1111']) == 9


def test_random_3():
    assert biggest_square(['111111', '111111', '111101', '111111', '111101']) == 16


def test_random_4():
    assert biggest_square(['11', '11', '11', '01', '11', '11']) == 4


def test_random_5():
    assert biggest_square(['011', '111', '111', '011', '111', '111']) == 4


def test_random_6():
    assert biggest_square(['1110111', '0111111', '1111111', '1111110']) == 9


def test_random_7():
    assert biggest_square(['111', '111']) == 4


def test_random_8():
    assert biggest_square(['1111', '1111', '1110', '1110', '1111', '1111', '1111']) == 9


def test_random_9():
    assert biggest_square(['1111', '1110', '1111', '1111', '1011', '1111']) == 9


def test_random_10():
    assert biggest_square(['11111', '11111', '11111', '01101']) == 9


def test_random_11():
    assert biggest_square(['00111', '01111', '11111', '11111', '01111', '11111']) == 16


def test_random_12():
    assert biggest_square(['1', '1']) == 1


def test_random_13():
    assert biggest_square(['1111', '1111', '0100', '1111', '1011']) == 4


def test_random_14():
    assert biggest_square(['011111', '111111', '111111', '101111', '010111']) == 16


def test_random_15():
    assert biggest_square(['110111']) == 1


def test_random_16():
    assert biggest_square(['1', '1', '1', '1', '1', '1']) == 1


def test_random_17():
    assert biggest_square(['01111', '11111', '11111', '11111', '11011']) == 16


def test_random_18():
    assert biggest_square(['1', '1', '1', '0']) == 1


def test_random_19():
    assert biggest_square(['1']) == 1


def test_random_20():
    assert biggest_square(['1101011', '1111111', '1111111', '1111111', '1111101', '1111011']) == 16


def test_random_21():
    assert biggest_square(['1111111', '1111110', '1111111', '1111111', '1111111', '1111111']) == 36


def test_random_22():
    assert biggest_square(['11111', '11111', '11111', '11111', '11111']) == 25


def test_random_23():
    assert biggest_square(['0']) == 0


def test_random_24():
    assert biggest_square(['0', '0']) == 0


def test_random_25():
    assert biggest_square(['11011', '11111', '11111', '11111', '11111', '11111', '11111']) == 25


def test_every_call_starts_fresh():
    tests = [test_example, test_only_single_ones, test_no_ones, test_one_cell, test_three_by_three,
             test_a_wide_block, test_a_hole_in_the_middle, test_a_hole_at_the_side, test_one_row,
             test_one_column, test_bottom_right_corner, test_top_left_corner, test_a_step_missing,
             test_all_but_the_first, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
