// Tests for count_complete_tree_nodes.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../count_complete_tree_nodes.cpp"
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
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6})) == 6);
}

void test_empty_tree() {
    assert(count_nodes(nullptr) == 0);
}

void test_one_node() {
    assert(count_nodes(preon_test::tree({1})) == 1);
}

void test_completely_full() {
    assert(count_nodes(preon_test::tree({0, 1, 2, 3, 4, 5, 6})) == 7);
}

void test_one_on_the_last_level() {
    assert(count_nodes(preon_test::tree({0, 1, 2, 3, 4, 5, 6, 7})) == 8);
}

void test_two_nodes() {
    assert(count_nodes(preon_test::tree({1, 2})) == 2);
}

void test_many_nodes() {
    assert(count_nodes(preon_test::tree(vector<optional<int>>(50'000, 1))) == 50'000);
}

void test_three_nodes() {
    assert(count_nodes(preon_test::tree({1, 2, 3})) == 3);
}

void test_one_missing() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14})) == 14);
}

void test_last_level_half_full() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11})) == 11);
}

void test_just_over_half() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12})) == 12);
}

void test_equal_values() {
    assert(count_nodes(preon_test::tree({0, 0, 0, 0, 0})) == 5);
}

void test_random_1() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17})) == 17);
}

void test_random_2() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31})) == 31);
}

void test_random_3() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19})) == 19);
}

void test_random_4() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13})) == 13);
}

void test_random_5() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16})) == 16);
}

void test_random_6() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34})) == 34);
}

void test_random_7() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5})) == 5);
}

void test_random_8() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42})) == 42);
}

void test_random_9() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9})) == 9);
}

void test_random_10() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20})) == 20);
}

void test_random_11() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22})) == 22);
}

void test_random_12() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25})) == 25);
}

void test_random_13() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8})) == 8);
}

void test_random_14() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41})) == 41);
}

void test_random_15() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38})) == 38);
}

void test_random_16() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7})) == 7);
}

void test_random_17() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43})) == 43);
}

void test_random_18() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44})) == 44);
}

void test_random_19() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24})) == 24);
}

void test_random_20() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23})) == 23);
}

void test_random_21() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26})) == 26);
}

void test_random_22() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37})) == 37);
}

void test_random_23() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33})) == 33);
}

void test_random_24() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39})) == 39);
}

void test_random_25() {
    assert(count_nodes(preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29})) == 29);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_empty_tree, test_one_node, test_two_nodes,
                               test_three_nodes, test_one_missing, test_last_level_half_full,
                               test_just_over_half, test_equal_values, test_random_1, test_random_2,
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
