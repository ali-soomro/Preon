// Tests for game_of_life.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../game_of_life.cpp"
#include <cassert>

namespace test {

vector<vector<int>> after(vector<vector<int>> grid) {
    next_step(grid);
    return grid;
}

}  // namespace test

void test_example() {
    assert(test::after({{0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {0, 0, 0}}) == vector<vector<int>>{{0, 0, 0}, {1, 0, 1}, {0, 1, 1}, {0, 1, 0}});
}

void test_three_make_a_fourth() {
    assert(test::after({{1, 1}, {1, 0}}) == vector<vector<int>>{{1, 1}, {1, 1}});
}

void test_turning_line() {
    assert(test::after({{0, 1, 0}, {0, 1, 0}, {0, 1, 0}}) == vector<vector<int>>{{0, 0, 0}, {1, 1, 1}, {0, 0, 0}});
}

void test_lonely() {
    assert(test::after({{1}}) == vector<vector<int>>{{0}});
}

void test_crowded() {
    assert(test::after({{1, 1, 1}, {1, 1, 1}, {1, 1, 1}}) == vector<vector<int>>{{1, 0, 1}, {0, 0, 0}, {1, 0, 1}});
}

void test_one_row() {
    assert(test::after({{1, 1, 1, 0}}) == vector<vector<int>>{{0, 1, 0, 0}});
}

void test_four_neighbours_are_too_many() {
    assert(test::after({{0, 1, 0}, {1, 1, 1}, {0, 1, 0}}) == vector<vector<int>>{{1, 1, 1}, {1, 0, 1}, {1, 1, 1}});
}

void test_two_die() {
    assert(test::after({{1, 1}}) == vector<vector<int>>{{0, 0}});
}

void test_one_column() {
    assert(test::after({{1}, {1}, {1}}) == vector<vector<int>>{{0}, {1}, {0}});
}

void test_lying_line() {
    assert(test::after({{0, 0, 0}, {1, 1, 1}, {0, 0, 0}}) == vector<vector<int>>{{0, 1, 0}, {0, 1, 0}, {0, 1, 0}});
}

void test_edges_dont_meet() {
    assert(test::after({{1, 0, 0, 1}, {0, 0, 0, 0}, {0, 0, 0, 0}, {1, 0, 0, 1}}) == vector<vector<int>>{{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}});
}

void test_born_in_the_middle() {
    assert(test::after({{1, 0, 1}, {0, 0, 0}, {0, 1, 0}}) == vector<vector<int>>{{0, 0, 0}, {0, 1, 0}, {0, 0, 0}});
}

void test_two_lines() {
    assert(test::after({{0, 0, 0, 0}, {0, 1, 1, 1}, {1, 1, 1, 0}, {0, 0, 0, 0}}) == vector<vector<int>>{{0, 0, 1, 0}, {1, 0, 0, 1}, {1, 0, 0, 1}, {0, 1, 0, 0}});
}

void test_random_1() {
    assert(test::after({{0, 0, 1}, {1, 0, 1}, {0, 1, 1}}) == vector<vector<int>>{{0, 1, 0}, {0, 0, 1}, {0, 1, 1}});
}

void test_random_2() {
    assert(test::after({{0, 1, 0, 1}, {0, 0, 0, 0}, {1, 1, 0, 0}, {1, 1, 1, 0}}) == vector<vector<int>>{{0, 0, 0, 0}, {1, 1, 1, 0}, {1, 0, 1, 0}, {1, 0, 1, 0}});
}

void test_random_3() {
    assert(test::after({{0, 0}, {1, 0}, {0, 1}, {1, 1}}) == vector<vector<int>>{{0, 0}, {0, 0}, {0, 1}, {1, 1}});
}

void test_random_4() {
    assert(test::after({{0, 0, 1, 0}, {0, 1, 1, 1}}) == vector<vector<int>>{{0, 1, 1, 1}, {0, 1, 1, 1}});
}

void test_random_5() {
    assert(test::after({{0, 0, 1, 1}}) == vector<vector<int>>{{0, 0, 0, 0}});
}

void test_random_6() {
    assert(test::after({{0, 0}, {1, 0}, {1, 0}, {0, 1}}) == vector<vector<int>>{{0, 0}, {0, 0}, {1, 1}, {0, 0}});
}

void test_random_7() {
    assert(test::after({{1, 0, 0}, {1, 1, 1}, {0, 0, 0}, {1, 1, 1}}) == vector<vector<int>>{{1, 0, 0}, {1, 1, 0}, {0, 0, 0}, {0, 1, 0}});
}

void test_random_8() {
    assert(test::after({{1, 1}, {1, 1}, {1, 1}, {0, 0}}) == vector<vector<int>>{{1, 1}, {0, 0}, {1, 1}, {0, 0}});
}

void test_random_9() {
    assert(test::after({{1, 0}, {1, 1}, {1, 0}}) == vector<vector<int>>{{1, 1}, {1, 1}, {1, 1}});
}

void test_random_10() {
    assert(test::after({{1}, {1}, {0}}) == vector<vector<int>>{{0}, {0}, {0}});
}

void test_random_11() {
    assert(test::after({{1, 0, 0, 0}, {1, 1, 1, 0}}) == vector<vector<int>>{{1, 0, 0, 0}, {1, 1, 0, 0}});
}

void test_random_12() {
    assert(test::after({{1, 0}, {1, 1}}) == vector<vector<int>>{{1, 1}, {1, 1}});
}

void test_random_13() {
    assert(test::after({{1, 1}, {1, 1}, {0, 0}, {0, 1}}) == vector<vector<int>>{{1, 1}, {1, 1}, {1, 1}, {0, 0}});
}

void test_random_14() {
    assert(test::after({{0, 1, 0, 1, 0}, {1, 1, 1, 1, 0}}) == vector<vector<int>>{{1, 1, 0, 1, 0}, {1, 1, 0, 1, 0}});
}

void test_random_15() {
    assert(test::after({{0}, {1}}) == vector<vector<int>>{{0}, {0}});
}

void test_random_16() {
    assert(test::after({{0}, {1}, {0}}) == vector<vector<int>>{{0}, {0}, {0}});
}

void test_random_17() {
    assert(test::after({{1}, {1}}) == vector<vector<int>>{{0}, {0}});
}

void test_random_18() {
    assert(test::after({{1, 0}, {0, 0}, {1, 1}, {1, 0}}) == vector<vector<int>>{{0, 0}, {1, 1}, {1, 1}, {1, 1}});
}

void test_random_19() {
    assert(test::after({{0, 0}, {1, 1}, {0, 1}, {1, 1}}) == vector<vector<int>>{{0, 0}, {1, 1}, {0, 0}, {1, 1}});
}

void test_random_20() {
    assert(test::after({{0, 1}, {1, 0}}) == vector<vector<int>>{{0, 0}, {0, 0}});
}

void test_random_21() {
    assert(test::after({{1, 0}}) == vector<vector<int>>{{0, 0}});
}

void test_random_22() {
    assert(test::after({{0, 1, 0, 1, 1}, {0, 0, 0, 1, 0}}) == vector<vector<int>>{{0, 0, 1, 1, 1}, {0, 0, 1, 1, 1}});
}

void test_random_23() {
    assert(test::after({{0, 1}}) == vector<vector<int>>{{0, 0}});
}

void test_random_24() {
    assert(test::after({{0, 0}, {0, 1}, {1, 0}}) == vector<vector<int>>{{0, 0}, {0, 0}, {0, 0}});
}

void test_random_25() {
    assert(test::after({{0, 0, 0, 1, 0}, {1, 0, 1, 0, 0}, {1, 0, 1, 0, 1}}) == vector<vector<int>>{{0, 0, 0, 0, 0}, {0, 0, 1, 0, 0}, {0, 0, 0, 1, 0}});
}

void test_every_call_starts_fresh() {
    assert(test::after({{1}}) == vector<vector<int>>{{0}});
    assert(test::after({{0, 0}, {1, 1}, {0, 1}, {1, 1}}) == vector<vector<int>>{{0, 0}, {1, 1}, {0, 0}, {1, 1}});
    assert(test::after({{1, 1, 1, 0}}) == vector<vector<int>>{{0, 1, 0, 0}});
    assert(test::after({{1, 0}, {0, 0}, {1, 1}, {1, 0}}) == vector<vector<int>>{{0, 0}, {1, 1}, {1, 1}, {1, 1}});
    assert(test::after({{1, 1}}) == vector<vector<int>>{{0, 0}});
    assert(test::after({{1}}) == vector<vector<int>>{{0}});
    assert(test::after({{0, 0}, {1, 1}, {0, 1}, {1, 1}}) == vector<vector<int>>{{0, 0}, {1, 1}, {0, 0}, {1, 1}});
}
