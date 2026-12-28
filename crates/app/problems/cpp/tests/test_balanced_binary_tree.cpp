// Tests for balanced_binary_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../balanced_binary_tree.cpp"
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
    assert(is_balanced(preon_test::tree({3, 9, 20, null, null, 15, 7})) == true);
}

void test_too_deep_on_one_side() {
    assert(is_balanced(preon_test::tree({1, 2, 2, 3, 3, null, null, 4, 4})) == false);
}

void test_empty() {
    assert(is_balanced(nullptr) == true);
}

void test_only_wrong_further_down() {
    assert(is_balanced(preon_test::tree({1, 2, 2, 3, null, null, 3, 4, null, null, 4})) == false);
}

void test_one_node() {
    assert(is_balanced(preon_test::tree({1})) == true);
}

void test_problem_deep_on_the_right() {
    assert(is_balanced(preon_test::tree({1, 2, 3, 4, 5, null, 6, 7, null, null, null, null, 8})) == false);
}

void test_problem_deep_on_the_left() {
    assert(is_balanced(preon_test::tree({1, 2, 3, 4, null, 5, 6, 7, null, null, null, 8})) == false);
}

void test_ends_differ_by_two() {
    assert(is_balanced(preon_test::tree({1, 2, 3, 4, 5, 6, null, 7})) == true);
}

void test_two_nodes() {
    assert(is_balanced(preon_test::tree({1, 2})) == true);
}

void test_three_in_a_row() {
    assert(is_balanced(preon_test::tree({1, 2, null, 3})) == false);
}

void test_three_in_a_row_on_the_right() {
    assert(is_balanced(preon_test::tree({1, null, 2, null, 3})) == false);
}

void test_full() {
    assert(is_balanced(preon_test::tree({1, 2, 3, 4, 5, 6, 7})) == true);
}

void test_random_1() {
    assert(is_balanced(preon_test::tree({3, 2, null, 4, 3, null, null, 9, 1})) == false);
}

void test_random_2() {
    assert(is_balanced(preon_test::tree({0, null, 3, 0, 3})) == false);
}

void test_random_3() {
    assert(is_balanced(preon_test::tree({8, null, 8, 2, null, 2})) == false);
}

void test_random_4() {
    assert(is_balanced(preon_test::tree({2, null, 5})) == true);
}

void test_random_5() {
    assert(is_balanced(preon_test::tree({0, null, 7})) == true);
}

void test_random_6() {
    assert(is_balanced(preon_test::tree({0, 8, 0, null, null, 3, 5, null, 7})) == false);
}

void test_random_7() {
    assert(is_balanced(preon_test::tree({7, 4, null, 4, 9, null, 3})) == false);
}

void test_random_8() {
    assert(is_balanced(preon_test::tree({1, null, 4})) == true);
}

void test_random_9() {
    assert(is_balanced(preon_test::tree({0})) == true);
}

void test_random_10() {
    assert(is_balanced(preon_test::tree({9, 2, null, 9})) == false);
}

void test_random_11() {
    assert(is_balanced(preon_test::tree({3, 7, 0, 5, 1, null, 5, null, null, null, null, 9})) == false);
}

void test_random_12() {
    assert(is_balanced(preon_test::tree({4, null, 0})) == true);
}

void test_random_13() {
    assert(is_balanced(preon_test::tree({0, null, 0, 1, 2, 3, null, 7, null, null, null, 5})) == false);
}

void test_random_14() {
    assert(is_balanced(preon_test::tree({7, 1, null, 3, 0})) == false);
}

void test_random_15() {
    assert(is_balanced(preon_test::tree({8, 2, 8, null, 5, 1})) == true);
}

void test_random_16() {
    assert(is_balanced(preon_test::tree({9, null, 4, 3, null, 5})) == false);
}

void test_random_17() {
    assert(is_balanced(preon_test::tree({5, 9, 6, null, 9, 3})) == true);
}

void test_random_18() {
    assert(is_balanced(preon_test::tree({7, null, 0, null, 0})) == false);
}

void test_random_19() {
    assert(is_balanced(preon_test::tree({0, null, 0})) == true);
}

void test_random_20() {
    assert(is_balanced(preon_test::tree({6})) == true);
}

void test_random_21() {
    assert(is_balanced(preon_test::tree({2})) == true);
}

void test_random_22() {
    assert(is_balanced(preon_test::tree({0, null, 7, 1, 9, null, 6, 6})) == false);
}

void test_random_23() {
    assert(is_balanced(preon_test::tree({9, 2, 2, 5, 9, null, null, 9})) == false);
}

void test_random_24() {
    assert(is_balanced(preon_test::tree({1, 5})) == true);
}

void test_random_25() {
    assert(is_balanced(preon_test::tree({5, 5, 2, null, 3, 5, 8, null, null, null, null, null, 8})) == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_too_deep_on_one_side, test_empty,
                               test_only_wrong_further_down, test_one_node,
                               test_problem_deep_on_the_right, test_problem_deep_on_the_left,
                               test_ends_differ_by_two, test_two_nodes, test_three_in_a_row,
                               test_three_in_a_row_on_the_right, test_full, test_random_1,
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
