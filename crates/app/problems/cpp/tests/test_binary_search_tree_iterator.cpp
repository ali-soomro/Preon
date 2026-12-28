// Tests for binary_search_tree_iterator.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../binary_search_tree_iterator.cpp"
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

vector<int> everything(InOrder numbers) {
    vector<int> found;
    while (numbers.has_next()) {
        found.push_back(numbers.next());
        assert(found.size() <= 100 && "it never ends");
    }
    return found;
}

}  // namespace preon_test

void test_example() {
    InOrder numbers(preon_test::tree({7, 3, 15, null, null, 9, 20}));
    assert(numbers.next() == 3);
    assert(numbers.next() == 7);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 9);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 15);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 20);
    assert(numbers.has_next() == false);
}

void test_one_node() {
    assert(preon_test::everything(InOrder(preon_test::tree({5}))) == vector<int>{5});
}

void test_only_left() {
    assert(preon_test::everything(InOrder(preon_test::tree({3, 2, null, 1}))) == vector<int>{1, 2, 3});
}

void test_only_right() {
    assert(preon_test::everything(InOrder(preon_test::tree({1, null, 2, null, 3}))) == vector<int>{1, 2, 3});
}

void test_asking_twice_moves_nothing() {
    InOrder numbers(preon_test::tree({2, 1}));
    assert(numbers.has_next() == true);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 1);
}

void test_turning_back() {
    assert(preon_test::everything(InOrder(preon_test::tree({6, 2, 8, 1, 4, null, null, null, null, 3, 5}))) == vector<int>{1, 2, 3, 4, 5, 6, 8});
}

void test_with_a_zero() {
    assert(preon_test::everything(InOrder(preon_test::tree({0, -1, 1}))) == vector<int>{-1, 0, 1});
}

void test_completely_full() {
    assert(preon_test::everything(InOrder(preon_test::tree({4, 2, 6, 1, 3, 5, 7}))) == vector<int>{1, 2, 3, 4, 5, 6, 7});
}

void test_right_and_then_left() {
    assert(preon_test::everything(InOrder(preon_test::tree({1, null, 5, 3, null, 2, 4}))) == vector<int>{1, 2, 3, 4, 5});
}

void test_negative_numbers() {
    assert(preon_test::everything(InOrder(preon_test::tree({-5, -9, -1}))) == vector<int>{-9, -5, -1});
}

void test_two_at_the_same_time() {
    InOrder one(preon_test::tree({2, 1, 3}));
    InOrder other(preon_test::tree({5, 4, 6}));
    assert(one.next() == 1);
    assert(other.next() == 4);
    assert(one.next() == 2);
    assert(other.next() == 5);
}

void test_without_asking_first() {
    InOrder numbers(preon_test::tree({3, 1, 4, null, 2}));
    assert(numbers.next() == 1);
    assert(numbers.next() == 2);
    assert(numbers.next() == 3);
    assert(numbers.next() == 4);
    assert(numbers.has_next() == false);
}

void test_random_1() {
    InOrder numbers(preon_test::tree({36, -4}));
    assert(numbers.next() == -4);
    assert(numbers.next() == 36);
    assert(numbers.has_next() == false);
}

void test_random_2() {
    InOrder numbers(preon_test::tree({-19}));
    assert(numbers.next() == -19);
    assert(numbers.has_next() == false);
}

void test_random_3() {
    InOrder numbers(preon_test::tree({6, -15, 17, null, -7, null, 26, null, null, 23, 35}));
    assert(numbers.next() == -15);
    assert(numbers.next() == -7);
    assert(numbers.next() == 6);
    assert(numbers.next() == 17);
    assert(numbers.next() == 23);
    assert(numbers.next() == 26);
    assert(numbers.next() == 35);
    assert(numbers.has_next() == false);
}

void test_random_4() {
    InOrder numbers(preon_test::tree({40, 33, null, 15, 38, 2, 27, 34, null, null, null, null, 28}));
    assert(numbers.next() == 2);
    assert(numbers.next() == 15);
    assert(numbers.next() == 27);
    assert(numbers.next() == 28);
    assert(numbers.next() == 33);
    assert(numbers.next() == 34);
    assert(numbers.next() == 38);
    assert(numbers.next() == 40);
    assert(numbers.has_next() == false);
}

void test_random_5() {
    InOrder numbers(preon_test::tree({-2, -13, 26, null, null, null, 31}));
    assert(numbers.has_next() == true);
    assert(numbers.next() == -13);
    assert(numbers.next() == -2);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 26);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 31);
    assert(numbers.has_next() == false);
}

void test_random_6() {
    InOrder numbers(preon_test::tree({2, null, 25, 4, 35, null, 22, null, null, 15}));
    assert(numbers.next() == 2);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 4);
    assert(numbers.next() == 15);
    assert(numbers.next() == 22);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 25);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 35);
    assert(numbers.has_next() == false);
}

void test_random_7() {
    InOrder numbers(preon_test::tree({18}));
    assert(numbers.next() == 18);
    assert(numbers.has_next() == false);
}

void test_random_8() {
    InOrder numbers(preon_test::tree({35, -9, null, null, 27, 25, null, 16, null, 1, 18, null, 6}));
    assert(numbers.has_next() == true);
    assert(numbers.next() == -9);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 1);
    assert(numbers.next() == 6);
    assert(numbers.next() == 16);
    assert(numbers.next() == 18);
    assert(numbers.next() == 25);
    assert(numbers.next() == 27);
    assert(numbers.next() == 35);
    assert(numbers.has_next() == false);
}

void test_random_9() {
    InOrder numbers(preon_test::tree({21, -7, 30, -19, null, null, 34, null, null, null, 40}));
    assert(numbers.has_next() == true);
    assert(numbers.next() == -19);
    assert(numbers.next() == -7);
    assert(numbers.next() == 21);
    assert(numbers.next() == 30);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 34);
    assert(numbers.next() == 40);
    assert(numbers.has_next() == false);
}

void test_random_10() {
    InOrder numbers(preon_test::tree({20, -11, 28, -15, 18, null, null, null, -12, 2}));
    assert(numbers.has_next() == true);
    assert(numbers.next() == -15);
    assert(numbers.has_next() == true);
    assert(numbers.next() == -12);
    assert(numbers.has_next() == true);
    assert(numbers.next() == -11);
    assert(numbers.next() == 2);
    assert(numbers.next() == 18);
    assert(numbers.next() == 20);
    assert(numbers.next() == 28);
    assert(numbers.has_next() == false);
}

void test_random_11() {
    InOrder numbers(preon_test::tree({17, -12, null, -17, -1, null, null, null, 15}));
    assert(numbers.next() == -17);
    assert(numbers.has_next() == true);
    assert(numbers.next() == -12);
    assert(numbers.next() == -1);
    assert(numbers.next() == 15);
    assert(numbers.has_next() == true);
    assert(numbers.next() == 17);
    assert(numbers.has_next() == false);
}

void test_random_12() {
    InOrder numbers(preon_test::tree({-4}));
    assert(numbers.next() == -4);
    assert(numbers.has_next() == false);
}

void test_two_of_them_share_nothing() {
    InOrder numbers(preon_test::tree({36, -4}));
    assert(numbers.next() == -4);
    InOrder other_numbers(preon_test::tree({-19}));
    assert(other_numbers.next() == -19);
    assert(other_numbers.has_next() == false);
    assert(numbers.next() == 36);
    assert(numbers.has_next() == false);
}
