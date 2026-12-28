// Tests for game_of_life.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../game_of_life.cpp"
#include <cassert>

namespace preon_test {

vector<vector<int>> after(vector<vector<int>> grid) {
    next_step(grid);
    return grid;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({{0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {0, 0, 0}}) == vector<vector<int>>{{0, 0, 0}, {1, 0, 1}, {0, 1, 1}, {0, 1, 0}});
}

void test_three_make_a_fourth() {
    assert(preon_test::after({{1, 1}, {1, 0}}) == vector<vector<int>>{{1, 1}, {1, 1}});
}

void test_turning_line() {
    assert(preon_test::after({{0, 1, 0}, {0, 1, 0}, {0, 1, 0}}) == vector<vector<int>>{{0, 0, 0}, {1, 1, 1}, {0, 0, 0}});
}

void test_lonely() {
    assert(preon_test::after({{1}}) == vector<vector<int>>{{0}});
}

void test_crowded() {
    assert(preon_test::after({{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}) == vector<vector<int>>{{1, 0, 1}, {0, 0, 0}, {1, 0, 1}});
}

void test_one_row() {
    assert(preon_test::after({{1, 1, 1, 0}}) == vector<vector<int>>{{0, 1, 0, 0}});
}

void test_four_neighbours_are_too_many() {
    assert(preon_test::after({{0, 1, 0}, {1, 1, 1}, {0, 1, 0}}) == vector<vector<int>>{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}});
}

void test_two_die() {
    assert(preon_test::after({{1, 1}}) == vector<vector<int>>{{0, 0}});
}

void test_one_column() {
    assert(preon_test::after({{1}, {1}, {1}}) == vector<vector<int>>{{0}, {1}, {0}});
}

void test_lying_line() {
    assert(preon_test::after({{0, 0, 0}, {1, 1, 1}, {0, 0, 0}}) == vector<vector<int>>{{0, 1, 0}, {0, 1, 0}, {0, 1, 0}});
}

void test_edges_dont_meet() {
    assert(preon_test::after({{1, 0, 0, 1}, {0, 0, 0, 0}, {0, 0, 0, 0}, {1, 0, 0, 1}}) == vector<vector<int>>{{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}});
}

void test_born_in_the_middle() {
    assert(preon_test::after({{1, 0, 1}, {0, 0, 0}, {0, 1, 0}}) == vector<vector<int>>{{0, 0, 0}, {0, 1, 0}, {0, 0, 0}});
}

void test_two_lines() {
    assert(preon_test::after({{0, 0, 0, 0}, {0, 1, 1, 1}, {1, 1, 1, 0}, {0, 0, 0, 0}}) == vector<vector<int>>{{0, 0, 1, 0}, {1, 0, 0, 1}, {1, 0, 0, 1}, {0, 1, 0, 0}});
}

void test_random_1() {
    assert(preon_test::after({{0, 0, 1}, {1, 0, 1}, {0, 1, 1}}) == vector<vector<int>>{{0, 1, 0}, {0, 0, 1}, {0, 1, 1}});
}

void test_random_2() {
    assert(preon_test::after({{0, 1, 0, 1}, {0, 0, 0, 0}, {1, 1, 0, 0}, {1, 1, 1, 0}}) == vector<vector<int>>{{0, 0, 0, 0}, {1, 1, 1, 0}, {1, 0, 1, 0}, {1, 0, 1, 0}});
}

void test_random_3() {
    assert(preon_test::after({{0, 0}, {1, 0}, {0, 1}, {1, 1}}) == vector<vector<int>>{{0, 0}, {0, 0}, {0, 1}, {1, 1}});
}

void test_random_4() {
    assert(preon_test::after({{0, 0, 1, 0}, {0, 1, 1, 1}}) == vector<vector<int>>{{0, 1, 1, 1}, {0, 1, 1, 1}});
}

void test_random_5() {
    assert(preon_test::after({{0, 0, 1, 1}}) == vector<vector<int>>{{0, 0, 0, 0}});
}

void test_random_6() {
    assert(preon_test::after({{0, 0}, {1, 0}, {1, 0}, {0, 1}}) == vector<vector<int>>{{0, 0}, {0, 0}, {1, 1}, {0, 0}});
}

void test_random_7() {
    assert(preon_test::after({{1, 0, 0}, {1, 1, 1}, {0, 0, 0}, {1, 1, 1}}) == vector<vector<int>>{{1, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 0}});
}

void test_random_8() {
    assert(preon_test::after({{1, 1}, {1, 1}, {1, 1}, {0, 0}}) == vector<vector<int>>{{1, 1}, {0, 0}, {1, 1}, {0, 0}});
}

void test_random_9() {
    assert(preon_test::after({{1, 0}, {1, 1}, {1, 0}}) == vector<vector<int>>{{1, 1}, {1, 1}, {1, 1}});
}

void test_random_10() {
    assert(preon_test::after({{1}, {1}, {0}}) == vector<vector<int>>{{0}, {0}, {0}});
}

void test_random_11() {
    assert(preon_test::after({{1, 0, 0, 0}, {1, 1, 1, 0}}) == vector<vector<int>>{{1, 0, 0, 0}, {1, 1, 0, 0}});
}

void test_random_12() {
    assert(preon_test::after({{1, 0}, {1, 1}}) == vector<vector<int>>{{1, 1}, {1, 1}});
}

void test_random_13() {
    assert(preon_test::after({{1, 1}, {1, 1}, {0, 0}, {0, 1}}) == vector<vector<int>>{{1, 1}, {1, 1}, {1, 1}, {0, 0}});
}

void test_random_14() {
    assert(preon_test::after({{0, 1, 0, 1, 0}, {1, 1, 1, 1, 0}}) == vector<vector<int>>{{1, 1, 0, 1, 0}, {1, 1, 0, 1, 0}});
}

void test_random_15() {
    assert(preon_test::after({{0}, {1}}) == vector<vector<int>>{{0}, {0}});
}

void test_random_16() {
    assert(preon_test::after({{0}, {1}, {0}}) == vector<vector<int>>{{0}, {0}, {0}});
}

void test_random_17() {
    assert(preon_test::after({{1}, {1}}) == vector<vector<int>>{{0}, {0}});
}

void test_random_18() {
    assert(preon_test::after({{1, 0}, {0, 0}, {1, 1}, {1, 0}}) == vector<vector<int>>{{0, 0}, {1, 1}, {1, 1}, {1, 1}});
}

void test_random_19() {
    assert(preon_test::after({{0, 0}, {1, 1}, {0, 1}, {1, 1}}) == vector<vector<int>>{{0, 0}, {1, 1}, {0, 0}, {1, 1}});
}

void test_random_20() {
    assert(preon_test::after({{0, 1}, {1, 0}}) == vector<vector<int>>{{0, 0}, {0, 0}});
}

void test_random_21() {
    assert(preon_test::after({{1, 0}}) == vector<vector<int>>{{0, 0}});
}

void test_random_22() {
    assert(preon_test::after({{0, 1, 0, 1, 1}, {0, 0, 0, 1, 0}}) == vector<vector<int>>{{0, 0, 1, 1, 1}, {0, 0, 1, 1, 1}});
}

void test_random_23() {
    assert(preon_test::after({{0, 1}}) == vector<vector<int>>{{0, 0}});
}

void test_random_24() {
    assert(preon_test::after({{0, 0}, {0, 1}, {1, 0}}) == vector<vector<int>>{{0, 0}, {0, 0}, {0, 0}});
}

void test_random_25() {
    assert(preon_test::after({{0, 0, 0, 1, 0}, {1, 0, 1, 0, 0}, {1, 0, 1, 0, 1}}) == vector<vector<int>>{{0, 0, 0, 0, 0}, {0, 0, 1, 0, 0}, {0, 0, 0, 1, 0}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_three_make_a_fourth, test_turning_line, test_lonely,
                               test_crowded, test_one_row, test_four_neighbours_are_too_many,
                               test_two_die, test_one_column, test_lying_line, test_edges_dont_meet,
                               test_born_in_the_middle, test_two_lines, test_random_1, test_random_2,
                               test_random_3, test_random_4, test_random_5, test_random_6,
                               test_random_7, test_random_8, test_random_9, test_random_10,
                               test_random_11, test_random_12, test_random_13, test_random_14,
                               test_random_15, test_random_16, test_random_17, test_random_18,
                               test_random_19, test_random_20, test_random_21, test_random_22,
                               test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
