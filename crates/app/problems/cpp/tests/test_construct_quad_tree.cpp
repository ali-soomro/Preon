// Tests for construct_quad_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../construct_quad_tree.cpp"
#include <cassert>

namespace preon_test {

// A leaf is just its number, and anything else is a list of its four quarters: "[1, 0, 0, [1, 0, 0, 1]]".
string described(Node* node) {
    assert(node && "a part of the tree is missing");
    if (node->is_leaf) return to_string(node->val);
    return "[" + preon_test::described(node->top_left) + ", " + preon_test::described(node->top_right) + ", " + preon_test::described(node->bottom_left) + ", " + preon_test::described(node->bottom_right) + "]";
}

}  // namespace preon_test

void test_example() {
    vector<vector<int>> grid = {{0, 1}, {1, 0}};
    assert(preon_test::described(build(grid)) == "[0, 1, 1, 0]");
}

void test_all_the_same() {
    vector<vector<int>> grid = {{1, 1}, {1, 1}};
    assert(preon_test::described(build(grid)) == "1");
}

void test_one_cell() {
    vector<vector<int>> grid = {{0}};
    assert(preon_test::described(build(grid)) == "0");
}

void test_one_quarter_is_mixed() {
    vector<vector<int>> grid = {{1, 1, 0, 0}, {1, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}};
    assert(preon_test::described(build(grid)) == "[1, 0, 0, [1, 0, 0, 1]]");
}

void test_eight_by_eight() {
    vector<int> half = {1, 1, 1, 1, 0, 0, 0, 0}, full(8, 1);
    vector<vector<int>> grid = {half, half, full, full, half, half, half, half};
    assert(preon_test::described(build(grid)) == "[1, [0, 0, 1, 1], 1, 0]");
}

void test_only_one_corner_is_mixed() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 0}, {1, 1, 0, 1}};
    assert(preon_test::described(build(grid)) == "[1, 1, 1, [1, 0, 0, 1]]");
}

void test_one_cell_with_a_one() {
    vector<vector<int>> grid = {{1}};
    assert(preon_test::described(build(grid)) == "1");
}

void test_all_zeros() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}};
    assert(preon_test::described(build(grid)) == "0");
}

void test_top_and_bottom() {
    vector<vector<int>> grid = {{1, 1}, {0, 0}};
    assert(preon_test::described(build(grid)) == "[1, 1, 0, 0]");
}

void test_left_and_right() {
    vector<vector<int>> grid = {{1, 0}, {1, 0}};
    assert(preon_test::described(build(grid)) == "[1, 0, 1, 0]");
}

void test_every_quarter_is_mixed() {
    vector<vector<int>> grid = {{0, 1, 0, 1}, {1, 0, 1, 0}, {0, 1, 0, 1}, {1, 0, 1, 0}};
    assert(preon_test::described(build(grid)) == "[[0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0]]");
}

void test_one_different_cell_in_a_big_grid() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 1}};
    assert(preon_test::described(build(grid)) == "[0, 0, 0, [0, 0, 0, [0, 0, 0, 1]]]");
}

void test_random_1() {
    vector<vector<int>> grid = {{0, 1, 0, 0}, {0, 0, 1, 1}, {0, 0, 0, 0}, {1, 0, 1, 1}};
    assert(preon_test::described(build(grid)) == "[[0, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 0], [0, 0, 1, 1]]");
}

void test_random_2() {
    vector<vector<int>> grid = {{0, 1, 0, 0}, {0, 1, 1, 1}, {1, 0, 0, 0}, {1, 0, 0, 0}};
    assert(preon_test::described(build(grid)) == "[[0, 1, 0, 1], [0, 0, 1, 1], [1, 0, 1, 0], 0]");
}

void test_random_3() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {1, 0, 0, 0}, {0, 0, 1, 1}, {1, 1, 0, 0}};
    assert(preon_test::described(build(grid)) == "[[0, 0, 1, 0], 0, [0, 0, 1, 1], [1, 1, 0, 0]]");
}

void test_random_4() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {1, 1, 1, 1}, {1, 1, 1, 1}, {0, 0, 0, 0}};
    assert(preon_test::described(build(grid)) == "[[0, 0, 1, 1], [0, 0, 1, 1], [1, 1, 0, 0], [1, 1, 0, 0]]");
}

void test_random_5() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}};
    assert(preon_test::described(build(grid)) == "0");
}

void test_random_6() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}, {0, 0, 0, 0}};
    assert(preon_test::described(build(grid)) == "[1, 1, [1, 1, 0, 0], [1, 1, 0, 0]]");
}

void test_random_7() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1, 1, 1}, {0, 0, 0, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1, 1, 1}, {1, 1, 1, 1, 1, 1, 1, 1}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}};
    assert(preon_test::described(build(grid)) == "[[0, 0, [1, 1, 0, 0], [1, 1, 0, 0]], [0, 0, [1, 1, 0, 0], [1, 1, 0, 0]], [1, 1, 0, 0], [1, 1, 0, 0]]");
}

void test_random_8() {
    vector<vector<int>> grid = {{0, 0}, {0, 0}};
    assert(preon_test::described(build(grid)) == "0");
}

void test_random_9() {
    vector<vector<int>> grid = {{1, 1, 0, 0}, {1, 0, 0, 0}, {1, 1, 1, 0}, {0, 0, 0, 0}};
    assert(preon_test::described(build(grid)) == "[[1, 1, 1, 0], 0, [1, 1, 0, 0], [1, 0, 0, 0]]");
}

void test_random_10() {
    vector<vector<int>> grid = {{0, 1, 1, 0}, {0, 1, 0, 1}, {0, 0, 0, 1}, {1, 1, 1, 0}};
    assert(preon_test::described(build(grid)) == "[[0, 1, 0, 1], [1, 0, 0, 1], [0, 0, 1, 1], [0, 1, 1, 0]]");
}

void test_random_11() {
    vector<vector<int>> grid = {{0, 0, 1, 1}, {0, 0, 1, 1}, {0, 1, 1, 0}, {0, 1, 0, 1}};
    assert(preon_test::described(build(grid)) == "[0, 1, [0, 1, 0, 1], [1, 0, 0, 1]]");
}

void test_random_12() {
    vector<vector<int>> grid = {{0, 0, 0, 1}, {0, 0, 1, 1}, {1, 1, 0, 0}, {1, 1, 0, 0}};
    assert(preon_test::described(build(grid)) == "[0, [0, 1, 1, 1], 1, 0]");
}

void test_random_13() {
    vector<vector<int>> grid = {{1, 0, 0, 0}, {1, 0, 1, 1}, {1, 1, 1, 1}, {1, 1, 0, 0}};
    assert(preon_test::described(build(grid)) == "[[1, 0, 1, 0], [0, 0, 1, 1], 1, [1, 1, 0, 0]]");
}

void test_random_14() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {0, 0, 0, 0}, {0, 0, 0, 0}, {1, 1, 1, 1}};
    assert(preon_test::described(build(grid)) == "[[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]");
}

void test_random_15() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1, 1, 1}, {1, 1, 1, 1, 1, 1, 1, 1}, {1, 1, 1, 1, 1, 1, 1, 1}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1, 1, 1}};
    assert(preon_test::described(build(grid)) == "[[0, 0, 1, 1], [0, 0, 1, 1], [[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]], [[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]]");
}

void test_random_16() {
    vector<vector<int>> grid = {{1, 1}, {1, 1}};
    assert(preon_test::described(build(grid)) == "1");
}

void test_random_17() {
    vector<vector<int>> grid = {{1, 0}, {1, 1}};
    assert(preon_test::described(build(grid)) == "[1, 0, 1, 1]");
}

void test_random_18() {
    vector<vector<int>> grid = {{1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}};
    assert(preon_test::described(build(grid)) == "1");
}

void test_random_19() {
    vector<vector<int>> grid = {{1, 0}, {1, 0}};
    assert(preon_test::described(build(grid)) == "[1, 0, 1, 0]");
}

void test_random_20() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {1, 1, 1, 1}, {1, 1, 0, 0}, {1, 1, 1, 1}};
    assert(preon_test::described(build(grid)) == "[[0, 0, 1, 1], [0, 0, 1, 1], 1, [0, 0, 1, 1]]");
}

void test_random_21() {
    vector<vector<int>> grid = {{0, 1}, {0, 0}};
    assert(preon_test::described(build(grid)) == "[0, 1, 0, 0]");
}

void test_random_22() {
    vector<vector<int>> grid = {{1, 1, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 1}, {1, 1, 0, 1}};
    assert(preon_test::described(build(grid)) == "[[1, 1, 0, 0], 0, [0, 0, 1, 1], [0, 1, 0, 1]]");
}

void test_random_23() {
    vector<vector<int>> grid = {{0, 0, 0, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1, 1, 1}, {0, 0, 0, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1, 1, 1}, {0, 0, 0, 0, 0, 0, 0, 0}, {0, 0, 0, 0, 0, 0, 0, 0}, {1, 1, 1, 1, 1, 1, 1, 1}, {1, 1, 1, 1, 1, 1, 1, 1}};
    assert(preon_test::described(build(grid)) == "[[[0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1]], [[0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1]], [0, 0, 1, 1], [0, 0, 1, 1]]");
}

void test_random_24() {
    vector<vector<int>> grid = {{0, 0, 0, 0}, {1, 1, 0, 0}, {1, 1, 0, 1}, {1, 1, 1, 0}};
    assert(preon_test::described(build(grid)) == "[[0, 0, 1, 1], 0, 1, [0, 1, 1, 0]]");
}

void test_random_25() {
    vector<vector<int>> grid = {{0, 1, 0, 1}, {0, 0, 1, 1}, {1, 1, 1, 0}, {0, 0, 0, 1}};
    assert(preon_test::described(build(grid)) == "[[0, 1, 0, 0], [0, 1, 1, 1], [1, 1, 0, 0], [1, 0, 0, 1]]");
}

void test_every_call_starts_fresh() {
    vector<vector<int>> grid = {{1}};
    assert(preon_test::described(build(grid)) == "1");
    vector<vector<int>> grid2 = {{0, 1, 0, 1}, {0, 0, 1, 1}, {1, 1, 1, 0}, {0, 0, 0, 1}};
    assert(preon_test::described(build(grid2)) == "[[0, 1, 0, 0], [0, 1, 1, 1], [1, 1, 0, 0], [1, 0, 0, 1]]");
    vector<vector<int>> grid3 = {{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}};
    assert(preon_test::described(build(grid3)) == "0");
    vector<vector<int>> grid4 = {{1, 1, 1, 1}, {0, 0, 0, 0}, {0, 0, 0, 0}, {1, 1, 1, 1}};
    assert(preon_test::described(build(grid4)) == "[[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]");
    vector<vector<int>> grid5 = {{0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}};
    assert(preon_test::described(build(grid5)) == "0");
    vector<vector<int>> grid6 = {{1}};
    assert(preon_test::described(build(grid6)) == "1");
    vector<vector<int>> grid7 = {{0, 1, 0, 1}, {0, 0, 1, 1}, {1, 1, 1, 0}, {0, 0, 0, 1}};
    assert(preon_test::described(build(grid7)) == "[[0, 1, 0, 0], [0, 1, 1, 1], [1, 1, 0, 0], [1, 0, 0, 1]]");
}
