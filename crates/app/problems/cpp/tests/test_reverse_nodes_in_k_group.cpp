// Tests for reverse_nodes_in_k_group.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../reverse_nodes_in_k_group.cpp"
#include <cassert>

namespace preon_test {

// linked({1, 2}) makes 1 -> 2.
ListNode* linked(const vector<int>& items) {
    ListNode* head = nullptr;
    for (int i = items.size() - 1; i >= 0; i--) head = new ListNode(items[i], head);
    return head;
}

// The values of a linked list.
vector<int> values(ListNode* node) {
    vector<int> found;
    for (; node; node = node->next) {
        found.push_back(node->val);
        assert(found.size() <= 100'000 && "the list goes round in a loop");
    }
    return found;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3, 4, 5}), 2)) == vector<int>{2, 1, 4, 3, 5});
}

void test_two_left_over() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3, 4, 5}), 3)) == vector<int>{3, 2, 1, 4, 5});
}

void test_nothing_left_over() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3, 4, 5, 6}), 3)) == vector<int>{3, 2, 1, 6, 5, 4});
}

void test_groups_of_one() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3}), 1)) == vector<int>{1, 2, 3});
}

void test_one_group() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3}), 3)) == vector<int>{3, 2, 1});
}

void test_three_groups() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3, 4, 5, 6}), 2)) == vector<int>{2, 1, 4, 3, 6, 5});
}

void test_nodes_move_instead_of_values() {
    auto head = preon_test::linked({1, 2});
    auto second = head->next;
    assert(reverse_groups(head, 2) == second);
}

void test_one_node() {
    assert(preon_test::values(reverse_groups(preon_test::linked({8}), 1)) == vector<int>{8});
}

void test_one_left_over() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3, 4}), 3)) == vector<int>{3, 2, 1, 4});
}

void test_almost_two_groups() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3, 4, 5, 6, 7}), 4)) == vector<int>{4, 3, 2, 1, 5, 6, 7});
}

void test_equal_values() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 1, 2, 1, 1, 2}), 3)) == vector<int>{2, 1, 1, 2, 1, 1});
}

void test_many_groups() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12}), 4)) == vector<int>{4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9});
}

void test_random_1() {
    assert(preon_test::values(reverse_groups(preon_test::linked({17, 10, 12, -6, 16, -2, -18, -5, 17, 11}), 1)) == vector<int>{17, 10, 12, -6, 16, -2, -18, -5, 17, 11});
}

void test_random_2() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-16, 19, -19, 9, 2}), 5)) == vector<int>{2, 9, -19, 19, -16});
}

void test_random_3() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-10, -11, -9}), 3)) == vector<int>{-9, -11, -10});
}

void test_random_4() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-10, -10, -12, 13, -18, -20, -10, 15}), 4)) == vector<int>{13, -12, -10, -10, 15, -10, -20, -18});
}

void test_random_5() {
    assert(preon_test::values(reverse_groups(preon_test::linked({20, -1, 8, 6, 7, -7, -7, -18, 7}), 2)) == vector<int>{-1, 20, 6, 8, -7, 7, -18, -7, 7});
}

void test_random_6() {
    assert(preon_test::values(reverse_groups(preon_test::linked({18, 7, 5, 10, 4, -10, 18, -5}), 4)) == vector<int>{10, 5, 7, 18, -5, 18, -10, 4});
}

void test_random_7() {
    assert(preon_test::values(reverse_groups(preon_test::linked({2, 14, 13, -8}), 4)) == vector<int>{-8, 13, 14, 2});
}

void test_random_8() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-12, -6, 14, 8, 17, 11, 7}), 2)) == vector<int>{-6, -12, 8, 14, 11, 17, 7});
}

void test_random_9() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-10, -7, -3, -15, -8, 7, 9, 10}), 3)) == vector<int>{-3, -7, -10, 7, -8, -15, 9, 10});
}

void test_random_10() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-17, -13, -11}), 3)) == vector<int>{-11, -13, -17});
}

void test_random_11() {
    assert(preon_test::values(reverse_groups(preon_test::linked({12, -16, 6, -12, -16}), 4)) == vector<int>{-12, 6, -16, 12, -16});
}

void test_random_12() {
    assert(preon_test::values(reverse_groups(preon_test::linked({1, -19, -14, 14, 2, -10, 11}), 1)) == vector<int>{1, -19, -14, 14, 2, -10, 11});
}

void test_random_13() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-6, -9, 2, -16}), 4)) == vector<int>{-16, 2, -9, -6});
}

void test_random_14() {
    assert(preon_test::values(reverse_groups(preon_test::linked({9, 2}), 2)) == vector<int>{2, 9});
}

void test_random_15() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-5, -3, 16, -17, 14, 17, 11}), 5)) == vector<int>{14, -17, 16, -3, -5, 17, 11});
}

void test_random_16() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-18, 6, -11, -19, -15, 6, 9, 8, -16}), 2)) == vector<int>{6, -18, -19, -11, 6, -15, 8, 9, -16});
}

void test_random_17() {
    assert(preon_test::values(reverse_groups(preon_test::linked({6, -1, -7, 3}), 4)) == vector<int>{3, -7, -1, 6});
}

void test_random_18() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-12, -3}), 1)) == vector<int>{-12, -3});
}

void test_random_19() {
    assert(preon_test::values(reverse_groups(preon_test::linked({15, -2, 18, 6, -7, 9}), 1)) == vector<int>{15, -2, 18, 6, -7, 9});
}

void test_random_20() {
    assert(preon_test::values(reverse_groups(preon_test::linked({5, 4, -4, -2, 5, -2, 16, 13, 17, 0}), 2)) == vector<int>{4, 5, -2, -4, -2, 5, 13, 16, 0, 17});
}

void test_random_21() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-5, 6, -7, 1, -9}), 3)) == vector<int>{-7, 6, -5, 1, -9});
}

void test_random_22() {
    assert(preon_test::values(reverse_groups(preon_test::linked({11, 19, -8, -8, 17, 2, -12}), 4)) == vector<int>{-8, -8, 19, 11, 17, 2, -12});
}

void test_random_23() {
    assert(preon_test::values(reverse_groups(preon_test::linked({-17, -16, -15}), 1)) == vector<int>{-17, -16, -15});
}

void test_random_24() {
    assert(preon_test::values(reverse_groups(preon_test::linked({0, 4, 18, -14}), 1)) == vector<int>{0, 4, 18, -14});
}

void test_random_25() {
    assert(preon_test::values(reverse_groups(preon_test::linked({19, 3, -12, 17}), 3)) == vector<int>{-12, 3, 19, 17});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_left_over, test_nothing_left_over,
                               test_groups_of_one, test_one_group, test_three_groups,
                               test_nodes_move_instead_of_values, test_one_node, test_one_left_over,
                               test_almost_two_groups, test_equal_values, test_many_groups,
                               test_random_1, test_random_2, test_random_3, test_random_4,
                               test_random_5, test_random_6, test_random_7, test_random_8,
                               test_random_9, test_random_10, test_random_11, test_random_12,
                               test_random_13, test_random_14, test_random_15, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
