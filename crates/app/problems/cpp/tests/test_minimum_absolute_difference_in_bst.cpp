// Tests for minimum_absolute_difference_in_bst.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../minimum_absolute_difference_in_bst.cpp"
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
    assert(smallest_gap(preon_test::tree({4, 2, 6, 1, 3})) == 1);
}

void test_between_neighbours() {
    assert(smallest_gap(preon_test::tree({1, 0, 48, null, null, 12, 49})) == 1);
}

void test_not_directly_connected() {
    assert(smallest_gap(preon_test::tree({236, 104, 701, null, 227, null, 911})) == 9);
}

void test_two_nodes() {
    assert(smallest_gap(preon_test::tree({5, 1})) == 4);
}

void test_a_bend() {
    assert(smallest_gap(preon_test::tree({1, null, 5, 3})) == 2);
}

void test_far_from_the_root() {
    assert(smallest_gap(preon_test::tree({50, 20, 90, 10, 48, 60, 99})) == 2);
}

void test_with_a_zero() {
    assert(smallest_gap(preon_test::tree({2, 0, 9})) == 2);
}

void test_right_and_then_left() {
    assert(smallest_gap(preon_test::tree({10, null, 20, 11})) == 1);
}

void test_two_nodes_right() {
    assert(smallest_gap(preon_test::tree({3, null, 10})) == 7);
}

void test_all_the_same_gap() {
    assert(smallest_gap(preon_test::tree({20, 10, 30})) == 10);
}

void test_last_two() {
    assert(smallest_gap(preon_test::tree({50, 20, 90, null, null, null, 91})) == 1);
}

void test_root_and_the_biggest_on_its_left() {
    assert(smallest_gap(preon_test::tree({50, 10, 80, null, 49})) == 1);
}

void test_root_and_the_smallest_on_its_right() {
    assert(smallest_gap(preon_test::tree({50, 10, 80, null, null, 53})) == 3);
}

void test_very_far_apart() {
    assert(smallest_gap(preon_test::tree({0, null, 1000000000})) == 1000000000);
}

void test_random_1() {
    assert(smallest_gap(preon_test::tree({289, 137, null, null, 206, null, 219, null, 262, null, 265})) == 3);
}

void test_random_2() {
    assert(smallest_gap(preon_test::tree({27, 17, 29, 10, 21, null, null, 7, null, null, 24})) == 2);
}

void test_random_3() {
    assert(smallest_gap(preon_test::tree({5, 2, 78, null, null, 70, null, 17, null, 10, 41})) == 3);
}

void test_random_4() {
    assert(smallest_gap(preon_test::tree({33, 0})) == 33);
}

void test_random_5() {
    assert(smallest_gap(preon_test::tree({225, 210, 234, 30, null, null, 299, null, 147, null, null, null, 182, 149})) == 2);
}

void test_random_6() {
    assert(smallest_gap(preon_test::tree({20, 8, 25, 6, 15, 21, 26, null, null, null, 16})) == 1);
}

void test_random_7() {
    assert(smallest_gap(preon_test::tree({12, 3, 22, null, 11, 14})) == 1);
}

void test_random_8() {
    assert(smallest_gap(preon_test::tree({18, 1, 19, null, 12, null, null, 5, null, null, 10, 9})) == 1);
}

void test_random_9() {
    assert(smallest_gap(preon_test::tree({19, null, 70, 57, 78, null, 68})) == 2);
}

void test_random_10() {
    assert(smallest_gap(preon_test::tree({99, 17})) == 82);
}

void test_random_11() {
    assert(smallest_gap(preon_test::tree({158, 83, 185, null, null, 162, 283, null, null, 219, null, 196, 239})) == 4);
}

void test_random_12() {
    assert(smallest_gap(preon_test::tree({71, 8, 72, null, 42, null, 73, 31, 59, null, 85})) == 1);
}

void test_random_13() {
    assert(smallest_gap(preon_test::tree({17, 13, 28, null, null, null, 64, null, 82, null, 86})) == 4);
}

void test_random_14() {
    assert(smallest_gap(preon_test::tree({154, 62, 261, 37})) == 25);
}

void test_random_15() {
    assert(smallest_gap(preon_test::tree({42, 25, 44, 1, 26, null, 51, null, 5, null, null, null, 67})) == 1);
}

void test_random_16() {
    assert(smallest_gap(preon_test::tree({21, null, 94, null, 269, 152, 285, null, 201, null, 290})) == 5);
}

void test_random_17() {
    assert(smallest_gap(preon_test::tree({25, 3, null, 0, 19, null, null, 7, null, null, 16})) == 3);
}

void test_random_18() {
    assert(smallest_gap(preon_test::tree({0, null, 3})) == 3);
}

void test_random_19() {
    assert(smallest_gap(preon_test::tree({10, null, 24, null, 44, null, 62})) == 14);
}

void test_random_20() {
    assert(smallest_gap(preon_test::tree({88, 7, null, null, 69, null, 82})) == 6);
}

void test_random_21() {
    assert(smallest_gap(preon_test::tree({29, 21, null, 1})) == 8);
}

void test_random_22() {
    assert(smallest_gap(preon_test::tree({20, 3})) == 17);
}

void test_random_23() {
    assert(smallest_gap(preon_test::tree({251, 23, null, null, 127})) == 104);
}

void test_random_24() {
    assert(smallest_gap(preon_test::tree({7, null, 29, 18})) == 11);
}

void test_random_25() {
    assert(smallest_gap(preon_test::tree({33, null, 94, null, 248})) == 61);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_between_neighbours, test_not_directly_connected,
                               test_two_nodes, test_a_bend, test_far_from_the_root, test_with_a_zero,
                               test_right_and_then_left, test_two_nodes_right, test_all_the_same_gap,
                               test_last_two, test_root_and_the_biggest_on_its_left,
                               test_root_and_the_smallest_on_its_right, test_random_1, test_random_2,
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
