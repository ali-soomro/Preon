// Tests for surrounded_regions.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../surrounded_regions.cpp"
#include <cassert>

namespace preon_test {

vector<string> after(const vector<string>& lines) {
    vector<vector<char>> board;
    for (auto& line : lines) board.emplace_back(line.begin(), line.end());
    capture(board);
    vector<string> found;
    for (auto& row : board) found.emplace_back(row.begin(), row.end());
    return found;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({"XXXX", "XOOX", "XXOX", "XOXX"}) == vector<string>{"XXXX", "XXXX", "XXXX", "XOXX"});
}

void test_one_in_the_middle() {
    assert(preon_test::after({"XXX", "XOX", "XXX"}) == vector<string>{"XXX", "XXX", "XXX"});
}

void test_several_areas() {
    assert(preon_test::after({"XXXXX", "XOXOX", "XXXOX", "XOXXX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXX", "XOXXX"});
}

void test_corners_dont_connect() {
    assert(preon_test::after({"OXX", "XOX", "XXX"}) == vector<string>{"OXX", "XXX", "XXX"});
}

void test_connected_to_the_edge() {
    assert(preon_test::after({"XOXXX", "XOOXX", "XXXOX", "XXXXX"}) == vector<string>{"XOXXX", "XOOXX", "XXXXX", "XXXXX"});
}

void test_winding_way_out() {
    assert(preon_test::after({"XXXXX", "XOOOX", "XXXOX", "XOXOX"}) == vector<string>{"XXXXX", "XOOOX", "XXXOX", "XOXOX"});
    assert(preon_test::after({"XXXXX", "XOOOX", "XXXOX", "XXXXX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXX", "XXXXX"});
}

void test_open_at_the_side() {
    assert(preon_test::after({"XXXXX", "OOXOO", "XXXXX"}) == vector<string>{"XXXXX", "OOXOO", "XXXXX"});
    assert(preon_test::after({"XXXXX", "OOXOX", "XXXXX"}) == vector<string>{"XXXXX", "OOXXX", "XXXXX"});
}

void test_two_in_a_row() {
    assert(preon_test::after({"XXXX", "XOOX", "XXXX"}) == vector<string>{"XXXX", "XXXX", "XXXX"});
}

void test_around_an_x() {
    assert(preon_test::after({"XXXXX", "XOOOX", "XOXOX", "XOOOX", "XXXXX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXX", "XXXXX", "XXXXX"});
}

void test_diagonal_to_the_edge() {
    assert(preon_test::after({"XXXO", "XXOX", "XXXX"}) == vector<string>{"XXXO", "XXXX", "XXXX"});
}

void test_one_caught_and_one_free() {
    assert(preon_test::after({"XXXX", "XOXO", "XXXX"}) == vector<string>{"XXXX", "XXXO", "XXXX"});
}

void test_upwards_to_the_edge() {
    assert(preon_test::after({"XXXXX", "XOXOX", "XOXOX", "XOXXX"}) == vector<string>{"XXXXX", "XOXXX", "XOXXX", "XOXXX"});
}

void test_small_or_not() {
    assert(preon_test::after({"O"}) == vector<string>{"O"});
    assert(preon_test::after({"OO", "OO"}) == vector<string>{"OO", "OO"});
    assert(preon_test::after({"OOO", "OOO", "OOO"}) == vector<string>{"OOO", "OOO", "OOO"});
    assert(preon_test::after({"XXX", "XOX", "XXX"}) == vector<string>{"XXX", "XXX", "XXX"});
}

void test_random_1() {
    assert(preon_test::after({"OXXX", "XOOX", "XXXX"}) == vector<string>{"OXXX", "XXXX", "XXXX"});
}

void test_random_2() {
    assert(preon_test::after({"XXOOX", "XOOXO", "XOXOX", "XXXXX"}) == vector<string>{"XXOOX", "XOOXO", "XOXXX", "XXXXX"});
}

void test_random_3() {
    assert(preon_test::after({"OXXXX", "XOOOX", "XOXOO", "XOXOX", "XXOXO", "XXXXX"}) == vector<string>{"OXXXX", "XOOOX", "XOXOO", "XOXOX", "XXXXO", "XXXXX"});
}

void test_random_4() {
    assert(preon_test::after({"XXXXX", "XOOOX", "XXOXO", "XXXOO", "XXXOO", "OOXOX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXO", "XXXOO", "XXXOO", "OOXOX"});
}

void test_random_5() {
    assert(preon_test::after({"OXXX", "XOXX", "XXXO"}) == vector<string>{"OXXX", "XXXX", "XXXO"});
}

void test_random_6() {
    assert(preon_test::after({"XXXOXO", "XXOXOO", "OXOXXO", "OXOXOX", "OXOXOX", "OXXOXX"}) == vector<string>{"XXXOXO", "XXXXOO", "OXXXXO", "OXXXXX", "OXXXXX", "OXXOXX"});
}

void test_random_7() {
    assert(preon_test::after({"XXO", "XOX", "XOX", "OXX", "XXO", "OXX"}) == vector<string>{"XXO", "XXX", "XXX", "OXX", "XXO", "OXX"});
}

void test_random_8() {
    assert(preon_test::after({"OOOOO", "XOOXO", "OXXXX", "XOOOX", "XOOXX", "OXXOX"}) == vector<string>{"OOOOO", "XOOXO", "OXXXX", "XXXXX", "XXXXX", "OXXOX"});
}

void test_random_9() {
    assert(preon_test::after({"XXXO", "XOXX", "XXXX", "XOOX", "XXXX"}) == vector<string>{"XXXO", "XXXX", "XXXX", "XXXX", "XXXX"});
}

void test_random_10() {
    assert(preon_test::after({"XXOX", "XOXX", "XOOX", "XXXO", "OOXX"}) == vector<string>{"XXOX", "XXXX", "XXXX", "XXXO", "OOXX"});
}

void test_random_11() {
    assert(preon_test::after({"XXXX", "OXOX", "XOXX", "OOOX", "OXOO"}) == vector<string>{"XXXX", "OXXX", "XOXX", "OOOX", "OXOO"});
}

void test_random_12() {
    assert(preon_test::after({"XOOXOO", "XOXOXX", "OOXXXO"}) == vector<string>{"XOOXOO", "XOXXXX", "OOXXXO"});
}

void test_random_13() {
    assert(preon_test::after({"OOXXO", "OOXOX", "OXOOX", "XOXOX", "XXOOO", "XXXXX"}) == vector<string>{"OOXXO", "OOXOX", "OXOOX", "XXXOX", "XXOOO", "XXXXX"});
}

void test_random_14() {
    assert(preon_test::after({"XXOOXX", "XOOOOX", "OOXOOO", "XXOOOO", "XOXXOX", "XXXXXX"}) == vector<string>{"XXOOXX", "XOOOOX", "OOXOOO", "XXOOOO", "XXXXOX", "XXXXXX"});
}

void test_random_15() {
    assert(preon_test::after({"XOXXXX", "OOXOOX", "XOXOOX", "XOXXXX"}) == vector<string>{"XOXXXX", "OOXXXX", "XOXXXX", "XOXXXX"});
}

void test_random_16() {
    assert(preon_test::after({"OXXXX", "OOXOX", "XOXOX", "XXOXO"}) == vector<string>{"OXXXX", "OOXXX", "XOXXX", "XXOXO"});
}

void test_random_17() {
    assert(preon_test::after({"OXX", "XOX", "XXO", "XOX", "OXO", "XXX"}) == vector<string>{"OXX", "XXX", "XXO", "XXX", "OXO", "XXX"});
}

void test_random_18() {
    assert(preon_test::after({"OXXXO", "XOXXO", "OXXXX"}) == vector<string>{"OXXXO", "XXXXO", "OXXXX"});
}

void test_random_19() {
    assert(preon_test::after({"OXXXOO", "XXOXOX", "OXXXXO"}) == vector<string>{"OXXXOO", "XXXXOX", "OXXXXO"});
}

void test_random_20() {
    assert(preon_test::after({"XOO", "OOX", "OXO", "XOX", "XOX", "XXX"}) == vector<string>{"XOO", "OOX", "OXO", "XXX", "XXX", "XXX"});
}

void test_random_21() {
    assert(preon_test::after({"XXXX", "XXOX", "XXXX", "XXOX"}) == vector<string>{"XXXX", "XXXX", "XXXX", "XXOX"});
}

void test_random_22() {
    assert(preon_test::after({"XOXOX", "XOOOX", "XOXXO", "XXOXX", "XOXOO", "XXOXX"}) == vector<string>{"XOXOX", "XOOOX", "XOXXO", "XXXXX", "XXXOO", "XXOXX"});
}

void test_random_23() {
    assert(preon_test::after({"OOOX", "XOOX", "XXXX", "XOXX", "XXXX"}) == vector<string>{"OOOX", "XOOX", "XXXX", "XXXX", "XXXX"});
}

void test_random_24() {
    assert(preon_test::after({"XXXXX", "XXOXX", "OOOXO", "XOXOX", "XXOXX"}) == vector<string>{"XXXXX", "XXOXX", "OOOXO", "XOXXX", "XXOXX"});
}

void test_random_25() {
    assert(preon_test::after({"XXXOX", "XXOXX", "XXXXO"}) == vector<string>{"XXXOX", "XXXXX", "XXXXO"});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_in_the_middle, test_several_areas,
                               test_corners_dont_connect, test_connected_to_the_edge,
                               test_winding_way_out, test_open_at_the_side, test_two_in_a_row,
                               test_around_an_x, test_diagonal_to_the_edge,
                               test_one_caught_and_one_free, test_upwards_to_the_edge,
                               test_small_or_not, test_random_1, test_random_2, test_random_3,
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
