// Tests for binary_tree_zigzag_level_order_traversal.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../binary_tree_zigzag_level_order_traversal.cpp"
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
    assert(zigzag_levels(preon_test::tree({3, 9, 20, null, null, 15, 7})) == vector<vector<int>>{{3}, {20, 9}, {15, 7}});
}

void test_one_node() {
    assert(zigzag_levels(preon_test::tree({1})) == vector<vector<int>>{{1}});
}

void test_empty_tree() {
    assert(zigzag_levels(nullptr) == vector<vector<int>>{});
}

void test_with_a_gap() {
    assert(zigzag_levels(preon_test::tree({1, 2, 3, 4, null, null, 5})) == vector<vector<int>>{{1}, {3, 2}, {4, 5}});
}

void test_four_levels() {
    TreeNode* root = preon_test::tree({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15});
    assert(zigzag_levels(root) == vector<vector<int>>{{1}, {3, 2}, {4, 5, 6, 7}, {15, 14, 13, 12, 11, 10, 9, 8}});
}

void test_only_left() {
    assert(zigzag_levels(preon_test::tree({1, 2, null, 3})) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_two_levels() {
    assert(zigzag_levels(preon_test::tree({1, 2, 3})) == vector<vector<int>>{{1}, {3, 2}});
}

void test_only_right() {
    assert(zigzag_levels(preon_test::tree({1, null, 2, null, 3})) == vector<vector<int>>{{1}, {2}, {3}});
}

void test_gap_on_the_level_that_goes_left() {
    assert(zigzag_levels(preon_test::tree({1, 2, 3, 4, null, 5, 6, 7, null, null, 8})) == vector<vector<int>>{{1}, {3, 2}, {4, 5, 6}, {8, 7}});
}

void test_negative_numbers() {
    assert(zigzag_levels(preon_test::tree({0, -1, -2, -3, -4})) == vector<vector<int>>{{0}, {-2, -1}, {-3, -4}});
}

void test_equal_values() {
    assert(zigzag_levels(preon_test::tree({1, 1, 2, 1, 2})) == vector<vector<int>>{{1}, {2, 1}, {1, 2}});
}

void test_random_1() {
    assert(zigzag_levels(preon_test::tree({-7, 9, -9, null, -1, 10, null, null, null, 5})) == vector<vector<int>>{{-7}, {-9, 9}, {-1, 10}, {5}});
}

void test_random_2() {
    assert(zigzag_levels(preon_test::tree({13, 0, 19, null, null, -4})) == vector<vector<int>>{{13}, {19, 0}, {-4}});
}

void test_random_3() {
    assert(zigzag_levels(preon_test::tree({20, -9, 7, 0, 2, 2, null, null, null, null, 16, null, null, 1})) == vector<vector<int>>{{20}, {7, -9}, {0, 2, 2}, {16}, {1}});
}

void test_random_4() {
    assert(zigzag_levels(preon_test::tree({14, 9, 19, null, null, 9, null, null, 9})) == vector<vector<int>>{{14}, {19, 9}, {9}, {9}});
}

void test_random_5() {
    assert(zigzag_levels(preon_test::tree({-3, 16, null, 14})) == vector<vector<int>>{{-3}, {16}, {14}});
}

void test_random_6() {
    assert(zigzag_levels(preon_test::tree({1, 7, 12, 20, 0, null, null, -1, null, 17, null, 18, null, null, -2})) == vector<vector<int>>{{1}, {12, 7}, {20, 0}, {17, -1}, {18, -2}});
}

void test_random_7() {
    assert(zigzag_levels(preon_test::tree({20, 13, -2, 7, null, null, -9, -1, -6, null, 12, null, 1, null, null, null, 2, null, null, null, 18})) == vector<vector<int>>{{20}, {-2, 13}, {7, -9}, {12, -6, -1}, {1, 2}, {18}});
}

void test_random_8() {
    assert(zigzag_levels(preon_test::tree({-6, 19, 5, null, 14, 19, null, null, 16, null, null, null, -7, null, 16, -1})) == vector<vector<int>>{{-6}, {5, 19}, {14, 19}, {16}, {-7}, {16}, {-1}});
}

void test_random_9() {
    assert(zigzag_levels(preon_test::tree({12, 0, 10, null, null, 10, 19})) == vector<vector<int>>{{12}, {10, 0}, {10, 19}});
}

void test_random_10() {
    assert(zigzag_levels(preon_test::tree({2, -9, 1, null, 14, null, -6, 8, null, null, null, null, 8, null, 1})) == vector<vector<int>>{{2}, {1, -9}, {14, -6}, {8}, {8}, {1}});
}

void test_random_11() {
    assert(zigzag_levels(preon_test::tree({6, -2, -8, null, null, -3, null, 8, -7, 16, 17, null, null, null, null, null, -1})) == vector<vector<int>>{{6}, {-8, -2}, {-3}, {-7, 8}, {16, 17}, {-1}});
}

void test_random_12() {
    assert(zigzag_levels(preon_test::tree({6, -1, -2, 13, 9, 12, null, null, 15, null, null, 18, -3})) == vector<vector<int>>{{6}, {-2, -1}, {13, 9, 12}, {-3, 18, 15}});
}

void test_random_13() {
    assert(zigzag_levels(preon_test::tree({14, 0, null, 2, null, null, 3, 6})) == vector<vector<int>>{{14}, {0}, {2}, {3}, {6}});
}

void test_random_14() {
    assert(zigzag_levels(preon_test::tree({-9, -3, 9, null, 6, null, null, -1, 7, null, -7, 1, null, 10, null, null, 1})) == vector<vector<int>>{{-9}, {9, -3}, {6}, {7, -1}, {-7, 1}, {1, 10}});
}

void test_random_15() {
    assert(zigzag_levels(preon_test::tree({17, 17, 11, -2, 3, null, 19, null, null, null, null, -2, null, 2, 11, null, 18})) == vector<vector<int>>{{17}, {11, 17}, {-2, 3, 19}, {-2}, {2, 11}, {18}});
}

void test_random_16() {
    assert(zigzag_levels(preon_test::tree({7, -1, 15, null, null, 4, -6})) == vector<vector<int>>{{7}, {15, -1}, {4, -6}});
}

void test_random_17() {
    assert(zigzag_levels(preon_test::tree({9, 15, 0, -5, null, 4, null, null, null, 11})) == vector<vector<int>>{{9}, {0, 15}, {-5, 4}, {11}});
}

void test_random_18() {
    assert(zigzag_levels(preon_test::tree({-9, 13, 2, -4, null, 10})) == vector<vector<int>>{{-9}, {2, 13}, {-4, 10}});
}

void test_random_19() {
    assert(zigzag_levels(preon_test::tree({4, 8, 6, null, 20, 9, null, 7, 2, null, null, -4, -8})) == vector<vector<int>>{{4}, {6, 8}, {20, 9}, {2, 7}, {-4, -8}});
}

void test_random_20() {
    assert(zigzag_levels(preon_test::tree({6, -5, null, 4})) == vector<vector<int>>{{6}, {-5}, {4}});
}

void test_random_21() {
    assert(zigzag_levels(preon_test::tree({1, 2, 14, null, null, 13})) == vector<vector<int>>{{1}, {14, 2}, {13}});
}

void test_random_22() {
    assert(zigzag_levels(preon_test::tree({16, 10, 18, 18, -4, 4, -7, null, -7, null, null, null, null, 6, null, 17, null, null, 7})) == vector<vector<int>>{{16}, {18, 10}, {18, -4, 4, -7}, {6, -7}, {17, 7}});
}

void test_random_23() {
    assert(zigzag_levels(preon_test::tree({16, -1, 17, 12, null, null, -1, null, 12, null, null, 19})) == vector<vector<int>>{{16}, {17, -1}, {12, -1}, {12}, {19}});
}

void test_random_24() {
    assert(zigzag_levels(preon_test::tree({4, -4, -1, 5, null, null, -6, -6, null, -4, null, 2, 14, null, null, null, -5, null, null, 5})) == vector<vector<int>>{{4}, {-1, -4}, {5, -6}, {-4, -6}, {2, 14}, {-5}, {5}});
}

void test_random_25() {
    assert(zigzag_levels(preon_test::tree({17, 5, 10})) == vector<vector<int>>{{17}, {10, 5}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_node, test_empty_tree, test_with_a_gap,
                               test_only_left, test_two_levels, test_only_right,
                               test_gap_on_the_level_that_goes_left, test_negative_numbers,
                               test_equal_values, test_random_1, test_random_2, test_random_3,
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
