// Tests for spiral_matrix.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../spiral_matrix.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> grid = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}};
    assert(spiral(grid) == vector<int>{1, 2, 3, 6, 9, 8, 7, 4, 5});
}

void test_wide() {
    vector<vector<int>> grid = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}};
    assert(spiral(grid) == vector<int>{1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7});
}

void test_one_row() {
    vector<vector<int>> grid = {{1, 2, 3}};
    assert(spiral(grid) == vector<int>{1, 2, 3});
}

void test_one_column() {
    vector<vector<int>> grid = {{1}, {2}, {3}};
    assert(spiral(grid) == vector<int>{1, 2, 3});
}

void test_tall() {
    vector<vector<int>> grid = {{1, 2}, {3, 4}, {5, 6}};
    assert(spiral(grid) == vector<int>{1, 2, 4, 6, 5, 3});
}

void test_one_cell() {
    vector<vector<int>> grid = {{7}};
    assert(spiral(grid) == vector<int>{7});
}

void test_equal_numbers() {
    vector<vector<int>> grid = {{0, 0, 1}, {1, 0, 0}};
    assert(spiral(grid) == vector<int>{0, 0, 1, 0, 0, 1});
}

void test_four_by_four() {
    vector<vector<int>> grid = {{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}, {13, 14, 15, 16}};
    assert(spiral(grid) == vector<int>{1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10});
}

void test_two_by_two() {
    vector<vector<int>> grid = {{1, 2}, {3, 4}};
    assert(spiral(grid) == vector<int>{1, 2, 4, 3});
}

void test_two_rows() {
    vector<vector<int>> grid = {{1, 2, 3, 4}, {5, 6, 7, 8}};
    assert(spiral(grid) == vector<int>{1, 2, 3, 4, 8, 7, 6, 5});
}

void test_one_column_left_inside() {
    vector<vector<int>> grid = {{1, 2, 3}, {4, 5, 6}, {7, 8, 9}, {10, 11, 12}};
    assert(spiral(grid) == vector<int>{1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8});
}

void test_one_row_left_inside() {
    vector<vector<int>> grid = {{1, 2, 3, 4, 5}, {6, 7, 8, 9, 10}, {11, 12, 13, 14, 15}};
    assert(spiral(grid) == vector<int>{1, 2, 3, 4, 5, 10, 15, 14, 13, 12, 11, 6, 7, 8, 9});
}

void test_all_equal() {
    vector<vector<int>> grid = {{4, 4}, {4, 4}, {4, 4}};
    assert(spiral(grid) == vector<int>{4, 4, 4, 4, 4, 4});
}

void test_random_1() {
    vector<vector<int>> grid = {{28}};
    assert(spiral(grid) == vector<int>{28});
}

void test_random_2() {
    vector<vector<int>> grid = {{28, 18, 28, 13}, {16, 15, 18, -8}, {3, 25, 11, 19}, {7, -6, 6, 24}};
    assert(spiral(grid) == vector<int>{28, 18, 28, 13, -8, 19, 24, 6, -6, 7, 3, 16, 15, 18, 11, 25});
}

void test_random_3() {
    vector<vector<int>> grid = {{28, -4, 28}, {0, 15, 12}, {8, 3, 21}};
    assert(spiral(grid) == vector<int>{28, -4, 28, 12, 21, 3, 8, 0, 15});
}

void test_random_4() {
    vector<vector<int>> grid = {{9, 30, 3, 9}, {-7, 18, 7, 22}, {0, 2, -3, 5}, {29, 27, 18, -5}};
    assert(spiral(grid) == vector<int>{9, 30, 3, 9, 22, 5, -5, 18, 27, 29, 0, -7, 18, 7, -3, 2});
}

void test_random_5() {
    vector<vector<int>> grid = {{-9, 27, 21, 26}, {22, 25, 21, 19}};
    assert(spiral(grid) == vector<int>{-9, 27, 21, 26, 19, 21, 25, 22});
}

void test_random_6() {
    vector<vector<int>> grid = {{-3, 28, 16}, {10, 11, 8}, {23, 11, -2}, {-4, 9, 14}};
    assert(spiral(grid) == vector<int>{-3, 28, 16, 8, -2, 14, 9, -4, 23, 10, 11, 11});
}

void test_random_7() {
    vector<vector<int>> grid = {{-9, 20, 23}, {19, 14, 15}, {-3, 26, 8}, {-9, -2, 7}};
    assert(spiral(grid) == vector<int>{-9, 20, 23, 15, 8, 7, -2, -9, -3, 19, 14, 26});
}

void test_random_8() {
    vector<vector<int>> grid = {{19}, {29}, {12}};
    assert(spiral(grid) == vector<int>{19, 29, 12});
}

void test_random_9() {
    vector<vector<int>> grid = {{13}, {6}};
    assert(spiral(grid) == vector<int>{13, 6});
}

void test_random_10() {
    vector<vector<int>> grid = {{-6}, {27}};
    assert(spiral(grid) == vector<int>{-6, 27});
}

void test_random_11() {
    vector<vector<int>> grid = {{-9, -7, 14}, {4, 23, 16}};
    assert(spiral(grid) == vector<int>{-9, -7, 14, 16, 23, 4});
}

void test_random_12() {
    vector<vector<int>> grid = {{6, 29, 15}, {4, 25, 18}};
    assert(spiral(grid) == vector<int>{6, 29, 15, 18, 25, 4});
}

void test_random_13() {
    vector<vector<int>> grid = {{23, 27, 10}, {28, 2, 24}, {1, 14, -7}};
    assert(spiral(grid) == vector<int>{23, 27, 10, 24, -7, 14, 1, 28, 2});
}

void test_random_14() {
    vector<vector<int>> grid = {{7, 19, 13}, {26, 6, 25}, {13, -5, -9}, {18, 3, -7}, {14, 24, -1}};
    assert(spiral(grid) == vector<int>{7, 19, 13, 25, -9, -7, -1, 24, 14, 18, 13, 26, 6, -5, 3});
}

void test_random_15() {
    vector<vector<int>> grid = {{28, -8, 15, 30, 11}, {15, 24, 14, -9, 11}, {16, 15, 3, 15, -6}, {26, 1, 30, -2, 17}, {26, -7, 23, 7, 7}};
    assert(spiral(grid) == vector<int>{28, -8, 15, 30, 11, 11, -6, 17, 7, 7, 23, -7, 26, 26, 16, 15, 24, 14, -9, 15, -2, 30, 1, 15, 3});
}

void test_random_16() {
    vector<vector<int>> grid = {{3, 10, 29, 27, 29}};
    assert(spiral(grid) == vector<int>{3, 10, 29, 27, 29});
}

void test_random_17() {
    vector<vector<int>> grid = {{23, -7, 16, 20}, {29, -5, -7, 18}, {12, -8, -7, 1}, {24, 26, 8, 26}};
    assert(spiral(grid) == vector<int>{23, -7, 16, 20, 18, 1, 26, 8, 26, 24, 12, 29, -5, -7, -7, -8});
}

void test_random_18() {
    vector<vector<int>> grid = {{27, 1}, {26, 12}, {19, -2}, {15, 21}, {18, 14}};
    assert(spiral(grid) == vector<int>{27, 1, 12, -2, 21, 14, 18, 15, 19, 26});
}

void test_random_19() {
    vector<vector<int>> grid = {{20}};
    assert(spiral(grid) == vector<int>{20});
}

void test_random_20() {
    vector<vector<int>> grid = {{7, 8, 29}, {10, 18, 27}, {27, 12, -1}};
    assert(spiral(grid) == vector<int>{7, 8, 29, 27, -1, 12, 27, 10, 18});
}

void test_random_21() {
    vector<vector<int>> grid = {{-3, 5, 16, 29}, {30, -9, 10, -7}, {-6, 16, 5, -1}, {27, 27, 11, 26}};
    assert(spiral(grid) == vector<int>{-3, 5, 16, 29, -7, -1, 26, 11, 27, 27, -6, 30, -9, 10, 5, 16});
}

void test_random_22() {
    vector<vector<int>> grid = {{27, 17, 23}, {10, 1, 2}};
    assert(spiral(grid) == vector<int>{27, 17, 23, 2, 1, 10});
}

void test_random_23() {
    vector<vector<int>> grid = {{3, 6, 15}, {2, 6, 20}};
    assert(spiral(grid) == vector<int>{3, 6, 15, 20, 6, 2});
}

void test_random_24() {
    vector<vector<int>> grid = {{11, 6, -9, 4}, {11, 20, 1, -6}};
    assert(spiral(grid) == vector<int>{11, 6, -9, 4, -6, 1, 20, 11});
}

void test_random_25() {
    vector<vector<int>> grid = {{25, 21, -2}, {27, -5, 30}, {-3, -7, 23}};
    assert(spiral(grid) == vector<int>{25, 21, -2, 30, 23, -7, -3, 27, -5});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_wide, test_one_row, test_one_column, test_tall,
                               test_one_cell, test_equal_numbers, test_four_by_four, test_two_by_two,
                               test_two_rows, test_one_column_left_inside, test_one_row_left_inside,
                               test_all_equal, test_random_1, test_random_2, test_random_3,
                               test_random_4, test_random_5, test_random_6, test_random_7,
                               test_random_8, test_random_9, test_random_10, test_random_11,
                               test_random_12, test_random_13, test_random_14, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
