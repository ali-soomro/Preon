// Tests for flatten_binary_tree_to_linked_list.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../flatten_binary_tree_to_linked_list.cpp"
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

vector<int> after(TreeNode* root) {
    vector<TreeNode*> nodes, waiting = {root};
    vector<int> before;
    while (!waiting.empty()) {
        TreeNode* node = waiting.back();
        waiting.pop_back();
        if (!node) continue;
        nodes.push_back(node);
        before.push_back(node->val);
        waiting.insert(waiting.end(), {node->right, node->left});
    }
    flatten(root);
    vector<int> found;
    for (TreeNode* node = root; node; node = node->right) {
        assert(std::count(nodes.begin(), nodes.end(), node) && "part of the chain is a new node, not one of the tree's");
        assert(node->left == nullptr && "a node still has something on its left");
        found.push_back(node->val);
        assert(found.size() <= 100 && "the chain goes round in a loop");
    }
    TreeNode* node = root;
    for (int i = 0; found == before && i < nodes.size(); i++, node = node->right) {
        assert(node == nodes[i] && "the values are right, but they've moved to other nodes");
    }
    return found;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after(preon_test::tree({1, 2, 5, 3, 4, null, 6})) == vector<int>{1, 2, 3, 4, 5, 6});
}

void test_only_left() {
    assert(preon_test::after(preon_test::tree({1, 2, null, 3})) == vector<int>{1, 2, 3});
}

void test_three_nodes() {
    assert(preon_test::after(preon_test::tree({1, 2, 3})) == vector<int>{1, 2, 3});
}

void test_left_and_then_right() {
    assert(preon_test::after(preon_test::tree({1, 2, null, null, 3})) == vector<int>{1, 2, 3});
}

void test_left_goes_deep() {
    assert(preon_test::after(preon_test::tree({1, 2, 6, 3, 5, null, null, null, 4})) == vector<int>{1, 2, 3, 4, 5, 6});
}

void test_nothing_to_flatten() {
    assert(preon_test::after(nullptr) == vector<int>{});
    assert(preon_test::after(preon_test::tree({1, 2})) == vector<int>{1, 2});
}

void test_two_nodes() {
    assert(preon_test::after(preon_test::tree({1, 2})) == vector<int>{1, 2});
}

void test_completely_full() {
    assert(preon_test::after(preon_test::tree({1, 2, 5, 3, 4, 6, 7})) == vector<int>{1, 2, 3, 4, 5, 6, 7});
}

void test_left_only_further_down() {
    assert(preon_test::after(preon_test::tree({1, null, 2, 3})) == vector<int>{1, 2, 3});
}

void test_left_of_the_right_side() {
    assert(preon_test::after(preon_test::tree({1, 2, 3, null, null, 4, 5})) == vector<int>{1, 2, 3, 4, 5});
}

void test_equal_values() {
    assert(preon_test::after(preon_test::tree({1, 1, 2, 1})) == vector<int>{1, 1, 1, 2});
}

void test_random_1() {
    assert(preon_test::after(preon_test::tree({5, 11, 13, 12, 0, null, 20, 12, null, null, null, null, 14})) == vector<int>{5, 11, 12, 12, 0, 13, 20, 14});
}

void test_random_2() {
    assert(preon_test::after(preon_test::tree({4, 1, null, 10, 10, null, null, null, 2, 2})) == vector<int>{4, 1, 10, 10, 2, 2});
}

void test_random_3() {
    assert(preon_test::after(preon_test::tree({9, 3, null, null, 2})) == vector<int>{9, 3, 2});
}

void test_random_4() {
    assert(preon_test::after(preon_test::tree({18, 8, 15, null, 2})) == vector<int>{18, 8, 2, 15});
}

void test_random_5() {
    assert(preon_test::after(preon_test::tree({0, 9, null, null, 3, 17})) == vector<int>{0, 9, 3, 17});
}

void test_random_6() {
    assert(preon_test::after(preon_test::tree({15, 1, 2, null, 8, null, 16})) == vector<int>{15, 1, 8, 2, 16});
}

void test_random_7() {
    assert(preon_test::after(preon_test::tree({13, 9, 12, 18, 10})) == vector<int>{13, 9, 18, 10, 12});
}

void test_random_8() {
    assert(preon_test::after(preon_test::tree({20, 9, null, null, 8, 14})) == vector<int>{20, 9, 8, 14});
}

void test_random_9() {
    assert(preon_test::after(preon_test::tree({6, 17, 16, 14, 5, null, null, 3, 16, null, 1, null, null, null, null, 18})) == vector<int>{6, 17, 14, 3, 16, 5, 1, 18, 16});
}

void test_random_10() {
    assert(preon_test::after(preon_test::tree({15, 6, 4, null, null, null, 5, 8, 18, null, 6})) == vector<int>{15, 6, 4, 5, 8, 6, 18});
}

void test_random_11() {
    assert(preon_test::after(preon_test::tree({8, 9, null, null, 18})) == vector<int>{8, 9, 18});
}

void test_random_12() {
    assert(preon_test::after(preon_test::tree({10, 16, 1, null, null, 12, null, null, 10})) == vector<int>{10, 16, 1, 12, 10});
}

void test_random_13() {
    assert(preon_test::after(preon_test::tree({11, 8})) == vector<int>{11, 8});
}

void test_random_14() {
    assert(preon_test::after(preon_test::tree({20, null, 4, 7, null, 2, null, 16, null, null, 5, null, 2})) == vector<int>{20, 4, 7, 2, 16, 5, 2});
}

void test_random_15() {
    assert(preon_test::after(preon_test::tree({5, 15, 15, 4, 3})) == vector<int>{5, 15, 4, 3, 15});
}

void test_random_16() {
    assert(preon_test::after(preon_test::tree({1, 9, 3, null, null, 8})) == vector<int>{1, 9, 3, 8});
}

void test_random_17() {
    assert(preon_test::after(preon_test::tree({19, 18, 5, 7})) == vector<int>{19, 18, 7, 5});
}

void test_random_18() {
    assert(preon_test::after(preon_test::tree({3, 13, null, 14, 6})) == vector<int>{3, 13, 14, 6});
}

void test_random_19() {
    assert(preon_test::after(preon_test::tree({12, 7, 5, 19, 8, 13})) == vector<int>{12, 7, 19, 8, 5, 13});
}

void test_random_20() {
    assert(preon_test::after(preon_test::tree({12, null, 20, 0, null, 14, 9, null, 3})) == vector<int>{12, 20, 0, 14, 3, 9});
}

void test_random_21() {
    assert(preon_test::after(preon_test::tree({18, 12, null, 12})) == vector<int>{18, 12, 12});
}

void test_random_22() {
    assert(preon_test::after(preon_test::tree({1, null, 0, 12, null, 15, 7})) == vector<int>{1, 0, 12, 15, 7});
}

void test_random_23() {
    assert(preon_test::after(preon_test::tree({9, 6, 12, null, 14, null, null, 14, null, 0, null, 17})) == vector<int>{9, 6, 14, 14, 0, 17, 12});
}

void test_random_24() {
    assert(preon_test::after(preon_test::tree({10, null, 2, 16, 6, 5, null, null, null, null, 17})) == vector<int>{10, 2, 16, 5, 17, 6});
}

void test_random_25() {
    assert(preon_test::after(preon_test::tree({12, 18, 8, null, null, 9, 7, null, null, 17, null, 14})) == vector<int>{12, 18, 8, 9, 7, 17, 14});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_only_left, test_three_nodes, test_left_and_then_right,
                               test_left_goes_deep, test_nothing_to_flatten, test_two_nodes,
                               test_completely_full, test_left_only_further_down,
                               test_left_of_the_right_side, test_equal_values, test_random_1,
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
