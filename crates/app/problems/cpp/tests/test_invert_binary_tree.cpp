// Tests for invert_binary_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../invert_binary_tree.cpp"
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

// The opposite of tree(...).
vector<optional<int>> level_order(TreeNode* root) {
    vector<optional<int>> found;
    vector<TreeNode*> waiting = {root};
    for (size_t i = 0; i < waiting.size(); i++) {
        TreeNode* node = waiting[i];
        found.push_back(node ? optional(node->val) : nullopt);
        if (node) waiting.insert(waiting.end(), {node->left, node->right});
        assert(waiting.size() < 1'000'000 && "the tree goes round in a loop");
    }
    while (!found.empty() && !found.back()) found.pop_back();
    return found;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::level_order(invert(preon_test::tree({4, 2, 7, 1, 3, 6, 9}))) == vector<optional<int>>{4, 7, 2, 9, 6, 3, 1});
}

void test_small() {
    assert(preon_test::level_order(invert(preon_test::tree({2, 1, 3}))) == vector<optional<int>>{2, 3, 1});
}

void test_one_side() {
    assert(preon_test::level_order(invert(preon_test::tree({1, 2, null, 3}))) == vector<optional<int>>{1, null, 2, null, 3});
}

void test_uneven() {
    assert(preon_test::level_order(invert(preon_test::tree({1, 2, 3, null, 4}))) == vector<optional<int>>{1, 3, 2, null, null, 4});
}

void test_empty_or_not() {
    assert(preon_test::level_order(invert(preon_test::tree({1, 2}))) == vector<optional<int>>{1, null, 2});
    assert(invert(nullptr) == nullptr);
}

void test_one_node() {
    assert(preon_test::level_order(invert(preon_test::tree({5}))) == vector<optional<int>>{5});
}

void test_only_right() {
    assert(preon_test::level_order(invert(preon_test::tree({1, null, 2, null, 3}))) == vector<optional<int>>{1, 2, null, 3});
}

void test_equal_values() {
    assert(preon_test::level_order(invert(preon_test::tree({1, 1, 1, 1}))) == vector<optional<int>>{1, 1, 1, null, null, null, 1});
}

void test_random_1() {
    assert(preon_test::level_order(invert(preon_test::tree({7, 4, -5, null, null, -1, 4}))) == vector<optional<int>>{7, -5, 4, 4, -1});
}

void test_random_2() {
    assert(preon_test::level_order(invert(preon_test::tree({-3, 0, 7, -2, 5, null, null, 0, null, null, null, -7}))) == vector<optional<int>>{-3, 7, 0, null, null, 5, -2, null, null, null, 0, null, -7});
}

void test_random_3() {
    assert(preon_test::level_order(invert(preon_test::tree({5, 9, null, -4, null, -5, null, null, -2, -4, 5, null, null, 1}))) == vector<optional<int>>{5, null, 9, null, -4, null, -5, -2, null, 5, -4, null, 1});
}

void test_random_4() {
    assert(preon_test::level_order(invert(preon_test::tree({0, -5, 5, null, 2, null, -2, null, null, null, -2, null, 0, null, -3}))) == vector<optional<int>>{0, 5, -5, -2, null, 2, null, -2, null, null, null, 0, null, -3});
}

void test_random_5() {
    assert(preon_test::level_order(invert(preon_test::tree({-7, 4}))) == vector<optional<int>>{-7, null, 4});
}

void test_random_6() {
    assert(preon_test::level_order(invert(preon_test::tree({4, -8, null, 1, 7, null, 7, null, -7, null, 5}))) == vector<optional<int>>{4, null, -8, 7, 1, -7, null, 7, null, null, null, 5});
}

void test_random_7() {
    assert(preon_test::level_order(invert(preon_test::tree({4, -8}))) == vector<optional<int>>{4, null, -8});
}

void test_random_8() {
    assert(preon_test::level_order(invert(preon_test::tree({-1, -2, 7, -1, null, null, null, -6, null, null, -2}))) == vector<optional<int>>{-1, 7, -2, null, null, null, -1, null, -6, -2});
}

void test_random_9() {
    assert(preon_test::level_order(invert(preon_test::tree({9, 5}))) == vector<optional<int>>{9, null, 5});
}

void test_random_10() {
    assert(preon_test::level_order(invert(preon_test::tree({-2, -5, null, 7, 3, -6}))) == vector<optional<int>>{-2, null, -5, 3, 7, null, null, null, -6});
}

void test_random_11() {
    assert(preon_test::level_order(invert(preon_test::tree({7, -8, -4, -2, null, null, -3, null, null, 2, 8, -5, -9}))) == vector<optional<int>>{7, -4, -8, -3, null, null, -2, 8, 2, null, null, null, null, -9, -5});
}

void test_random_12() {
    assert(preon_test::level_order(invert(preon_test::tree({1, 8, 2, 6, -4, 1, null, 2, 3}))) == vector<optional<int>>{1, 2, 8, null, 1, -4, 6, null, null, null, null, 3, 2});
}

void test_random_13() {
    assert(preon_test::level_order(invert(preon_test::tree({-5, 5, -9, 8, null, -4, 7, null, -1}))) == vector<optional<int>>{-5, -9, 5, 7, -4, null, 8, null, null, null, null, -1});
}

void test_random_14() {
    assert(preon_test::level_order(invert(preon_test::tree({3, 7, -8, null, null, null, 2, null, -2, 3}))) == vector<optional<int>>{3, -8, 7, 2, null, null, null, -2, null, null, 3});
}

void test_random_15() {
    assert(preon_test::level_order(invert(preon_test::tree({-4, -5, -2, null, 7, -1, 8, null, -9, null, null, null, null, null, -9}))) == vector<optional<int>>{-4, -2, -5, 8, -1, 7, null, null, null, null, null, -9, null, -9});
}

void test_random_16() {
    assert(preon_test::level_order(invert(preon_test::tree({8, 4, 5, null, 6, -2, 6, 7, null, null, null, null, null, null, 6}))) == vector<optional<int>>{8, 5, 4, 6, -2, 6, null, null, null, null, null, null, 7, 6});
}

void test_random_17() {
    assert(preon_test::level_order(invert(preon_test::tree({3, null, 4, -1}))) == vector<optional<int>>{3, 4, null, null, -1});
}

void test_random_18() {
    assert(preon_test::level_order(invert(preon_test::tree({4, 6, null, -3, 9, null, -9, -2, 8, null, null, null, null, 4, null, -6}))) == vector<optional<int>>{4, null, 6, 9, -3, 8, -2, -9, null, null, 4, null, null, null, null, null, -6});
}

void test_random_19() {
    assert(preon_test::level_order(invert(preon_test::tree({8, -7, -8, null, null, null, 7, -3, -4, -9, 8, null, null, null, null, null, 3}))) == vector<optional<int>>{8, -8, -7, 7, null, null, null, -4, -3, null, null, 8, -9, 3});
}

void test_random_20() {
    assert(preon_test::level_order(invert(preon_test::tree({-6, 8, 9, 0, 4, null, 2, null, null, null, null, 1, 6}))) == vector<optional<int>>{-6, 9, 8, 2, null, 4, 0, 6, 1});
}

void test_random_21() {
    assert(preon_test::level_order(invert(preon_test::tree({6, -4, null, null, -3}))) == vector<optional<int>>{6, null, -4, -3});
}

void test_random_22() {
    assert(preon_test::level_order(invert(preon_test::tree({0, 5, -5, -2}))) == vector<optional<int>>{0, -5, 5, null, null, null, -2});
}

void test_random_23() {
    assert(preon_test::level_order(invert(preon_test::tree({-2, -2, -3, null, 9, -8, null, -4, null, -1}))) == vector<optional<int>>{-2, -3, -2, null, -8, 9, null, null, -1, null, -4});
}

void test_random_24() {
    assert(preon_test::level_order(invert(preon_test::tree({1, 0, -2, 3, null, 3, null, 7, null, null, -4, null, 0, null, -7}))) == vector<optional<int>>{1, -2, 0, null, 3, null, 3, -4, null, null, 7, -7, null, 0});
}

void test_random_25() {
    assert(preon_test::level_order(invert(preon_test::tree({9, 4, null, -5}))) == vector<optional<int>>{9, null, 4, null, -5});
}

void test_every_call_starts_fresh() {
    assert(preon_test::level_order(invert(preon_test::tree({5}))) == vector<optional<int>>{5});
    assert(preon_test::level_order(invert(preon_test::tree({4, 6, null, -3, 9, null, -9, -2, 8, null, null, null, null, 4, null, -6}))) == vector<optional<int>>{4, null, 6, 9, -3, 8, -2, -9, null, null, 4, null, null, null, null, null, -6});
    assert(preon_test::level_order(invert(preon_test::tree({2, 1, 3}))) == vector<optional<int>>{2, 3, 1});
    assert(preon_test::level_order(invert(preon_test::tree({7, -8, -4, -2, null, null, -3, null, null, 2, 8, -5, -9}))) == vector<optional<int>>{7, -4, -8, -3, null, null, -2, 8, 2, null, null, null, null, -9, -5});
    assert(preon_test::level_order(invert(preon_test::tree({-7, 4}))) == vector<optional<int>>{-7, null, 4});
    assert(preon_test::level_order(invert(preon_test::tree({5}))) == vector<optional<int>>{5});
    assert(preon_test::level_order(invert(preon_test::tree({4, 6, null, -3, 9, null, -9, -2, 8, null, null, null, null, 4, null, -6}))) == vector<optional<int>>{4, null, 6, 9, -3, 8, -2, -9, null, null, 4, null, null, null, null, null, -6});
}
