// Tests for construct_binary_tree_from_inorder_and_postorder_traversal.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../construct_binary_tree_from_inorder_and_postorder_traversal.cpp"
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
    vector<int> inorder = {9, 3, 15, 20, 7};
    vector<int> postorder = {9, 15, 7, 20, 3};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{3, 9, 20, null, null, 15, 7});
}

void test_one_node() {
    vector<int> inorder = {-1};
    vector<int> postorder = {-1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-1});
}

void test_only_left() {
    vector<int> inorder = {3, 2, 1};
    vector<int> postorder = {3, 2, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, 2, null, 3});
}

void test_only_right() {
    vector<int> inorder = {1, 2, 3};
    vector<int> postorder = {3, 2, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, null, 2, null, 3});
}

void test_more_on_the_left() {
    vector<int> inorder = {4, 2, 5, 1, 3};
    vector<int> postorder = {4, 5, 2, 3, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, 2, 3, 4, 5});
}

void test_two_nodes_left() {
    vector<int> inorder = {2, 1};
    vector<int> postorder = {2, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, 2});
}

void test_two_nodes_right() {
    vector<int> inorder = {1, 2};
    vector<int> postorder = {2, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, null, 2});
}

void test_completely_full() {
    vector<int> inorder = {4, 2, 5, 1, 6, 3, 7};
    vector<int> postorder = {4, 5, 2, 6, 7, 3, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, 2, 3, 4, 5, 6, 7});
}

void test_left_and_then_right() {
    vector<int> inorder = {2, 3, 1};
    vector<int> postorder = {3, 2, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, 2, null, null, 3});
}

void test_right_and_then_left() {
    vector<int> inorder = {1, 3, 2};
    vector<int> postorder = {3, 2, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, null, 2, 3});
}

void test_random_1() {
    vector<int> inorder = {13, -6};
    vector<int> postorder = {-6, 13};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{13, null, -6});
}

void test_random_2() {
    vector<int> inorder = {12, 35, -20, 38, 8};
    vector<int> postorder = {12, -20, 38, 35, 8};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{8, 35, null, 12, 38, null, null, -20});
}

void test_random_3() {
    vector<int> inorder = {14, -5, 26, 30, -12, -2};
    vector<int> postorder = {14, -5, 26, -12, 30, -2};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-2, 30, null, 26, -12, -5, null, null, null, 14});
}

void test_random_4() {
    vector<int> inorder = {5, 23, -19};
    vector<int> postorder = {23, 5, -19};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-19, 5, null, null, 23});
}

void test_random_5() {
    vector<int> inorder = {6, 25};
    vector<int> postorder = {25, 6};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{6, null, 25});
}

void test_random_6() {
    vector<int> inorder = {23, -5, 27, -18, 31, 29};
    vector<int> postorder = {23, -5, 29, 31, -18, 27};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{27, -5, -18, 23, null, null, 31, null, null, null, 29});
}

void test_random_7() {
    vector<int> inorder = {-3, 5, 37, 19, 34};
    vector<int> postorder = {19, 34, 37, 5, -3};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-3, null, 5, null, 37, null, 34, 19});
}

void test_random_8() {
    vector<int> inorder = {-17, -13, 27, 1};
    vector<int> postorder = {-17, 1, 27, -13};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-13, -17, 27, null, null, null, 1});
}

void test_random_9() {
    vector<int> inorder = {18, 13, 16};
    vector<int> postorder = {18, 16, 13};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{13, 18, 16});
}

void test_random_10() {
    vector<int> inorder = {18, -16, 24, 0, -2, 39, 2, 16, -17};
    vector<int> postorder = {18, 0, 24, -2, 39, -16, 16, -17, 2};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{2, -16, -17, 18, 39, 16, null, null, null, -2, null, null, null, 24, null, null, 0});
}

void test_random_11() {
    vector<int> inorder = {23, -13, -16, 31, 17, 40, 1};
    vector<int> postorder = {-16, -13, 40, 1, 17, 31, 23};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{23, null, 31, -13, 17, null, -16, null, 1, null, null, 40});
}

void test_random_12() {
    vector<int> inorder = {1, -2, -18, 6};
    vector<int> postorder = {-2, -18, 6, 1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{1, null, 6, -18, null, -2});
}

void test_random_13() {
    vector<int> inorder = {-6, 31, 34, 27, 8};
    vector<int> postorder = {34, 27, 31, 8, -6};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-6, null, 8, 31, null, null, 27, 34});
}

void test_random_14() {
    vector<int> inorder = {39, 0, 25, 22, -18};
    vector<int> postorder = {0, 25, 22, 39, -18};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-18, 39, null, null, 22, 25, null, 0});
}

void test_random_15() {
    vector<int> inorder = {-20, -5};
    vector<int> postorder = {-5, -20};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-20, null, -5});
}

void test_random_16() {
    vector<int> inorder = {24, -17, 16, -7, 32, -8, -10, 15, 3};
    vector<int> postorder = {16, -17, 32, -8, 15, -10, 3, -7, 24};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{24, null, -7, -17, 3, null, 16, -10, null, null, null, -8, 15, 32});
}

void test_random_17() {
    vector<int> inorder = {9, 7};
    vector<int> postorder = {9, 7};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{7, 9});
}

void test_random_18() {
    vector<int> inorder = {38, 8, 10};
    vector<int> postorder = {10, 8, 38};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{38, null, 8, null, 10});
}

void test_random_19() {
    vector<int> inorder = {6, 9, 0, 17, 24, 36, -14, -18, 4};
    vector<int> postorder = {9, 6, 0, 24, 4, -18, -14, 36, 17};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{17, 0, 36, 6, null, 24, -14, null, 9, null, null, null, -18, null, null, null, 4});
}

void test_random_20() {
    vector<int> inorder = {39, 3, 8, 7, 9};
    vector<int> postorder = {8, 3, 9, 7, 39};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{39, null, 7, 3, 9, null, 8});
}

void test_random_21() {
    vector<int> inorder = {20, 2, 0, 27, -19, -18, 40};
    vector<int> postorder = {-19, 27, 0, 2, 20, 40, -18};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-18, 20, 40, null, 2, null, null, null, 0, null, 27, null, -19});
}

void test_random_22() {
    vector<int> inorder = {12, 40, 24, -15, 13, 38, 22};
    vector<int> postorder = {12, 24, 13, 38, -15, 22, 40};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{40, 12, 22, null, null, -15, null, 24, 38, null, null, 13});
}

void test_random_23() {
    vector<int> inorder = {27, 38, 35, -13, 6, 16};
    vector<int> postorder = {38, 6, 16, -13, 35, 27};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{27, null, 35, 38, -13, null, null, null, 16, 6});
}

void test_random_24() {
    vector<int> inorder = {-13, 20, 5, 32, 2, 15, 4};
    vector<int> postorder = {-13, 20, 32, 5, 4, 15, 2};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{2, 5, 15, 20, 32, null, 4, -13});
}

void test_random_25() {
    vector<int> inorder = {8, -4, -15, 33, -18, -8, 15};
    vector<int> postorder = {33, -15, -8, 15, -18, -4, 8};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{8, null, -4, null, -18, -15, 15, null, 33, -8});
}

void test_every_call_starts_fresh() {
    vector<int> inorder = {-1};
    vector<int> postorder = {-1};
    assert(preon_test::level_order(build_tree(inorder, postorder)) == vector<optional<int>>{-1});
    vector<int> inorder2 = {6, 9, 0, 17, 24, 36, -14, -18, 4};
    vector<int> postorder2 = {9, 6, 0, 24, 4, -18, -14, 36, 17};
    assert(preon_test::level_order(build_tree(inorder2, postorder2)) == vector<optional<int>>{17, 0, 36, 6, null, 24, -14, null, 9, null, null, null, -18, null, null, null, 4});
    vector<int> inorder3 = {2, 1};
    vector<int> postorder3 = {2, 1};
    assert(preon_test::level_order(build_tree(inorder3, postorder3)) == vector<optional<int>>{1, 2});
    vector<int> inorder4 = {18, -16, 24, 0, -2, 39, 2, 16, -17};
    vector<int> postorder4 = {18, 0, 24, -2, 39, -16, 16, -17, 2};
    assert(preon_test::level_order(build_tree(inorder4, postorder4)) == vector<optional<int>>{2, -16, -17, 18, 39, 16, null, null, null, -2, null, null, null, 24, null, null, 0});
    vector<int> inorder5 = {9, 7};
    vector<int> postorder5 = {9, 7};
    assert(preon_test::level_order(build_tree(inorder5, postorder5)) == vector<optional<int>>{7, 9});
    vector<int> inorder6 = {-1};
    vector<int> postorder6 = {-1};
    assert(preon_test::level_order(build_tree(inorder6, postorder6)) == vector<optional<int>>{-1});
    vector<int> inorder7 = {6, 9, 0, 17, 24, 36, -14, -18, 4};
    vector<int> postorder7 = {9, 6, 0, 24, 4, -18, -14, 36, 17};
    assert(preon_test::level_order(build_tree(inorder7, postorder7)) == vector<optional<int>>{17, 0, 36, 6, null, 24, -14, null, 9, null, null, null, -18, null, null, null, 4});
}
