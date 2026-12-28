// Tests for rotate_list.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../rotate_list.cpp"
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
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2, 3, 4, 5}), 2)) == vector<int>{4, 5, 1, 2, 3});
}

void test_more_than_the_length() {
    assert(preon_test::values(rotate_list(preon_test::linked({0, 1, 2}), 4)) == vector<int>{2, 0, 1});
}

void test_not_at_all() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2, 3}), 0)) == vector<int>{1, 2, 3});
}

void test_full_circle() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2}), 2)) == vector<int>{1, 2});
}

void test_one_node() {
    assert(preon_test::values(rotate_list(preon_test::linked({1}), 99)) == vector<int>{1});
}

void test_very_far() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2, 3}), 2000000000)) == vector<int>{2, 3, 1});
}

void test_empty_or_not() {
    assert(rotate_list(nullptr, 3) == nullptr);
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2}), 1)) == vector<int>{2, 1});
}

void test_all_but_one() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2, 3, 4}), 3)) == vector<int>{2, 3, 4, 1});
}

void test_several_full_circles() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2, 3}), 9)) == vector<int>{1, 2, 3});
}

void test_one_more_than_the_length() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2, 3}), 4)) == vector<int>{3, 1, 2});
}

void test_biggest_possible_number() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 2}), 2147483647)) == vector<int>{2, 1});
}

void test_equal_values() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 1, 2}), 1)) == vector<int>{2, 1, 1});
}

void test_random_1() {
    assert(preon_test::values(rotate_list(preon_test::linked({16, -18, -6, -3}), 16)) == vector<int>{16, -18, -6, -3});
}

void test_random_2() {
    assert(preon_test::values(rotate_list(preon_test::linked({-2, 19, 4, 19, -9}), 9)) == vector<int>{19, 4, 19, -9, -2});
}

void test_random_3() {
    assert(preon_test::values(rotate_list(preon_test::linked({16, -12, 7, -1}), 24)) == vector<int>{16, -12, 7, -1});
}

void test_random_4() {
    assert(preon_test::values(rotate_list(preon_test::linked({18, 5}), 11)) == vector<int>{5, 18});
}

void test_random_5() {
    assert(preon_test::values(rotate_list(preon_test::linked({-6, 6, -3, -13}), 16)) == vector<int>{-6, 6, -3, -13});
}

void test_random_6() {
    assert(preon_test::values(rotate_list(preon_test::linked({14, 9, -19, -3, -10}), 10)) == vector<int>{14, 9, -19, -3, -10});
}

void test_random_7() {
    assert(preon_test::values(rotate_list(preon_test::linked({0, 18, -2, -12, -6, 14, 16}), 24)) == vector<int>{-6, 14, 16, 0, 18, -2, -12});
}

void test_random_8() {
    assert(preon_test::values(rotate_list(preon_test::linked({-2, -9, -1, 1, -10, 8, 8, 5}), 18)) == vector<int>{8, 5, -2, -9, -1, 1, -10, 8});
}

void test_random_9() {
    assert(preon_test::values(rotate_list(preon_test::linked({1, 9, 12, 7, -20, -2, -1}), 9)) == vector<int>{-2, -1, 1, 9, 12, 7, -20});
}

void test_random_10() {
    assert(preon_test::values(rotate_list(preon_test::linked({-13, -1, -19, 12}), 19)) == vector<int>{-1, -19, 12, -13});
}

void test_random_11() {
    assert(preon_test::values(rotate_list(preon_test::linked({-4, 13}), 4)) == vector<int>{-4, 13});
}

void test_random_12() {
    assert(preon_test::values(rotate_list(preon_test::linked({20, -4, 11, 13, -5}), 18)) == vector<int>{11, 13, -5, 20, -4});
}

void test_random_13() {
    assert(preon_test::values(rotate_list(preon_test::linked({11, 4, 16, -13, 8, 10, -3, -10}), 14)) == vector<int>{16, -13, 8, 10, -3, -10, 11, 4});
}

void test_random_14() {
    assert(preon_test::values(rotate_list(preon_test::linked({-7, 19, -3}), 4)) == vector<int>{-3, -7, 19});
}

void test_random_15() {
    assert(preon_test::values(rotate_list(preon_test::linked({12, 19, 3, 8, 7, 11}), 23)) == vector<int>{19, 3, 8, 7, 11, 12});
}

void test_random_16() {
    assert(preon_test::values(rotate_list(preon_test::linked({5, -19}), 16)) == vector<int>{5, -19});
}

void test_random_17() {
    assert(preon_test::values(rotate_list(preon_test::linked({-10, 10, 15, -15}), 4)) == vector<int>{-10, 10, 15, -15});
}

void test_random_18() {
    assert(preon_test::values(rotate_list(preon_test::linked({-13, -17, 11}), 16)) == vector<int>{11, -13, -17});
}

void test_random_19() {
    assert(preon_test::values(rotate_list(preon_test::linked({11, 8, -12, -4}), 20)) == vector<int>{11, 8, -12, -4});
}

void test_random_20() {
    assert(preon_test::values(rotate_list(preon_test::linked({-12, 8, -7, -10}), 7)) == vector<int>{8, -7, -10, -12});
}

void test_random_21() {
    assert(preon_test::values(rotate_list(preon_test::linked({-7, 17, -14, 16, 5}), 15)) == vector<int>{-7, 17, -14, 16, 5});
}

void test_random_22() {
    assert(preon_test::values(rotate_list(preon_test::linked({-12, 1, -18, 7, 11}), 25)) == vector<int>{-12, 1, -18, 7, 11});
}

void test_random_23() {
    assert(preon_test::values(rotate_list(preon_test::linked({0, -19, 7, 1, -10}), 10)) == vector<int>{0, -19, 7, 1, -10});
}

void test_random_24() {
    assert(preon_test::values(rotate_list(preon_test::linked({7, 3, 4}), 2)) == vector<int>{3, 4, 7});
}

void test_random_25() {
    assert(preon_test::values(rotate_list(preon_test::linked({3, -11, 15, 14, -12, 12, -5}), 20)) == vector<int>{-11, 15, 14, -12, 12, -5, 3});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_more_than_the_length, test_not_at_all,
                               test_full_circle, test_one_node, test_empty_or_not, test_all_but_one,
                               test_several_full_circles, test_one_more_than_the_length,
                               test_biggest_possible_number, test_equal_values, test_random_1,
                               test_random_2, test_random_3, test_random_4, test_random_5,
                               test_random_6, test_random_7, test_random_8, test_random_9,
                               test_random_10, test_random_11, test_random_12, test_random_13,
                               test_random_14, test_random_15, test_random_16, test_random_17,
                               test_random_18, test_random_19, test_random_20, test_random_21,
                               test_random_22, test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
