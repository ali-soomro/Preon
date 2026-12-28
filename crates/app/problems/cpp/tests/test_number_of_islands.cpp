// Tests for number_of_islands.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../number_of_islands.cpp"
#include <cassert>

void test_example() {
    vector<vector<char>> grid = {{'1', '1', '0', '0', '0'}, {'1', '1', '0', '0', '0'}, {'0', '0', '1', '0', '0'}, {'0', '0', '0', '1', '1'}};
    assert(count_islands(grid) == 3);
}

void test_one_island() {
    vector<vector<char>> grid = {{'1', '1', '1', '1', '0'}, {'1', '1', '0', '1', '0'}, {'1', '1', '0', '0', '0'}, {'0', '0', '0', '0', '0'}};
    assert(count_islands(grid) == 1);
}

void test_only_water() {
    vector<vector<char>> grid = {{'0', '0', '0'}, {'0', '0', '0'}};
    assert(count_islands(grid) == 0);
}

void test_corners_dont_connect() {
    vector<vector<char>> grid = {{'1', '0', '1'}, {'0', '1', '0'}, {'1', '0', '1'}};
    assert(count_islands(grid) == 5);
}

void test_ring() {
    vector<vector<char>> grid = {{'1', '1', '1'}, {'1', '0', '1'}, {'1', '1', '1'}};
    assert(count_islands(grid) == 1);
}

void test_joined_from_the_left() {
    vector<vector<char>> grid = {{'0', '1'}, {'1', '1'}};
    assert(count_islands(grid) == 1);
}

void test_joined_from_below() {
    vector<vector<char>> grid = {{'1', '0', '1'}, {'1', '1', '1'}};
    assert(count_islands(grid) == 1);
}

void test_one_cell_of_land() {
    vector<vector<char>> grid = {{'1'}};
    assert(count_islands(grid) == 1);
}

void test_one_cell_of_water() {
    vector<vector<char>> grid = {{'0'}};
    assert(count_islands(grid) == 0);
}

void test_one_row() {
    vector<vector<char>> grid = {{'1', '0', '1', '1', '0'}};
    assert(count_islands(grid) == 2);
}

void test_one_column() {
    vector<vector<char>> grid = {{'1'}, {'0'}, {'1'}};
    assert(count_islands(grid) == 2);
}

void test_long_way_round() {
    vector<vector<char>> grid = {{'1', '1', '1', '1', '1'}, {'0', '0', '0', '0', '1'}, {'1', '1', '1', '0', '1'}, {'1', '0', '0', '0', '1'}, {'1', '1', '1', '1', '1'}};
    assert(count_islands(grid) == 1);
}

void test_random_1() {
    vector<vector<char>> grid = {{'1', '0', '1'}};
    assert(count_islands(grid) == 2);
}

void test_random_2() {
    vector<vector<char>> grid = {{'1', '1', '1', '1', '1'}};
    assert(count_islands(grid) == 1);
}

void test_random_3() {
    vector<vector<char>> grid = {{'1'}, {'1'}};
    assert(count_islands(grid) == 1);
}

void test_random_4() {
    vector<vector<char>> grid = {{'1', '0', '1'}, {'1', '1', '1'}, {'0', '1', '0'}, {'0', '1', '1'}, {'0', '1', '1'}};
    assert(count_islands(grid) == 1);
}

void test_random_5() {
    vector<vector<char>> grid = {{'1', '1', '1'}};
    assert(count_islands(grid) == 1);
}

void test_random_6() {
    vector<vector<char>> grid = {{'1', '1', '1', '0'}, {'1', '0', '0', '1'}, {'0', '1', '0', '0'}};
    assert(count_islands(grid) == 3);
}

void test_random_7() {
    vector<vector<char>> grid = {{'0', '0', '1', '0', '1'}, {'0', '0', '1', '0', '1'}, {'1', '1', '0', '1', '1'}, {'1', '1', '1', '1', '1'}, {'1', '1', '1', '1', '1'}};
    assert(count_islands(grid) == 2);
}

void test_random_8() {
    vector<vector<char>> grid = {{'1'}, {'0'}, {'1'}, {'1'}};
    assert(count_islands(grid) == 2);
}

void test_random_9() {
    vector<vector<char>> grid = {{'0', '1'}, {'1', '1'}, {'0', '1'}};
    assert(count_islands(grid) == 1);
}

void test_random_10() {
    vector<vector<char>> grid = {{'1', '1'}, {'1', '1'}, {'0', '0'}, {'1', '0'}};
    assert(count_islands(grid) == 2);
}

void test_random_11() {
    vector<vector<char>> grid = {{'1', '0', '0', '1', '1'}, {'0', '0', '1', '0', '1'}};
    assert(count_islands(grid) == 3);
}

void test_random_12() {
    vector<vector<char>> grid = {{'1', '0', '1'}, {'0', '1', '1'}, {'0', '1', '1'}, {'0', '0', '1'}};
    assert(count_islands(grid) == 2);
}

void test_random_13() {
    vector<vector<char>> grid = {{'0'}};
    assert(count_islands(grid) == 0);
}

void test_random_14() {
    vector<vector<char>> grid = {{'0', '1', '1', '1', '1'}, {'1', '0', '0', '0', '1'}, {'1', '1', '0', '0', '0'}, {'1', '0', '1', '0', '1'}};
    assert(count_islands(grid) == 4);
}

void test_random_15() {
    vector<vector<char>> grid = {{'0', '1'}, {'1', '0'}, {'0', '1'}, {'1', '1'}, {'1', '0'}};
    assert(count_islands(grid) == 3);
}

void test_random_16() {
    vector<vector<char>> grid = {{'0', '0', '0'}};
    assert(count_islands(grid) == 0);
}

void test_random_17() {
    vector<vector<char>> grid = {{'1', '1', '0'}, {'0', '0', '1'}, {'1', '0', '1'}, {'1', '1', '0'}};
    assert(count_islands(grid) == 3);
}

void test_random_18() {
    vector<vector<char>> grid = {{'1', '1', '0', '1'}, {'1', '0', '1', '0'}, {'1', '0', '0', '1'}, {'0', '1', '1', '0'}};
    assert(count_islands(grid) == 5);
}

void test_random_19() {
    vector<vector<char>> grid = {{'1', '0', '1', '1'}, {'0', '1', '1', '1'}, {'1', '1', '1', '1'}, {'1', '1', '0', '0'}, {'1', '0', '0', '1'}};
    assert(count_islands(grid) == 3);
}

void test_random_20() {
    vector<vector<char>> grid = {{'1', '0', '1', '0', '0'}, {'0', '0', '0', '1', '0'}, {'1', '0', '1', '1', '1'}};
    assert(count_islands(grid) == 4);
}

void test_random_21() {
    vector<vector<char>> grid = {{'1', '1', '1', '0'}, {'0', '1', '1', '1'}, {'1', '0', '0', '0'}, {'0', '1', '0', '1'}, {'1', '1', '0', '0'}};
    assert(count_islands(grid) == 4);
}

void test_random_22() {
    vector<vector<char>> grid = {{'0', '1'}, {'1', '0'}, {'0', '1'}, {'1', '0'}, {'1', '1'}};
    assert(count_islands(grid) == 4);
}

void test_random_23() {
    vector<vector<char>> grid = {{'0', '1', '0', '0', '1'}, {'0', '0', '0', '1', '0'}, {'1', '0', '1', '1', '1'}};
    assert(count_islands(grid) == 4);
}

void test_random_24() {
    vector<vector<char>> grid = {{'1', '0', '1', '1', '0'}, {'0', '1', '0', '0', '1'}, {'1', '0', '1', '1', '1'}};
    assert(count_islands(grid) == 5);
}

void test_random_25() {
    vector<vector<char>> grid = {{'1', '0', '0', '1', '0'}, {'1', '0', '1', '0', '0'}, {'0', '0', '1', '1', '0'}, {'1', '0', '1', '0', '1'}};
    assert(count_islands(grid) == 5);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_island, test_only_water,
                               test_corners_dont_connect, test_ring, test_joined_from_the_left,
                               test_joined_from_below, test_one_cell_of_land, test_one_cell_of_water,
                               test_one_row, test_one_column, test_long_way_round, test_random_1,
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
