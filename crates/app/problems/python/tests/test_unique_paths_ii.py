# Tests for unique_paths_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from unique_paths_ii import count_paths


def test_example():
    assert count_paths([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2


def test_two_by_two():
    assert count_paths([[0, 1], [0, 0]]) == 1


def test_start_is_blocked():
    assert count_paths([[1, 0], [0, 0]]) == 0


def test_end_is_blocked():
    assert count_paths([[0, 0], [0, 1]]) == 0


def test_blocked_row():
    assert count_paths([[0, 1, 0]]) == 0


def test_nothing_blocked():
    assert count_paths([[0] * 7 for _ in range(3)]) == 28


def test_blocked_edge():
    assert count_paths([[0, 1, 0], [0, 0, 0]]) == 1


def test_one_cell():
    assert count_paths([[0]]) == 1


def test_big_grid():
    assert count_paths([[0] * 18 for _ in range(18)]) == 2_333_606_220


def test_blocked_in_the_first_column():
    assert count_paths([[0, 0], [1, 0], [0, 0]]) == 1


def test_one_blocked_cell():
    assert count_paths([[1]]) == 0


def test_one_free_row():
    assert count_paths([[0, 0, 0, 0]]) == 1


def test_one_free_column():
    assert count_paths([[0], [0], [0]]) == 1


def test_wall_across():
    assert count_paths([[0, 0, 0], [1, 1, 1], [0, 0, 0]]) == 0


def test_one_gap_in_the_wall():
    assert count_paths([[0, 0, 0], [1, 0, 1], [0, 0, 0]]) == 1


def test_only_the_edge():
    assert count_paths([[0, 0, 0], [0, 1, 1], [0, 0, 0]]) == 1


def test_huge_grid():
    assert count_paths([[0] * 30 for _ in range(30)]) == 30_067_266_499_541_040


def test_random_1():
    assert count_paths([[1, 0, 0, 0], [1, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]) == 0


def test_random_2():
    assert count_paths([[0, 1], [0, 0], [0, 0], [1, 1], [0, 0], [0, 0]]) == 0


def test_random_3():
    assert count_paths([[1, 0, 1, 0, 0], [0, 0, 0, 0, 0], [0, 1, 1, 0, 0], [0, 0, 0, 1, 1], [0, 1, 0, 0, 0], [0, 0, 0, 0, 0]]) == 0


def test_random_4():
    assert count_paths([[0, 1, 0, 0, 0, 0], [0, 0, 1, 1, 1, 0], [0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]) == 51


def test_random_5():
    assert count_paths([[1, 0, 0, 0], [0, 0, 0, 0]]) == 0


def test_random_6():
    assert count_paths([[1, 0, 0], [0, 0, 1], [1, 0, 1], [0, 0, 0], [0, 0, 1]]) == 0


def test_random_7():
    assert count_paths([[0, 0, 0, 0, 0, 0]]) == 1


def test_random_8():
    assert count_paths([[0, 0, 0], [0, 0, 0], [1, 0, 0]]) == 5


def test_random_9():
    assert count_paths([[0, 0, 0, 0], [1, 0, 0, 0], [1, 1, 0, 0]]) == 5


def test_random_10():
    assert count_paths([[0, 0, 0, 0, 1, 1], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]) == 18


def test_random_11():
    assert count_paths([[0, 0, 0]]) == 1


def test_random_12():
    assert count_paths([[0, 0, 1], [1, 0, 0], [0, 0, 0]]) == 2


def test_random_13():
    assert count_paths([[0, 0, 0, 0, 1], [0, 0, 0, 0, 0]]) == 4


def test_random_14():
    assert count_paths([[0, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [1, 0, 0, 0]]) == 1


def test_random_15():
    assert count_paths([[0, 1], [0, 0], [0, 0], [1, 0]]) == 2


def test_random_16():
    assert count_paths([[0, 1, 0, 0, 0], [0, 0, 0, 0, 0], [0, 1, 1, 0, 0], [0, 0, 0, 0, 0]]) == 4


def test_random_17():
    assert count_paths([[0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 0, 0], [0, 1, 0, 0]]) == 10


def test_random_18():
    assert count_paths([[0, 1], [0, 0], [0, 0], [0, 0], [0, 0]]) == 4


def test_random_19():
    assert count_paths([[0, 0, 1, 0], [0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0]]) == 10


def test_random_20():
    assert count_paths([[0, 0, 0, 1, 1, 0], [1, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 1, 0], [0, 0, 0, 0, 0, 0]]) == 29


def test_random_21():
    assert count_paths([[0, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 0, 0, 0]]) == 48


def test_random_22():
    assert count_paths([[0, 0, 0], [0, 1, 0]]) == 1


def test_random_23():
    assert count_paths([[0, 0, 1, 0, 1], [0, 0, 0, 0, 1], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 1, 0, 1, 0], [0, 1, 1, 0, 0]]) == 23


def test_random_24():
    assert count_paths([[0, 0, 0, 0, 0], [1, 0, 0, 0, 1], [0, 0, 0, 1, 1], [0, 0, 0, 0, 0]]) == 4


def test_random_25():
    assert count_paths([[0, 0, 0, 1, 0], [0, 0, 0, 0, 0], [1, 0, 0, 0, 0], [0, 0, 0, 0, 0]]) == 26


def test_every_call_starts_fresh():
    tests = [test_example, test_two_by_two, test_start_is_blocked, test_end_is_blocked,
             test_blocked_row, test_nothing_blocked, test_blocked_edge, test_one_cell, test_big_grid,
             test_blocked_in_the_first_column, test_one_blocked_cell, test_one_free_row,
             test_one_free_column, test_wall_across, test_one_gap_in_the_wall, test_only_the_edge,
             test_huge_grid, test_random_1, test_random_2, test_random_3, test_random_4, test_random_5,
             test_random_6, test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
