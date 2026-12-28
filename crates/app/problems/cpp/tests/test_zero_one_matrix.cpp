// Tests for zero_one_matrix.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../zero_one_matrix.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> grid = {{0, 0, 0}, {0, 1, 0}, {1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{0, 0, 0}, {0, 1, 0}, {1, 2, 1}});
}

void test_one_row() {
    vector<vector<int>> grid = {{1, 1, 0, 1}};
    assert(distances(grid) == vector<vector<int>>{{2, 1, 0, 1}});
}

void test_from_the_corner() {
    vector<vector<int>> grid = {{1, 1, 1}, {1, 1, 1}, {1, 1, 0}};
    assert(distances(grid) == vector<vector<int>>{{4, 3, 2}, {3, 2, 1}, {2, 1, 0}});
}

void test_two_zeros() {
    vector<vector<int>> grid = {{0, 1, 1, 1, 0}};
    assert(distances(grid) == vector<vector<int>>{{0, 1, 2, 1, 0}});
}

void test_big_grid() {
    int size = 300;
    vector<vector<int>> grid(size, vector<int>(size, 1));
    grid[0][0] = 0;
    assert(distances(grid)[size - 1][size - 1] == 2 * (size - 1));
}

void test_only_zeros() {
    vector<vector<int>> grid = {{0, 0}, {0, 0}};
    assert(distances(grid) == vector<vector<int>>{{0, 0}, {0, 0}});
}

void test_one_column() {
    vector<vector<int>> grid = {{1}, {1}, {0}};
    assert(distances(grid) == vector<vector<int>>{{2}, {1}, {0}});
}

void test_zero_in_the_middle() {
    vector<vector<int>> grid = {{1, 1, 1}, {1, 0, 1}, {1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{2, 1, 2}, {1, 0, 1}, {2, 1, 2}});
}

void test_random_1() {
    vector<vector<int>> grid = {{1, 1, 1, 1, 1}, {0, 1, 1, 1, 1}, {0, 1, 1, 1, 1}, {1, 1, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 2, 3, 4, 5}, {0, 1, 2, 3, 4}, {0, 1, 2, 3, 4}, {1, 2, 3, 4, 5}});
}

void test_random_2() {
    vector<vector<int>> grid = {{1, 1, 1, 0, 0}, {1, 1, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{3, 2, 1, 0, 0}, {4, 3, 2, 1, 1}});
}

void test_random_3() {
    vector<vector<int>> grid = {{1, 0, 1, 1, 0}, {1, 1, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 0, 1, 1, 0}, {2, 1, 2, 2, 1}});
}

void test_random_4() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{2, 3, 4, 5}, {1, 2, 3, 4}, {0, 1, 2, 3}});
}

void test_random_5() {
    vector<vector<int>> grid = {{1, 1, 1}, {0, 1, 1}, {1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 2, 3}, {0, 1, 2}, {1, 2, 3}});
}

void test_random_6() {
    vector<vector<int>> grid = {{1}, {0}, {0}, {1}, {1}};
    assert(distances(grid) == vector<vector<int>>{{1}, {0}, {0}, {1}, {2}});
}

void test_random_7() {
    vector<vector<int>> grid = {{0}, {1}};
    assert(distances(grid) == vector<vector<int>>{{0}, {1}});
}

void test_random_8() {
    vector<vector<int>> grid = {{0, 0}, {0, 1}, {1, 1}};
    assert(distances(grid) == vector<vector<int>>{{0, 0}, {0, 1}, {1, 2}});
}

void test_random_9() {
    vector<vector<int>> grid = {{1, 1, 1, 1, 1}, {0, 1, 1, 1, 1}, {1, 1, 1, 1, 1}, {1, 1, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 2, 3, 4, 5}, {0, 1, 2, 3, 4}, {1, 2, 3, 4, 5}, {2, 3, 4, 5, 6}});
}

void test_random_10() {
    vector<vector<int>> grid = {{1, 1, 0, 1, 1}, {0, 0, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 1, 0, 1, 2}, {0, 0, 1, 2, 3}});
}

void test_random_11() {
    vector<vector<int>> grid = {{1, 0, 1, 1}, {1, 1, 0, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 0, 1, 2}, {2, 1, 0, 1}});
}

void test_random_12() {
    vector<vector<int>> grid = {{0, 1}, {0, 1}, {0, 1}, {1, 1}};
    assert(distances(grid) == vector<vector<int>>{{0, 1}, {0, 1}, {0, 1}, {1, 2}});
}

void test_random_13() {
    vector<vector<int>> grid = {{1, 1}, {1, 1}, {1, 0}, {1, 1}, {1, 1}};
    assert(distances(grid) == vector<vector<int>>{{3, 2}, {2, 1}, {1, 0}, {2, 1}, {3, 2}});
}

void test_random_14() {
    vector<vector<int>> grid = {{1}, {1}, {1}, {0}};
    assert(distances(grid) == vector<vector<int>>{{3}, {2}, {1}, {0}});
}

void test_random_15() {
    vector<vector<int>> grid = {{0, 1, 1, 1, 1}, {1, 1, 1, 1, 1}, {0, 0, 1, 0, 0}, {0, 1, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{0, 1, 2, 2, 2}, {1, 1, 2, 1, 1}, {0, 0, 1, 0, 0}, {0, 1, 2, 1, 1}});
}

void test_random_16() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {0, 1, 1, 1}, {1, 1, 1, 0}, {1, 1, 1, 1}, {1, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 2, 3, 2}, {0, 1, 2, 1}, {1, 2, 1, 0}, {2, 3, 2, 1}, {3, 4, 3, 2}});
}

void test_random_17() {
    vector<vector<int>> grid = {{1, 0, 0, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 0, 0, 1}, {2, 1, 1, 2}, {3, 2, 2, 3}, {4, 3, 3, 4}});
}

void test_random_18() {
    vector<vector<int>> grid = {{1, 0}, {0, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 0}, {0, 1}});
}

void test_random_19() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {0, 0, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{1, 1, 2, 3}, {0, 0, 1, 2}});
}

void test_random_20() {
    vector<vector<int>> grid = {{1, 1, 1, 0, 1}, {1, 0, 1, 1, 1}, {1, 1, 0, 1, 1}};
    assert(distances(grid) == vector<vector<int>>{{2, 1, 1, 0, 1}, {1, 0, 1, 1, 2}, {2, 1, 0, 1, 2}});
}

void test_random_21() {
    vector<vector<int>> grid = {{1, 1}, {1, 1}, {0, 1}, {1, 1}, {1, 1}};
    assert(distances(grid) == vector<vector<int>>{{2, 3}, {1, 2}, {0, 1}, {1, 2}, {2, 3}});
}

void test_random_22() {
    vector<vector<int>> grid = {{1, 1, 1, 1, 1}, {1, 1, 1, 1, 1}, {0, 0, 1, 1, 0}};
    assert(distances(grid) == vector<vector<int>>{{2, 2, 3, 3, 2}, {1, 1, 2, 2, 1}, {0, 0, 1, 1, 0}});
}

void test_random_23() {
    vector<vector<int>> grid = {{1}, {0}, {1}};
    assert(distances(grid) == vector<vector<int>>{{1}, {0}, {1}});
}

void test_random_24() {
    vector<vector<int>> grid = {{0, 1, 1}, {0, 0, 1}, {1, 1, 1}, {1, 0, 1}};
    assert(distances(grid) == vector<vector<int>>{{0, 1, 2}, {0, 0, 1}, {1, 1, 2}, {1, 0, 1}});
}

void test_random_25() {
    vector<vector<int>> grid = {{1, 1, 1, 0}};
    assert(distances(grid) == vector<vector<int>>{{3, 2, 1, 0}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_row, test_from_the_corner, test_two_zeros,
                               test_only_zeros, test_one_column, test_zero_in_the_middle, test_random_1,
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
