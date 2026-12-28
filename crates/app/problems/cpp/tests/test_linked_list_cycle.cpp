// Tests for linked_list_cycle.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../linked_list_cycle.cpp"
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

// The last node leads back to the one at this position, or nowhere if it's -1.
ListNode* looped(const vector<int>& items, int back_to) {
    ListNode *head = preon_test::linked(items), *target = nullptr, *node = head;
    for (int i = 0; ; i++, node = node->next) {
        if (i == back_to) target = node;
        if (!node->next) break;
    }
    node->next = target;
    return head;
}

}  // namespace preon_test

void test_example() {
    auto head = preon_test::linked({3, 2, 0, -4});
    head->next->next->next->next = head->next;
    assert(has_cycle(head) == true);
}

void test_no_loop() {
    assert(has_cycle(preon_test::linked({1, 2, 3})) == false);
}

void test_to_itself() {
    auto head = preon_test::linked({1});
    head->next = head;
    assert(has_cycle(head) == true);
}

void test_one_node() {
    assert(has_cycle(preon_test::linked({1})) == false);
}

void test_empty() {
    assert(has_cycle(nullptr) == false);
}

void test_equal_values() {
    assert(has_cycle(preon_test::linked({1, 1, 1, 1})) == false);
}

void test_long_without_a_loop() {
    assert(has_cycle(preon_test::linked(preon_test::range(0, 20000))) == false);
}

void test_two_nodes_in_a_loop() {
    assert(has_cycle(preon_test::looped({1, 2}, 0)) == true);
}

void test_only_the_last_one_loops() {
    assert(has_cycle(preon_test::looped({1, 2, 3, 4}, 3)) == true);
}

void test_long_loop() {
    assert(has_cycle(preon_test::looped(preon_test::range(0, 20000), 10000)) == true);
}

void test_random_1() {
    assert(has_cycle(preon_test::looped({-2, -8, 6, -8, -6, 6}, 0)) == true);
}

void test_random_2() {
    assert(has_cycle(preon_test::looped({0, 8, -7, -9, 6, -2}, 5)) == true);
}

void test_random_3() {
    assert(has_cycle(preon_test::looped({7, 0, 0, -6, -5, -6, 9, 1}, 0)) == true);
}

void test_random_4() {
    assert(has_cycle(preon_test::looped({7, -2, 0}, 2)) == true);
}

void test_random_5() {
    assert(has_cycle(preon_test::looped({7, -2, -3, -4, -7, -6, -9, -2}, 5)) == true);
}

void test_random_6() {
    assert(has_cycle(preon_test::looped({1, 9}, 0)) == true);
}

void test_random_7() {
    assert(has_cycle(preon_test::looped({4, -8, -8, -8, 0, 4}, 2)) == true);
}

void test_random_8() {
    assert(has_cycle(preon_test::looped({7, 4}, 0)) == true);
}

void test_random_9() {
    assert(has_cycle(preon_test::looped({8, -8, 6, -4, 2, 8, 7}, 3)) == true);
}

void test_random_10() {
    assert(has_cycle(preon_test::looped({8, 8, 0, -5, -2, 1}, -1)) == false);
}

void test_random_11() {
    assert(has_cycle(preon_test::looped({8, 7, 4, 6, -3, 6}, -1)) == false);
}

void test_random_12() {
    assert(has_cycle(preon_test::looped({-2, 0, -6, 8}, -1)) == false);
}

void test_random_13() {
    assert(has_cycle(preon_test::looped({-5, 3, -4, 9, 0, -5, -4, -7}, -1)) == false);
}

void test_random_14() {
    assert(has_cycle(preon_test::looped({-9, -7}, 0)) == true);
}

void test_random_15() {
    assert(has_cycle(preon_test::looped({-9, 5, -5}, -1)) == false);
}

void test_random_16() {
    assert(has_cycle(preon_test::looped({-2, -4, -5, 8, 5, -3, -1, -5}, -1)) == false);
}

void test_random_17() {
    assert(has_cycle(preon_test::looped({8, -4, 7, 6, 2, -4}, -1)) == false);
}

void test_random_18() {
    assert(has_cycle(preon_test::looped({0, 8, -1, -3, -3, 4}, -1)) == false);
}

void test_random_19() {
    assert(has_cycle(preon_test::looped({8, -1, 5, -6, 3}, -1)) == false);
}

void test_random_20() {
    assert(has_cycle(preon_test::looped({-2, -7, 1, 7, 4, 8}, -1)) == false);
}

void test_random_21() {
    assert(has_cycle(preon_test::looped({3, -7, -8, -2, -6, 9, 0, 5}, -1)) == false);
}

void test_random_22() {
    assert(has_cycle(preon_test::looped({5, 5, 2, 6, 8, 6}, -1)) == false);
}

void test_random_23() {
    assert(has_cycle(preon_test::looped({-5, 9, -1, 2, -2, -7, 7}, -1)) == false);
}

void test_random_24() {
    assert(has_cycle(preon_test::looped({-9, 7, 4, -3, 3, 2}, 3)) == true);
}

void test_random_25() {
    assert(has_cycle(preon_test::looped({-4, 2}, 0)) == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_no_loop, test_to_itself, test_one_node, test_empty,
                               test_equal_values, test_two_nodes_in_a_loop,
                               test_only_the_last_one_loops, test_random_1, test_random_2,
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
