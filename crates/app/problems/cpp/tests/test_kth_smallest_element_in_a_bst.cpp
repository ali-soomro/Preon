// Tests for kth_smallest_element_in_a_bst.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../kth_smallest_element_in_a_bst.cpp"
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
    assert(kth_smallest(preon_test::tree({3, 1, 4, null, 2}), 1) == 1);
}

void test_in_the_middle() {
    assert(kth_smallest(preon_test::tree({5, 3, 6, 2, 4, null, null, 1}), 3) == 3);
}

void test_the_biggest() {
    assert(kth_smallest(preon_test::tree({2, 1, 3}), 3) == 3);
}

void test_one_node() {
    assert(kth_smallest(preon_test::tree({9}), 1) == 9);
}

void test_the_root() {
    assert(kth_smallest(preon_test::tree({5, 3, 6, 2, 4, null, null, 1}), 5) == 5);
}

void test_with_gaps() {
    assert(kth_smallest(preon_test::tree({20, 10, 30}), 2) == 20);
}

void test_negative() {
    assert(kth_smallest(preon_test::tree({0, -50, 8, null, -3}), 2) == -3);
}

void test_zero_counts() {
    assert(kth_smallest(preon_test::tree({5, 0, 8}), 1) == 0);
}

void test_only_left() {
    assert(kth_smallest(preon_test::tree({3, 2, null, 1}), 2) == 2);
}

void test_only_right() {
    assert(kth_smallest(preon_test::tree({1, null, 2, null, 3}), 2) == 2);
}

void test_smallest_isnt_a_leaf() {
    assert(kth_smallest(preon_test::tree({9, 1, null, null, 5}), 1) == 1);
}

void test_just_after_the_root() {
    assert(kth_smallest(preon_test::tree({5, 2, 9, 1, 3, 7}), 5) == 7);
}

void test_all_negative() {
    assert(kth_smallest(preon_test::tree({-5, -8, -2}), 3) == -2);
}

void test_random_1() {
    assert(kth_smallest(preon_test::tree({37, 20}), 1) == 20);
}

void test_random_2() {
    assert(kth_smallest(preon_test::tree({37, -4, 40, null, 10, null, null, 9}), 5) == 40);
}

void test_random_3() {
    assert(kth_smallest(preon_test::tree({-20, null, 2, null, 34, 21, 38}), 3) == 21);
}

void test_random_4() {
    assert(kth_smallest(preon_test::tree({-17, null, 35, 25, null, -14, null, null, -2, null, 9}), 5) == 25);
}

void test_random_5() {
    assert(kth_smallest(preon_test::tree({-6, -16, 34, null, null, -4, 39, null, 24, 36, null, 3, 26, null, null, null, 13}), 2) == -6);
}

void test_random_6() {
    assert(kth_smallest(preon_test::tree({11, -4, 39, null, -3, 13, 40, null, null, null, 22}), 3) == 11);
}

void test_random_7() {
    assert(kth_smallest(preon_test::tree({-15, null, 16, -8, 38, null, 9}), 3) == 9);
}

void test_random_8() {
    assert(kth_smallest(preon_test::tree({39, -15, null, -20, 2, null, null, null, 15}), 4) == 15);
}

void test_random_9() {
    assert(kth_smallest(preon_test::tree({20, 11, 39, -7, null, null, null, -8}), 2) == -7);
}

void test_random_10() {
    assert(kth_smallest(preon_test::tree({-10, -18, 16, null, null, 9, 37, 7, null, 30}), 7) == 37);
}

void test_random_11() {
    assert(kth_smallest(preon_test::tree({24, -17, 27, null, 6, 26, 37, -9, 15, null, null, 31, null, null, null, null, 18}), 3) == 6);
}

void test_random_12() {
    assert(kth_smallest(preon_test::tree({21, 3, 22, -9, null, null, null, -18, -5, -20}), 1) == -20);
}

void test_random_13() {
    assert(kth_smallest(preon_test::tree({8, -14, 13, null, null, 11, 26, null, null, null, 34, null, 36}), 2) == 8);
}

void test_random_14() {
    assert(kth_smallest(preon_test::tree({31, 23, 39, 10, 29, 33, null, -14, 15, null, null, null, null, null, -9, null, null, null, 1}), 5) == 15);
}

void test_random_15() {
    assert(kth_smallest(preon_test::tree({-9, null, 39}), 1) == -9);
}

void test_random_16() {
    assert(kth_smallest(preon_test::tree({9, null, 19}), 2) == 19);
}

void test_random_17() {
    assert(kth_smallest(preon_test::tree({26, 21, 27, 4, 23, null, 31, -5, 20, null, null, null, null, null, 3, 7}), 8) == 26);
}

void test_random_18() {
    assert(kth_smallest(preon_test::tree({0, -10, 29, null, -6, 7, null, null, -4, null, 21, -5, -1, 17, null, null, null, null, null, 14}), 7) == 7);
}

void test_random_19() {
    assert(kth_smallest(preon_test::tree({-16, -20, 26}), 1) == -20);
}

void test_random_20() {
    assert(kth_smallest(preon_test::tree({38, 25, null, 12}), 1) == 12);
}

void test_random_21() {
    assert(kth_smallest(preon_test::tree({9, null, 40, 35, null, 17, 36}), 3) == 35);
}

void test_random_22() {
    assert(kth_smallest(preon_test::tree({-8, -11, 35, null, null, 8, null, null, 12, 11, 15}), 4) == 11);
}

void test_random_23() {
    assert(kth_smallest(preon_test::tree({24, 12, 29, 6, null, 26, 35, -17, null, null, null, null, null, null, -5}), 5) == 24);
}

void test_random_24() {
    assert(kth_smallest(preon_test::tree({25, -9, 38, -17, 5, 27, null, null, null, -1, null, null, 36}), 4) == 5);
}

void test_random_25() {
    assert(kth_smallest(preon_test::tree({6, -15, 33, null, -7, 19, null, null, -6, null, 32, null, 1}), 7) == 32);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_in_the_middle, test_the_biggest, test_one_node,
                               test_the_root, test_with_gaps, test_negative, test_zero_counts,
                               test_only_left, test_only_right, test_smallest_isnt_a_leaf,
                               test_just_after_the_root, test_all_negative, test_random_1,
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
