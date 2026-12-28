// Tests for path_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../path_sum.cpp"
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
    assert(has_path(preon_test::tree({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1}), 22) == true);
}

void test_no_such_path() {
    assert(has_path(preon_test::tree({1, 2, 3}), 5) == false);
}

void test_empty_tree() {
    assert(has_path(nullptr, 0) == false);
}

void test_stops_before_a_leaf() {
    assert(has_path(preon_test::tree({1, 2}), 1) == false);
}

void test_negative_numbers() {
    assert(has_path(preon_test::tree({-2, null, -3}), -5) == true);
}

void test_goes_over_and_comes_back() {
    assert(has_path(preon_test::tree({5, 9, null, -4}), 10) == true);
}

void test_one_node() {
    assert(has_path(preon_test::tree({1}), 1) == true);
}

void test_right_child_only() {
    assert(has_path(preon_test::tree({1, null, 2}), 1) == false);
}

void test_one_node_with_another_value() {
    assert(has_path(preon_test::tree({1}), 2) == false);
}

void test_root_is_zero_but_no_leaf() {
    assert(has_path(preon_test::tree({0, 1}), 0) == false);
}

void test_last_leaf() {
    assert(has_path(preon_test::tree({1, 2, 3, 4, 5, 6, 7}), 11) == true);
}

void test_starting_below_the_root() {
    assert(has_path(preon_test::tree({1, 2, 3, 4}), 6) == false);
}

void test_adds_up_to_zero() {
    assert(has_path(preon_test::tree({1, -2, null, 1}), 0) == true);
}

void test_negative_target_not_there() {
    assert(has_path(preon_test::tree({-2, -3, 1}), -2) == false);
}

void test_random_1() {
    assert(has_path(preon_test::tree({1, -3, -4, null, -3, null, -2, 0, null, 1}), -5) == true);
}

void test_random_2() {
    assert(has_path(preon_test::tree({-5, -2}), -7) == true);
}

void test_random_3() {
    assert(has_path(preon_test::tree({4, -4, 4, 4, null, -4, -4, 9, 7, null, null, null, 3}), 4) == true);
}

void test_random_4() {
    assert(has_path(preon_test::tree({3, -4, 5, 7, 5, -3, null, null, null, null, 8, null, null, 2}), 15) == false);
}

void test_random_5() {
    assert(has_path(preon_test::tree({2, -5, 8, 2, 0, null, null, null, null, 9, null, 5}), 10) == true);
}

void test_random_6() {
    assert(has_path(preon_test::tree({4, 9, 9, 2, 8, 0, null, null, 8, null, null, null, null, null, 1}), 24) == true);
}

void test_random_7() {
    assert(has_path(preon_test::tree({0, -2, -3, 9}), 7) == true);
}

void test_random_8() {
    assert(has_path(preon_test::tree({-3, 0, null, -4, -3, 4, -5, -5, 6}), -3) == true);
}

void test_random_9() {
    assert(has_path(preon_test::tree({1, -5, -5, null, null, 9, null, null, 8, null, 0, 0}), -4) == true);
}

void test_random_10() {
    assert(has_path(preon_test::tree({7, -2, 4, -5, null, -3, 7, 2, null, -1, 9}), 2) == true);
}

void test_random_11() {
    assert(has_path(preon_test::tree({-2, 3, null, null, 0, 4, -5, null, -2, -1, 1, null, null, null, -5}), 1) == false);
}

void test_random_12() {
    assert(has_path(preon_test::tree({4, 3, null, null, -4}), 7) == false);
}

void test_random_13() {
    assert(has_path(preon_test::tree({-3, 1, 8}), 5) == true);
}

void test_random_14() {
    assert(has_path(preon_test::tree({-3, -4, 2, null, null, null, 0}), -1) == true);
}

void test_random_15() {
    assert(has_path(preon_test::tree({-3, 8}), 0) == false);
}

void test_random_16() {
    assert(has_path(preon_test::tree({7, null, -3, 3, 0, null, 0}), 7) == true);
}

void test_random_17() {
    assert(has_path(preon_test::tree({-3, 3, 0, null, null, null, 3, null, 5}), -3) == false);
}

void test_random_18() {
    assert(has_path(preon_test::tree({-2, -1}), -3) == true);
}

void test_random_19() {
    assert(has_path(preon_test::tree({-5, -3, null, 2}), -5) == false);
}

void test_random_20() {
    assert(has_path(preon_test::tree({1, 3, -4, 8, null, 4, null, null, 8, null, null, -1, 5}), 0) == false);
}

void test_random_21() {
    assert(has_path(preon_test::tree({0, 1, 0, 9}), 1) == false);
}

void test_random_22() {
    assert(has_path(preon_test::tree({8, null, 2}), 0) == false);
}

void test_random_23() {
    assert(has_path(preon_test::tree({8, -1}), 8) == false);
}

void test_random_24() {
    assert(has_path(preon_test::tree({9, 8, null, 8, -5, null, -5, 5, null, -2, null, 3}), 17) == false);
}

void test_random_25() {
    assert(has_path(preon_test::tree({0, 8, -2}), 0) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_no_such_path, test_empty_tree,
                               test_stops_before_a_leaf, test_negative_numbers,
                               test_goes_over_and_comes_back, test_one_node, test_right_child_only,
                               test_one_node_with_another_value, test_root_is_zero_but_no_leaf,
                               test_last_leaf, test_starting_below_the_root, test_adds_up_to_zero,
                               test_negative_target_not_there, test_random_1, test_random_2,
                               test_random_3, test_random_4, test_random_5, test_random_6,
                               test_random_7, test_random_8, test_random_9, test_random_10,
                               test_random_11, test_random_12, test_random_13, test_random_14,
                               test_random_15, test_random_16, test_random_17, test_random_18,
                               test_random_19, test_random_20, test_random_21, test_random_22,
                               test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
