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
    vector<vector<char>> grid = {{'0', '0', '0'}, {'0', '0', '0'}};
    assert(count_islands(grid) == 0);
    vector<vector<char>> grid2 = {{'1', '0', '1'}, {'0', '1', '0'}, {'1', '0', '1'}};
    assert(count_islands(grid2) == 5);
    vector<vector<char>> grid3 = {{'1', '1', '1', '1', '0'}, {'1', '1', '0', '1', '0'}, {'1', '1', '0', '0', '0'}, {'0', '0', '0', '0', '0'}};
    assert(count_islands(grid3) == 1);
    vector<vector<char>> grid4 = {{'0', '1', '1', '1', '1'}, {'1', '0', '0', '0', '1'}, {'1', '1', '0', '0', '0'}, {'1', '0', '1', '0', '1'}};
    assert(count_islands(grid4) == 4);
    vector<vector<char>> grid5 = {{'1', '0', '1', '1', '0'}};
    assert(count_islands(grid5) == 2);
    vector<vector<char>> grid6 = {{'0', '0', '0'}, {'0', '0', '0'}};
    assert(count_islands(grid6) == 0);
    vector<vector<char>> grid7 = {{'1', '0', '1'}, {'0', '1', '0'}, {'1', '0', '1'}};
    assert(count_islands(grid7) == 5);
}
