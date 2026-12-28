// Tests for rotate_image.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../rotate_image.cpp"
#include <cassert>

namespace preon_test {

vector<vector<int>> after(vector<vector<int>> grid) {
    rotate(grid);
    return grid;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}) == vector<vector<int>>{{7, 4, 1}, {8, 5, 2}, {9, 6, 3}});
}

void test_two_by_two() {
    assert(preon_test::after({{1, 2}, {3, 4}}) == vector<vector<int>>{{3, 1}, {4, 2}});
}

void test_four_by_four() {
    assert(preon_test::after({{5, 1, 9, 11}, {2, 4, 8, 10}, {13, 3, 6, 7}, {15, 14, 12, 16}}) == vector<vector<int>>{{15, 13, 2, 5}, {14, 3, 4, 1}, {12, 6, 8, 9}, {16, 7, 10, 11}});
}

void test_equal_numbers() {
    assert(preon_test::after({{1, 1}, {2, 2}}) == vector<vector<int>>{{2, 1}, {2, 1}});
}

void test_only_one_corner() {
    assert(preon_test::after({{1, 0, 0}, {0, 0, 0}, {0, 0, 0}}) == vector<vector<int>>{{0, 0, 1}, {0, 0, 0}, {0, 0, 0}});
}

void test_only_an_edge() {
    assert(preon_test::after({{0, 1, 0}, {0, 0, 0}, {0, 0, 0}}) == vector<vector<int>>{{0, 0, 0}, {0, 0, 1}, {0, 0, 0}});
}

void test_negative_numbers() {
    assert(preon_test::after({{-1, -2}, {-3, -4}}) == vector<vector<int>>{{-3, -1}, {-4, -2}});
}

void test_rows_become_columns() {
    assert(preon_test::after({{1, 1, 1}, {2, 2, 2}, {3, 3, 3}}) == vector<vector<int>>{{3, 2, 1}, {3, 2, 1}, {3, 2, 1}});
}

void test_five_by_five() {
    assert(preon_test::after({{1, 2, 3, 4, 5}, {6, 7, 8, 9, 10}, {11, 12, 13, 14, 15}, {16, 17, 18, 19, 20}, {21, 22, 23, 24, 25}}) == vector<vector<int>>{{21, 16, 11, 6, 1}, {22, 17, 12, 7, 2}, {23, 18, 13, 8, 3}, {24, 19, 14, 9, 4}, {25, 20, 15, 10, 5}});
}

void test_random_1() {
    assert(preon_test::after({{10, 18, 10}, {5, 3, 1}, {19, 18, 1}}) == vector<vector<int>>{{19, 5, 10}, {18, 3, 18}, {1, 1, 10}});
}

void test_random_2() {
    assert(preon_test::after({{15, -4, 4}, {-8, -3, 19}, {1, 8, -3}}) == vector<vector<int>>{{1, -8, 15}, {8, -3, -4}, {-3, 19, 4}});
}

void test_random_3() {
    assert(preon_test::after({{2, 5, -3}, {2, -7, 8}, {-4, -2, 3}}) == vector<vector<int>>{{-4, 2, 2}, {-2, -7, 5}, {3, 8, -3}});
}

void test_random_4() {
    assert(preon_test::after({{-8, -3, -5, 6}, {6, 16, 13, 17}, {19, 10, -2, -3}, {-7, 0, 14, 16}}) == vector<vector<int>>{{-7, 19, 6, -8}, {0, 10, 16, -3}, {14, -2, 13, -5}, {16, -3, 17, 6}});
}

void test_random_5() {
    assert(preon_test::after({{12, -9, 7, -8}, {19, 0, 2, -5}, {12, 14, 20, 19}, {8, 2, 15, 3}}) == vector<vector<int>>{{8, 12, 19, 12}, {2, 14, 0, -9}, {15, 20, 2, 7}, {3, 19, -5, -8}});
}

void test_random_6() {
    assert(preon_test::after({{20, -7, 12}, {10, 18, 19}, {-3, 10, -9}}) == vector<vector<int>>{{-3, 10, 20}, {10, 18, -7}, {-9, 19, 12}});
}

void test_random_7() {
    assert(preon_test::after({{7, 14, 0, 12}, {5, -4, 0, -3}, {-5, 17, 4, 20}, {-6, 19, -6, 12}}) == vector<vector<int>>{{-6, -5, 5, 7}, {19, 17, -4, 14}, {-6, 4, 0, 0}, {12, 20, -3, 12}});
}

void test_random_8() {
    assert(preon_test::after({{13, 19}, {9, 13}}) == vector<vector<int>>{{9, 13}, {13, 19}});
}

void test_random_9() {
    assert(preon_test::after({{-4, 13, -5, -7}, {19, -8, -7, 19}, {12, 12, -5, 12}, {-4, 9, 4, 15}}) == vector<vector<int>>{{-4, 12, 19, -4}, {9, 12, -8, 13}, {4, -5, -7, -5}, {15, 12, 19, -7}});
}

void test_random_10() {
    assert(preon_test::after({{10, -6}, {20, 13}}) == vector<vector<int>>{{20, 10}, {13, -6}});
}

void test_random_11() {
    assert(preon_test::after({{10, 10, -3}, {7, 8, 16}, {4, 7, -8}}) == vector<vector<int>>{{4, 7, 10}, {7, 8, 10}, {-8, 16, -3}});
}

void test_random_12() {
    assert(preon_test::after({{-4, 5, 20}, {7, -7, 1}, {20, 13, 5}}) == vector<vector<int>>{{20, 7, -4}, {13, -7, 5}, {5, 1, 20}});
}

void test_random_13() {
    assert(preon_test::after({{19, 17}, {6, 11}}) == vector<vector<int>>{{6, 19}, {11, 17}});
}

void test_random_14() {
    assert(preon_test::after({{14, 5, 16}, {-6, 7, 13}, {5, 10, 15}}) == vector<vector<int>>{{5, -6, 14}, {10, 7, 5}, {15, 13, 16}});
}

void test_random_15() {
    assert(preon_test::after({{9, 8}, {17, 19}}) == vector<vector<int>>{{17, 9}, {19, 8}});
}

void test_random_16() {
    assert(preon_test::after({{5, 15, 16}, {15, -3, 13}, {13, 15, 4}}) == vector<vector<int>>{{13, 15, 5}, {15, -3, 15}, {4, 13, 16}});
}

void test_random_17() {
    assert(preon_test::after({{12, 10, 17}, {15, 5, 7}, {9, 13, -4}}) == vector<vector<int>>{{9, 15, 12}, {13, 5, 10}, {-4, 7, 17}});
}

void test_random_18() {
    assert(preon_test::after({{-1, 11, -8}, {-1, 20, 4}, {5, 15, 4}}) == vector<vector<int>>{{5, -1, -1}, {15, 20, 11}, {4, 4, -8}});
}

void test_random_19() {
    assert(preon_test::after({{-7, 13, 7}, {-2, 6, -7}, {16, -4, 16}}) == vector<vector<int>>{{16, -2, -7}, {-4, 6, 13}, {16, -7, 7}});
}

void test_random_20() {
    assert(preon_test::after({{-5, 16, -9, 16}, {12, 18, 12, 5}, {0, 5, -7, 6}, {7, 16, 5, 11}}) == vector<vector<int>>{{7, 0, 12, -5}, {16, 5, 18, 16}, {5, -7, 12, -9}, {11, 6, 5, 16}});
}

void test_random_21() {
    assert(preon_test::after({{-2, 9, 9}, {-6, -7, 15}, {-7, -2, -7}}) == vector<vector<int>>{{-7, -6, -2}, {-2, -7, 9}, {-7, 15, 9}});
}

void test_random_22() {
    assert(preon_test::after({{19, 19, 19}, {5, 9, 11}, {-9, 1, -4}}) == vector<vector<int>>{{-9, 5, 19}, {1, 9, 19}, {-4, 11, 19}});
}

void test_random_23() {
    assert(preon_test::after({{4, -4, -7}, {0, 10, 15}, {-7, -3, -2}}) == vector<vector<int>>{{-7, 0, 4}, {-3, 10, -4}, {-2, 15, -7}});
}

void test_random_24() {
    assert(preon_test::after({{11, 14, 11, 18}, {-2, -7, 18, 14}, {-6, 4, 2, -1}, {11, 15, -2, 17}}) == vector<vector<int>>{{11, -6, -2, 11}, {15, 4, -7, 14}, {-2, 2, 18, 11}, {17, -1, 14, 18}});
}

void test_random_25() {
    assert(preon_test::after({{-1, 19, -3}, {8, 10, -4}, {16, 19, 1}}) == vector<vector<int>>{{16, 8, -1}, {19, 10, 19}, {1, -4, -3}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_by_two, test_four_by_four, test_equal_numbers,
                               test_only_one_corner, test_only_an_edge, test_negative_numbers,
                               test_rows_become_columns, test_random_1, test_random_2, test_random_3,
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
