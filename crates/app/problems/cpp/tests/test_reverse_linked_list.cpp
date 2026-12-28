// Tests for reverse_linked_list.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../reverse_linked_list.cpp"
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
    assert(preon_test::values(reverse(preon_test::linked({1, 2, 3, 4, 5}))) == vector<int>{5, 4, 3, 2, 1});
}

void test_two_nodes() {
    assert(preon_test::values(reverse(preon_test::linked({1, 2}))) == vector<int>{2, 1});
}

void test_one_node() {
    assert(preon_test::values(reverse(preon_test::linked({7}))) == vector<int>{7});
}

void test_longer() {
    assert(preon_test::values(reverse(preon_test::linked(preon_test::range(0, 500)))) == preon_test::range(499, -1, -1));
}

void test_empty_or_not() {
    assert(preon_test::values(reverse(preon_test::linked({1, 2}))) == vector<int>{2, 1});
    assert(reverse(nullptr) == nullptr);
}

void test_equal_values() {
    assert(preon_test::values(reverse(preon_test::linked({1, 1, 2}))) == vector<int>{2, 1, 1});
}

void test_same_in_both_directions() {
    assert(preon_test::values(reverse(preon_test::linked({1, 2, 1}))) == vector<int>{1, 2, 1});
}

void test_three_nodes() {
    assert(preon_test::values(reverse(preon_test::linked({0, 1, 2}))) == vector<int>{2, 1, 0});
}

void test_random_1() {
    assert(preon_test::values(reverse(preon_test::linked({-4, 5, -13, -2}))) == vector<int>{-2, -13, 5, -4});
}

void test_random_2() {
    assert(preon_test::values(reverse(preon_test::linked({12, -3, -11, -5}))) == vector<int>{-5, -11, -3, 12});
}

void test_random_3() {
    assert(preon_test::values(reverse(preon_test::linked({15, 11, 7, -20, -1, -16, 11, 5}))) == vector<int>{5, 11, -16, -1, -20, 7, 11, 15});
}

void test_random_4() {
    assert(preon_test::values(reverse(preon_test::linked({5, 17, 19, 8, 13, -2}))) == vector<int>{-2, 13, 8, 19, 17, 5});
}

void test_random_5() {
    assert(preon_test::values(reverse(preon_test::linked({3, -10, -10, 17, -20, 1}))) == vector<int>{1, -20, 17, -10, -10, 3});
}

void test_random_6() {
    assert(preon_test::values(reverse(preon_test::linked({1, -20, 12, 13, -6}))) == vector<int>{-6, 13, 12, -20, 1});
}

void test_random_7() {
    assert(preon_test::values(reverse(preon_test::linked({-10, -16, -8, -7, -19, -9, -5, -2}))) == vector<int>{-2, -5, -9, -19, -7, -8, -16, -10});
}

void test_random_8() {
    assert(preon_test::values(reverse(preon_test::linked({-3, 7, -14, -3, 17}))) == vector<int>{17, -3, -14, 7, -3});
}

void test_random_9() {
    assert(preon_test::values(reverse(preon_test::linked({20, 10}))) == vector<int>{10, 20});
}

void test_random_10() {
    assert(preon_test::values(reverse(preon_test::linked({6, 7, 17, -16, 14, 9, 15}))) == vector<int>{15, 9, 14, -16, 17, 7, 6});
}

void test_random_11() {
    assert(preon_test::values(reverse(preon_test::linked({-15, 14, 1, 5}))) == vector<int>{5, 1, 14, -15});
}

void test_random_12() {
    assert(preon_test::values(reverse(preon_test::linked({10, -5, 16, 15, 7, 3}))) == vector<int>{3, 7, 15, 16, -5, 10});
}

void test_random_13() {
    assert(preon_test::values(reverse(preon_test::linked({16, 9, 5, -1, 18}))) == vector<int>{18, -1, 5, 9, 16});
}

void test_random_14() {
    assert(preon_test::values(reverse(preon_test::linked({-14, 18, 15}))) == vector<int>{15, 18, -14});
}

void test_random_15() {
    assert(preon_test::values(reverse(preon_test::linked({-7, 11, 20, 4, 5, -7}))) == vector<int>{-7, 5, 4, 20, 11, -7});
}

void test_random_16() {
    assert(preon_test::values(reverse(preon_test::linked({-4, -4, 5, 5, -2, 6, -17}))) == vector<int>{-17, 6, -2, 5, 5, -4, -4});
}

void test_random_17() {
    assert(preon_test::values(reverse(preon_test::linked({12, -15, 12, 11, 17, -1, 18}))) == vector<int>{18, -1, 17, 11, 12, -15, 12});
}

void test_random_18() {
    assert(preon_test::values(reverse(preon_test::linked({-1, 9, 4, 15, 0}))) == vector<int>{0, 15, 4, 9, -1});
}

void test_random_19() {
    assert(preon_test::values(reverse(preon_test::linked({-17, -3, 15}))) == vector<int>{15, -3, -17});
}

void test_random_20() {
    assert(preon_test::values(reverse(preon_test::linked({-6, 14, -19, -10}))) == vector<int>{-10, -19, 14, -6});
}

void test_random_21() {
    assert(preon_test::values(reverse(preon_test::linked({6, -19, -11, -20, 10}))) == vector<int>{10, -20, -11, -19, 6});
}

void test_random_22() {
    assert(preon_test::values(reverse(preon_test::linked({-17, 11, 18, -4, 0}))) == vector<int>{0, -4, 18, 11, -17});
}

void test_random_23() {
    assert(preon_test::values(reverse(preon_test::linked({-12, -13, -3, -2, -18, -5, -8, 5, 11}))) == vector<int>{11, 5, -8, -5, -18, -2, -3, -13, -12});
}

void test_random_24() {
    assert(preon_test::values(reverse(preon_test::linked({6, 18, 8, -12, 10, 18, -10, -20}))) == vector<int>{-20, -10, 18, 10, -12, 8, 18, 6});
}

void test_random_25() {
    assert(preon_test::values(reverse(preon_test::linked({-18, 0, -4, 12}))) == vector<int>{12, -4, 0, -18});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_nodes, test_one_node, test_empty_or_not,
                               test_equal_values, test_same_in_both_directions, test_three_nodes,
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
