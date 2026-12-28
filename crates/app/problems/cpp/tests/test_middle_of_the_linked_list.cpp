// Tests for middle_of_the_linked_list.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../middle_of_the_linked_list.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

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
    assert(preon_test::values(middle(preon_test::linked({1, 2, 3, 4, 5}))) == vector<int>{3, 4, 5});
}

void test_even_length() {
    assert(preon_test::values(middle(preon_test::linked({1, 2, 3, 4, 5, 6}))) == vector<int>{4, 5, 6});
}

void test_one_node() {
    assert(preon_test::values(middle(preon_test::linked({1}))) == vector<int>{1});
}

void test_two_nodes() {
    assert(preon_test::values(middle(preon_test::linked({1, 2}))) == vector<int>{2});
}

void test_the_node_itself() {
    auto head = preon_test::linked({1, 2, 3});
    assert(middle(head) == head->next);
}

void test_three_nodes() {
    assert(preon_test::values(middle(preon_test::linked({1, 2, 3}))) == vector<int>{2, 3});
}

void test_four_nodes() {
    assert(preon_test::values(middle(preon_test::linked({1, 2, 3, 4}))) == vector<int>{3, 4});
}

void test_equal_values() {
    assert(preon_test::values(middle(preon_test::linked({5, 5, 5, 5, 5}))) == vector<int>{5, 5, 5});
}

void test_many_nodes() {
    assert(preon_test::values(middle(preon_test::linked(preon_test::range(0, 1001)))) == preon_test::range(500, 1001));
}

void test_many_nodes_even() {
    assert(preon_test::values(middle(preon_test::linked(preon_test::range(0, 1000)))) == preon_test::range(500, 1000));
}

void test_random_1() {
    assert(preon_test::values(middle(preon_test::linked({17, -16, -3, 1, 2, -15, 18, 11}))) == vector<int>{2, -15, 18, 11});
}

void test_random_2() {
    assert(preon_test::values(middle(preon_test::linked({4, 7, -18, -2, -16}))) == vector<int>{-18, -2, -16});
}

void test_random_3() {
    assert(preon_test::values(middle(preon_test::linked({-16, -2, -2, 17, 0, -4}))) == vector<int>{17, 0, -4});
}

void test_random_4() {
    assert(preon_test::values(middle(preon_test::linked({-12, -15, 15, 7, 20, 0, 18, -1, 10, -15, -16, 17}))) == vector<int>{18, -1, 10, -15, -16, 17});
}

void test_random_5() {
    assert(preon_test::values(middle(preon_test::linked({-15, 17, 11, -12, 20, 7, 16, 14, 0, 0}))) == vector<int>{7, 16, 14, 0, 0});
}

void test_random_6() {
    assert(preon_test::values(middle(preon_test::linked({0, -17, 10, 3, 13}))) == vector<int>{10, 3, 13});
}

void test_random_7() {
    assert(preon_test::values(middle(preon_test::linked({12, 11, 1, -6, 18, -10, 6, -9, 15, 13}))) == vector<int>{-10, 6, -9, 15, 13});
}

void test_random_8() {
    assert(preon_test::values(middle(preon_test::linked({8, 6}))) == vector<int>{6});
}

void test_random_9() {
    assert(preon_test::values(middle(preon_test::linked({19, -12, -18, 20, -20, -6, -13, -7, -7}))) == vector<int>{-20, -6, -13, -7, -7});
}

void test_random_10() {
    assert(preon_test::values(middle(preon_test::linked({-13, -10, -15, -1, 2, -10}))) == vector<int>{-1, 2, -10});
}

void test_random_11() {
    assert(preon_test::values(middle(preon_test::linked({-15, -4, -15, -7, 3, -18, -18}))) == vector<int>{-7, 3, -18, -18});
}

void test_random_12() {
    assert(preon_test::values(middle(preon_test::linked({10, 18, 9, -8, -6, 11, 10}))) == vector<int>{-8, -6, 11, 10});
}

void test_random_13() {
    assert(preon_test::values(middle(preon_test::linked({6, -19, 4, -5, 7, -4, -11, 20}))) == vector<int>{7, -4, -11, 20});
}

void test_random_14() {
    assert(preon_test::values(middle(preon_test::linked({-10, 17, 12, 4, 20, 0, 7, 8, -12, 8, -12}))) == vector<int>{0, 7, 8, -12, 8, -12});
}

void test_random_15() {
    assert(preon_test::values(middle(preon_test::linked({16, -20, -7, -19, -16, -13, -2}))) == vector<int>{-19, -16, -13, -2});
}

void test_random_16() {
    assert(preon_test::values(middle(preon_test::linked({19, 10, -2, 14, 9, 19}))) == vector<int>{14, 9, 19});
}

void test_random_17() {
    assert(preon_test::values(middle(preon_test::linked({-15, 2, -6, -3, 12, 13, 15}))) == vector<int>{-3, 12, 13, 15});
}

void test_random_18() {
    assert(preon_test::values(middle(preon_test::linked({-3, -9, -9, -18}))) == vector<int>{-9, -18});
}

void test_random_19() {
    assert(preon_test::values(middle(preon_test::linked({-4, -10, 7, 2, 2}))) == vector<int>{7, 2, 2});
}

void test_random_20() {
    assert(preon_test::values(middle(preon_test::linked({-15, -8, -15, 12, -12, -7, -17, -2, 8, 19, -17}))) == vector<int>{-7, -17, -2, 8, 19, -17});
}

void test_random_21() {
    assert(preon_test::values(middle(preon_test::linked({0, 18, 5, -6, 6, 9, 3, -19, -2, 7, -2, 16}))) == vector<int>{3, -19, -2, 7, -2, 16});
}

void test_random_22() {
    assert(preon_test::values(middle(preon_test::linked({-12, -3, -9, 16, 16, 18, -20, 5, -16, -20, 7}))) == vector<int>{18, -20, 5, -16, -20, 7});
}

void test_random_23() {
    assert(preon_test::values(middle(preon_test::linked({5, -19, 18}))) == vector<int>{-19, 18});
}

void test_random_24() {
    assert(preon_test::values(middle(preon_test::linked({-19, 4, 19, 8, -8, 17, -12, -3, -18, 7, 18, -14}))) == vector<int>{-12, -3, -18, 7, 18, -14});
}

void test_random_25() {
    assert(preon_test::values(middle(preon_test::linked({-5, 14, 4, 4, -7, -3, 4, -11}))) == vector<int>{-7, -3, 4, -11});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_even_length, test_one_node, test_two_nodes,
                               test_the_node_itself, test_three_nodes, test_four_nodes,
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
