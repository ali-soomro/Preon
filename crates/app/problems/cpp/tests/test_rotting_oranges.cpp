// Tests for rotting_oranges.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../rotting_oranges.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> grid = {{2, 1, 1}, {1, 1, 0}, {0, 1, 1}};
    assert(minutes(grid) == 4);
}

void test_out_of_reach() {
    vector<vector<int>> grid = {{2, 1, 1}, {0, 1, 1}, {1, 0, 1}};
    assert(minutes(grid) == -1);
}

void test_none_fresh() {
    vector<vector<int>> grid = {{0, 2}};
    assert(minutes(grid) == 0);
}

void test_no_oranges() {
    vector<vector<int>> grid = {{0}};
    assert(minutes(grid) == 0);
}

void test_from_two_sides() {
    vector<vector<int>> grid = {{2, 1, 1, 1, 2}};
    assert(minutes(grid) == 2);
}

void test_only_fresh() {
    vector<vector<int>> grid = {{1}};
    assert(minutes(grid) == -1);
}

void test_upwards() {
    vector<vector<int>> grid = {{1}, {2}};
    assert(minutes(grid) == 1);
}

void test_all_rotten() {
    vector<vector<int>> grid = {{2, 2}, {2, 2}};
    assert(minutes(grid) == 0);
}

void test_from_the_middle() {
    vector<vector<int>> grid = {{1, 1, 1}, {1, 2, 1}, {1, 1, 1}};
    assert(minutes(grid) == 2);
}

void test_around_a_wall() {
    vector<vector<int>> grid = {{2, 0, 1}, {1, 0, 1}, {1, 1, 1}};
    assert(minutes(grid) == 6);
}

void test_corners_dont_touch() {
    vector<vector<int>> grid = {{2, 0}, {0, 1}};
    assert(minutes(grid) == -1);
}

void test_random_1() {
    vector<vector<int>> grid = {{2, 1, 1, 1, 0}};
    assert(minutes(grid) == 3);
}

void test_random_2() {
    vector<vector<int>> grid = {{1, 1, 1, 1, 2}, {1, 1, 1, 1, 2}, {2, 1, 2, 1, 1}};
    assert(minutes(grid) == 3);
}

void test_random_3() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {0, 2, 1, 1}, {1, 1, 2, 0}};
    assert(minutes(grid) == 3);
}

void test_random_4() {
    vector<vector<int>> grid = {{1}, {1}};
    assert(minutes(grid) == -1);
}

void test_random_5() {
    vector<vector<int>> grid = {{0, 1, 1, 1, 1}, {1, 1, 0, 1, 1}};
    assert(minutes(grid) == -1);
}

void test_random_6() {
    vector<vector<int>> grid = {{2, 0, 1, 1, 1}, {2, 1, 1, 1, 1}, {0, 1, 1, 1, 2}, {2, 2, 1, 1, 1}};
    assert(minutes(grid) == 3);
}

void test_random_7() {
    vector<vector<int>> grid = {{1, 1}, {0, 1}, {1, 1}, {2, 1}, {2, 1}};
    assert(minutes(grid) == 5);
}

void test_random_8() {
    vector<vector<int>> grid = {{2, 1}, {1, 2}, {1, 1}};
    assert(minutes(grid) == 2);
}

void test_random_9() {
    vector<vector<int>> grid = {{1}, {1}, {1}};
    assert(minutes(grid) == -1);
}

void test_random_10() {
    vector<vector<int>> grid = {{1, 1, 2}, {2, 1, 1}};
    assert(minutes(grid) == 1);
}

void test_random_11() {
    vector<vector<int>> grid = {{1, 1}, {1, 1}};
    assert(minutes(grid) == -1);
}

void test_random_12() {
    vector<vector<int>> grid = {{1, 1, 1, 1}};
    assert(minutes(grid) == -1);
}

void test_random_13() {
    vector<vector<int>> grid = {{1, 2, 0, 1}, {0, 0, 0, 2}, {1, 1, 1, 1}};
    assert(minutes(grid) == 4);
}

void test_random_14() {
    vector<vector<int>> grid = {{1, 2}};
    assert(minutes(grid) == 1);
}

void test_random_15() {
    vector<vector<int>> grid = {{2, 1, 1}, {2, 2, 0}};
    assert(minutes(grid) == 2);
}

void test_random_16() {
    vector<vector<int>> grid = {{1, 1, 1, 1, 0}, {2, 1, 1, 1, 0}};
    assert(minutes(grid) == 4);
}

void test_random_17() {
    vector<vector<int>> grid = {{1, 2, 1}, {2, 1, 1}};
    assert(minutes(grid) == 2);
}

void test_random_18() {
    vector<vector<int>> grid = {{1, 1, 2}, {1, 1, 2}, {0, 1, 1}, {1, 1, 1}};
    assert(minutes(grid) == 4);
}

void test_random_19() {
    vector<vector<int>> grid = {{1, 2, 0}, {2, 1, 1}};
    assert(minutes(grid) == 2);
}

void test_random_20() {
    vector<vector<int>> grid = {{2, 0}, {0, 0}, {1, 1}, {2, 1}};
    assert(minutes(grid) == 2);
}

void test_random_21() {
    vector<vector<int>> grid = {{0, 1, 1, 0}, {1, 0, 1, 1}, {1, 2, 2, 1}, {1, 1, 2, 1}};
    assert(minutes(grid) == 3);
}

void test_random_22() {
    vector<vector<int>> grid = {{1, 1, 1}, {0, 1, 1}, {1, 1, 1}, {2, 2, 1}};
    assert(minutes(grid) == 4);
}

void test_random_23() {
    vector<vector<int>> grid = {{2}};
    assert(minutes(grid) == 0);
}

void test_random_24() {
    vector<vector<int>> grid = {{1, 1, 1}, {1, 0, 1}, {1, 1, 1}, {2, 0, 1}};
    assert(minutes(grid) == 5);
}

void test_random_25() {
    vector<vector<int>> grid = {{1, 2, 2, 1}};
    assert(minutes(grid) == 1);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_out_of_reach, test_none_fresh, test_no_oranges,
                               test_from_two_sides, test_only_fresh, test_upwards, test_all_rotten,
                               test_from_the_middle, test_around_a_wall, test_corners_dont_touch,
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
