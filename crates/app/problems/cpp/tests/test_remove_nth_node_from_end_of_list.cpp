// Tests for remove_nth_node_from_end_of_list.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../remove_nth_node_from_end_of_list.cpp"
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
    assert(preon_test::values(remove_from_end(preon_test::linked({1, 2, 3, 4, 5}), 2)) == vector<int>{1, 2, 3, 5});
}

void test_the_first() {
    assert(preon_test::values(remove_from_end(preon_test::linked({1, 2}), 2)) == vector<int>{2});
}

void test_the_last() {
    assert(preon_test::values(remove_from_end(preon_test::linked({1, 2}), 1)) == vector<int>{1});
}

void test_the_middle() {
    assert(preon_test::values(remove_from_end(preon_test::linked({1, 2, 3}), 2)) == vector<int>{1, 3});
}

void test_until_nothing_is_left() {
    auto head = remove_from_end(preon_test::linked({1, 2}), 1);
    assert(preon_test::values(head) == vector<int>{1});
    assert(remove_from_end(head, 1) == nullptr);
}

void test_the_first_of_many() {
    assert(preon_test::values(remove_from_end(preon_test::linked({1, 2, 3, 4, 5}), 5)) == vector<int>{2, 3, 4, 5});
}

void test_the_last_of_many() {
    assert(preon_test::values(remove_from_end(preon_test::linked({1, 2, 3, 4, 5}), 1)) == vector<int>{1, 2, 3, 4});
}

void test_second_of_many() {
    assert(preon_test::values(remove_from_end(preon_test::linked({1, 2, 3, 4, 5}), 4)) == vector<int>{1, 3, 4, 5});
}

void test_equal_values() {
    assert(preon_test::values(remove_from_end(preon_test::linked({7, 7, 8, 7}), 2)) == vector<int>{7, 7, 7});
}

void test_random_1() {
    assert(preon_test::values(remove_from_end(preon_test::linked({5, 16}), 2)) == vector<int>{16});
}

void test_random_2() {
    assert(preon_test::values(remove_from_end(preon_test::linked({1, -8, 15, -1, -11, 16, -19, -3}), 6)) == vector<int>{1, -8, -1, -11, 16, -19, -3});
}

void test_random_3() {
    assert(preon_test::values(remove_from_end(preon_test::linked({15, 1, 18, -17, 9, 6, 19}), 6)) == vector<int>{15, 18, -17, 9, 6, 19});
}

void test_random_4() {
    assert(preon_test::values(remove_from_end(preon_test::linked({12, -3}), 1)) == vector<int>{12});
}

void test_random_5() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-6, -19, 15, 18, 10, -7, 6}), 2)) == vector<int>{-6, -19, 15, 18, 10, 6});
}

void test_random_6() {
    assert(preon_test::values(remove_from_end(preon_test::linked({20, 10, 17, -9, 6, 12, 10, -6, -9}), 5)) == vector<int>{20, 10, 17, -9, 12, 10, -6, -9});
}

void test_random_7() {
    assert(preon_test::values(remove_from_end(preon_test::linked({12, 3, 17, 2}), 3)) == vector<int>{12, 17, 2});
}

void test_random_8() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-3, 4, 19, -4, 2}), 1)) == vector<int>{-3, 4, 19, -4});
}

void test_random_9() {
    assert(preon_test::values(remove_from_end(preon_test::linked({18, 20, -15}), 1)) == vector<int>{18, 20});
}

void test_random_10() {
    assert(preon_test::values(remove_from_end(preon_test::linked({10, 13, -10, 17}), 4)) == vector<int>{13, -10, 17});
}

void test_random_11() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-8, 15, -12, -19, 14, 14, -15}), 6)) == vector<int>{-8, -12, -19, 14, 14, -15});
}

void test_random_12() {
    assert(preon_test::values(remove_from_end(preon_test::linked({19, 0, 3, -6, -2, 14, -19, -20, 11}), 3)) == vector<int>{19, 0, 3, -6, -2, 14, -20, 11});
}

void test_random_13() {
    assert(preon_test::values(remove_from_end(preon_test::linked({9, 6, -13, 20}), 4)) == vector<int>{6, -13, 20});
}

void test_random_14() {
    assert(preon_test::values(remove_from_end(preon_test::linked({5, -2, 1, -11, -10}), 4)) == vector<int>{5, 1, -11, -10});
}

void test_random_15() {
    assert(preon_test::values(remove_from_end(preon_test::linked({10, -9, 19, 16, -15, 10, -19, 11, 3}), 2)) == vector<int>{10, -9, 19, 16, -15, 10, -19, 3});
}

void test_random_16() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-3, 8, -20}), 2)) == vector<int>{-3, -20});
}

void test_random_17() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-1, 4, -12, -6, -4, -6, 18}), 4)) == vector<int>{-1, 4, -12, -4, -6, 18});
}

void test_random_18() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-14, 0}), 1)) == vector<int>{-14});
}

void test_random_19() {
    assert(preon_test::values(remove_from_end(preon_test::linked({13, 1, -19, 19, 13}), 2)) == vector<int>{13, 1, -19, 13});
}

void test_random_20() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-4, -14}), 2)) == vector<int>{-14});
}

void test_random_21() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-20, -15, 4, -13, 13}), 3)) == vector<int>{-20, -15, -13, 13});
}

void test_random_22() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-12, 19, 16, -5, 7, -15, -5}), 5)) == vector<int>{-12, 19, -5, 7, -15, -5});
}

void test_random_23() {
    assert(preon_test::values(remove_from_end(preon_test::linked({-18, 19, -8, -8, 11, -12, 20, -4}), 7)) == vector<int>{-18, -8, -8, 11, -12, 20, -4});
}

void test_random_24() {
    assert(preon_test::values(remove_from_end(preon_test::linked({4, 9, -19, -2, -13}), 2)) == vector<int>{4, 9, -19, -13});
}

void test_random_25() {
    assert(preon_test::values(remove_from_end(preon_test::linked({20, 17, 1, 3, 8, 4, -1, -3}), 8)) == vector<int>{17, 1, 3, 8, 4, -1, -3});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_the_first, test_the_last, test_the_middle,
                               test_until_nothing_is_left, test_the_first_of_many,
                               test_the_last_of_many, test_second_of_many, test_equal_values,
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
