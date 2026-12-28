// Tests for binary_tree_right_side_view.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../binary_tree_right_side_view.cpp"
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
    assert(right_view(preon_test::tree({1, 2, 3, null, 5, null, 4})) == vector<int>{1, 3, 4});
}

void test_left_is_deeper() {
    assert(right_view(preon_test::tree({1, 2, 3, 4})) == vector<int>{1, 3, 4});
}

void test_only_right() {
    assert(right_view(preon_test::tree({1, null, 3})) == vector<int>{1, 3});
}

void test_empty() {
    assert(right_view(nullptr) == vector<int>{});
}

void test_only_left() {
    assert(right_view(preon_test::tree({1, 2, null, 3})) == vector<int>{1, 2, 3});
}

void test_deepest_is_on_the_left() {
    assert(right_view(preon_test::tree({1, 2, 0, 4, 5, null, null, 6})) == vector<int>{1, 0, 5, 6});
}

void test_one_node() {
    assert(right_view(preon_test::tree({4})) == vector<int>{4});
}

void test_full() {
    assert(right_view(preon_test::tree({1, 2, 3, 4, 5, 6, 7})) == vector<int>{1, 3, 7});
}

void test_equal_values() {
    assert(right_view(preon_test::tree({1, 1, 1, 1})) == vector<int>{1, 1, 1});
}

void test_last_of_the_left_side() {
    assert(right_view(preon_test::tree({1, 2, 3, 4, 5})) == vector<int>{1, 3, 5});
}

void test_negative_numbers() {
    assert(right_view(preon_test::tree({-1, -2, -3})) == vector<int>{-1, -3});
}

void test_random_1() {
    assert(right_view(preon_test::tree({10, -4, -4, 16})) == vector<int>{10, -4, 16});
}

void test_random_2() {
    assert(right_view(preon_test::tree({16, 13, -5, -6, 5, 15, null, null, null, 4, null, null, null, null, 3})) == vector<int>{16, -5, 15, 4, 3});
}

void test_random_3() {
    assert(right_view(preon_test::tree({12, 19, 14, null, -6, null, null, 10, 4, null, null, null, 6})) == vector<int>{12, 14, -6, 4, 6});
}

void test_random_4() {
    assert(right_view(preon_test::tree({8, 20, 17, null, 2, -7, null, 10, -3, -5, null, null, null, 17, null, null, -8})) == vector<int>{8, 17, -7, -5, -8});
}

void test_random_5() {
    assert(right_view(preon_test::tree({8, null, 17, -6, -3, 18})) == vector<int>{8, 17, -3, 18});
}

void test_random_6() {
    assert(right_view(preon_test::tree({14, -8})) == vector<int>{14, -8});
}

void test_random_7() {
    assert(right_view(preon_test::tree({5, -4, null, -7, 17, null, 1, 18, 0, null, null, 12})) == vector<int>{5, -4, 17, 0, 12});
}

void test_random_8() {
    assert(right_view(preon_test::tree({13, -8, -1, null, 0, -9, null, null, 14, null, 9, null, null, -7})) == vector<int>{13, -1, -9, 9, -7});
}

void test_random_9() {
    assert(right_view(preon_test::tree({16, 17, 18, -5, null, null, 16, null, -4})) == vector<int>{16, 18, 16, -4});
}

void test_random_10() {
    assert(right_view(preon_test::tree({7, -5, -1, -9, null, null, null, 16})) == vector<int>{7, -1, -9, 16});
}

void test_random_11() {
    assert(right_view(preon_test::tree({5, 6, -1, 17, -4, 8})) == vector<int>{5, -1, 8});
}

void test_random_12() {
    assert(right_view(preon_test::tree({1, 13, 8, -4, -3, 3, null, null, null, null, 19, null, 13, null, null, 2, 9, 3})) == vector<int>{1, 8, 3, 13, 9, 3});
}

void test_random_13() {
    assert(right_view(preon_test::tree({3, null, 13, null, 13})) == vector<int>{3, 13, 13});
}

void test_random_14() {
    assert(right_view(preon_test::tree({-6, 8, 16, 11, 20})) == vector<int>{-6, 16, 20});
}

void test_random_15() {
    assert(right_view(preon_test::tree({10, 20, 13, null, -1, 2, 6, 4, 15, null, null, 1, null, -4, null, -8})) == vector<int>{10, 13, 6, 1, -8});
}

void test_random_16() {
    assert(right_view(preon_test::tree({16, 13, 4, -6, 1, -6})) == vector<int>{16, 4, -6});
}

void test_random_17() {
    assert(right_view(preon_test::tree({13, 19, 8, null, null, 5, null, 15, -1, -8, 16, null, null, null, null, null, 19, 18, 20})) == vector<int>{13, 8, 5, -1, 16, 19, 20});
}

void test_random_18() {
    assert(right_view(preon_test::tree({17, 12, 10})) == vector<int>{17, 10});
}

void test_random_19() {
    assert(right_view(preon_test::tree({8, 7, null, 9})) == vector<int>{8, 7, 9});
}

void test_random_20() {
    assert(right_view(preon_test::tree({-6, null, 3, 0, -8, 15, 2, null, -8, null, null, null, null, -6, -9, null, 0})) == vector<int>{-6, 3, -8, -8, -9, 0});
}

void test_random_21() {
    assert(right_view(preon_test::tree({-5, -4})) == vector<int>{-5, -4});
}

void test_random_22() {
    assert(right_view(preon_test::tree({-7, 0, 18, null, 18, null, 3, -9, null, null, 1, null, null, 20, null, null, -5})) == vector<int>{-7, 18, 3, 1, 20, -5});
}

void test_random_23() {
    assert(right_view(preon_test::tree({2, 15})) == vector<int>{2, 15});
}

void test_random_24() {
    assert(right_view(preon_test::tree({6, -6, null, 5, 17, null, -9})) == vector<int>{6, -6, 17, -9});
}

void test_random_25() {
    assert(right_view(preon_test::tree({4, -1, 14, null, 11})) == vector<int>{4, 14, 11});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_left_is_deeper, test_only_right, test_empty,
                               test_only_left, test_deepest_is_on_the_left, test_one_node, test_full,
                               test_equal_values, test_last_of_the_left_side, test_negative_numbers,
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
