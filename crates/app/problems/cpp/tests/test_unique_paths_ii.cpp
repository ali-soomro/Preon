// Tests for unique_paths_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../unique_paths_ii.cpp"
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
    vector<vector<int>> grid = {{0, 0, 0}, {0, 1, 0}, {0, 0, 0}};
    assert(count_paths(grid) == 2);
}

void test_two_by_two() {
    vector<vector<int>> grid = {{0, 1}, {0, 0}};
    assert(count_paths(grid) == 1);
}

void test_start_is_blocked() {
    vector<vector<int>> grid = {{1, 0}, {0, 0}};
    assert(count_paths(grid) == 0);
}

void test_end_is_blocked() {
    vector<vector<int>> grid = {{0, 0}, {0, 1}};
    assert(count_paths(grid) == 0);
}

void test_blocked_row() {
    vector<vector<int>> grid = {{0, 1, 0}};
    assert(count_paths(grid) == 0);
}

void test_nothing_blocked() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 28);
}

void test_blocked_edge() {
    vector<vector<int>> grid = {{0, 1, 0}, {0, 0, 0}};
    assert(count_paths(grid) == 1);
}

void test_one_cell() {
    vector<vector<int>> grid = {{0}};
    assert(count_paths(grid) == 1);
}

void test_big_grid() {
    vector<vector<int>> grid = vector<vector<int>>(18, preon_test::repeated(vector<int>{0}, 18));
    assert(count_paths(grid) == 2333606220LL);
}

void test_blocked_in_the_first_column() {
    vector<vector<int>> grid = {{0, 0}, {1, 0}, {0, 0}};
    assert(count_paths(grid) == 1);
}

void test_one_blocked_cell() {
    vector<vector<int>> grid = {{1}};
    assert(count_paths(grid) == 0);
}

void test_one_free_row() {
    vector<vector<int>> grid = {{0, 0, 0, 0}};
    assert(count_paths(grid) == 1);
}

void test_one_free_column() {
    vector<vector<int>> grid = {{0}, {0}, {0}};
    assert(count_paths(grid) == 1);
}

void test_wall_across() {
    vector<vector<int>> grid = {{0, 0, 0}, {1, 1, 1}, {0, 0, 0}};
    assert(count_paths(grid) == 0);
}

void test_one_gap_in_the_wall() {
    vector<vector<int>> grid = {{0, 0, 0}, {1, 0, 1}, {0, 0, 0}};
    assert(count_paths(grid) == 1);
}

void test_only_the_edge() {
    vector<vector<int>> grid = {{0, 0, 0}, {0, 1, 1}, {0, 0, 0}};
    assert(count_paths(grid) == 1);
}

void test_huge_grid() {
    vector<vector<int>> grid = vector<vector<int>>(30, preon_test::repeated(vector<int>{0}, 30));
    assert(count_paths(grid) == 30067266499541040LL);
}

void test_random_1() {
    vector<vector<int>> grid = {{1, 0, 0, 0}, {1, 0, 1, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {1, 0, 0, 0}};
    assert(count_paths(grid) == 0);
}

void test_random_2() {
    vector<vector<int>> grid = {{0, 1}, {0, 0}, {0, 0}, {1, 1}, {0, 0}, {0, 0}};
    assert(count_paths(grid) == 0);
}

void test_random_3() {
    vector<vector<int>> grid = {{1, 0, 1, 0, 0}, {0, 0, 0, 0, 0}, {0, 1, 1, 0, 0}, {0, 0, 0, 1, 1}, {0, 1, 0, 0, 0}, {0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 0);
}

void test_random_4() {
    vector<vector<int>> grid = {{0, 1, 0, 0, 0, 0}, {0, 0, 1, 1, 1, 0}, {0, 0, 1, 0, 0, 0}, {0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 51);
}

void test_random_5() {
    vector<vector<int>> grid = {{1, 0, 0, 0}, {0, 0, 0, 0}};
    assert(count_paths(grid) == 0);
}

void test_random_6() {
    vector<vector<int>> grid = {{1, 0, 0}, {0, 0, 1}, {1, 0, 1}, {0, 0, 0}, {0, 0, 1}};
    assert(count_paths(grid) == 0);
}

void test_random_7() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 1);
}

void test_random_8() {
    vector<vector<int>> grid = {{0, 0, 0}, {0, 0, 0}, {1, 0, 0}};
    assert(count_paths(grid) == 5);
}

void test_random_9() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {1, 0, 0, 0}, {1, 1, 0, 0}};
    assert(count_paths(grid) == 5);
}

void test_random_10() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 1, 1}, {0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 18);
}

void test_random_11() {
    vector<vector<int>> grid = {{0, 0, 0}};
    assert(count_paths(grid) == 1);
}

void test_random_12() {
    vector<vector<int>> grid = {{0, 0, 1}, {1, 0, 0}, {0, 0, 0}};
    assert(count_paths(grid) == 2);
}

void test_random_13() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 1}, {0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 4);
}

void test_random_14() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {0, 0, 1, 0}, {0, 1, 0, 0}, {1, 0, 0, 0}};
    assert(count_paths(grid) == 1);
}

void test_random_15() {
    vector<vector<int>> grid = {{0, 1}, {0, 0}, {0, 0}, {1, 0}};
    assert(count_paths(grid) == 2);
}

void test_random_16() {
    vector<vector<int>> grid = {{0, 1, 0, 0, 0}, {0, 0, 0, 0, 0}, {0, 1, 1, 0, 0}, {0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 4);
}

void test_random_17() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {0, 0, 0, 0}, {1, 1, 0, 0}, {0, 1, 0, 0}};
    assert(count_paths(grid) == 10);
}

void test_random_18() {
    vector<vector<int>> grid = {{0, 1}, {0, 0}, {0, 0}, {0, 0}, {0, 0}};
    assert(count_paths(grid) == 4);
}

void test_random_19() {
    vector<vector<int>> grid = {{0, 0, 1, 0}, {0, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 0, 0}, {0, 1, 0, 0}};
    assert(count_paths(grid) == 10);
}

void test_random_20() {
    vector<vector<int>> grid = {{0, 0, 0, 1, 1, 0}, {1, 0, 0, 0, 0, 1}, {0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0}, {0, 0, 0, 1, 1, 0}, {0, 0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 29);
}

void test_random_21() {
    vector<vector<int>> grid = {{0, 0, 0, 1, 0}, {0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}, {1, 1, 0, 0, 0}, {0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 48);
}

void test_random_22() {
    vector<vector<int>> grid = {{0, 0, 0}, {0, 1, 0}};
    assert(count_paths(grid) == 1);
}

void test_random_23() {
    vector<vector<int>> grid = {{0, 0, 1, 0, 1}, {0, 0, 0, 0, 1}, {0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}, {0, 1, 0, 1, 0}, {0, 1, 1, 0, 0}};
    assert(count_paths(grid) == 23);
}

void test_random_24() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 0}, {1, 0, 0, 0, 1}, {0, 0, 0, 1, 1}, {0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 4);
}

void test_random_25() {
    vector<vector<int>> grid = {{0, 0, 0, 1, 0}, {0, 0, 0, 0, 0}, {1, 0, 0, 0, 0}, {0, 0, 0, 0, 0}};
    assert(count_paths(grid) == 26);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_by_two, test_start_is_blocked,
                               test_end_is_blocked, test_blocked_row, test_nothing_blocked,
                               test_blocked_edge, test_one_cell, test_big_grid,
                               test_blocked_in_the_first_column, test_one_blocked_cell,
                               test_one_free_row, test_one_free_column, test_wall_across,
                               test_one_gap_in_the_wall, test_only_the_edge, test_huge_grid,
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
