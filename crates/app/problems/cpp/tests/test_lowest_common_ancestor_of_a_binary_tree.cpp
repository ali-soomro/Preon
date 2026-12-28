// Tests for lowest_common_ancestor_of_a_binary_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../lowest_common_ancestor_of_a_binary_tree.cpp"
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

// The node with this value.
TreeNode* find(TreeNode* root, int value) {
    if (!root || root->val == value) return root;
    TreeNode* left = preon_test::find(root->left, value);
    return left ? left : preon_test::find(root->right, value);
}

// The value of the answer for the nodes with these two values.
int common_value(const vector<optional<int>>& items, int p, int q) {
    TreeNode* root = preon_test::tree(items);
    TreeNode* found = common_ancestor(root, preon_test::find(root, p), preon_test::find(root, q));
    assert(found && preon_test::find(root, found->val) == found);
    return found->val;
}

}  // namespace preon_test

void test_example() {
    auto root = preon_test::tree({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});
    assert(common_ancestor(root, preon_test::find(root, 5), preon_test::find(root, 1)) == root);
}

void test_one_is_the_answer() {
    auto root = preon_test::tree({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});
    assert(common_ancestor(root, preon_test::find(root, 5), preon_test::find(root, 4)) == preon_test::find(root, 5));
}

void test_deeper_down() {
    auto root = preon_test::tree({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});
    assert(common_ancestor(root, preon_test::find(root, 7), preon_test::find(root, 4)) == preon_test::find(root, 2));
}

void test_two_nodes() {
    auto root = preon_test::tree({1, 2});
    assert(common_ancestor(root, root, preon_test::find(root, 2)) == root);
}

void test_different_depths() {
    auto root = preon_test::tree({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});
    assert(common_ancestor(root, preon_test::find(root, 6), preon_test::find(root, 4)) == preon_test::find(root, 5));
}

void test_with_a_zero() {
    auto root = preon_test::tree({3, 5, 1, 6, 2, 0, 8, null, null, 7, 4});
    assert(common_ancestor(root, preon_test::find(root, 0), preon_test::find(root, 8)) == preon_test::find(root, 1));
}

void test_second_is_above_the_first() {
    assert(preon_test::common_value({1, 2, 3, 4}, 4, 2) == 2);
}

void test_in_a_row() {
    assert(preon_test::common_value({1, null, 2, null, 3, null, 4}, 4, 3) == 3);
}

void test_far_apart() {
    assert(preon_test::common_value({1, 2, 3, 4, null, null, 5, 6, null, null, 7}, 6, 7) == 1);
}

void test_not_a_search_tree() {
    assert(preon_test::common_value({1, 9, 2, 8, 3}, 3, 8) == 9);
}

void test_random_1() {
    assert(preon_test::common_value({26, 28, 2, 29, 11, null, 20}, 2, 29) == 26);
}

void test_random_2() {
    assert(preon_test::common_value({25, 7, null, 22, 28, null, null, 10, 15, null, 11, 18, 4, 6, null, 29}, 15, 18) == 15);
}

void test_random_3() {
    assert(preon_test::common_value({5, 0, 7, null, 20}, 7, 5) == 5);
}

void test_random_4() {
    assert(preon_test::common_value({29, 16, 14, 0, 7, 8, 27, 18, null, 9, 15, null, 2}, 29, 2) == 29);
}

void test_random_5() {
    assert(preon_test::common_value({27, 20, 6, 14, null, 29, 24, null, null, 10, 18, null, 30, null, 16}, 27, 30) == 27);
}

void test_random_6() {
    assert(preon_test::common_value({24, 9, 27, null, 15, 14, 4, 7, null, null, 25, null, null, 17, 19}, 19, 27) == 24);
}

void test_random_7() {
    assert(preon_test::common_value({8, 17, 30, null, 2, 13, 25, 20, null, null, null, null, null, 15, null, 18}, 2, 25) == 8);
}

void test_random_8() {
    assert(preon_test::common_value({25, 13, 6, 1, null, null, null, 11, 19, null, null, null, 23}, 23, 25) == 25);
}

void test_random_9() {
    assert(preon_test::common_value({2, 10, 24, 28, null, 17, 7, 29, null, null, null, 12}, 17, 24) == 24);
}

void test_random_10() {
    assert(preon_test::common_value({28, null, 19, 11}, 19, 11) == 19);
}

void test_random_11() {
    assert(preon_test::common_value({21, null, 20, null, 23, 27}, 27, 23) == 23);
}

void test_random_12() {
    assert(preon_test::common_value({26, 23, null, null, 19, 11, 29, 7, 15, null, null, 24}, 15, 24) == 11);
}

void test_random_13() {
    assert(preon_test::common_value({1, 7, 13, 10, null, 25, 26, null, null, null, 12, null, null, 6, null, null, 30}, 1, 6) == 1);
}

void test_random_14() {
    assert(preon_test::common_value({7, 19, 1, null, 28, 27, 26, 11, null, null, 5, null, 23, 4, 9}, 23, 4) == 7);
}

void test_random_15() {
    assert(preon_test::common_value({26, 5, 6, null, 0, 23, 15, null, null, 2, null, null, null, null, 13}, 13, 15) == 6);
}

void test_random_16() {
    assert(preon_test::common_value({16, 14, 17}, 16, 14) == 16);
}

void test_random_17() {
    assert(preon_test::common_value({14, 21, null, 15, 23, null, null, 7}, 7, 15) == 21);
}

void test_random_18() {
    assert(preon_test::common_value({11, 25, 14, 12, 28, 17, 4, 20, 8, null, null, null, null, null, null, 13}, 8, 17) == 11);
}

void test_random_19() {
    assert(preon_test::common_value({21, 9, 14, 2, 0, null, 28, null, null, 1}, 0, 14) == 21);
}

void test_random_20() {
    assert(preon_test::common_value({8, 1, 6, 16, 24}, 6, 16) == 8);
}

void test_random_21() {
    assert(preon_test::common_value({3, 16, 24, null, null, null, 22}, 3, 16) == 3);
}

void test_random_22() {
    assert(preon_test::common_value({12, 9, 1, 4, 5, null, 10, 28, null, 18, null, null, 3, 13}, 13, 28) == 28);
}

void test_random_23() {
    assert(preon_test::common_value({22, 26, 12, null, 1}, 1, 22) == 22);
}

void test_random_24() {
    assert(preon_test::common_value({13, 28, 26, 24, null, 2, null, 5, 27, null, null, null, 3, null, 18, 30}, 24, 28) == 28);
}

void test_random_25() {
    assert(preon_test::common_value({21, 27, 5, 29, 9, null, null, null, 8, null, null, 16, 20, 15, null, null, null, null, 11}, 16, 8) == 8);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_is_the_answer, test_deeper_down, test_two_nodes,
                               test_different_depths, test_with_a_zero, test_second_is_above_the_first,
                               test_in_a_row, test_far_apart, test_not_a_search_tree, test_random_1,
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
