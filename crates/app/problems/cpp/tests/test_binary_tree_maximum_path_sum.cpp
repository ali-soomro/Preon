// Tests for binary_tree_maximum_path_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../binary_tree_maximum_path_sum.cpp"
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
    assert(best_path(preon_test::tree({-10, 9, 20, null, null, 15, 7})) == 42);
}

void test_all_nodes() {
    assert(best_path(preon_test::tree({1, 2, 3})) == 6);
}

void test_one_negative_node() {
    assert(best_path(preon_test::tree({-3})) == -3);
}

void test_all_negative() {
    assert(best_path(preon_test::tree({-2, -1})) == -1);
}

void test_better_without_a_child() {
    assert(best_path(preon_test::tree({2, -1})) == 2);
}

void test_long_way() {
    assert(best_path(preon_test::tree({5, 4, 8, 11, null, 13, 4, 7, 2, null, null, null, 1})) == 48);
}

void test_through_a_negative_node() {
    assert(best_path(preon_test::tree({-1, 5, 6})) == 10);
}

void test_only_one_child_helps() {
    assert(best_path(preon_test::tree({1, 2, -5})) == 3);
}

void test_zero_beats_negative() {
    assert(best_path(preon_test::tree({-1, 0, -2})) == 0);
}

void test_only_down_one_side() {
    assert(best_path(preon_test::tree({1, 2, null, 3})) == 6);
}

void test_below_the_root() {
    assert(best_path(preon_test::tree({-20, 4, null, 5, 6})) == 15);
}

void test_best_is_one_leaf() {
    assert(best_path(preon_test::tree({-5, -6, 9, -7, -8, -9, -10})) == 9);
}

void test_cant_use_three_branches() {
    assert(best_path(preon_test::tree({10, 5, null, 4, 3})) == 19);
}

void test_big_dip_isnt_worth_it() {
    assert(best_path(preon_test::tree({-100, 30, 40})) == 40);
}

void test_random_1() {
    assert(best_path(preon_test::tree({11, 5, null, -3, -7})) == 16);
}

void test_random_2() {
    assert(best_path(preon_test::tree({6, -12, 2, 7})) == 8);
}

void test_random_3() {
    assert(best_path(preon_test::tree({10, null, 9, 9, null, 1})) == 29);
}

void test_random_4() {
    assert(best_path(preon_test::tree({-9, 9, null, 9})) == 18);
}

void test_random_5() {
    assert(best_path(preon_test::tree({11, 8, -3, 10, -5, null, 2, null, null, null, null, -2, null, null, 7})) == 33);
}

void test_random_6() {
    assert(best_path(preon_test::tree({9, 7, 5, null, null, null, 1, -2})) == 22);
}

void test_random_7() {
    assert(best_path(preon_test::tree({-4, -1, -6, 5, null, -4, null, null, 2, null, null, 9})) == 16);
}

void test_random_8() {
    assert(best_path(preon_test::tree({-1, 2, 6, 2, null, null, -12, -2, null, null, null, null, 1})) == 9);
}

void test_random_9() {
    assert(best_path(preon_test::tree({-11, null, 5, -9, null, null, 1})) == 5);
}

void test_random_10() {
    assert(best_path(preon_test::tree({3, -11, null, 10, null, 9})) == 19);
}

void test_random_11() {
    assert(best_path(preon_test::tree({7, 12, 8, null, -4, -5, 9, null, null, null, null, 10, 8})) == 46);
}

void test_random_12() {
    assert(best_path(preon_test::tree({2, 11, -4, null, -6, 8, null, 11})) == 22);
}

void test_random_13() {
    assert(best_path(preon_test::tree({7, null, 12})) == 19);
}

void test_random_14() {
    assert(best_path(preon_test::tree({9, 11, -2, null, 8, 5, null, null, -7})) == 31);
}

void test_random_15() {
    assert(best_path(preon_test::tree({8, 5, 0, 8, -11, 3})) == 24);
}

void test_random_16() {
    assert(best_path(preon_test::tree({-1, -7, 7, 1, -7, null, -4, null, null, null, null, 0})) == 7);
}

void test_random_17() {
    assert(best_path(preon_test::tree({-6, -3})) == -3);
}

void test_random_18() {
    assert(best_path(preon_test::tree({-10, null, 12, -10})) == 12);
}

void test_random_19() {
    assert(best_path(preon_test::tree({1, null, -7, -1})) == 1);
}

void test_random_20() {
    assert(best_path(preon_test::tree({-9, 11, null, 3})) == 14);
}

void test_random_21() {
    assert(best_path(preon_test::tree({9, null, -7})) == 9);
}

void test_random_22() {
    assert(best_path(preon_test::tree({2, 8, -9, null, null, -2})) == 10);
}

void test_random_23() {
    assert(best_path(preon_test::tree({-10, null, -7, -6, -12, -12, null, -3, null, null, null, -11, null, -6})) == -3);
}

void test_random_24() {
    assert(best_path(preon_test::tree({7, -5, 0, null, null, 7})) == 14);
}

void test_random_25() {
    assert(best_path(preon_test::tree({3, -4, -12, null, null, null, -6, -4, -1})) == 3);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_all_nodes, test_one_negative_node, test_all_negative,
                               test_better_without_a_child, test_long_way, test_through_a_negative_node,
                               test_only_one_child_helps, test_zero_beats_negative,
                               test_only_down_one_side, test_below_the_root, test_best_is_one_leaf,
                               test_cant_use_three_branches, test_big_dip_isnt_worth_it, test_random_1,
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
