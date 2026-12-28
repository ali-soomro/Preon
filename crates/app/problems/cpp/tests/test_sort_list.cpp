// Tests for sort_list.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../sort_list.cpp"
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
    assert(preon_test::values(sort_list(preon_test::linked({4, 2, 1, 3}))) == vector<int>{1, 2, 3, 4});
}

void test_negative_numbers() {
    assert(preon_test::values(sort_list(preon_test::linked({-1, 5, 3, 4, 0}))) == vector<int>{-1, 0, 3, 4, 5});
}

void test_equal_numbers() {
    assert(preon_test::values(sort_list(preon_test::linked({2, 1, 2, 1}))) == vector<int>{1, 1, 2, 2});
}

void test_one_node() {
    assert(preon_test::values(sort_list(preon_test::linked({1}))) == vector<int>{1});
}

void test_already_in_order() {
    assert(preon_test::values(sort_list(preon_test::linked({1, 2, 3}))) == vector<int>{1, 2, 3});
}

void test_long_list() {
    for (long long step = 7'919; step < 7'949; step++) {
        vector<int> numbers;
        for (int i = 0; i < 39'989; i++) numbers.push_back(i * step % 39'989);
        assert(preon_test::values(sort_list(preon_test::linked(numbers))) == preon_test::range(0, 39'989));
    }
}

void test_two_nodes() {
    assert(preon_test::values(sort_list(preon_test::linked({2, 1}))) == vector<int>{1, 2});
}

void test_falling() {
    assert(preon_test::values(sort_list(preon_test::linked({5, 4, 3, 2, 1}))) == vector<int>{1, 2, 3, 4, 5});
}

void test_smallest_comes_last() {
    assert(preon_test::values(sort_list(preon_test::linked({2, 3, 4, 1}))) == vector<int>{1, 2, 3, 4});
}

void test_all_equal() {
    assert(preon_test::values(sort_list(preon_test::linked({7, 7, 7}))) == vector<int>{7, 7, 7});
}

void test_biggest_and_smallest_numbers() {
    assert(preon_test::values(sort_list(preon_test::linked({2147483647, 0, INT_MIN}))) == vector<int>{INT_MIN, 0, 2147483647});
}

void test_random_1() {
    assert(preon_test::values(sort_list(preon_test::linked({15, -6, -1, 6, -16}))) == vector<int>{-16, -6, -1, 6, 15});
}

void test_random_2() {
    assert(preon_test::values(sort_list(preon_test::linked({-15, -11, -20}))) == vector<int>{-20, -15, -11});
}

void test_random_3() {
    assert(preon_test::values(sort_list(preon_test::linked({-9, 10, -10, 8, 0, -8}))) == vector<int>{-10, -9, -8, 0, 8, 10});
}

void test_random_4() {
    assert(preon_test::values(sort_list(preon_test::linked({-3, 17, 3, 20}))) == vector<int>{-3, 3, 17, 20});
}

void test_random_5() {
    assert(preon_test::values(sort_list(preon_test::linked({-10, 19, -14, -12, -19, -17, 11}))) == vector<int>{-19, -17, -14, -12, -10, 11, 19});
}

void test_random_6() {
    assert(preon_test::values(sort_list(preon_test::linked({-13, -3, 18, 5, -14, -19, -18, 5}))) == vector<int>{-19, -18, -14, -13, -3, 5, 5, 18});
}

void test_random_7() {
    assert(preon_test::values(sort_list(preon_test::linked({5, 5, -19, 18, -10, 17, -3, -3}))) == vector<int>{-19, -10, -3, -3, 5, 5, 17, 18});
}

void test_random_8() {
    assert(preon_test::values(sort_list(preon_test::linked({13, 8, 5, 12, -20, 5}))) == vector<int>{-20, 5, 5, 8, 12, 13});
}

void test_random_9() {
    assert(preon_test::values(sort_list(preon_test::linked({15, 11, 15, -3, 0, 2, 19, 18, 0}))) == vector<int>{-3, 0, 0, 2, 11, 15, 15, 18, 19});
}

void test_random_10() {
    assert(preon_test::values(sort_list(preon_test::linked({-3, 12, -9, 14, -5, 5, -5}))) == vector<int>{-9, -5, -5, -3, 5, 12, 14});
}

void test_random_11() {
    assert(preon_test::values(sort_list(preon_test::linked({20, -7, -19, -18, 18, 1, 1, 2, -16, 19}))) == vector<int>{-19, -18, -16, -7, 1, 1, 2, 18, 19, 20});
}

void test_random_12() {
    assert(preon_test::values(sort_list(preon_test::linked({9, 3}))) == vector<int>{3, 9});
}

void test_random_13() {
    assert(preon_test::values(sort_list(preon_test::linked({15, -17, -14, 4, 14, -8, 5, -19, 17}))) == vector<int>{-19, -17, -14, -8, 4, 5, 14, 15, 17});
}

void test_random_14() {
    assert(preon_test::values(sort_list(preon_test::linked({-20, 15, -14, -8, -18, -11}))) == vector<int>{-20, -18, -14, -11, -8, 15});
}

void test_random_15() {
    assert(preon_test::values(sort_list(preon_test::linked({-3, -2}))) == vector<int>{-3, -2});
}

void test_random_16() {
    assert(preon_test::values(sort_list(preon_test::linked({17, -18}))) == vector<int>{-18, 17});
}

void test_random_17() {
    assert(preon_test::values(sort_list(preon_test::linked({20, -5}))) == vector<int>{-5, 20});
}

void test_random_18() {
    assert(preon_test::values(sort_list(preon_test::linked({-17, 10, 15, 14}))) == vector<int>{-17, 10, 14, 15});
}

void test_random_19() {
    assert(preon_test::values(sort_list(preon_test::linked({12, 9}))) == vector<int>{9, 12});
}

void test_random_20() {
    assert(preon_test::values(sort_list(preon_test::linked({1, 0, 19}))) == vector<int>{0, 1, 19});
}

void test_random_21() {
    assert(preon_test::values(sort_list(preon_test::linked({16, -19, 12, 18, -13, -16, 2, 13, -1, 9}))) == vector<int>{-19, -16, -13, -1, 2, 9, 12, 13, 16, 18});
}

void test_random_22() {
    assert(preon_test::values(sort_list(preon_test::linked({20, -3, 0, 8, -19, -2, 12, 6}))) == vector<int>{-19, -3, -2, 0, 6, 8, 12, 20});
}

void test_random_23() {
    assert(preon_test::values(sort_list(preon_test::linked({-17, -18, 7, 6, -10, 8, 18, -11, -12, 20, -11}))) == vector<int>{-18, -17, -12, -11, -11, -10, 6, 7, 8, 18, 20});
}

void test_random_24() {
    assert(preon_test::values(sort_list(preon_test::linked({-13, 17, 16, 12, -19, -9, -2, 15, 11, 4}))) == vector<int>{-19, -13, -9, -2, 4, 11, 12, 15, 16, 17});
}

void test_random_25() {
    assert(preon_test::values(sort_list(preon_test::linked({-9, 12, 4, -11, -11, -2, 9, 1, 14, 9}))) == vector<int>{-11, -11, -9, -2, 1, 4, 9, 9, 12, 14});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_negative_numbers, test_equal_numbers, test_one_node,
                               test_already_in_order, test_two_nodes, test_falling,
                               test_smallest_comes_last, test_all_equal,
                               test_biggest_and_smallest_numbers, test_random_1, test_random_2,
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
