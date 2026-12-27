# Tests for valid_sudoku.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from valid_sudoku import is_valid


GOOD = [
    "53..7....",
    "6..195...",
    ".98....6.",
    "8...6...3",
    "4..8.3..1",
    "7...2...6",
    ".6....28.",
    "...419..5",
    "....8..79",
]


def changed(row, column, digit):
    # The good board with one more digit.
    board = [list(line) for line in GOOD]
    board[row][column] = digit
    return ["".join(line) for line in board]


def test_example():
    assert is_valid(GOOD) == True


def test_twice_in_a_row():
    assert is_valid(changed(0, 6, "5")) == False


def test_twice_in_a_column():
    assert is_valid(changed(8, 0, "5")) == False


def test_twice_in_a_block():
    assert is_valid(changed(2, 0, "3")) == False


def test_empty_board():
    assert is_valid(["." * 9] * 9) == True


def test_one_more_that_fits():
    assert is_valid(changed(0, 2, "4")) == True


def test_twice_in_the_last_row():
    assert is_valid(changed(8, 1, "7")) == False


def test_twice_in_the_last_column():
    assert is_valid(changed(0, 8, "1")) == False


def test_twice_in_the_last_block():
    assert is_valid(changed(7, 6, "7")) == False


def test_nines_count_too():
    assert is_valid(changed(0, 8, "9")) == False


def test_full_board():
    assert is_valid([
        "534678912",
        "672195348",
        "198342567",
        "859761423",
        "426853791",
        "713924856",
        "961537284",
        "287419635",
        "345286179",
    ]) == True


def test_only_the_blocks_are_wrong():
    assert is_valid([
        "123456789",
        "234567891",
        "345678912",
        "456789123",
        "567891234",
        "678912345",
        "789123456",
        "891234567",
        "912345678",
    ]) == False


def test_only_the_columns_are_wrong():
    assert is_valid([
        "123456789",
        "456789123",
        "789123456",
        "123456789",
        "456789123",
        "789123456",
        "123456789",
        "456789123",
        "789123456",
    ]) == False


def test_one_digit_in_every_block():
    assert is_valid([
        "1........",
        "...1.....",
        "......1..",
        ".1.......",
        "....1....",
        ".......1.",
        "..1......",
        ".....1...",
        "........1",
    ]) == True


def test_far_apart_in_a_row():
    assert is_valid(["........."] * 4 + ["2.......2"] + ["........."] * 4) == False


def test_twice_in_the_middle_block():
    assert is_valid(["........."] * 3 + ["...8.....", ".........", ".....8..."] + ["........."] * 3) == False


def test_random_1():
    assert is_valid(changed(5, 6, "3")) == False


def test_random_2():
    assert is_valid(changed(1, 2, "5")) == False


def test_random_3():
    assert is_valid(changed(8, 1, "3")) == False


def test_random_4():
    assert is_valid(changed(3, 1, "6")) == False


def test_random_5():
    assert is_valid(changed(4, 7, "9")) == True


def test_random_6():
    assert is_valid(changed(4, 3, "6")) == False


def test_random_7():
    assert is_valid(changed(0, 5, "3")) == False


def test_random_8():
    assert is_valid(changed(1, 0, "6")) == True


def test_random_9():
    assert is_valid(changed(2, 5, "8")) == False


def test_random_10():
    assert is_valid(changed(2, 1, "9")) == True


def test_random_11():
    assert is_valid(changed(7, 0, "3")) == True


def test_random_12():
    assert is_valid(changed(7, 2, "6")) == False


def test_random_13():
    assert is_valid(changed(3, 3, "3")) == False


def test_random_14():
    assert is_valid(changed(5, 0, "9")) == True


def test_random_15():
    assert is_valid(changed(1, 5, "3")) == False


def test_random_16():
    assert is_valid(changed(2, 3, "5")) == False


def test_random_17():
    assert is_valid(changed(5, 1, "4")) == False


def test_random_18():
    assert is_valid(changed(2, 4, "6")) == False


def test_random_19():
    assert is_valid(changed(6, 1, "5")) == True


def test_random_20():
    assert is_valid(changed(6, 3, "7")) == True


def test_random_21():
    assert is_valid(changed(2, 4, "4")) == True


def test_random_22():
    assert is_valid(changed(1, 1, "2")) == True


def test_random_23():
    assert is_valid(changed(7, 3, "3")) == True


def test_random_24():
    assert is_valid(changed(3, 5, "4")) == True


def test_random_25():
    assert is_valid(changed(4, 8, "2")) == True


def test_every_call_starts_fresh():
    tests = [test_twice_in_a_row, test_twice_in_a_column, test_twice_in_a_block,
             test_one_more_that_fits, test_twice_in_the_last_row, test_twice_in_the_last_column,
             test_twice_in_the_last_block, test_nines_count_too, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
