// Tests for symmetric_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../symmetric_tree.cpp"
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
    assert(is_symmetric(preon_test::tree({1, 2, 2, 3, 4, 4, 3})) == true);
}

void test_leaning_the_same_way() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, null, 3, null, 3})) == false);
}

void test_one_node() {
    assert(is_symmetric(preon_test::tree({1})) == true);
}

void test_different_values() {
    assert(is_symmetric(preon_test::tree({1, 2, 3})) == false);
}

void test_one_side_only() {
    assert(is_symmetric(preon_test::tree({1, 2})) == false);
}

void test_copied_instead_of_mirrored() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, 3, 4, 3, 4})) == false);
}

void test_gaps_that_match() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, 3, null, null, 3})) == true);
}

void test_both_lean_left() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, 2, null, 2})) == false);
}

void test_three_equal_nodes() {
    assert(is_symmetric(preon_test::tree({1, 1, 1})) == true);
}

void test_right_side_only() {
    assert(is_symmetric(preon_test::tree({1, null, 1})) == false);
}

void test_gaps_on_the_outside() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, null, 3, 3})) == true);
}

void test_same_values_other_shape() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, 3, null, 3})) == false);
}

void test_differs_far_down() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, 3, 4, 4, 3, 5, null, null, null, null, null, null, 6})) == false);
}

void test_matches_far_down() {
    assert(is_symmetric(preon_test::tree({1, 2, 2, 3, 4, 4, 3, 5, null, null, null, null, null, null, 5})) == true);
}

void test_random_1() {
    assert(is_symmetric(preon_test::tree({2, 4, 4, null, 1, 1, null, 4, 3, 3, 4})) == true);
}

void test_random_2() {
    assert(is_symmetric(preon_test::tree({1, 1, 1, 4, null, null, 1, 2, null, null, 2})) == false);
}

void test_random_3() {
    assert(is_symmetric(preon_test::tree({2, 1, 1, 2, 1, 1, 2, 4, null, 4, 3, 3, 4, null, 4})) == true);
}

void test_random_4() {
    assert(is_symmetric(preon_test::tree({2, 1, 1, 2, 1, 1, 2, 4, 3, null, 4, 4, null, 3, 3})) == false);
}

void test_random_5() {
    assert(is_symmetric(preon_test::tree({1, 3, 3})) == true);
}

void test_random_6() {
    assert(is_symmetric(preon_test::tree({4, 2, 2, 1, 3, null, 1})) == false);
}

void test_random_7() {
    assert(is_symmetric(preon_test::tree({2, 2, 2, 2, null, null, 3, 4, 1, 1, 4})) == false);
}

void test_random_8() {
    assert(is_symmetric(preon_test::tree({2, 2, 2})) == true);
}

void test_random_9() {
    assert(is_symmetric(preon_test::tree({1, 1, 1, 3, 3, 2, 3, null, 3, 4, null, null, 4, 3})) == false);
}

void test_random_10() {
    assert(is_symmetric(preon_test::tree({4, 3, 3})) == true);
}

void test_random_11() {
    assert(is_symmetric(preon_test::tree({1, 4, 4, 4, 4, 4, 4, 2, 4, null, 2, 2, null, 1, 2})) == false);
}

void test_random_12() {
    assert(is_symmetric(preon_test::tree({4, 4, 4, 3, 1, 1, 3, 3, 1, 4, 4, 4, 4, 1})) == false);
}

void test_random_13() {
    assert(is_symmetric(preon_test::tree({1, 1, 1, 1, null, null, 1, 2, 2, 2, 2})) == true);
}

void test_random_14() {
    assert(is_symmetric(preon_test::tree({4, 4, 4, 4, 4, 4, null, 2, 1, 1, 2})) == false);
}

void test_random_15() {
    assert(is_symmetric(preon_test::tree({1, 1, 1, null, 4, 4, null, 4, null, null, 4})) == true);
}

void test_random_16() {
    assert(is_symmetric(preon_test::tree({4, 3, 3, 3, 1, 1, 3, 1, 4, null, null, null, null, 4, 1})) == true);
}

void test_random_17() {
    assert(is_symmetric(preon_test::tree({4, 1, 1})) == true);
}

void test_random_18() {
    assert(is_symmetric(preon_test::tree({2, 2, 2, null, 3, 3, null, 4, null, null, 4})) == true);
}

void test_random_19() {
    assert(is_symmetric(preon_test::tree({2, 3, 2, null, 1, 1, null, null, 3, 3})) == false);
}

void test_random_20() {
    assert(is_symmetric(preon_test::tree({2, 2, 2, null, 1, 1, null, 4, 1, null, 4})) == false);
}

void test_random_21() {
    assert(is_symmetric(preon_test::tree({2, 3, 3, 3, 2, 2, 3, 3, null, 3, 4, 4, 3, null, 4})) == false);
}

void test_random_22() {
    assert(is_symmetric(preon_test::tree({3, 4, 4, null, 3, 3})) == true);
}

void test_random_23() {
    assert(is_symmetric(preon_test::tree({1, 1, 1, null, 4, 4, null, 2, null, null, 2})) == true);
}

void test_random_24() {
    assert(is_symmetric(preon_test::tree({2, 4, 4, 3, 4, 3, 3, 3, 4, 3, 4, 4, 3, 4, 3})) == false);
}

void test_random_25() {
    assert(is_symmetric(preon_test::tree({3, 1, 1, 1, 3, 3})) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_leaning_the_same_way, test_one_node,
                               test_different_values, test_one_side_only,
                               test_copied_instead_of_mirrored, test_gaps_that_match,
                               test_both_lean_left, test_three_equal_nodes, test_right_side_only,
                               test_gaps_on_the_outside, test_same_values_other_shape,
                               test_differs_far_down, test_matches_far_down, test_random_1,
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
