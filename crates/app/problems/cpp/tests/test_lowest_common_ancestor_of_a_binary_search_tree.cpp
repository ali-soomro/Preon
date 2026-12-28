// Tests for lowest_common_ancestor_of_a_binary_search_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../lowest_common_ancestor_of_a_binary_search_tree.cpp"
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
    auto root = preon_test::tree({6, 2, 8, 0, 4, 7, 9, null, null, 3, 5});
    assert(common_ancestor(root, preon_test::find(root, 2), preon_test::find(root, 8)) == root);
}

void test_one_is_the_answer() {
    auto root = preon_test::tree({6, 2, 8, 0, 4, 7, 9, null, null, 3, 5});
    assert(common_ancestor(root, preon_test::find(root, 2), preon_test::find(root, 4)) == preon_test::find(root, 2));
}

void test_deeper_down() {
    auto root = preon_test::tree({6, 2, 8, 0, 4, 7, 9, null, null, 3, 5});
    assert(common_ancestor(root, preon_test::find(root, 5), preon_test::find(root, 3)) == preon_test::find(root, 4));
}

void test_two_nodes() {
    auto root = preon_test::tree({2, 1});
    assert(common_ancestor(root, preon_test::find(root, 1), root) == root);
}

void test_different_depths() {
    auto root = preon_test::tree({6, 2, 8, 0, 4, 7, 9, null, null, 3, 5});
    assert(common_ancestor(root, preon_test::find(root, 3), preon_test::find(root, 0)) == preon_test::find(root, 2));
}

void test_root_is_one_of_them() {
    auto root = preon_test::tree({6, 2, 8, 0, 4, 7, 9, null, null, 3, 5});
    assert(common_ancestor(root, root, preon_test::find(root, 2)) == root);
    assert(common_ancestor(root, preon_test::find(root, 8), root) == root);
}

void test_random_1() {
    assert(preon_test::common_value({25, 15, 26, 7, 16, null, 30, 4, 9, null, 17}, 25, 4) == 25);
}

void test_random_2() {
    assert(preon_test::common_value({0, null, 10, 5, 23, 3, null, 11, null, null, null, null, 19}, 19, 5) == 10);
}

void test_random_3() {
    assert(preon_test::common_value({19, 16, 20, 8, 17, null, 26, null, 9, null, null, 23, 30, null, 12}, 23, 20) == 20);
}

void test_random_4() {
    assert(preon_test::common_value({4, 1, 22, null, null, 14, 27, 9, 19, 23, 29, null, 10}, 29, 10) == 22);
}

void test_random_5() {
    assert(preon_test::common_value({22, 11, 27, 1, null, null, null, null, 6, 5}, 22, 6) == 22);
}

void test_random_6() {
    assert(preon_test::common_value({13, 7, 24, null, null, 14, null, null, 23}, 23, 13) == 13);
}

void test_random_7() {
    assert(preon_test::common_value({0, null, 30, 19, null, 4, 22, 1, 15, null, null, null, null, 10}, 1, 0) == 0);
}

void test_random_8() {
    assert(preon_test::common_value({21, 5, 29, null, 6, 23, null, null, 17, null, 26, null, 19}, 23, 6) == 21);
}

void test_random_9() {
    assert(preon_test::common_value({4, 1, 12, 0, null, null, 30, null, null, 19, null, 17, 23, 16, null, 20, null, 13}, 17, 23) == 19);
}

void test_random_10() {
    assert(preon_test::common_value({7, 5, 9, null, null, null, 10}, 5, 9) == 7);
}

void test_random_11() {
    assert(preon_test::common_value({23, 2, 29, 1, 15, null, null, null, null, 6, 18, 3, 12, null, null, null, null, null, 13, null, 14}, 12, 29) == 23);
}

void test_random_12() {
    assert(preon_test::common_value({21, 17, 27, 13, null, null, 29, 11, null, null, null, 1}, 11, 13) == 13);
}

void test_random_13() {
    assert(preon_test::common_value({21, 11, null, 9, null, 2}, 11, 21) == 21);
}

void test_random_14() {
    assert(preon_test::common_value({4, 3, 17, 2, null, 5, 29, null, null, null, 9, 19, null, 8, 13}, 4, 3) == 4);
}

void test_random_15() {
    assert(preon_test::common_value({6, 3, 14, 1, null, null, 16, null, null, null, 26, 18, 28, null, null, 27}, 28, 3) == 6);
}

void test_random_16() {
    assert(preon_test::common_value({11, 4, 24, null, 8, 14}, 11, 4) == 11);
}

void test_random_17() {
    assert(preon_test::common_value({0, null, 12, 2, 27, null, 7, 25, 30, 5, 11, 20, null, 29}, 11, 12) == 12);
}

void test_random_18() {
    assert(preon_test::common_value({15, 14, 18, 10}, 18, 15) == 15);
}

void test_random_19() {
    assert(preon_test::common_value({30, 20, null, 14, null, 13, null, 6, null, 5}, 13, 30) == 30);
}

void test_random_20() {
    assert(preon_test::common_value({13, 2, 24}, 2, 24) == 13);
}

void test_random_21() {
    assert(preon_test::common_value({28, 12, null, null, 19, 14}, 12, 14) == 12);
}

void test_random_22() {
    assert(preon_test::common_value({4, 3, 10, null, null, 5, 21, null, null, 12, 26, null, 15}, 3, 26) == 4);
}

void test_random_23() {
    assert(preon_test::common_value({14, 0, 21, null, 7, 20, 26, 1, 11, 17, null, 22, null, null, null, null, null, null, null, null, 24}, 1, 11) == 7);
}

void test_random_24() {
    assert(preon_test::common_value({2, null, 28, 13, null, 12, 15, null, null, null, 18, null, 25}, 15, 25) == 15);
}

void test_random_25() {
    assert(preon_test::common_value({8, 0, 24, null, null, 13, 29}, 13, 0) == 8);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_is_the_answer, test_deeper_down, test_two_nodes,
                               test_different_depths, test_root_is_one_of_them, test_random_1,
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
