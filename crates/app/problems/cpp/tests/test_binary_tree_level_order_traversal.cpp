// Tests for binary_tree_level_order_traversal.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../binary_tree_level_order_traversal.cpp"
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
    assert(levels(preon_test::tree({3, 9, 20, null, null, 15, 7})) == vector<vector<int>>{{3}, {9, 20}, {15, 7}});
}

void test_one_node() {
    assert(levels(preon_test::tree({1})) == vector<vector<int>>{{1}});
}

void test_empty() {
    assert(levels(nullptr) == vector<vector<int>>{});
}

void test_one_side() {
    assert(levels(preon_test::tree({1, 2, null, 3})) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_gaps() {
    assert(levels(preon_test::tree({1, 2, 3, null, 4, null, 5})) == vector<vector<int>>{{1}, {2, 3}, {4, 5}});
}

void test_equal_values_and_zero() {
    assert(levels(preon_test::tree({5, 0, 5, null, 5})) == vector<vector<int>>{{5}, {0, 5}, {5}});
}

void test_only_right() {
    assert(levels(preon_test::tree({1, null, 2, null, 3})) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_full() {
    assert(levels(preon_test::tree({1, 2, 3, 4, 5, 6, 7})) == vector<vector<int>>{{1}, {2, 3}, {4, 5, 6, 7}});
}

void test_negative_numbers() {
    assert(levels(preon_test::tree({-1, -2, -3})) == vector<vector<int>>{{-1}, {-2, -3}});
}

void test_random_1() {
    assert(levels(preon_test::tree({-8, -7, 9, 4, null, 1, 1})) == vector<vector<int>>{{-8}, {-7, 9}, {4, 1, 1}});
}

void test_random_2() {
    assert(levels(preon_test::tree({7, -1, 1, 4, null, 5, null, null, 8, 3})) == vector<vector<int>>{{7}, {-1, 1}, {4, 5}, {8, 3}});
}

void test_random_3() {
    assert(levels(preon_test::tree({6, -2, 3, 7, 1, null, 6, null, null, null, null, 8, null, null, 9})) == vector<vector<int>>{{6}, {-2, 3}, {7, 1, 6}, {8}, {9}});
}

void test_random_4() {
    assert(levels(preon_test::tree({3, 2, -3, null, null, null, 7})) == vector<vector<int>>{{3}, {2, -3}, {7}});
}

void test_random_5() {
    assert(levels(preon_test::tree({2, 6, null, -5, 6, null, null, 8, -8, null, null, -9})) == vector<vector<int>>{{2}, {6}, {-5, 6}, {8, -8}, {-9}});
}

void test_random_6() {
    assert(levels(preon_test::tree({-6, 1, 7, -2, 0, null, null, null, null, null, 5})) == vector<vector<int>>{{-6}, {1, 7}, {-2, 0}, {5}});
}

void test_random_7() {
    assert(levels(preon_test::tree({7, 3, -9, null, 1})) == vector<vector<int>>{{7}, {3, -9}, {1}});
}

void test_random_8() {
    assert(levels(preon_test::tree({-5, -3})) == vector<vector<int>>{{-5}, {-3}});
}

void test_random_9() {
    assert(levels(preon_test::tree({0, null, -7, -9, null, -7})) == vector<vector<int>>{{0}, {-7}, {-9}, {-7}});
}

void test_random_10() {
    assert(levels(preon_test::tree({-4, -6, 9, 1, null, null, -2, 7, null, null, null, 5, null, -7})) == vector<vector<int>>{{-4}, {-6, 9}, {1, -2}, {7}, {5}, {-7}});
}

void test_random_11() {
    assert(levels(preon_test::tree({3, -8, -5, 0, -8, -7, -1, null, null, null, null, null, null, 1, null, null, -9})) == vector<vector<int>>{{3}, {-8, -5}, {0, -8, -7, -1}, {1}, {-9}});
}

void test_random_12() {
    assert(levels(preon_test::tree({-2, null, -7, 9, 4, 0, null, null, null, null, 5, null, 0})) == vector<vector<int>>{{-2}, {-7}, {9, 4}, {0}, {5}, {0}});
}

void test_random_13() {
    assert(levels(preon_test::tree({1, -2, null, 9, -8, null, null, 9})) == vector<vector<int>>{{1}, {-2}, {9, -8}, {9}});
}

void test_random_14() {
    assert(levels(preon_test::tree({-1, 6, null, -2})) == vector<vector<int>>{{-1}, {6}, {-2}});
}

void test_random_15() {
    assert(levels(preon_test::tree({-5, -9, -1, 9})) == vector<vector<int>>{{-5}, {-9, -1}, {9}});
}

void test_random_16() {
    assert(levels(preon_test::tree({-8, 4, -1, 4, null, -6, 9, null, null, null, null, 6, null, null, 8, null, -3})) == vector<vector<int>>{{-8}, {4, -1}, {4, -6, 9}, {6}, {8}, {-3}});
}

void test_random_17() {
    assert(levels(preon_test::tree({-7, 1, -9, null, null, -7, 3, 2, -5, null, null, null, 2, 9})) == vector<vector<int>>{{-7}, {1, -9}, {-7, 3}, {2, -5}, {2, 9}});
}

void test_random_18() {
    assert(levels(preon_test::tree({-1, null, -7, 0})) == vector<vector<int>>{{-1}, {-7}, {0}});
}

void test_random_19() {
    assert(levels(preon_test::tree({-4, 7, null, null, -1, 5, null, -7, 9, -6, null, null, null, null, -3})) == vector<vector<int>>{{-4}, {7}, {-1}, {5}, {-7, 9}, {-6}, {-3}});
}

void test_random_20() {
    assert(levels(preon_test::tree({-6, 9, -3, -6, null, 0, 3, null, null, null, null, 5, null, null, -2})) == vector<vector<int>>{{-6}, {9, -3}, {-6, 0, 3}, {5}, {-2}});
}

void test_random_21() {
    assert(levels(preon_test::tree({7, 5, -6, null, null, -1, 3, null, -9, 2})) == vector<vector<int>>{{7}, {5, -6}, {-1, 3}, {-9, 2}});
}

void test_random_22() {
    assert(levels(preon_test::tree({-6, -3, 7, null, null, 5, null, null, 9, -1})) == vector<vector<int>>{{-6}, {-3, 7}, {5}, {9}, {-1}});
}

void test_random_23() {
    assert(levels(preon_test::tree({7, null, 4, 0, 7, null, -3})) == vector<vector<int>>{{7}, {4}, {0, 7}, {-3}});
}

void test_random_24() {
    assert(levels(preon_test::tree({2, -5, 9, -5, 6, null, null, -9, -5})) == vector<vector<int>>{{2}, {-5, 9}, {-5, 6}, {-9, -5}});
}

void test_random_25() {
    assert(levels(preon_test::tree({-6, null, -5, 3, -7, 5, null, null, -7, -6, null, null, 2})) == vector<vector<int>>{{-6}, {-5}, {3, -7}, {5, -7}, {-6, 2}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_node, test_empty, test_one_side, test_gaps,
                               test_equal_values_and_zero, test_only_right, test_full,
                               test_negative_numbers, test_random_1, test_random_2, test_random_3,
                               test_random_4, test_random_5, test_random_6, test_random_7,
                               test_random_8, test_random_9, test_random_10, test_random_11,
                               test_random_12, test_random_13, test_random_14, test_random_15,
                               test_random_16, test_random_17, test_random_18, test_random_19,
                               test_random_20, test_random_21, test_random_22, test_random_23,
                               test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
