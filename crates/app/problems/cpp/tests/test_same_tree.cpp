// Tests for same_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../same_tree.cpp"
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
    assert(same_tree(preon_test::tree({1, 2, 3}), preon_test::tree({1, 2, 3})) == true);
}

void test_other_side() {
    assert(same_tree(preon_test::tree({1, 2}), preon_test::tree({1, null, 2})) == false);
}

void test_other_values() {
    assert(same_tree(preon_test::tree({1, 2, 1}), preon_test::tree({1, 1, 2})) == false);
}

void test_both_empty() {
    assert(same_tree(nullptr, nullptr) == true);
}

void test_one_empty() {
    assert(same_tree(preon_test::tree({1}), nullptr) == false);
}

void test_differs_far_down() {
    assert(same_tree(preon_test::tree({1, 2, 3, 4, 5}), preon_test::tree({1, 2, 3, 4, 6})) == false);
}

void test_one_node_more() {
    assert(same_tree(preon_test::tree({1, 2, 3}), preon_test::tree({1, 2, 3, 4})) == false);
}

void test_other_side_same_value() {
    assert(same_tree(preon_test::tree({1, 1}), preon_test::tree({1, null, 1})) == false);
}

void test_first_is_empty() {
    assert(same_tree(nullptr, preon_test::tree({1})) == false);
}

void test_one_node() {
    assert(same_tree(preon_test::tree({4}), preon_test::tree({4})) == true);
}

void test_other_root() {
    assert(same_tree(preon_test::tree({1, 2, 3}), preon_test::tree({4, 2, 3})) == false);
}

void test_first_has_one_node_more() {
    assert(same_tree(preon_test::tree({1, 2, 3, 4}), preon_test::tree({1, 2, 3})) == false);
}

void test_gaps_in_the_same_places() {
    assert(same_tree(preon_test::tree({1, null, 2, 3}), preon_test::tree({1, null, 2, 3})) == true);
}

void test_same_order_other_shape() {
    assert(same_tree(preon_test::tree({1, 2, null, 3}), preon_test::tree({1, 2, 3})) == false);
}

void test_random_1() {
    assert(same_tree(preon_test::tree({1, 3, null, 4, 7, 3, 1, null, null, 8}), preon_test::tree({1, 3, null, 4, 7, 4, 1, null, null, 8})) == false);
}

void test_random_2() {
    assert(same_tree(preon_test::tree({2, 9, 5, 7, null, null, null, 0, 0}), preon_test::tree({2, 7, 9, 0, null, 5, null, 0})) == false);
}

void test_random_3() {
    assert(same_tree(preon_test::tree({5, null, 2, null, 8, 3, null, 7}), preon_test::tree({5, null, 2, null, 8, 3, null, 8})) == false);
}

void test_random_4() {
    assert(same_tree(preon_test::tree({6, 9, null, 1, null, 6}), preon_test::tree({6, 9, null, 1, null, 6})) == true);
}

void test_random_5() {
    assert(same_tree(preon_test::tree({5, 7, 0, 9}), preon_test::tree({5, 7, 0, 9})) == true);
}

void test_random_6() {
    assert(same_tree(preon_test::tree({8, 8, 3, null, null, 9, null, null, 0}), preon_test::tree({8, 8, 3, null, null, 9, null, null, 0})) == true);
}

void test_random_7() {
    assert(same_tree(preon_test::tree({3, null, 3}), preon_test::tree({3, null, 3})) == true);
}

void test_random_8() {
    assert(same_tree(preon_test::tree({9, 8}), preon_test::tree({9, 8})) == true);
}

void test_random_9() {
    assert(same_tree(preon_test::tree({7, 9, 2}), preon_test::tree({7, 9, null, 2})) == false);
}

void test_random_10() {
    assert(same_tree(preon_test::tree({7, 7, null, 9, 3}), preon_test::tree({7, 7, null, 9, 3})) == true);
}

void test_random_11() {
    assert(same_tree(preon_test::tree({1, 6, null, null, 6, null, 3}), preon_test::tree({1, 6, null, null, 6, null, 3})) == true);
}

void test_random_12() {
    assert(same_tree(preon_test::tree({0, null, 1, null, 0}), preon_test::tree({0, null, 1, null, 0})) == true);
}

void test_random_13() {
    assert(same_tree(preon_test::tree({2, 5, null, null, 3}), preon_test::tree({2, 5, null, null, 3})) == true);
}

void test_random_14() {
    assert(same_tree(preon_test::tree({1, 4, 7}), preon_test::tree({1, 4, 8})) == false);
}

void test_random_15() {
    assert(same_tree(preon_test::tree({4, 3, 5, null, null, 6, null, null, 8}), preon_test::tree({4, 3, 5, null, null, 6, null, null, 9})) == false);
}

void test_random_16() {
    assert(same_tree(preon_test::tree({4, 1, 7, 3}), preon_test::tree({4, 1, 7, 3})) == true);
}

void test_random_17() {
    assert(same_tree(preon_test::tree({7, null, 5, null, 6}), preon_test::tree({8, null, 5, null, 6})) == false);
}

void test_random_18() {
    assert(same_tree(preon_test::tree({3, 8, 8, 5, 3, null, null, 6, null, null, 8}), preon_test::tree({3, 8, 8, null, null, null, 5, 3, null, 6, null, null, 8})) == false);
}

void test_random_19() {
    assert(same_tree(preon_test::tree({8, 5}), preon_test::tree({8, 5})) == true);
}

void test_random_20() {
    assert(same_tree(preon_test::tree({6, 8, 4, null, null, 7, null, 6, null, 1}), preon_test::tree({6, 8, 4, null, null, 7, null, 6, null, 1})) == true);
}

void test_random_21() {
    assert(same_tree(preon_test::tree({2, null, 4}), preon_test::tree({2, null, 4})) == true);
}

void test_random_22() {
    assert(same_tree(preon_test::tree({5, 3, 8, null, 2, null, 6, null, 5}), preon_test::tree({5, 3, 9, null, 2, null, 6, null, 5})) == false);
}

void test_random_23() {
    assert(same_tree(preon_test::tree({7, 3, 9, null, 3}), preon_test::tree({7, 3, 3, 9})) == false);
}

void test_random_24() {
    assert(same_tree(preon_test::tree({8, 2, 8, 3, null, null, null, null, 7}), preon_test::tree({8, 2, 8, 4, null, null, null, null, 7})) == false);
}

void test_random_25() {
    assert(same_tree(preon_test::tree({4, 8, null, 2, null, null, 1, null, 5}), preon_test::tree({4, 1, 8, null, 5, null, 2})) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_other_side, test_other_values, test_both_empty,
                               test_one_empty, test_differs_far_down, test_one_node_more,
                               test_other_side_same_value, test_first_is_empty, test_one_node,
                               test_other_root, test_first_has_one_node_more,
                               test_gaps_in_the_same_places, test_same_order_other_shape, test_random_1,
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
