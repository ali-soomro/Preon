// Tests for minimum_height_trees.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../minimum_height_trees.cpp"
#include <cassert>

namespace preon_test {

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<vector<int>> links = {{1, 0}, {1, 2}, {1, 3}};
    assert(preon_test::sorted(best_roots(4, links)) == vector<int>{1});
}

void test_two_roots() {
    vector<vector<int>> links = {{3, 0}, {3, 1}, {3, 2}, {3, 4}, {5, 4}};
    assert(preon_test::sorted(best_roots(6, links)) == vector<int>{3, 4});
}

void test_one_node() {
    vector<vector<int>> links = {};
    assert(preon_test::sorted(best_roots(1, links)) == vector<int>{0});
}

void test_two_nodes() {
    vector<vector<int>> links = {{0, 1}};
    assert(preon_test::sorted(best_roots(2, links)) == vector<int>{0, 1});
}

void test_in_a_row() {
    vector<vector<int>> links = {{0, 1}, {1, 2}, {2, 3}, {3, 4}};
    assert(preon_test::sorted(best_roots(5, links)) == vector<int>{2});
}

void test_many_nodes() {
    vector<vector<int>> links;
    for (int i = 1; i < 65'535; i++) links.push_back({i, (i - 1) / 2});
    assert(best_roots(65'535, links) == vector<int>{0});
}

void test_a_short_side_branch() {
    vector<vector<int>> links = {{0, 3}, {1, 2}, {2, 3}, {3, 4}, {4, 5}};
    assert(preon_test::sorted(best_roots(6, links)) == vector<int>{3});
}

void test_three_in_a_row() {
    vector<vector<int>> links = {{2, 0}, {0, 1}};
    assert(preon_test::sorted(best_roots(3, links)) == vector<int>{0});
}

void test_four_in_a_row() {
    vector<vector<int>> links = {{0, 1}, {1, 2}, {2, 3}};
    assert(preon_test::sorted(best_roots(4, links)) == vector<int>{1, 2});
}

void test_most_links_isnt_best() {
    vector<vector<int>> links = {{0, 1}, {0, 2}, {0, 3}, {0, 4}, {4, 5}, {5, 6}, {6, 7}};
    assert(preon_test::sorted(best_roots(8, links)) == vector<int>{4, 5});
}

void test_a_big_star() {
    vector<vector<int>> links = {{6, 0}, {6, 1}, {6, 2}, {6, 3}, {6, 4}, {6, 5}};
    assert(preon_test::sorted(best_roots(7, links)) == vector<int>{6});
}

void test_two_stars() {
    vector<vector<int>> links = {{0, 1}, {0, 2}, {0, 3}, {3, 4}, {3, 5}};
    assert(preon_test::sorted(best_roots(6, links)) == vector<int>{0, 3});
}

void test_random_1() {
    vector<vector<int>> links = {{3, 2}, {1, 3}, {0, 1}};
    assert(preon_test::sorted(best_roots(4, links)) == vector<int>{1, 3});
}

void test_random_2() {
    vector<vector<int>> links = {{2, 0}, {1, 3}, {1, 0}};
    assert(preon_test::sorted(best_roots(4, links)) == vector<int>{0, 1});
}

void test_random_3() {
    vector<vector<int>> links = {{4, 2}, {2, 5}, {2, 1}, {1, 0}, {4, 3}};
    assert(preon_test::sorted(best_roots(6, links)) == vector<int>{2});
}

void test_random_4() {
    vector<vector<int>> links = {{1, 0}, {2, 0}};
    assert(preon_test::sorted(best_roots(3, links)) == vector<int>{0});
}

void test_random_5() {
    vector<vector<int>> links = {{6, 3}, {0, 6}, {1, 2}, {1, 5}, {6, 4}, {0, 7}, {2, 0}};
    assert(preon_test::sorted(best_roots(8, links)) == vector<int>{0, 2});
}

void test_random_6() {
    vector<vector<int>> links = {{2, 1}, {2, 0}};
    assert(preon_test::sorted(best_roots(3, links)) == vector<int>{2});
}

void test_random_7() {
    vector<vector<int>> links = {{3, 2}, {6, 7}, {4, 8}, {2, 4}, {7, 8}, {6, 5}, {2, 0}, {6, 1}};
    assert(preon_test::sorted(best_roots(9, links)) == vector<int>{8});
}

void test_random_8() {
    vector<vector<int>> links = {{4, 3}, {6, 9}, {0, 6}, {0, 7}, {8, 5}, {6, 2}, {1, 0}, {9, 8}, {2, 3}};
    assert(preon_test::sorted(best_roots(10, links)) == vector<int>{6});
}

void test_random_9() {
    vector<vector<int>> links = {{2, 1}, {3, 0}, {0, 2}};
    assert(preon_test::sorted(best_roots(4, links)) == vector<int>{0, 2});
}

void test_random_10() {
    vector<vector<int>> links = {{4, 6}, {5, 2}, {1, 2}, {0, 1}, {3, 7}, {7, 6}, {0, 4}};
    assert(preon_test::sorted(best_roots(8, links)) == vector<int>{0, 4});
}

void test_random_11() {
    vector<vector<int>> links = {{4, 3}, {9, 7}, {8, 3}, {8, 1}, {5, 9}, {5, 1}, {6, 2}, {4, 0}, {1, 6}};
    assert(preon_test::sorted(best_roots(10, links)) == vector<int>{1, 8});
}

void test_random_12() {
    vector<vector<int>> links = {{3, 0}, {2, 3}, {1, 0}, {4, 6}, {4, 5}, {0, 4}};
    assert(preon_test::sorted(best_roots(7, links)) == vector<int>{0});
}

void test_random_13() {
    vector<vector<int>> links = {{1, 3}, {0, 4}, {3, 4}, {1, 2}};
    assert(preon_test::sorted(best_roots(5, links)) == vector<int>{3});
}

void test_random_14() {
    vector<vector<int>> links = {{3, 5}, {1, 7}, {2, 7}, {1, 4}, {8, 0}, {8, 3}, {2, 0}, {8, 6}};
    assert(preon_test::sorted(best_roots(9, links)) == vector<int>{0, 2});
}

void test_random_15() {
    vector<vector<int>> links = {{2, 4}, {3, 4}, {1, 0}, {1, 2}};
    assert(preon_test::sorted(best_roots(5, links)) == vector<int>{2});
}

void test_random_16() {
    vector<vector<int>> links = {{5, 2}, {2, 3}, {4, 0}, {4, 3}, {5, 1}};
    assert(preon_test::sorted(best_roots(6, links)) == vector<int>{2, 3});
}

void test_random_17() {
    vector<vector<int>> links = {{2, 0}, {2, 1}, {3, 1}, {4, 2}};
    assert(preon_test::sorted(best_roots(5, links)) == vector<int>{1, 2});
}

void test_random_18() {
    vector<vector<int>> links = {{2, 1}, {1, 0}, {3, 4}, {0, 5}, {0, 4}};
    assert(preon_test::sorted(best_roots(6, links)) == vector<int>{0});
}

void test_random_19() {
    vector<vector<int>> links = {{0, 2}, {0, 1}};
    assert(preon_test::sorted(best_roots(3, links)) == vector<int>{0});
}

void test_random_20() {
    vector<vector<int>> links = {{1, 0}, {0, 2}};
    assert(preon_test::sorted(best_roots(3, links)) == vector<int>{0});
}

void test_random_21() {
    vector<vector<int>> links = {{2, 0}, {4, 2}, {3, 5}, {3, 0}, {1, 5}};
    assert(preon_test::sorted(best_roots(6, links)) == vector<int>{0, 3});
}

void test_random_22() {
    vector<vector<int>> links = {{5, 8}, {6, 0}, {1, 8}, {7, 4}, {7, 3}, {5, 2}, {3, 2}, {8, 6}};
    assert(preon_test::sorted(best_roots(9, links)) == vector<int>{2, 5});
}

void test_random_23() {
    vector<vector<int>> links = {{1, 0}, {2, 1}};
    assert(preon_test::sorted(best_roots(3, links)) == vector<int>{1});
}

void test_random_24() {
    vector<vector<int>> links = {{4, 0}, {3, 2}, {3, 1}, {4, 2}};
    assert(preon_test::sorted(best_roots(5, links)) == vector<int>{2});
}

void test_random_25() {
    vector<vector<int>> links = {{1, 6}, {3, 1}, {3, 5}, {0, 2}, {5, 4}, {0, 3}};
    assert(preon_test::sorted(best_roots(7, links)) == vector<int>{3});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_roots, test_one_node, test_two_nodes,
                               test_in_a_row, test_a_short_side_branch, test_three_in_a_row,
                               test_four_in_a_row, test_most_links_isnt_best, test_a_big_star,
                               test_two_stars, test_random_1, test_random_2, test_random_3,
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
