// Tests for minimum_path_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../minimum_path_sum.cpp"
#include <cassert>

namespace preon_test {

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    vector<vector<int>> grid = {{1, 3, 1}, {1, 5, 1}, {4, 2, 1}};
    assert(cheapest_path(grid) == 7);
}

void test_two_rows() {
    vector<vector<int>> grid = {{1, 2, 3}, {4, 5, 6}};
    assert(cheapest_path(grid) == 12);
}

void test_one_number() {
    vector<vector<int>> grid = {{5}};
    assert(cheapest_path(grid) == 5);
}

void test_one_row() {
    vector<vector<int>> grid = {{1, 2, 3}};
    assert(cheapest_path(grid) == 6);
}

void test_one_column() {
    vector<vector<int>> grid = {{1}, {2}, {3}};
    assert(cheapest_path(grid) == 6);
}

void test_the_smaller_step_isnt_best() {
    vector<vector<int>> grid = {{1, 2, 1}, {1, 9, 1}, {1, 9, 1}};
    assert(cheapest_path(grid) == 6);
}

void test_big_grid() {
    vector<vector<int>> grid = vector<vector<int>>(20, preon_test::repeated(vector<int>{1}, 20));
    assert(cheapest_path(grid) == 39);
}

void test_only_right_and_down() {
    vector<vector<int>> grid = {{1, 9, 1, 1, 1}, {1, 9, 1, 9, 1}, {1, 1, 1, 9, 1}};
    assert(cheapest_path(grid) == 15);
}

void test_only_zeros() {
    vector<vector<int>> grid = {{0, 0}, {0, 0}};
    assert(cheapest_path(grid) == 0);
}

void test_down_first() {
    vector<vector<int>> grid = {{1, 9}, {1, 1}};
    assert(cheapest_path(grid) == 3);
}

void test_right_first() {
    vector<vector<int>> grid = {{1, 1}, {9, 1}};
    assert(cheapest_path(grid) == 3);
}

void test_along_the_edge() {
    vector<vector<int>> grid = {{1, 1, 1}, {9, 9, 1}, {9, 9, 1}};
    assert(cheapest_path(grid) == 5);
}

void test_the_ends_count() {
    vector<vector<int>> grid = {{7, 0}, {0, 8}};
    assert(cheapest_path(grid) == 15);
}

void test_no_diagonal_steps() {
    vector<vector<int>> grid = {{1, 5, 9}, {5, 1, 5}, {9, 5, 1}};
    assert(cheapest_path(grid) == 13);
}

void test_random_1() {
    vector<vector<int>> grid = {{5, 6, 0}, {2, 8, 8}, {2, 7, 5}};
    assert(cheapest_path(grid) == 21);
}

void test_random_2() {
    vector<vector<int>> grid = {{2, 8}, {2, 6}, {4, 4}};
    assert(cheapest_path(grid) == 12);
}

void test_random_3() {
    vector<vector<int>> grid = {{4, 0, 4, 3}, {8, 1, 1, 5}};
    assert(cheapest_path(grid) == 11);
}

void test_random_4() {
    vector<vector<int>> grid = {{2, 8, 8, 7}, {5, 6, 9, 7}};
    assert(cheapest_path(grid) == 29);
}

void test_random_5() {
    vector<vector<int>> grid = {{4}, {4}, {2}, {2}, {5}};
    assert(cheapest_path(grid) == 17);
}

void test_random_6() {
    vector<vector<int>> grid = {{4}, {3}, {1}};
    assert(cheapest_path(grid) == 8);
}

void test_random_7() {
    vector<vector<int>> grid = {{9, 1, 7, 7}, {4, 8, 6, 4}};
    assert(cheapest_path(grid) == 27);
}

void test_random_8() {
    vector<vector<int>> grid = {{8}, {7}, {7}, {5}};
    assert(cheapest_path(grid) == 27);
}

void test_random_9() {
    vector<vector<int>> grid = {{7, 0, 8, 9}, {2, 9, 9, 4}, {8, 4, 1, 1}};
    assert(cheapest_path(grid) == 22);
}

void test_random_10() {
    vector<vector<int>> grid = {{5, 2}, {6, 3}, {7, 5}, {4, 3}, {3, 0}};
    assert(cheapest_path(grid) == 18);
}

void test_random_11() {
    vector<vector<int>> grid = {{9, 9, 7, 1, 2}, {2, 3, 3, 8, 9}, {5, 0, 2, 2, 6}};
    assert(cheapest_path(grid) == 24);
}

void test_random_12() {
    vector<vector<int>> grid = {{1, 2, 5, 1, 4}, {6, 9, 6, 2, 7}, {8, 7, 2, 3, 9}, {5, 7, 2, 0, 4}, {0, 8, 4, 8, 4}};
    assert(cheapest_path(grid) == 22);
}

void test_random_13() {
    vector<vector<int>> grid = {{5, 1}, {2, 5}};
    assert(cheapest_path(grid) == 11);
}

void test_random_14() {
    vector<vector<int>> grid = {{0, 7}, {9, 7}, {5, 9}};
    assert(cheapest_path(grid) == 23);
}

void test_random_15() {
    vector<vector<int>> grid = {{9, 3, 0}, {4, 7, 7}, {7, 9, 4}};
    assert(cheapest_path(grid) == 23);
}

void test_random_16() {
    vector<vector<int>> grid = {{4, 5, 9, 3}, {7, 3, 5, 7}, {9, 1, 3, 4}, {4, 0, 8, 9}, {1, 5, 4, 6}};
    assert(cheapest_path(grid) == 28);
}

void test_random_17() {
    vector<vector<int>> grid = {{8, 5, 1, 1, 0}, {8, 3, 8, 4, 6}};
    assert(cheapest_path(grid) == 21);
}

void test_random_18() {
    vector<vector<int>> grid = {{2, 6, 1, 5}};
    assert(cheapest_path(grid) == 14);
}

void test_random_19() {
    vector<vector<int>> grid = {{4}};
    assert(cheapest_path(grid) == 4);
}

void test_random_20() {
    vector<vector<int>> grid = {{9, 2, 3, 3, 9}, {0, 9, 2, 6, 4}};
    assert(cheapest_path(grid) == 26);
}

void test_random_21() {
    vector<vector<int>> grid = {{5, 1, 3}};
    assert(cheapest_path(grid) == 9);
}

void test_random_22() {
    vector<vector<int>> grid = {{2, 2, 3, 4, 8}};
    assert(cheapest_path(grid) == 19);
}

void test_random_23() {
    vector<vector<int>> grid = {{0, 8}, {1, 6}, {0, 6}, {0, 8}, {5, 8}};
    assert(cheapest_path(grid) == 14);
}

void test_random_24() {
    vector<vector<int>> grid = {{6}, {6}, {4}};
    assert(cheapest_path(grid) == 16);
}

void test_random_25() {
    vector<vector<int>> grid = {{5, 2, 1}};
    assert(cheapest_path(grid) == 8);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_rows, test_one_number, test_one_row,
                               test_one_column, test_the_smaller_step_isnt_best, test_big_grid,
                               test_only_right_and_down, test_only_zeros, test_down_first,
                               test_right_first, test_along_the_edge, test_the_ends_count,
                               test_no_diagonal_steps, test_random_1, test_random_2, test_random_3,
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
