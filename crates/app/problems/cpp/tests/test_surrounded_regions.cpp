// Tests for surrounded_regions.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../surrounded_regions.cpp"
#include <cassert>

namespace test {

vector<string> after(const vector<string>& lines) {
    vector<vector<char>> board;
    for (auto& line : lines) board.emplace_back(line.begin(), line.end());
    capture(board);
    vector<string> found;
    for (auto& row : board) found.emplace_back(row.begin(), row.end());
    return found;
}

}  // namespace test

void test_example() {
    assert(test::after({"XXXX", "XOOX", "XXOX", "XOXX"}) == vector<string>{"XXXX", "XXXX", "XXXX", "XOXX"});
}

void test_one_in_the_middle() {
    assert(test::after({"XXX", "XOX", "XXX"}) == vector<string>{"XXX", "XXX", "XXX"});
}

void test_several_areas() {
    assert(test::after({"XXXXX", "XOXOX", "XXXOX", "XOXXX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXX", "XOXXX"});
}

void test_corners_dont_connect() {
    assert(test::after({"OXX", "XOX", "XXX"}) == vector<string>{"OXX", "XXX", "XXX"});
}

void test_connected_to_the_edge() {
    assert(test::after({"XOXXX", "XOOXX", "XXXOX", "XXXXX"}) == vector<string>{"XOXXX", "XOOXX", "XXXXX", "XXXXX"});
}

void test_winding_way_out() {
    assert(test::after({"XXXXX", "XOOOX", "XXXOX", "XOXOX"}) == vector<string>{"XXXXX", "XOOOX", "XXXOX", "XOXOX"});
    assert(test::after({"XXXXX", "XOOOX", "XXXOX", "XXXXX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXX", "XXXXX"});
}

void test_open_at_the_side() {
    assert(test::after({"XXXXX", "OOXOO", "XXXXX"}) == vector<string>{"XXXXX", "OOXOO", "XXXXX"});
    assert(test::after({"XXXXX", "OOXOX", "XXXXX"}) == vector<string>{"XXXXX", "OOXXX", "XXXXX"});
}

void test_two_in_a_row() {
    assert(test::after({"XXXX", "XOOX", "XXXX"}) == vector<string>{"XXXX", "XXXX", "XXXX"});
}

void test_around_an_x() {
    assert(test::after({"XXXXX", "XOOOX", "XOXOX", "XOOOX", "XXXXX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXX", "XXXXX", "XXXXX"});
}

void test_diagonal_to_the_edge() {
    assert(test::after({"XXXO", "XXOX", "XXXX"}) == vector<string>{"XXXO", "XXXX", "XXXX"});
}

void test_one_caught_and_one_free() {
    assert(test::after({"XXXX", "XOXO", "XXXX"}) == vector<string>{"XXXX", "XXXO", "XXXX"});
}

void test_upwards_to_the_edge() {
    assert(test::after({"XXXXX", "XOXOX", "XOXOX", "XOXXX"}) == vector<string>{"XXXXX", "XOXXX", "XOXXX", "XOXXX"});
}

void test_small_or_not() {
    assert(test::after({"O"}) == vector<string>{"O"});
    assert(test::after({"OO", "OO"}) == vector<string>{"OO", "OO"});
    assert(test::after({"OOO", "OOO", "OOO"}) == vector<string>{"OOO", "OOO", "OOO"});
    assert(test::after({"XXX", "XOX", "XXX"}) == vector<string>{"XXX", "XXX", "XXX"});
}

void test_random_1() {
    assert(test::after({"OXXX", "XOOX", "XXXX"}) == vector<string>{"OXXX", "XXXX", "XXXX"});
}

void test_random_2() {
    assert(test::after({"XXOOX", "XOOXO", "XOXOX", "XXXXX"}) == vector<string>{"XXOOX", "XOOXO", "XOXXX", "XXXXX"});
}

void test_random_3() {
    assert(test::after({"OXXXX", "XOOOX", "XOXOO", "XOXOX", "XXOXO", "XXXXX"}) == vector<string>{"OXXXX", "XOOOX", "XOXOO", "XOXOX", "XXXXO", "XXXXX"});
}

void test_random_4() {
    assert(test::after({"XXXXX", "XOOOX", "XXOXO", "XXXOO", "XXXOO", "OOXOX"}) == vector<string>{"XXXXX", "XXXXX", "XXXXO", "XXXOO", "XXXOO", "OOXOX"});
}

void test_random_5() {
    assert(test::after({"OXXX", "XOXX", "XXXO"}) == vector<string>{"OXXX", "XXXX", "XXXO"});
}

void test_random_6() {
    assert(test::after({"XXXOXO", "XXOXOO", "OXOXXO", "OXOXOX", "OXOXOX", "OXXOXX"}) == vector<string>{"XXXOXO", "XXXXOO", "OXXXXO", "OXXXXX", "OXXXXX", "OXXOXX"});
}

void test_random_7() {
    assert(test::after({"XXO", "XOX", "XOX", "OXX", "XXO", "OXX"}) == vector<string>{"XXO", "XXX", "XXX", "OXX", "XXO", "OXX"});
}

void test_random_8() {
    assert(test::after({"OOOOO", "XOOXO", "OXXXX", "XOOOX", "XOOXX", "OXXOX"}) == vector<string>{"OOOOO", "XOOXO", "OXXXX", "XXXXX", "XXXXX", "OXXOX"});
}

void test_random_9() {
    assert(test::after({"XXXO", "XOXX", "XXXX", "XOOX", "XXXX"}) == vector<string>{"XXXO", "XXXX", "XXXX", "XXXX", "XXXX"});
}

void test_random_10() {
    assert(test::after({"XXOX", "XOXX", "XOOX", "XXXO", "OOXX"}) == vector<string>{"XXOX", "XXXX", "XXXX", "XXXO", "OOXX"});
}

void test_random_11() {
    assert(test::after({"XXXX", "OXOX", "XOXX", "OOOX", "OXOO"}) == vector<string>{"XXXX", "OXXX", "XOXX", "OOOX", "OXOO"});
}

void test_random_12() {
    assert(test::after({"XOOXOO", "XOXOXX", "OOXXXO"}) == vector<string>{"XOOXOO", "XOXXXX", "OOXXXO"});
}

void test_random_13() {
    assert(test::after({"OOXXO", "OOXOX", "OXOOX", "XOXOX", "XXOOO", "XXXXX"}) == vector<string>{"OOXXO", "OOXOX", "OXOOX", "XXXOX", "XXOOO", "XXXXX"});
}

void test_random_14() {
    assert(test::after({"XXOOXX", "XOOOOX", "OOXOOO", "XXOOOO", "XOXXOX", "XXXXXX"}) == vector<string>{"XXOOXX", "XOOOOX", "OOXOOO", "XXOOOO", "XXXXOX", "XXXXXX"});
}

void test_random_15() {
    assert(test::after({"XOXXXX", "OOXOOX", "XOXOOX", "XOXXXX"}) == vector<string>{"XOXXXX", "OOXXXX", "XOXXXX", "XOXXXX"});
}

void test_random_16() {
    assert(test::after({"OXXXX", "OOXOX", "XOXOX", "XXOXO"}) == vector<string>{"OXXXX", "OOXXX", "XOXXX", "XXOXO"});
}

void test_random_17() {
    assert(test::after({"OXX", "XOX", "XXO", "XOX", "OXO", "XXX"}) == vector<string>{"OXX", "XXX", "XXO", "XXX", "OXO", "XXX"});
}

void test_random_18() {
    assert(test::after({"OXXXO", "XOXXO", "OXXXX"}) == vector<string>{"OXXXO", "XXXXO", "OXXXX"});
}

void test_random_19() {
    assert(test::after({"OXXXOO", "XXOXOX", "OXXXXO"}) == vector<string>{"OXXXOO", "XXXXOX", "OXXXXO"});
}

void test_random_20() {
    assert(test::after({"XOO", "OOX", "OXO", "XOX", "XOX", "XXX"}) == vector<string>{"XOO", "OOX", "OXO", "XXX", "XXX", "XXX"});
}

void test_random_21() {
    assert(test::after({"XXXX", "XXOX", "XXXX", "XXOX"}) == vector<string>{"XXXX", "XXXX", "XXXX", "XXOX"});
}

void test_random_22() {
    assert(test::after({"XOXOX", "XOOOX", "XOXXO", "XXOXX", "XOXOO", "XXOXX"}) == vector<string>{"XOXOX", "XOOOX", "XOXXO", "XXXXX", "XXXOO", "XXOXX"});
}

void test_random_23() {
    assert(test::after({"OOOX", "XOOX", "XXXX", "XOXX", "XXXX"}) == vector<string>{"OOOX", "XOOX", "XXXX", "XXXX", "XXXX"});
}

void test_random_24() {
    assert(test::after({"XXXXX", "XXOXX", "OOOXO", "XOXOX", "XXOXX"}) == vector<string>{"XXXXX", "XXOXX", "OOOXO", "XOXXX", "XXOXX"});
}

void test_random_25() {
    assert(test::after({"XXXOX", "XXOXX", "XXXXO"}) == vector<string>{"XXXOX", "XXXXX", "XXXXO"});
}

void test_every_call_starts_fresh() {
    assert(test::after({"XXX", "XOX", "XXX"}) == vector<string>{"XXX", "XXX", "XXX"});
    assert(test::after({"XOXOX", "XOOOX", "XOXXO", "XXOXX", "XOXOO", "XXOXX"}) == vector<string>{"XOXOX", "XOOOX", "XOXXO", "XXXXX", "XXXOO", "XXOXX"});
    assert(test::after({"OXX", "XOX", "XXX"}) == vector<string>{"OXX", "XXX", "XXX"});
    assert(test::after({"XOO", "OOX", "OXO", "XOX", "XOX", "XXX"}) == vector<string>{"XOO", "OOX", "OXO", "XXX", "XXX", "XXX"});
    assert(test::after({"XXXX", "XOOX", "XXXX"}) == vector<string>{"XXXX", "XXXX", "XXXX"});
    assert(test::after({"XXX", "XOX", "XXX"}) == vector<string>{"XXX", "XXX", "XXX"});
    assert(test::after({"XOXOX", "XOOOX", "XOXXO", "XXOXX", "XOXOO", "XXOXX"}) == vector<string>{"XOXOX", "XOOOX", "XOXXO", "XXXXX", "XXXOO", "XXOXX"});
}
