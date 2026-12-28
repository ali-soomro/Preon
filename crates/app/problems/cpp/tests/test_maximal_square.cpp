// Tests for maximal_square.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../maximal_square.cpp"
#include <cassert>

void test_example() {
    vector<vector<char>> grid = {{'1', '0', '1', '0', '0'}, {'1', '0', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '0', '0', '1', '0'}};
    assert(biggest_square(grid) == 4);
}

void test_only_single_ones() {
    vector<vector<char>> grid = {{'0', '1'}, {'1', '0'}};
    assert(biggest_square(grid) == 1);
}

void test_no_ones() {
    vector<vector<char>> grid = {{'0'}};
    assert(biggest_square(grid) == 0);
}

void test_one_cell() {
    vector<vector<char>> grid = {{'1'}};
    assert(biggest_square(grid) == 1);
}

void test_three_by_three() {
    vector<vector<char>> grid = {{'0', '1', '1', '1'}, {'1', '1', '1', '1'}, {'0', '1', '1', '1'}};
    assert(biggest_square(grid) == 9);
}

void test_a_wide_block() {
    vector<vector<char>> grid = {{'1', '1', '1', '1'}, {'1', '1', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_a_hole_in_the_middle() {
    vector<vector<char>> grid = {{'1', '1', '1'}, {'1', '0', '1'}, {'1', '1', '1'}};
    assert(biggest_square(grid) == 1);
}

void test_big_grid() {
    vector<vector<char>> grid(600, vector<char>(600, '1'));
    assert(biggest_square(grid) == 360'000);
}

void test_a_hole_at_the_side() {
    vector<vector<char>> grid = {{'1', '1', '1'}, {'1', '1', '0'}, {'1', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_one_row() {
    vector<vector<char>> grid = {{'1', '1', '1', '1'}};
    assert(biggest_square(grid) == 1);
}

void test_one_column() {
    vector<vector<char>> grid = {{'1'}, {'1'}, {'1'}};
    assert(biggest_square(grid) == 1);
}

void test_bottom_right_corner() {
    vector<vector<char>> grid = {{'0', '0', '0'}, {'0', '1', '1'}, {'0', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_top_left_corner() {
    vector<vector<char>> grid = {{'1', '1', '0'}, {'1', '1', '0'}, {'0', '0', '0'}};
    assert(biggest_square(grid) == 4);
}

void test_a_step_missing() {
    vector<vector<char>> grid = {{'0', '1', '1', '1'}, {'1', '1', '1', '1'}, {'1', '1', '1', '0'}};
    assert(biggest_square(grid) == 4);
}

void test_all_but_the_first() {
    vector<vector<char>> grid = {{'0', '1', '1'}, {'1', '1', '1'}, {'1', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_random_1() {
    vector<vector<char>> grid = {{'0', '1', '1', '1', '0', '1', '1'}, {'0', '0', '1', '1', '1', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_random_2() {
    vector<vector<char>> grid = {{'0', '1', '1', '1'}, {'1', '1', '1', '1'}, {'1', '1', '0', '1'}, {'1', '1', '1', '1'}, {'1', '1', '1', '1'}, {'1', '1', '1', '1'}};
    assert(biggest_square(grid) == 9);
}

void test_random_3() {
    vector<vector<char>> grid = {{'1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '0', '1'}, {'1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '0', '1'}};
    assert(biggest_square(grid) == 16);
}

void test_random_4() {
    vector<vector<char>> grid = {{'1', '1'}, {'1', '1'}, {'1', '1'}, {'0', '1'}, {'1', '1'}, {'1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_random_5() {
    vector<vector<char>> grid = {{'0', '1', '1'}, {'1', '1', '1'}, {'1', '1', '1'}, {'0', '1', '1'}, {'1', '1', '1'}, {'1', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_random_6() {
    vector<vector<char>> grid = {{'1', '1', '1', '0', '1', '1', '1'}, {'0', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '0'}};
    assert(biggest_square(grid) == 9);
}

void test_random_7() {
    vector<vector<char>> grid = {{'1', '1', '1'}, {'1', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_random_8() {
    vector<vector<char>> grid = {{'1', '1', '1', '1'}, {'1', '1', '1', '1'}, {'1', '1', '1', '0'}, {'1', '1', '1', '0'}, {'1', '1', '1', '1'}, {'1', '1', '1', '1'}, {'1', '1', '1', '1'}};
    assert(biggest_square(grid) == 9);
}

void test_random_9() {
    vector<vector<char>> grid = {{'1', '1', '1', '1'}, {'1', '1', '1', '0'}, {'1', '1', '1', '1'}, {'1', '1', '1', '1'}, {'1', '0', '1', '1'}, {'1', '1', '1', '1'}};
    assert(biggest_square(grid) == 9);
}

void test_random_10() {
    vector<vector<char>> grid = {{'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'0', '1', '1', '0', '1'}};
    assert(biggest_square(grid) == 9);
}

void test_random_11() {
    vector<vector<char>> grid = {{'0', '0', '1', '1', '1'}, {'0', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'0', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}};
    assert(biggest_square(grid) == 16);
}

void test_random_12() {
    vector<vector<char>> grid = {{'1'}, {'1'}};
    assert(biggest_square(grid) == 1);
}

void test_random_13() {
    vector<vector<char>> grid = {{'1', '1', '1', '1'}, {'1', '1', '1', '1'}, {'0', '1', '0', '0'}, {'1', '1', '1', '1'}, {'1', '0', '1', '1'}};
    assert(biggest_square(grid) == 4);
}

void test_random_14() {
    vector<vector<char>> grid = {{'0', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1'}, {'1', '0', '1', '1', '1', '1'}, {'0', '1', '0', '1', '1', '1'}};
    assert(biggest_square(grid) == 16);
}

void test_random_15() {
    vector<vector<char>> grid = {{'1', '1', '0', '1', '1', '1'}};
    assert(biggest_square(grid) == 1);
}

void test_random_16() {
    vector<vector<char>> grid = {{'1'}, {'1'}, {'1'}, {'1'}, {'1'}, {'1'}};
    assert(biggest_square(grid) == 1);
}

void test_random_17() {
    vector<vector<char>> grid = {{'0', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '0', '1', '1'}};
    assert(biggest_square(grid) == 16);
}

void test_random_18() {
    vector<vector<char>> grid = {{'1'}, {'1'}, {'1'}, {'0'}};
    assert(biggest_square(grid) == 1);
}

void test_random_19() {
    vector<vector<char>> grid = {{'1'}};
    assert(biggest_square(grid) == 1);
}

void test_random_20() {
    vector<vector<char>> grid = {{'1', '1', '0', '1', '0', '1', '1'}, {'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '0', '1'}, {'1', '1', '1', '1', '0', '1', '1'}};
    assert(biggest_square(grid) == 16);
}

void test_random_21() {
    vector<vector<char>> grid = {{'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '0'}, {'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1', '1', '1'}};
    assert(biggest_square(grid) == 36);
}

void test_random_22() {
    vector<vector<char>> grid = {{'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}};
    assert(biggest_square(grid) == 25);
}

void test_random_23() {
    vector<vector<char>> grid = {{'0'}};
    assert(biggest_square(grid) == 0);
}

void test_random_24() {
    vector<vector<char>> grid = {{'0'}, {'0'}};
    assert(biggest_square(grid) == 0);
}

void test_random_25() {
    vector<vector<char>> grid = {{'1', '1', '0', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}};
    assert(biggest_square(grid) == 25);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_only_single_ones, test_no_ones, test_one_cell,
                               test_three_by_three, test_a_wide_block, test_a_hole_in_the_middle,
                               test_a_hole_at_the_side, test_one_row, test_one_column,
                               test_bottom_right_corner, test_top_left_corner, test_a_step_missing,
                               test_all_but_the_first, test_random_1, test_random_2, test_random_3,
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
