// Tests for validate_binary_search_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../validate_binary_search_tree.cpp"
#include <cassert>
#include <optional>

// A gap in a tree.
#define null nullopt

namespace preon_test {

// Builds a tree level by level, from left to right. null leaves a gap.
TreeNode* tree(const vector<optional<int>>& items) {
    vector<TreeNode*> nodes;
    for (auto item : items) nodes.push_back(item ? new TreeNode(*item) : nullptr);
    size_t child = 1;
    for (auto node : nodes) {
        if (node && child < nodes.size()) node->left = nodes[child++];
        if (node && child < nodes.size()) node->right = nodes[child++];
    }
    return nodes.empty() ? nullptr : nodes[0];
}

}  // namespace preon_test

void test_example() {
    assert(is_search_tree(preon_test::tree({2, 1, 3})) == true);
}

void test_wrong_side() {
    assert(is_search_tree(preon_test::tree({5, 1, 4, null, null, 3, 6})) == false);
}

void test_wrong_further_down() {
    assert(is_search_tree(preon_test::tree({5, 4, 6, null, null, 3, 7})) == false);
}

void test_equal_isnt_allowed() {
    assert(is_search_tree(preon_test::tree({2, 2})) == false);
}

void test_deeper() {
    assert(is_search_tree(preon_test::tree({8, 3, 10, 1, 6, null, 14, null, null, 4, 7})) == true);
}

void test_one_node() {
    assert(is_search_tree(preon_test::tree({1})) == true);
}

void test_too_big_for_the_root() {
    assert(is_search_tree(preon_test::tree({5, 3, 7, 1, 6})) == false);
}

void test_three_levels_down() {
    assert(is_search_tree(preon_test::tree({5, 1, null, null, 3, 2, 6})) == false);
}

void test_equal_on_the_right() {
    assert(is_search_tree(preon_test::tree({2, null, 2})) == false);
}

void test_zero_is_a_limit_too() {
    assert(is_search_tree(preon_test::tree({0, null, -1})) == false);
}

void test_negative_root() {
    assert(is_search_tree(preon_test::tree({-5})) == true);
}

void test_smallest_possible_number() {
    assert(is_search_tree(preon_test::tree({INT_MIN})) == true);
}

void test_biggest_possible_number_on_the_right() {
    assert(is_search_tree(preon_test::tree({0, null, 2147483647})) == true);
}

void test_too_small_for_the_root() {
    assert(is_search_tree(preon_test::tree({5, 3, 8, null, null, 4})) == false);
}

void test_only_right() {
    assert(is_search_tree(preon_test::tree({1, null, 2, null, 3})) == true);
}

void test_random_1() {
    assert(is_search_tree(preon_test::tree({5, -19, 15, null, -10})) == true);
}

void test_random_2() {
    assert(is_search_tree(preon_test::tree({-20, null, 20, -12, null, null, -3, null, 9, null, 14})) == true);
}

void test_random_3() {
    assert(is_search_tree(preon_test::tree({8, 4})) == true);
}

void test_random_4() {
    assert(is_search_tree(preon_test::tree({14, -10, null, -18, 7, null, null, -8})) == true);
}

void test_random_5() {
    assert(is_search_tree(preon_test::tree({-18, null, -7, -15, 4, -17, -10, null, 15, null, null, null, null, null, 16})) == true);
}

void test_random_6() {
    assert(is_search_tree(preon_test::tree({-3, null, 9})) == true);
}

void test_random_7() {
    assert(is_search_tree(preon_test::tree({-11, -17, 11, -20, null, -2, null, null, null, -10, 5})) == true);
}

void test_random_8() {
    assert(is_search_tree(preon_test::tree({-16, null, 13, -3, 14, -10, 10})) == true);
}

void test_random_9() {
    assert(is_search_tree(preon_test::tree({19, -19})) == true);
}

void test_random_10() {
    assert(is_search_tree(preon_test::tree({4, -11, null, -18, 7})) == false);
}

void test_random_11() {
    assert(is_search_tree(preon_test::tree({-11, null, 9, 0})) == true);
}

void test_random_12() {
    assert(is_search_tree(preon_test::tree({6, 3, 19, -5, null, null, null, -10})) == true);
}

void test_random_13() {
    assert(is_search_tree(preon_test::tree({20, -17, 10, null, 2, null, 13, 1, 6, null, null, -8})) == false);
}

void test_random_14() {
    assert(is_search_tree(preon_test::tree({-8, null, 0})) == true);
}

void test_random_15() {
    assert(is_search_tree(preon_test::tree({17, -10, null, null, 9, -5})) == true);
}

void test_random_16() {
    assert(is_search_tree(preon_test::tree({17, -9, null, -11, -8, -13, null, null, -19, -18})) == false);
}

void test_random_17() {
    assert(is_search_tree(preon_test::tree({10, -15, 14, -19, 4, null, null, null, null, -8, null, -6, -1})) == false);
}

void test_random_18() {
    assert(is_search_tree(preon_test::tree({-11, -12, -16, -18, null, null, 12, null, null, 7, null, 2, 8})) == false);
}

void test_random_19() {
    assert(is_search_tree(preon_test::tree({12, -18, 15, null, -6, null, 18, -14, -2, null, null, null, -14})) == false);
}

void test_random_20() {
    assert(is_search_tree(preon_test::tree({-6, -17, 8, null, 3, -2, 15, null, null, null, 4, null, 19})) == false);
}

void test_random_21() {
    assert(is_search_tree(preon_test::tree({-16, null, 8, 5, null, null, 7, null, 13})) == false);
}

void test_random_22() {
    assert(is_search_tree(preon_test::tree({10, -3, null, 1})) == false);
}

void test_random_23() {
    assert(is_search_tree(preon_test::tree({-2, -14, -1, -19, null, null, 6, null, -28, null, 13, null, null, null, 19})) == false);
}

void test_random_24() {
    assert(is_search_tree(preon_test::tree({14, -11, 20, -1, -9, null, null, -19})) == false);
}

void test_random_25() {
    assert(is_search_tree(preon_test::tree({19, 10, null, 7, null, -13, null, null, 2, -8, null, null, 5, -3})) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_wrong_side, test_wrong_further_down,
                               test_equal_isnt_allowed, test_deeper, test_one_node,
                               test_too_big_for_the_root, test_three_levels_down,
                               test_equal_on_the_right, test_zero_is_a_limit_too, test_negative_root,
                               test_smallest_possible_number, test_biggest_possible_number_on_the_right,
                               test_too_small_for_the_root, test_only_right, test_random_1,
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
