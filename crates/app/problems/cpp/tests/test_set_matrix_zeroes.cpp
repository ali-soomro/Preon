// Tests for set_matrix_zeroes.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../set_matrix_zeroes.cpp"
#include <cassert>

namespace preon_test {

vector<vector<int>> after(vector<vector<int>> grid) {
    spread_zeros(grid);
    return grid;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({{1, 1, 1}, {1, 0, 1}, {1, 1, 1}}) == vector<vector<int>>{{1, 0, 1}, {0, 0, 0}, {1, 0, 1}});
}

void test_two_zeros() {
    assert(preon_test::after({{0, 1, 2, 0}, {3, 4, 5, 2}, {1, 3, 1, 5}}) == vector<vector<int>>{{0, 0, 0, 0}, {0, 4, 5, 0}, {0, 3, 1, 0}});
}

void test_one_row() {
    assert(preon_test::after({{1, 0, 3}}) == vector<vector<int>>{{0, 0, 0}});
}

void test_one_column() {
    assert(preon_test::after({{1}, {0}}) == vector<vector<int>>{{0}, {0}});
}

void test_in_the_corner() {
    assert(preon_test::after({{1, 2}, {3, 0}}) == vector<vector<int>>{{1, 0}, {0, 0}});
}

void test_no_zeros() {
    assert(preon_test::after({{1, 0}}) == vector<vector<int>>{{0, 0}});
    assert(preon_test::after({{1, 2}, {3, 4}}) == vector<vector<int>>{{1, 2}, {3, 4}});
}

void test_only_the_first_column() {
    assert(preon_test::after({{1, 0}, {1, 1}}) == vector<vector<int>>{{0, 0}, {1, 0}});
}

void test_negative_numbers() {
    assert(preon_test::after({{-1, 2}, {3, 0}}) == vector<vector<int>>{{-1, 0}, {0, 0}});
    assert(preon_test::after({{-1, 2}, {3, 4}}) == vector<vector<int>>{{-1, 2}, {3, 4}});
}

void test_in_the_first_corner() {
    assert(preon_test::after({{0, 1}, {2, 3}}) == vector<vector<int>>{{0, 0}, {0, 3}});
}

void test_only_in_the_first_row() {
    assert(preon_test::after({{1, 0, 2}, {3, 4, 5}, {6, 7, 8}}) == vector<vector<int>>{{0, 0, 0}, {3, 0, 5}, {6, 0, 8}});
}

void test_only_in_the_first_column() {
    assert(preon_test::after({{1, 2, 3}, {0, 4, 5}, {6, 7, 8}}) == vector<vector<int>>{{0, 2, 3}, {0, 0, 0}, {0, 7, 8}});
}

void test_two_in_the_same_row() {
    assert(preon_test::after({{1, 2, 3}, {0, 4, 0}}) == vector<vector<int>>{{0, 2, 0}, {0, 0, 0}});
}

void test_on_the_diagonal() {
    assert(preon_test::after({{0, 1, 1}, {1, 0, 1}, {1, 1, 0}}) == vector<vector<int>>{{0, 0, 0}, {0, 0, 0}, {0, 0, 0}});
}

void test_in_the_last_corner() {
    assert(preon_test::after({{1, 2, 3}, {4, 5, 6}, {7, 8, 0}}) == vector<vector<int>>{{1, 2, 0}, {4, 5, 0}, {0, 0, 0}});
}

void test_random_1() {
    assert(preon_test::after({{3, 6, 0, 6, 1}, {2, 1, -1, -1, 2}, {2, 4, 4, 6, -1}}) == vector<vector<int>>{{0, 0, 0, 0, 0}, {2, 1, 0, -1, 2}, {2, 4, 0, 6, -1}});
}

void test_random_2() {
    assert(preon_test::after({{2, 0, 3, -1, 2}}) == vector<vector<int>>{{0, 0, 0, 0, 0}});
}

void test_random_3() {
    assert(preon_test::after({{6, 5}, {-1, 0}, {0, 1}}) == vector<vector<int>>{{0, 0}, {0, 0}, {0, 0}});
}

void test_random_4() {
    assert(preon_test::after({{3, 0, 4}, {-1, -1, 2}, {0, 2, -1}, {3, 0, 1}}) == vector<vector<int>>{{0, 0, 0}, {0, 0, 2}, {0, 0, 0}, {0, 0, 0}});
}

void test_random_5() {
    assert(preon_test::after({{6, 4, 0, 3, 5}}) == vector<vector<int>>{{0, 0, 0, 0, 0}});
}

void test_random_6() {
    assert(preon_test::after({{3, 0, 1}, {3, 3, 5}, {5, 4, 5}}) == vector<vector<int>>{{0, 0, 0}, {3, 0, 5}, {5, 0, 5}});
}

void test_random_7() {
    assert(preon_test::after({{-1, 6, 2}, {-1, 1, -1}, {4, 0, 6}}) == vector<vector<int>>{{-1, 0, 2}, {-1, 0, -1}, {0, 0, 0}});
}

void test_random_8() {
    assert(preon_test::after({{4, 1, 5, 3}, {1, -1, 6, 0}, {0, 4, -1, 1}, {3, 1, -1, 1}}) == vector<vector<int>>{{0, 1, 5, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 1, -1, 0}});
}

void test_random_9() {
    assert(preon_test::after({{3, 4, 1, 0}, {-1, 6, 3, 0}, {1, 3, 0, 0}, {-1, 4, 5, 3}}) == vector<vector<int>>{{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {-1, 4, 0, 0}});
}

void test_random_10() {
    assert(preon_test::after({{4, 1, 0, 3}, {3, 3, 5, 0}}) == vector<vector<int>>{{0, 0, 0, 0}, {0, 0, 0, 0}});
}

void test_random_11() {
    assert(preon_test::after({{3, 5, 6, 0, 5}, {1, 1, 6, 4, 3}}) == vector<vector<int>>{{0, 0, 0, 0, 0}, {1, 1, 6, 0, 3}});
}

void test_random_12() {
    assert(preon_test::after({{0, 4}, {1, 2}, {-1, 4}}) == vector<vector<int>>{{0, 0}, {0, 2}, {0, 4}});
}

void test_random_13() {
    assert(preon_test::after({{1, 5, 2, 0, 2}, {-1, 2, -1, 0, 4}}) == vector<vector<int>>{{0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}});
}

void test_random_14() {
    assert(preon_test::after({{6, 3, -1, 6}, {0, 2, 2, 0}}) == vector<vector<int>>{{0, 3, -1, 0}, {0, 0, 0, 0}});
}

void test_random_15() {
    assert(preon_test::after({{2, 1, 0}, {-1, -1, 3}, {5, -1, 1}}) == vector<vector<int>>{{0, 0, 0}, {-1, -1, 0}, {5, -1, 0}});
}

void test_random_16() {
    assert(preon_test::after({{1, -1, 4}, {3, 0, 0}}) == vector<vector<int>>{{1, 0, 0}, {0, 0, 0}});
}

void test_random_17() {
    assert(preon_test::after({{4}, {5}, {4}, {0}}) == vector<vector<int>>{{0}, {0}, {0}, {0}});
}

void test_random_18() {
    assert(preon_test::after({{5}, {3}, {0}, {4}}) == vector<vector<int>>{{0}, {0}, {0}, {0}});
}

void test_random_19() {
    assert(preon_test::after({{6, -1}, {0, 6}}) == vector<vector<int>>{{0, -1}, {0, 0}});
}

void test_random_20() {
    assert(preon_test::after({{5, 3}, {3, 0}, {-1, -1}, {6, 0}}) == vector<vector<int>>{{5, 0}, {0, 0}, {-1, 0}, {0, 0}});
}

void test_random_21() {
    assert(preon_test::after({{3, 0, 4, -1}, {4, 0, 5, 0}, {5, 5, 1, 4}, {-1, 1, 0, -1}}) == vector<vector<int>>{{0, 0, 0, 0}, {0, 0, 0, 0}, {5, 0, 0, 0}, {0, 0, 0, 0}});
}

void test_random_22() {
    assert(preon_test::after({{3, 5, 0, 0, 3}, {5, -1, 6, 5, 0}}) == vector<vector<int>>{{0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}});
}

void test_random_23() {
    assert(preon_test::after({{3, -1, 3}, {0, 6, -1}, {2, 6, 1}}) == vector<vector<int>>{{0, -1, 3}, {0, 0, 0}, {0, 6, 1}});
}

void test_random_24() {
    assert(preon_test::after({{5, 0}, {5, 1}, {5, 5}}) == vector<vector<int>>{{0, 0}, {5, 0}, {5, 0}});
}

void test_random_25() {
    assert(preon_test::after({{2}, {0}, {0}}) == vector<vector<int>>{{0}, {0}, {0}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_zeros, test_one_row, test_one_column,
                               test_in_the_corner, test_no_zeros, test_only_the_first_column,
                               test_negative_numbers, test_in_the_first_corner,
                               test_only_in_the_first_row, test_only_in_the_first_column,
                               test_two_in_the_same_row, test_on_the_diagonal, test_in_the_last_corner,
                               test_random_1, test_random_2, test_random_3, test_random_4,
                               test_random_5, test_random_6, test_random_7, test_random_8,
                               test_random_9, test_random_10, test_random_11, test_random_12,
                               test_random_13, test_random_14, test_random_15, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
