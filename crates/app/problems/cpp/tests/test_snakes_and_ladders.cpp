// Tests for snakes_and_ladders.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../snakes_and_ladders.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1, -1}, {-1, 35, -1, -1, 13, -1}, {-1, -1, -1, -1, -1, -1}, {-1, 15, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 4);
}

void test_small_board() {
    vector<vector<int>> board = {{-1, -1}, {-1, 3}};
    assert(fewest_rolls(board) == 1);
}

void test_no_snakes_or_ladders() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 4);
}

void test_ladder_to_the_end() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {-1, -1, -1, -1}, {-1, -1, -1, -1}, {-1, 16, -1, -1}};
    assert(fewest_rolls(board) == 1);
}

void test_always_back_to_the_start() {
    vector<vector<int>> board = {{1, -1, -1}, {1, 1, 1}, {-1, 1, 1}};
    assert(fewest_rolls(board) == -1);
}

void test_one_ladder_per_roll() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {16, -1, -1, -1}, {-1, -1, -1, -1}, {-1, 9, -1, -1}};
    assert(fewest_rolls(board) == 2);
}

void test_second_row_goes_left() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {-1, -1, -1, -1}, {-1, -1, -1, 16}, {-1, -1, -1, -1}};
    assert(fewest_rolls(board) == 1);
}

void test_odd_number_of_rows() {
    vector<vector<int>> board = {{-1, -1, -1}, {-1, -1, -1}, {-1, -1, 9}};
    assert(fewest_rolls(board) == 1);
}

void test_down_a_snake_is_quickest() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1, -1, -1}, {17, -1, -1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1, -1, 49}, {-1, -1, -1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1, -1, -1}, {-1, 25, -1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 3);
}

void test_two_by_two() {
    vector<vector<int>> board = {{-1, -1}, {-1, -1}};
    assert(fewest_rolls(board) == 1);
}

void test_three_by_three() {
    vector<vector<int>> board = {{-1, -1, -1}, {-1, -1, -1}, {-1, -1, -1}};
    assert(fewest_rolls(board) == 2);
}

void test_ladder_just_too_far() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {-1, -1, -1, -1}, {16, -1, -1, -1}, {-1, -1, -1, -1}};
    assert(fewest_rolls(board) == 2);
}

void test_over_a_wall_of_snakes() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {-1, -1, -1, -1}, {1, 1, 1, 1}, {-1, -1, -1, -1}};
    assert(fewest_rolls(board) == 3);
}

void test_six_snakes_in_a_row() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {1, 1, -1, -1}, {1, 1, 1, 1}, {-1, -1, -1, -1}};
    assert(fewest_rolls(board) == -1);
}

void test_random_1() {
    vector<vector<int>> board = {{6, -1, -1}, {3, 3, -1}, {-1, 7, 4}};
    assert(fewest_rolls(board) == 2);
}

void test_random_2() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1}, {-1, -1, 20, -1, -1}, {4, 15, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, 23, 18, 13}};
    assert(fewest_rolls(board) == 2);
}

void test_random_3() {
    vector<vector<int>> board = {{-1, -1, -1, 6, -1}, {-1, -1, -1, -1, 19}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 4);
}

void test_random_4() {
    vector<vector<int>> board = {{-1, 7, -1}, {-1, 4, 1}, {-1, -1, -1}};
    assert(fewest_rolls(board) == 2);
}

void test_random_5() {
    vector<vector<int>> board = {{-1, 3, -1}, {-1, -1, -1}, {-1, 9, 1}};
    assert(fewest_rolls(board) == 1);
}

void test_random_6() {
    vector<vector<int>> board = {{3, 6, -1}, {1, 7, 2}, {-1, 3, -1}};
    assert(fewest_rolls(board) == 2);
}

void test_random_7() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {-1, -1, -1, 10}, {15, -1, 3, -1}, {-1, 3, -1, 15}};
    assert(fewest_rolls(board) == 2);
}

void test_random_8() {
    vector<vector<int>> board = {{11, -1, -1, 20, -1}, {17, -1, 20, 16, -1}, {-1, -1, 16, -1, -1}, {-1, 12, -1, -1, -1}, {-1, -1, -1, 5, -1}};
    assert(fewest_rolls(board) == 4);
}

void test_random_9() {
    vector<vector<int>> board = {{-1, -1, -1, -1}, {12, -1, 5, -1}, {-1, -1, -1, -1}, {-1, -1, -1, -1}};
    assert(fewest_rolls(board) == 3);
}

void test_random_10() {
    vector<vector<int>> board = {{-1, 3, -1, -1}, {-1, 15, -1, -1}, {-1, -1, -1, -1}, {-1, 4, -1, 1}};
    assert(fewest_rolls(board) == 3);
}

void test_random_11() {
    vector<vector<int>> board = {{-1, 4, 13, -1}, {-1, -1, -1, -1}, {-1, -1, -1, -1}, {-1, -1, -1, 5}};
    assert(fewest_rolls(board) == 3);
}

void test_random_12() {
    vector<vector<int>> board = {{-1, -1, -1, 25, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, 25}, {-1, -1, -1, 23, -1}};
    assert(fewest_rolls(board) == 1);
}

void test_random_13() {
    vector<vector<int>> board = {{4, -1, 10, 3, -1}, {-1, -1, -1, -1, 22}, {1, -1, -1, -1, -1}, {14, -1, 3, -1, -1}, {-1, 17, -1, -1, -1}};
    assert(fewest_rolls(board) == 3);
}

void test_random_14() {
    vector<vector<int>> board = {{-1, -1, 3, -1}, {12, 4, -1, -1}, {-1, -1, -1, 16}, {-1, 4, -1, -1}};
    assert(fewest_rolls(board) == 1);
}

void test_random_15() {
    vector<vector<int>> board = {{1, 9, -1}, {5, 3, 9}, {-1, 6, -1}};
    assert(fewest_rolls(board) == 1);
}

void test_random_16() {
    vector<vector<int>> board = {{3, 5, -1}, {9, 8, 3}, {-1, -1, -1}};
    assert(fewest_rolls(board) == 1);
}

void test_random_17() {
    vector<vector<int>> board = {{-1, -1, 1, -1}, {-1, -1, -1, -1}, {15, -1, -1, -1}, {-1, -1, -1, -1}};
    assert(fewest_rolls(board) == 3);
}

void test_random_18() {
    vector<vector<int>> board = {{-1, -1, -1, 8, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {4, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 4);
}

void test_random_19() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {18, -1, -1, -1, -1}, {11, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 4);
}

void test_random_20() {
    vector<vector<int>> board = {{-1, 21, -1, 11, -1}, {-1, -1, -1, -1, 4}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 4);
}

void test_random_21() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1}, {-1, 18, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, 1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 5);
}

void test_random_22() {
    vector<vector<int>> board = {{10, -1, -1, 2, -1}, {-1, 3, 17, -1, -1}, {-1, -1, 7, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 5);
}

void test_random_23() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, 2, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 5);
}

void test_random_24() {
    vector<vector<int>> board = {{17, -1, -1, -1, -1}, {-1, 11, -1, -1, -1}, {-1, -1, -1, -1, -1}, {7, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 5);
}

void test_random_25() {
    vector<vector<int>> board = {{-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, -1, -1}, {-1, -1, -1, 6, -1}, {-1, -1, -1, -1, -1}};
    assert(fewest_rolls(board) == 5);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_small_board, test_no_snakes_or_ladders,
                               test_ladder_to_the_end, test_always_back_to_the_start,
                               test_one_ladder_per_roll, test_second_row_goes_left,
                               test_odd_number_of_rows, test_down_a_snake_is_quickest, test_two_by_two,
                               test_three_by_three, test_ladder_just_too_far,
                               test_over_a_wall_of_snakes, test_six_snakes_in_a_row, test_random_1,
                               test_random_2, test_random_3, test_random_4, test_random_5,
                               test_random_6, test_random_7, test_random_8, test_random_9,
                               test_random_10, test_random_11, test_random_12, test_random_13,
                               test_random_14, test_random_15, test_random_16, test_random_17,
                               test_random_18, test_random_19, test_random_20, test_random_21,
                               test_random_22, test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
