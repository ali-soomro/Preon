// Tests for maximum_depth_of_binary_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../maximum_depth_of_binary_tree.cpp"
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
    assert(depth(preon_test::tree({3, 9, 20, null, null, 15, 7})) == 3);
}

void test_one_side() {
    assert(depth(preon_test::tree({1, null, 2})) == 2);
}

void test_empty() {
    assert(depth(nullptr) == 0);
}

void test_one_node() {
    assert(depth(preon_test::tree({1})) == 1);
}

void test_left_is_deeper() {
    assert(depth(preon_test::tree({1, 2, 3, 4, null, null, null, 5})) == 4);
}

void test_with_a_bend() {
    assert(depth(preon_test::tree({1, 2, null, null, 3})) == 3);
}

void test_zeros_count() {
    assert(depth(preon_test::tree({0, 0})) == 2);
}

void test_full() {
    assert(depth(preon_test::tree({1, 2, 3, 4, 5, 6, 7})) == 3);
}

void test_only_right() {
    assert(depth(preon_test::tree({1, null, 2, null, 3, null, 4})) == 4);
}

void test_right_is_deeper() {
    assert(depth(preon_test::tree({1, 2, 3, null, null, null, 4})) == 3);
}

void test_negative_numbers() {
    assert(depth(preon_test::tree({-1, -2})) == 2);
}

void test_hundred_in_a_row() {
    TreeNode* root = preon_test::tree({100});
    for (int value = 0; value < 99; value++) root = new TreeNode(value, root);
    assert(depth(root) == 100);
}

void test_random_1() {
    assert(depth(preon_test::tree({7, 3, 5, -9, 0, 5, 5, -3, 1, -7, null, null, 9, null, -8, null, null, null, null, null, -2, null, null, null, null, null, 2})) == 6);
}

void test_random_2() {
    assert(depth(preon_test::tree({9, 1, -2, null, -5, -4, null, null, -6, -3})) == 4);
}

void test_random_3() {
    assert(depth(preon_test::tree({-8, 6, 9, 9, 2, 1, -7, null, null, null, null, 4, null, -7, null, -2, -4, null, null, null, null, 8})) == 6);
}

void test_random_4() {
    assert(depth(preon_test::tree({-5, 5, 5, -5, null, null, 3, 1, 2, -7, 6, null, 6, null, null, 5})) == 5);
}

void test_random_5() {
    assert(depth(preon_test::tree({-8, 5, 9, 1, 2, 5, -2, null, null, -1, 3, 8, -1, null, null, null, null, null, null, null, null, -7, 5, null, null, 4})) == 6);
}

void test_random_6() {
    assert(depth(preon_test::tree({-6, -3, -4, -6, -9})) == 3);
}

void test_random_7() {
    assert(depth(preon_test::tree({-4, -8})) == 2);
}

void test_random_8() {
    assert(depth(preon_test::tree({6, 4, null, -5, null, 2, -2, 5, 3, -4})) == 5);
}

void test_random_9() {
    assert(depth(preon_test::tree({5, 7, -5, null, -2, 4, -8, null, null, -7, -3, -7, 2, 7, null, null, null, -9, null, null, null, null, null, -7, null, null, -9})) == 7);
}

void test_random_10() {
    assert(depth(preon_test::tree({4, 4, 7, 0, -9, -7, null, null, null, 7, null, -3, null, null, null, null, 5})) == 5);
}

void test_random_11() {
    assert(depth(preon_test::tree({-3, -5, -2})) == 2);
}

void test_random_12() {
    assert(depth(preon_test::tree({-5, 5, null, -4})) == 3);
}

void test_random_13() {
    assert(depth(preon_test::tree({8, 2, 0, -8, -3, null, 0, -8, 5, null, 8})) == 4);
}

void test_random_14() {
    assert(depth(preon_test::tree({5, null, -2})) == 2);
}

void test_random_15() {
    assert(depth(preon_test::tree({6, 1, 7, -3, -8, -8, 4, -5, null, null, null, null, null, -4, null, null, 2, null, -9})) == 5);
}

void test_random_16() {
    assert(depth(preon_test::tree({-1, 3, -6, -4, null, 4, 3, null, 0, -3, null, -1, 5, null, null, null, null, null, null, -3})) == 5);
}

void test_random_17() {
    assert(depth(preon_test::tree({-6, -6, 6, 3, null, null, 8, 9, -9, null, null, 2, -4, null, null, null, -9, -9, null, null, null, -2})) == 7);
}

void test_random_18() {
    assert(depth(preon_test::tree({6, -9, -9, null, null, 4})) == 3);
}

void test_random_19() {
    assert(depth(preon_test::tree({-1, 2, -4, null, null, -9, 5, 1, -7, null, 9, null, null, -8, -7, null, 1, null, null, null, null, null, -7, -5, null, null, 8})) == 8);
}

void test_random_20() {
    assert(depth(preon_test::tree({-2, null, 3, null, -6})) == 3);
}

void test_random_21() {
    assert(depth(preon_test::tree({-1, 4, -5, null, null, -8, null, 2})) == 4);
}

void test_random_22() {
    assert(depth(preon_test::tree({-8, null, -2, -3, 1, -3, 5, null, null, null, null, -5, 2, null, null, 2, -8, 7})) == 7);
}

void test_random_23() {
    assert(depth(preon_test::tree({5, 3, 7, 5, -4, -6, null, null, null, -4, null, null, 4})) == 4);
}

void test_random_24() {
    assert(depth(preon_test::tree({-4, -9, -3, null, -5, null, 2})) == 3);
}

void test_random_25() {
    assert(depth(preon_test::tree({9, 7, -6, null, 6, -4, 1, 4, -8, null, -6, null, null, null, null, null, null, null, 7, 2, null, null, 2})) == 7);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_side, test_empty, test_one_node,
                               test_left_is_deeper, test_with_a_bend, test_zeros_count, test_full,
                               test_only_right, test_right_is_deeper, test_negative_numbers,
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
