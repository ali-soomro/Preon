// Tests for search_a_2d_matrix.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../search_a_2d_matrix.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<vector<int>> grid = {{1, 3, 5, 7}, {10, 11, 16, 20}, {23, 30, 34, 60}};
    assert(contains(grid, 3) == true);
}

void test_not_there() {
    vector<vector<int>> grid = {{1, 3, 5, 7}, {10, 11, 16, 20}, {23, 30, 34, 60}};
    assert(contains(grid, 13) == false);
}

void test_between_two_rows() {
    vector<vector<int>> grid = {{1, 3}, {10, 11}};
    assert(contains(grid, 8) == false);
}

void test_the_first() {
    vector<vector<int>> grid = {{1, 3}, {10, 11}};
    assert(contains(grid, 1) == true);
}

void test_the_last() {
    vector<vector<int>> grid = {{1, 3}, {10, 11}};
    assert(contains(grid, 11) == true);
}

void test_too_big() {
    vector<vector<int>> grid = {{1, 3}, {10, 11}};
    assert(contains(grid, 12) == false);
}

void test_one_number() {
    vector<vector<int>> grid = {{1}};
    assert(contains(grid, 1) == true);
}

void test_few_looks() {
    vector<vector<int>> grid;
    for (int row = 0; row < 1'000; row++) grid.push_back(preon_test::range(row * 1'000, row * 1'000 + 1'000));
    for (int i = 0; i < 100'000; i++) assert(contains(grid, i * 10) == true);
}

void test_last_of_a_wide_grid() {
    vector<vector<int>> grid = {{1, 3, 5, 7}, {10, 11, 16, 20}, {23, 30, 34, 60}};
    assert(contains(grid, 60) == true);
}

void test_one_row() {
    vector<vector<int>> grid = {{1, 3, 5}};
    assert(contains(grid, 5) == true);
}

void test_one_column() {
    vector<vector<int>> grid = {{1}, {3}, {5}};
    assert(contains(grid, 3) == true);
}

void test_one_column_not_there() {
    vector<vector<int>> grid = {{1}, {3}, {5}};
    assert(contains(grid, 4) == false);
}

void test_too_small() {
    vector<vector<int>> grid = {{1, 3}, {10, 11}};
    assert(contains(grid, 0) == false);
}

void test_last_in_its_row() {
    vector<vector<int>> grid = {{1, 3, 5}, {10, 11, 16}, {23, 30, 34}};
    assert(contains(grid, 16) == true);
}

void test_first_in_its_row() {
    vector<vector<int>> grid = {{1, 3, 5}, {10, 11, 16}, {23, 30, 34}};
    assert(contains(grid, 23) == true);
}

void test_random_1() {
    vector<vector<int>> grid = {{-9}, {25}, {35}};
    assert(contains(grid, 35) == true);
}

void test_random_2() {
    vector<vector<int>> grid = {{-20, -7, 1, 44}};
    assert(contains(grid, -20) == true);
}

void test_random_3() {
    vector<vector<int>> grid = {{-20, -19, -8, -2}, {4, 6, 15, 25}};
    assert(contains(grid, 18) == false);
}

void test_random_4() {
    vector<vector<int>> grid = {{-14, 0, 3, 10}, {36, 46, 49, 54}};
    assert(contains(grid, 41) == false);
}

void test_random_5() {
    vector<vector<int>> grid = {{-14, -13, -11, -9}, {3, 5, 7, 15}, {24, 33, 41, 44}};
    assert(contains(grid, 16) == false);
}

void test_random_6() {
    vector<vector<int>> grid = {{-9, 0}, {1, 20}, {41, 46}, {57, 58}};
    assert(contains(grid, 29) == false);
}

void test_random_7() {
    vector<vector<int>> grid = {{-20, -2}, {12, 26}, {53, 58}};
    assert(contains(grid, 53) == true);
}

void test_random_8() {
    vector<vector<int>> grid = {{-18, -4, -2, -1}, {6, 12, 18, 31}, {37, 42, 51, 59}};
    assert(contains(grid, 42) == true);
}

void test_random_9() {
    vector<vector<int>> grid = {{-14, -7, -5, -1}, {1, 8, 12, 13}, {15, 22, 25, 30}, {40, 41, 45, 51}};
    assert(contains(grid, 52) == false);
}

void test_random_10() {
    vector<vector<int>> grid = {{46}};
    assert(contains(grid, 54) == false);
}

void test_random_11() {
    vector<vector<int>> grid = {{-18, -8, 32, 50}};
    assert(contains(grid, 40) == false);
}

void test_random_12() {
    vector<vector<int>> grid = {{13, 38}};
    assert(contains(grid, 38) == true);
}

void test_random_13() {
    vector<vector<int>> grid = {{-9}, {37}, {47}};
    assert(contains(grid, -9) == true);
}

void test_random_14() {
    vector<vector<int>> grid = {{-14}, {-8}};
    assert(contains(grid, -14) == true);
}

void test_random_15() {
    vector<vector<int>> grid = {{-5, 0}, {2, 4}, {10, 27}, {37, 44}};
    assert(contains(grid, -1) == false);
}

void test_random_16() {
    vector<vector<int>> grid = {{-5, -4, -1}, {2, 13, 15}, {16, 17, 22}, {23, 36, 46}};
    assert(contains(grid, -16) == false);
}

void test_random_17() {
    vector<vector<int>> grid = {{-16, -2, 2}, {10, 19, 30}, {35, 51, 52}};
    assert(contains(grid, -6) == false);
}

void test_random_18() {
    vector<vector<int>> grid = {{-2}, {31}};
    assert(contains(grid, -2) == true);
}

void test_random_19() {
    vector<vector<int>> grid = {{-13, 19}};
    assert(contains(grid, 37) == false);
}

void test_random_20() {
    vector<vector<int>> grid = {{34}};
    assert(contains(grid, 12) == false);
}

void test_random_21() {
    vector<vector<int>> grid = {{-17, -10, -6, -4}, {3, 5, 9, 15}, {16, 17, 21, 44}};
    assert(contains(grid, 9) == true);
}

void test_random_22() {
    vector<vector<int>> grid = {{42}};
    assert(contains(grid, -15) == false);
}

void test_random_23() {
    vector<vector<int>> grid = {{4, 14}, {20, 28}, {49, 52}};
    assert(contains(grid, 28) == true);
}

void test_random_24() {
    vector<vector<int>> grid = {{-12, 5}, {6, 38}, {52, 56}};
    assert(contains(grid, 38) == true);
}

void test_random_25() {
    vector<vector<int>> grid = {{-19, -17, -15, -6}, {-3, 3, 8, 9}, {11, 20, 31, 32}, {47, 50, 55, 58}};
    assert(contains(grid, -3) == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_there, test_between_two_rows, test_the_first,
                               test_the_last, test_too_big, test_one_number, test_last_of_a_wide_grid,
                               test_one_row, test_one_column, test_one_column_not_there, test_too_small,
                               test_last_in_its_row, test_first_in_its_row, test_random_1,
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
