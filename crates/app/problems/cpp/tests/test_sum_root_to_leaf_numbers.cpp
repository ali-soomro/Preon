// Tests for sum_root_to_leaf_numbers.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../sum_root_to_leaf_numbers.cpp"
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
    assert(sum_numbers(preon_test::tree({1, 2, 3})) == 25);
}

void test_longer() {
    assert(sum_numbers(preon_test::tree({4, 9, 0, 5, 1})) == 1026);
}

void test_one_node() {
    assert(sum_numbers(preon_test::tree({7})) == 7);
}

void test_ends_with_zero() {
    assert(sum_numbers(preon_test::tree({1, 0})) == 10);
}

void test_starts_with_zero() {
    assert(sum_numbers(preon_test::tree({0, 1})) == 1);
}

void test_only_right() {
    assert(sum_numbers(preon_test::tree({4, null, 9, null, 5})) == 495);
}

void test_full() {
    assert(sum_numbers(preon_test::tree({1, 2, 3, 4, 5, 6, 7})) == 522);
}

void test_leaves_on_different_levels() {
    assert(sum_numbers(preon_test::tree({1, 2, 3, null, 4})) == 137);
}

void test_zero_in_the_middle() {
    assert(sum_numbers(preon_test::tree({1, 0, null, 5})) == 105);
}

void test_zeros_at_the_start() {
    assert(sum_numbers(preon_test::tree({0, 0, null, 0, 7})) == 7);
}

void test_nine_digits() {
    assert(sum_numbers(preon_test::tree({1, 2, null, 3, null, 4, null, 5, null, 6, null, 7, null, 8, null, 9})) == 123456789);
}

void test_random_1() {
    assert(sum_numbers(preon_test::tree({7, 4, 7, 7, 7, 4, null, null, null, 3})) == 8994);
}

void test_random_2() {
    assert(sum_numbers(preon_test::tree({5, 7, 8, null, null, 3, null, 3, 0})) == 11720);
}

void test_random_3() {
    assert(sum_numbers(preon_test::tree({7, 3, 6, null, null, 0, null, 0})) == 7673);
}

void test_random_4() {
    assert(sum_numbers(preon_test::tree({3, 6, null, 9, null, 3, 1, null, 0, 1})) == 73841);
}

void test_random_5() {
    assert(sum_numbers(preon_test::tree({1, 2, null, 6, 4, 0, 5, null, null, 0})) == 13989);
}

void test_random_6() {
    assert(sum_numbers(preon_test::tree({6, null, 3, null, 1, 2})) == 6312);
}

void test_random_7() {
    assert(sum_numbers(preon_test::tree({3, 5})) == 35);
}

void test_random_8() {
    assert(sum_numbers(preon_test::tree({8, null, 9})) == 89);
}

void test_random_9() {
    assert(sum_numbers(preon_test::tree({2, 7, 1})) == 48);
}

void test_random_10() {
    assert(sum_numbers(preon_test::tree({8, 7, 4, 5})) == 959);
}

void test_random_11() {
    assert(sum_numbers(preon_test::tree({9, 2})) == 92);
}

void test_random_12() {
    assert(sum_numbers(preon_test::tree({7, null, 5})) == 75);
}

void test_random_13() {
    assert(sum_numbers(preon_test::tree({7, 6})) == 76);
}

void test_random_14() {
    assert(sum_numbers(preon_test::tree({3, 4, 1, null, 1, 9, null, null, null, null, 3})) == 3534);
}

void test_random_15() {
    assert(sum_numbers(preon_test::tree({6, 3, null, 1, 9, 5, 7, null, 4})) == 19026);
}

void test_random_16() {
    assert(sum_numbers(preon_test::tree({8, 5, 4, null, null, null, 5})) == 930);
}

void test_random_17() {
    assert(sum_numbers(preon_test::tree({5, 2, 7, null, null, null, 3})) == 625);
}

void test_random_18() {
    assert(sum_numbers(preon_test::tree({7, 7, 7, 1, 7, 1, 6, null, 1})) == 10035);
}

void test_random_19() {
    assert(sum_numbers(preon_test::tree({3, 4, 8, null, 6, 7})) == 733);
}

void test_random_20() {
    assert(sum_numbers(preon_test::tree({5, 0, 5, null, null, 5, 2, null, null, null, 3})) == 6128);
}

void test_random_21() {
    assert(sum_numbers(preon_test::tree({8, 5, 4, null, 7, null, 7})) == 1704);
}

void test_random_22() {
    assert(sum_numbers(preon_test::tree({6, 5, 7, null, 3})) == 720);
}

void test_random_23() {
    assert(sum_numbers(preon_test::tree({8, null, 8, 5, 2, 3, null, 9, null, null, 8})) == 97367);
}

void test_random_24() {
    assert(sum_numbers(preon_test::tree({9, null, 8, null, 4})) == 984);
}

void test_random_25() {
    assert(sum_numbers(preon_test::tree({9, null, 0, 0, null, 6, null, null, 3})) == 90063);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_longer, test_one_node, test_ends_with_zero,
                               test_starts_with_zero, test_only_right, test_full,
                               test_leaves_on_different_levels, test_zero_in_the_middle,
                               test_zeros_at_the_start, test_nine_digits, test_random_1, test_random_2,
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
