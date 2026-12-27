# Tests for number_of_islands.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from number_of_islands import count_islands


def cells(rows):
    return [list(row) for row in rows]


def test_example():
    assert count_islands(cells(["11000", "11000", "00100", "00011"])) == 3


def test_one_island():
    assert count_islands(cells(["11110", "11010", "11000", "00000"])) == 1


def test_only_water():
    assert count_islands(cells(["000", "000"])) == 0


def test_corners_dont_connect():
    assert count_islands(cells(["101", "010", "101"])) == 5


def test_ring():
    assert count_islands(cells(["111", "101", "111"])) == 1


def test_joined_from_the_left():
    assert count_islands(cells(["01", "11"])) == 1


def test_joined_from_below():
    assert count_islands(cells(["101", "111"])) == 1


def test_one_cell_of_land():
    assert count_islands(cells(["1"])) == 1


def test_one_cell_of_water():
    assert count_islands(cells(["0"])) == 0


def test_one_row():
    assert count_islands(cells(["10110"])) == 2


def test_one_column():
    assert count_islands(cells(["1", "0", "1"])) == 2


def test_long_way_round():
    assert count_islands(cells(["11111", "00001", "11101", "10001", "11111"])) == 1


def test_random_1():
    assert count_islands(cells(['101'])) == 2


def test_random_2():
    assert count_islands(cells(['11111'])) == 1


def test_random_3():
    assert count_islands(cells(['1', '1'])) == 1


def test_random_4():
    assert count_islands(cells(['101', '111', '010', '011', '011'])) == 1


def test_random_5():
    assert count_islands(cells(['111'])) == 1


def test_random_6():
    assert count_islands(cells(['1110', '1001', '0100'])) == 3


def test_random_7():
    assert count_islands(cells(['00101', '00101', '11011', '11111', '11111'])) == 2


def test_random_8():
    assert count_islands(cells(['1', '0', '1', '1'])) == 2


def test_random_9():
    assert count_islands(cells(['01', '11', '01'])) == 1


def test_random_10():
    assert count_islands(cells(['11', '11', '00', '10'])) == 2


def test_random_11():
    assert count_islands(cells(['10011', '00101'])) == 3


def test_random_12():
    assert count_islands(cells(['101', '011', '011', '001'])) == 2


def test_random_13():
    assert count_islands(cells(['0'])) == 0


def test_random_14():
    assert count_islands(cells(['01111', '10001', '11000', '10101'])) == 4


def test_random_15():
    assert count_islands(cells(['01', '10', '01', '11', '10'])) == 3


def test_random_16():
    assert count_islands(cells(['000'])) == 0


def test_random_17():
    assert count_islands(cells(['110', '001', '101', '110'])) == 3


def test_random_18():
    assert count_islands(cells(['1101', '1010', '1001', '0110'])) == 5


def test_random_19():
    assert count_islands(cells(['1011', '0111', '1111', '1100', '1001'])) == 3


def test_random_20():
    assert count_islands(cells(['10100', '00010', '10111'])) == 4


def test_random_21():
    assert count_islands(cells(['1110', '0111', '1000', '0101', '1100'])) == 4


def test_random_22():
    assert count_islands(cells(['01', '10', '01', '10', '11'])) == 4


def test_random_23():
    assert count_islands(cells(['01001', '00010', '10111'])) == 4


def test_random_24():
    assert count_islands(cells(['10110', '01001', '10111'])) == 5


def test_random_25():
    assert count_islands(cells(['10010', '10100', '00110', '10101'])) == 5


def test_every_call_starts_fresh():
    tests = [test_example, test_one_island, test_only_water, test_corners_dont_connect, test_ring,
             test_joined_from_the_left, test_joined_from_below, test_one_cell_of_land,
             test_one_cell_of_water, test_one_row, test_one_column, test_long_way_round, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
