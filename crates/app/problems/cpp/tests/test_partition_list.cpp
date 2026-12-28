// Tests for partition_list.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../partition_list.cpp"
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
    assert(preon_test::values(partition(preon_test::linked({1, 4, 3, 2, 5, 2}), 3)) == vector<int>{1, 2, 2, 4, 3, 5});
}

void test_two_nodes() {
    assert(preon_test::values(partition(preon_test::linked({2, 1}), 2)) == vector<int>{1, 2});
}

void test_equal_isnt_smaller() {
    assert(preon_test::values(partition(preon_test::linked({3, 1, 3}), 3)) == vector<int>{1, 3, 3});
}

void test_order_is_kept() {
    assert(preon_test::values(partition(preon_test::linked({5, 1, 4, 0}), 3)) == vector<int>{1, 0, 5, 4});
}

void test_all_smaller() {
    assert(preon_test::values(partition(preon_test::linked({2, 1}), 9)) == vector<int>{2, 1});
}

void test_none_smaller() {
    assert(preon_test::values(partition(preon_test::linked({6, 5}), 1)) == vector<int>{6, 5});
}

void test_one_node() {
    assert(preon_test::values(partition(preon_test::linked({1}), 0)) == vector<int>{1});
}

void test_already_in_place() {
    assert(preon_test::values(partition(preon_test::linked({1, 2, 5, 4}), 3)) == vector<int>{1, 2, 5, 4});
}

void test_last_one_is_smaller() {
    assert(preon_test::values(partition(preon_test::linked({5, 6, 7, 1}), 3)) == vector<int>{1, 5, 6, 7});
}

void test_all_equal_to_x() {
    assert(preon_test::values(partition(preon_test::linked({3, 3}), 3)) == vector<int>{3, 3});
}

void test_negative_x() {
    assert(preon_test::values(partition(preon_test::linked({0, -5, -2, -3}), -2)) == vector<int>{-5, -3, 0, -2});
}

void test_random_1() {
    assert(preon_test::values(partition(preon_test::linked({1, -7, -9, 9, -5, -6, 6}), 7)) == vector<int>{1, -7, -9, -5, -6, 6, 9});
}

void test_random_2() {
    assert(preon_test::values(partition(preon_test::linked({4, 9, 4, -2, 9, 9, 2, 6, 3}), -1)) == vector<int>{-2, 4, 9, 4, 9, 9, 2, 6, 3});
}

void test_random_3() {
    assert(preon_test::values(partition(preon_test::linked({-9, -7, -1, -1, 2, -1, 2, -1, 8}), -5)) == vector<int>{-9, -7, -1, -1, 2, -1, 2, -1, 8});
}

void test_random_4() {
    assert(preon_test::values(partition(preon_test::linked({-4, -1, 4, -9, 4, -3, -9, 3}), -4)) == vector<int>{-9, -9, -4, -1, 4, 4, -3, 3});
}

void test_random_5() {
    assert(preon_test::values(partition(preon_test::linked({3, 0, -4, 4, 5}), -5)) == vector<int>{3, 0, -4, 4, 5});
}

void test_random_6() {
    assert(preon_test::values(partition(preon_test::linked({3, -6, -5, 9}), 3)) == vector<int>{-6, -5, 3, 9});
}

void test_random_7() {
    assert(preon_test::values(partition(preon_test::linked({0, 1, 9, 6, -2, 6, -9, 4}), 0)) == vector<int>{-2, -9, 0, 1, 9, 6, 6, 4});
}

void test_random_8() {
    assert(preon_test::values(partition(preon_test::linked({1, -5, 2, 4, 2, -5, 9}), -3)) == vector<int>{-5, -5, 1, 2, 4, 2, 9});
}

void test_random_9() {
    assert(preon_test::values(partition(preon_test::linked({9, 1, -3, 0, -5, 6, -6, 5, 7}), 4)) == vector<int>{1, -3, 0, -5, -6, 9, 6, 5, 7});
}

void test_random_10() {
    assert(preon_test::values(partition(preon_test::linked({4, 5, 2}), -3)) == vector<int>{4, 5, 2});
}

void test_random_11() {
    assert(preon_test::values(partition(preon_test::linked({-4, -4, -4, -6, 6, -1, 2}), -1)) == vector<int>{-4, -4, -4, -6, 6, -1, 2});
}

void test_random_12() {
    assert(preon_test::values(partition(preon_test::linked({-6, 4, 2, 9, -2, 0, 7, -9, 9}), 7)) == vector<int>{-6, 4, 2, -2, 0, -9, 9, 7, 9});
}

void test_random_13() {
    assert(preon_test::values(partition(preon_test::linked({-7, 7, -7, 7}), 7)) == vector<int>{-7, -7, 7, 7});
}

void test_random_14() {
    assert(preon_test::values(partition(preon_test::linked({8, -2}), -6)) == vector<int>{8, -2});
}

void test_random_15() {
    assert(preon_test::values(partition(preon_test::linked({5, -9, 1}), 4)) == vector<int>{-9, 1, 5});
}

void test_random_16() {
    assert(preon_test::values(partition(preon_test::linked({0, 2, -6, -9}), 5)) == vector<int>{0, 2, -6, -9});
}

void test_random_17() {
    assert(preon_test::values(partition(preon_test::linked({6, 0, -3}), 4)) == vector<int>{0, -3, 6});
}

void test_random_18() {
    assert(preon_test::values(partition(preon_test::linked({-3, -9, 1, -8, 8}), 1)) == vector<int>{-3, -9, -8, 1, 8});
}

void test_random_19() {
    assert(preon_test::values(partition(preon_test::linked({1, -8, 8, 1}), 4)) == vector<int>{1, -8, 1, 8});
}

void test_random_20() {
    assert(preon_test::values(partition(preon_test::linked({-4, 6, 2}), 0)) == vector<int>{-4, 6, 2});
}

void test_random_21() {
    assert(preon_test::values(partition(preon_test::linked({-6, 6, 3, 5, 4, 8, 1, 4}), 4)) == vector<int>{-6, 3, 1, 6, 5, 4, 8, 4});
}

void test_random_22() {
    assert(preon_test::values(partition(preon_test::linked({-8, 8, -2}), 4)) == vector<int>{-8, -2, 8});
}

void test_random_23() {
    assert(preon_test::values(partition(preon_test::linked({-7, -1, 8, 3, 7, 6, -6}), -4)) == vector<int>{-7, -6, -1, 8, 3, 7, 6});
}

void test_random_24() {
    assert(preon_test::values(partition(preon_test::linked({4, -5, 4, -3, 0, 4, 6, -1, 2}), -5)) == vector<int>{4, -5, 4, -3, 0, 4, 6, -1, 2});
}

void test_random_25() {
    assert(preon_test::values(partition(preon_test::linked({9, 0, 6, -4, 9}), -5)) == vector<int>{9, 0, 6, -4, 9});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_nodes, test_equal_isnt_smaller,
                               test_order_is_kept, test_all_smaller, test_none_smaller, test_one_node,
                               test_already_in_place, test_last_one_is_smaller, test_all_equal_to_x,
                               test_negative_x, test_random_1, test_random_2, test_random_3,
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
