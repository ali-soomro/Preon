// Tests for diameter_of_binary_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../diameter_of_binary_tree.cpp"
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
    assert(diameter(preon_test::tree({1, 2, 3, 4, 5})) == 3);
}

void test_two_nodes() {
    assert(diameter(preon_test::tree({1, 2})) == 1);
}

void test_one_node() {
    assert(diameter(preon_test::tree({1})) == 0);
}

void test_not_through_the_root() {
    assert(diameter(preon_test::tree({1, 2, null, 3, 4, 5, null, null, 6, 7, null, null, 8})) == 6);
}

void test_in_a_row() {
    assert(diameter(preon_test::tree({1, 2, null, 3, null, 4})) == 3);
}

void test_deep_on_the_right() {
    assert(diameter(preon_test::tree({1, null, 2, null, 3, 4, 5, 6, null, null, 7, 8, null, null, 9})) == 6);
}

void test_only_right() {
    assert(diameter(preon_test::tree({1, null, 2, null, 3})) == 2);
}

void test_three_nodes() {
    assert(diameter(preon_test::tree({1, 2, 3})) == 2);
}

void test_full() {
    assert(diameter(preon_test::tree({1, 2, 3, 4, 5, 6, 7})) == 4);
}

void test_equal_values() {
    assert(diameter(preon_test::tree({1, 1, 1, 1})) == 3);
}

void test_long_arm_and_short_arm() {
    assert(diameter(preon_test::tree({1, 2, 3, 4, null, null, null, 5})) == 4);
}

void test_random_1() {
    assert(diameter(preon_test::tree({6, 8, 3, null, 4, 3, 2, null, 9, 4, null, null, null, 5, null, 2, 2, 1, 9, null, null, null, 1})) == 10);
}

void test_random_2() {
    assert(diameter(preon_test::tree({4, 3, 9})) == 2);
}

void test_random_3() {
    assert(diameter(preon_test::tree({5, 1, 6, 6, 6, 5, null, null, null, 0})) == 5);
}

void test_random_4() {
    assert(diameter(preon_test::tree({4, 7, 8, null, 0, 9, 5, 8, 4})) == 5);
}

void test_random_5() {
    assert(diameter(preon_test::tree({1, null, 1, 0, null, 5})) == 3);
}

void test_random_6() {
    assert(diameter(preon_test::tree({5, 4, null, null, 8, null, 7, 5})) == 4);
}

void test_random_7() {
    assert(diameter(preon_test::tree({8, 2, 1, null, 9, null, 5})) == 4);
}

void test_random_8() {
    assert(diameter(preon_test::tree({3, 2, 7, 6, 0, 2, null, 6})) == 5);
}

void test_random_9() {
    assert(diameter(preon_test::tree({7, 2, 2, null, null, null, 0})) == 3);
}

void test_random_10() {
    assert(diameter(preon_test::tree({8, 0, null, 8, null, 6, 5})) == 3);
}

void test_random_11() {
    assert(diameter(preon_test::tree({4, null, 7, 1, null, null, 3})) == 3);
}

void test_random_12() {
    assert(diameter(preon_test::tree({1, 6, 4, null, 5, 3, null, null, null, 9, 4, 8, null, 1, 6, null, null, null, null, null, 3})) == 7);
}

void test_random_13() {
    assert(diameter(preon_test::tree({7, 5, null, 7, 4, 4, 1, null, 6, 3, 3, null, 1, null, null, null, null, 6, 3, null, 7, null, null, null, null, null, 4})) == 7);
}

void test_random_14() {
    assert(diameter(preon_test::tree({3, 4, null, 3, 6, 9, null, 7, 2, 4, 8, null, null, null, 1})) == 6);
}

void test_random_15() {
    assert(diameter(preon_test::tree({4, null, 9, 0, 0, null, 3})) == 3);
}

void test_random_16() {
    assert(diameter(preon_test::tree({2, 5, null, null, 5, 0, 4, null, 1, null, 4, null, 2})) == 5);
}

void test_random_17() {
    assert(diameter(preon_test::tree({2, 2, null, 7, null, 8, null, null, 0})) == 4);
}

void test_random_18() {
    assert(diameter(preon_test::tree({7, 7, 0, null, 5, null, null, 7, 9, 2, null, null, null, 8})) == 6);
}

void test_random_19() {
    assert(diameter(preon_test::tree({1, null, 7, 0, 8, 4, null, null, null, 1, 7, null, null, 4, 6, 8, null, null, 3})) == 6);
}

void test_random_20() {
    assert(diameter(preon_test::tree({5, 1, null, 4, 0, 0, null, 9, null, 2, 5, null, null, null, null, 4, 9})) == 6);
}

void test_random_21() {
    assert(diameter(preon_test::tree({0, 1, 1, 4, 5, null, 8, 5, 9, 9})) == 5);
}

void test_random_22() {
    assert(diameter(preon_test::tree({6, 3, 0})) == 2);
}

void test_random_23() {
    assert(diameter(preon_test::tree({1, 6, null, 5, null, 5, null, null, 5})) == 4);
}

void test_random_24() {
    assert(diameter(preon_test::tree({1, 8, 4, 0, 1, 9, null, 1, 1, null, 3, null, null, null, null, null, null, null, 5})) == 6);
}

void test_random_25() {
    assert(diameter(preon_test::tree({7, 0, 8, null, 2, null, null, 3, 2, 5, null, null, 6, null, 8, null, 3, null, 1})) == 7);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_nodes, test_one_node, test_not_through_the_root,
                               test_in_a_row, test_deep_on_the_right, test_only_right, test_three_nodes,
                               test_full, test_equal_values, test_long_arm_and_short_arm, test_random_1,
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
