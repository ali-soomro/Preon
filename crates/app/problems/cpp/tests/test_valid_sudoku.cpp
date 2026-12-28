// Tests for valid_sudoku.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../valid_sudoku.cpp"
#include <cassert>

namespace preon_test {

vector<vector<char>> board_of(const vector<string>& lines) {
    vector<vector<char>> board;
    for (const string& line : lines) board.push_back(vector<char>(line.begin(), line.end()));
    return board;
}

const vector<string> GOOD = {
    "53..7....",
    "6..195...",
    ".98....6.",
    "8...6...3",
    "4..8.3..1",
    "7...2...6",
    ".6....28.",
    "...419..5",
    "....8..79",
};

// The good board with one more digit.
vector<vector<char>> changed(int row, int column, char digit) {
    vector<vector<char>> board = preon_test::board_of(GOOD);
    board[row][column] = digit;
    return board;
}

}  // namespace preon_test

void test_example() {
    vector<vector<char>> board = preon_test::board_of(preon_test::GOOD);
    assert(is_valid(board) == true);
}

void test_twice_in_a_row() {
    vector<vector<char>> board = preon_test::changed(0, 6, '5');
    assert(is_valid(board) == false);
}

void test_twice_in_a_column() {
    vector<vector<char>> board = preon_test::changed(8, 0, '5');
    assert(is_valid(board) == false);
}

void test_twice_in_a_block() {
    vector<vector<char>> board = preon_test::changed(2, 0, '3');
    assert(is_valid(board) == false);
}

void test_empty_board() {
    vector<vector<char>> board(9, vector<char>(9, '.'));
    assert(is_valid(board) == true);
}

void test_one_more_that_fits() {
    vector<vector<char>> board = preon_test::changed(0, 2, '4');
    assert(is_valid(board) == true);
}

void test_twice_in_the_last_row() {
    vector<vector<char>> board = preon_test::changed(8, 1, '7');
    assert(is_valid(board) == false);
}

void test_twice_in_the_last_column() {
    vector<vector<char>> board = preon_test::changed(0, 8, '1');
    assert(is_valid(board) == false);
}

void test_twice_in_the_last_block() {
    vector<vector<char>> board = preon_test::changed(7, 6, '7');
    assert(is_valid(board) == false);
}

void test_nines_count_too() {
    vector<vector<char>> board = preon_test::changed(0, 8, '9');
    assert(is_valid(board) == false);
}

void test_full_board() {
    vector<vector<char>> board = preon_test::board_of({
        "534678912",
        "672195348",
        "198342567",
        "859761423",
        "426853791",
        "713924856",
        "961537284",
        "287419635",
        "345286179",
    });
    assert(is_valid(board) == true);
}

void test_only_the_blocks_are_wrong() {
    vector<vector<char>> board = preon_test::board_of({
        "123456789",
        "234567891",
        "345678912",
        "456789123",
        "567891234",
        "678912345",
        "789123456",
        "891234567",
        "912345678",
    });
    assert(is_valid(board) == false);
}

void test_only_the_columns_are_wrong() {
    vector<vector<char>> board = preon_test::board_of({
        "123456789",
        "456789123",
        "789123456",
        "123456789",
        "456789123",
        "789123456",
        "123456789",
        "456789123",
        "789123456",
    });
    assert(is_valid(board) == false);
}

void test_one_digit_in_every_block() {
    vector<vector<char>> board = preon_test::board_of({
        "1........",
        "...1.....",
        "......1..",
        ".1.......",
        "....1....",
        ".......1.",
        "..1......",
        ".....1...",
        "........1",
    });
    assert(is_valid(board) == true);
}

void test_far_apart_in_a_row() {
    vector<vector<char>> board(9, vector<char>(9, '.'));
    board[4][0] = board[4][8] = '2';
    assert(is_valid(board) == false);
}

void test_twice_in_the_middle_block() {
    vector<vector<char>> board(9, vector<char>(9, '.'));
    board[3][3] = board[5][5] = '8';
    assert(is_valid(board) == false);
}

void test_random_1() {
    vector<vector<char>> board = preon_test::changed(5, 6, '3');
    assert(is_valid(board) == false);
}

void test_random_2() {
    vector<vector<char>> board = preon_test::changed(1, 2, '5');
    assert(is_valid(board) == false);
}

void test_random_3() {
    vector<vector<char>> board = preon_test::changed(8, 1, '3');
    assert(is_valid(board) == false);
}

void test_random_4() {
    vector<vector<char>> board = preon_test::changed(3, 1, '6');
    assert(is_valid(board) == false);
}

void test_random_5() {
    vector<vector<char>> board = preon_test::changed(4, 7, '9');
    assert(is_valid(board) == true);
}

void test_random_6() {
    vector<vector<char>> board = preon_test::changed(4, 3, '6');
    assert(is_valid(board) == false);
}

void test_random_7() {
    vector<vector<char>> board = preon_test::changed(0, 5, '3');
    assert(is_valid(board) == false);
}

void test_random_8() {
    vector<vector<char>> board = preon_test::changed(1, 0, '6');
    assert(is_valid(board) == true);
}

void test_random_9() {
    vector<vector<char>> board = preon_test::changed(2, 5, '8');
    assert(is_valid(board) == false);
}

void test_random_10() {
    vector<vector<char>> board = preon_test::changed(2, 1, '9');
    assert(is_valid(board) == true);
}

void test_random_11() {
    vector<vector<char>> board = preon_test::changed(7, 0, '3');
    assert(is_valid(board) == true);
}

void test_random_12() {
    vector<vector<char>> board = preon_test::changed(7, 2, '6');
    assert(is_valid(board) == false);
}

void test_random_13() {
    vector<vector<char>> board = preon_test::changed(3, 3, '3');
    assert(is_valid(board) == false);
}

void test_random_14() {
    vector<vector<char>> board = preon_test::changed(5, 0, '9');
    assert(is_valid(board) == true);
}

void test_random_15() {
    vector<vector<char>> board = preon_test::changed(1, 5, '3');
    assert(is_valid(board) == false);
}

void test_random_16() {
    vector<vector<char>> board = preon_test::changed(2, 3, '5');
    assert(is_valid(board) == false);
}

void test_random_17() {
    vector<vector<char>> board = preon_test::changed(5, 1, '4');
    assert(is_valid(board) == false);
}

void test_random_18() {
    vector<vector<char>> board = preon_test::changed(2, 4, '6');
    assert(is_valid(board) == false);
}

void test_random_19() {
    vector<vector<char>> board = preon_test::changed(6, 1, '5');
    assert(is_valid(board) == true);
}

void test_random_20() {
    vector<vector<char>> board = preon_test::changed(6, 3, '7');
    assert(is_valid(board) == true);
}

void test_random_21() {
    vector<vector<char>> board = preon_test::changed(2, 4, '4');
    assert(is_valid(board) == true);
}

void test_random_22() {
    vector<vector<char>> board = preon_test::changed(1, 1, '2');
    assert(is_valid(board) == true);
}

void test_random_23() {
    vector<vector<char>> board = preon_test::changed(7, 3, '3');
    assert(is_valid(board) == true);
}

void test_random_24() {
    vector<vector<char>> board = preon_test::changed(3, 5, '4');
    assert(is_valid(board) == true);
}

void test_random_25() {
    vector<vector<char>> board = preon_test::changed(4, 8, '2');
    assert(is_valid(board) == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_twice_in_a_row, test_twice_in_a_column, test_twice_in_a_block,
                               test_one_more_that_fits, test_twice_in_the_last_row,
                               test_twice_in_the_last_column, test_twice_in_the_last_block,
                               test_nines_count_too, test_random_1, test_random_2, test_random_3,
                               test_random_4, test_random_5, test_random_6, test_random_7,
                               test_random_8, test_random_9, test_random_10, test_random_11,
                               test_random_12, test_random_13, test_random_14, test_random_15,
                               test_random_16, test_random_17, test_random_18, test_random_19,
                               test_random_20, test_random_21, test_random_22, test_random_23,
                               test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
