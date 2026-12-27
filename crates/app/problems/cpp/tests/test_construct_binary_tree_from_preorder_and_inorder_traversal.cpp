// Tests for construct_binary_tree_from_preorder_and_inorder_traversal.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../construct_binary_tree_from_preorder_and_inorder_traversal.cpp"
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

// The opposite of tree(...).
vector<optional<int>> level_order(TreeNode* root) {
    vector<optional<int>> found;
    vector<TreeNode*> waiting = {root};
    for (size_t i = 0; i < waiting.size(); i++) {
        TreeNode* node = waiting[i];
        found.push_back(node ? optional(node->val) : nullopt);
        if (node) waiting.insert(waiting.end(), {node->left, node->right});
        assert(waiting.size() < 1'000'000 && "the tree goes round in a loop");
    }
    while (!found.empty() && !found.back()) found.pop_back();
    return found;
}

}  // namespace preon_test

void test_example() {
    vector<int> preorder = {3, 9, 20, 15, 7};
    vector<int> inorder = {9, 3, 15, 20, 7};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{3, 9, 20, null, null, 15, 7});
}

void test_one_node() {
    vector<int> preorder = {-1};
    vector<int> inorder = {-1};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-1});
}

void test_only_left() {
    vector<int> preorder = {1, 2, 3};
    vector<int> inorder = {3, 2, 1};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{1, 2, null, 3});
}

void test_only_right() {
    vector<int> preorder = {1, 2, 3};
    vector<int> inorder = {1, 2, 3};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{1, null, 2, null, 3});
}

void test_seven_nodes() {
    vector<int> preorder = {1, 2, 4, 5, 3, 6, 7};
    vector<int> inorder = {4, 2, 5, 1, 6, 3, 7};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{1, 2, 3, 4, 5, 6, 7});
}

void test_three_nodes() {
    vector<int> preorder = {1, 2, 3};
    vector<int> inorder = {2, 1, 3};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{1, 2, 3});
}

void test_one_on_the_left() {
    vector<int> preorder = {1, 2};
    vector<int> inorder = {2, 1};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{1, 2});
}

void test_one_on_the_right() {
    vector<int> preorder = {1, 2};
    vector<int> inorder = {1, 2};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{1, null, 2});
}

void test_zigzag() {
    vector<int> preorder = {1, 2, 3, 4};
    vector<int> inorder = {2, 4, 3, 1};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{1, 2, null, null, 3, 4});
}

void test_gap_on_the_left() {
    vector<int> preorder = {5, 3, 4, 8};
    vector<int> inorder = {3, 4, 5, 8};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{5, 3, 8, null, 4});
}

void test_random_1() {
    vector<int> preorder = {5, 36, 34, 23, 30, 26, 15};
    vector<int> inorder = {30, 23, 34, 36, 5, 15, 26};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{5, 36, 26, 34, null, 15, null, 23, null, null, null, 30});
}

void test_random_2() {
    vector<int> preorder = {4, 37};
    vector<int> inorder = {4, 37};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{4, null, 37});
}

void test_random_3() {
    vector<int> preorder = {-13, -3, 27, 31, 14, 29};
    vector<int> inorder = {31, 27, 14, 29, -3, -13};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-13, -3, null, 27, null, 31, 14, null, null, null, 29});
}

void test_random_4() {
    vector<int> preorder = {-10, 3, 34, -20};
    vector<int> inorder = {3, 34, -10, -20};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-10, 3, -20, null, 34});
}

void test_random_5() {
    vector<int> preorder = {37, 27, 30, 17, -19, -18};
    vector<int> inorder = {37, 17, -19, 30, 27, -18};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{37, null, 27, 30, -18, 17, null, null, null, null, -19});
}

void test_random_6() {
    vector<int> preorder = {-12, -1, -3, 25, 6, 26, 23, 21, 31};
    vector<int> inorder = {-3, 25, -1, 6, -12, 21, 23, 31, 26};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-12, -1, 26, -3, 6, 23, null, null, 25, null, null, 21, 31});
}

void test_random_7() {
    vector<int> preorder = {12, -14, 24, 6, -6, 34};
    vector<int> inorder = {-14, 24, 12, 34, -6, 6};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{12, -14, 6, null, 24, -6, null, null, null, 34});
}

void test_random_8() {
    vector<int> preorder = {37, -10, 11, -11, 19, -2, -15, 35};
    vector<int> inorder = {11, -10, -2, 19, 35, -15, -11, 37};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{37, -10, null, 11, -11, null, null, 19, null, -2, -15, null, null, 35});
}

void test_random_9() {
    vector<int> preorder = {-12, 38, 8, 7, -16, -1, 30, 22, 32};
    vector<int> inorder = {8, -16, 7, 38, -1, -12, 30, 22, 32};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-12, 38, 30, 8, -1, null, 22, null, 7, null, null, null, 32, -16});
}

void test_random_10() {
    vector<int> preorder = {28, 14, 3, 18, -13, -16, 17};
    vector<int> inorder = {28, -13, -16, 18, 3, 14, 17};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{28, null, 14, 3, 17, 18, null, null, null, -13, null, null, -16});
}

void test_random_11() {
    vector<int> preorder = {18, 0};
    vector<int> inorder = {18, 0};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{18, null, 0});
}

void test_random_12() {
    vector<int> preorder = {-8, 35, 7};
    vector<int> inorder = {-8, 7, 35};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-8, null, 35, 7});
}

void test_random_13() {
    vector<int> preorder = {-14, 36, 13, 32, 6, 9, 15};
    vector<int> inorder = {36, 13, 32, -14, 9, 6, 15};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-14, 36, 6, null, 13, 9, 15, null, 32});
}

void test_random_14() {
    vector<int> preorder = {-17, 9, -5, 24, -14, 18};
    vector<int> inorder = {9, -17, -5, -14, 24, 18};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-17, 9, -5, null, null, null, 24, -14, 18});
}

void test_random_15() {
    vector<int> preorder = {17, 20, 39, 35};
    vector<int> inorder = {39, 20, 17, 35};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{17, 20, 35, 39});
}

void test_random_16() {
    vector<int> preorder = {34, -19, 37, 35, -20, -15, 13, 25, 1};
    vector<int> inorder = {37, -15, -20, 13, 35, -19, 25, 34, 1};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{34, -19, 1, 37, 25, null, null, null, 35, null, null, -20, null, -15, 13});
}

void test_random_17() {
    vector<int> preorder = {24, 21};
    vector<int> inorder = {24, 21};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{24, null, 21});
}

void test_random_18() {
    vector<int> preorder = {0, 9};
    vector<int> inorder = {0, 9};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{0, null, 9});
}

void test_random_19() {
    vector<int> preorder = {3, 37, 40, 24};
    vector<int> inorder = {3, 37, 24, 40};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{3, null, 37, null, 40, 24});
}

void test_random_20() {
    vector<int> preorder = {-1, 24, -5, -18, 7};
    vector<int> inorder = {24, -5, -18, -1, 7};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-1, 24, 7, null, -5, null, null, null, -18});
}

void test_random_21() {
    vector<int> preorder = {-7, 36};
    vector<int> inorder = {36, -7};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-7, 36});
}

void test_random_22() {
    vector<int> preorder = {-10, 26, 24, 3, -20, 11, -12, 38, 5};
    vector<int> inorder = {3, 24, 11, -20, -12, 26, -10, 5, 38};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-10, 26, 38, 24, null, 5, null, 3, -20, null, null, null, null, 11, -12});
}

void test_random_23() {
    vector<int> preorder = {35, 7, 22, 40, 25, -20, 12};
    vector<int> inorder = {22, 7, 35, 25, 40, 12, -20};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{35, 7, 40, 22, null, 25, -20, null, null, null, null, 12});
}

void test_random_24() {
    vector<int> preorder = {28, 8, -13, -16, -3, 21};
    vector<int> inorder = {8, 28, -13, 21, -3, -16};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{28, 8, -13, null, null, null, -16, -3, null, 21});
}

void test_random_25() {
    vector<int> preorder = {-12, -1, 21};
    vector<int> inorder = {-12, -1, 21};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-12, null, -1, null, 21});
}

void test_every_call_starts_fresh() {
    vector<int> preorder = {-1};
    vector<int> inorder = {-1};
    assert(preon_test::level_order(build(preorder, inorder)) == vector<optional<int>>{-1});
    vector<int> preorder2 = {-10, 26, 24, 3, -20, 11, -12, 38, 5};
    vector<int> inorder2 = {3, 24, 11, -20, -12, 26, -10, 5, 38};
    assert(preon_test::level_order(build(preorder2, inorder2)) == vector<optional<int>>{-10, 26, 38, 24, null, 5, null, 3, -20, null, null, null, null, 11, -12});
    vector<int> preorder3 = {1, 2};
    vector<int> inorder3 = {2, 1};
    assert(preon_test::level_order(build(preorder3, inorder3)) == vector<optional<int>>{1, 2});
    vector<int> preorder4 = {34, -19, 37, 35, -20, -15, 13, 25, 1};
    vector<int> inorder4 = {37, -15, -20, 13, 35, -19, 25, 34, 1};
    assert(preon_test::level_order(build(preorder4, inorder4)) == vector<optional<int>>{34, -19, 1, 37, 25, null, null, null, 35, null, null, -20, null, -15, 13});
    vector<int> preorder5 = {-7, 36};
    vector<int> inorder5 = {36, -7};
    assert(preon_test::level_order(build(preorder5, inorder5)) == vector<optional<int>>{-7, 36});
    vector<int> preorder6 = {-1};
    vector<int> inorder6 = {-1};
    assert(preon_test::level_order(build(preorder6, inorder6)) == vector<optional<int>>{-1});
    vector<int> preorder7 = {-10, 26, 24, 3, -20, 11, -12, 38, 5};
    vector<int> inorder7 = {3, 24, 11, -20, -12, 26, -10, 5, 38};
    assert(preon_test::level_order(build(preorder7, inorder7)) == vector<optional<int>>{-10, 26, 38, 24, null, 5, null, 3, -20, null, null, null, null, 11, -12});
}
