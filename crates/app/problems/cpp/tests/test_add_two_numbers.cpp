// Tests for add_two_numbers.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../add_two_numbers.cpp"
#include <cassert>

namespace test {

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

}  // namespace test

void test_example() {
    assert(test::values(add(test::linked({2, 4, 3}), test::linked({5, 6, 4}))) == vector<int>{7, 0, 8});
}

void test_zeros() {
    assert(test::values(add(test::linked({0}), test::linked({0}))) == vector<int>{0});
}

void test_one_more_digit() {
    assert(test::values(add(test::linked({5}), test::linked({5}))) == vector<int>{0, 1});
}

void test_carrying_on() {
    assert(test::values(add(test::linked({9, 9, 9, 9, 9, 9, 9}), test::linked({9, 9, 9, 9}))) == vector<int>{8, 9, 9, 9, 0, 0, 0, 1});
}

void test_different_lengths() {
    assert(test::values(add(test::linked({1, 8}), test::linked({0}))) == vector<int>{1, 8});
}

void test_second_is_longer() {
    assert(test::values(add(test::linked({1}), test::linked({9, 9}))) == vector<int>{0, 0, 1});
}

void test_nothing_to_carry() {
    assert(test::values(add(test::linked({1}), test::linked({2, 3}))) == vector<int>{3, 3});
}

void test_carry_runs_through_the_longer_one() {
    assert(test::values(add(test::linked({1}), test::linked({9, 9, 9}))) == vector<int>{0, 0, 0, 1});
}

void test_zeros_inside() {
    assert(test::values(add(test::linked({0, 0, 1}), test::linked({0, 0, 9}))) == vector<int>{0, 0, 0, 1});
}

void test_nine_from_a_carry() {
    assert(test::values(add(test::linked({5, 8}), test::linked({5}))) == vector<int>{0, 9});
}

void test_carry_stops_halfway() {
    assert(test::values(add(test::linked({9, 9, 1}), test::linked({1}))) == vector<int>{0, 0, 2});
}

void test_too_long_for_any_int() {
    assert(test::values(add(test::linked({9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9}), test::linked({1}))) == vector<int>{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1});
}

void test_random_1() {
    assert(test::values(add(test::linked({2, 8, 9, 6, 2}), test::linked({6, 7, 9, 5}))) == vector<int>{8, 5, 9, 2, 3});
}

void test_random_2() {
    assert(test::values(add(test::linked({9, 4, 0, 4, 5}), test::linked({5, 2, 9, 5}))) == vector<int>{4, 7, 9, 9, 5});
}

void test_random_3() {
    assert(test::values(add(test::linked({9, 6, 1, 9, 5, 4}), test::linked({2, 5, 3, 5, 9}))) == vector<int>{1, 2, 5, 4, 5, 5});
}

void test_random_4() {
    assert(test::values(add(test::linked({5, 4}), test::linked({7, 1}))) == vector<int>{2, 6});
}

void test_random_5() {
    assert(test::values(add(test::linked({4, 9, 9, 6}), test::linked({7}))) == vector<int>{1, 0, 0, 7});
}

void test_random_6() {
    assert(test::values(add(test::linked({2, 5, 5, 4}), test::linked({2}))) == vector<int>{4, 5, 5, 4});
}

void test_random_7() {
    assert(test::values(add(test::linked({3, 1, 6}), test::linked({0, 1, 9, 1, 4}))) == vector<int>{3, 2, 5, 2, 4});
}

void test_random_8() {
    assert(test::values(add(test::linked({4}), test::linked({9, 7}))) == vector<int>{3, 8});
}

void test_random_9() {
    assert(test::values(add(test::linked({1, 1, 3, 1, 5}), test::linked({7, 0, 7}))) == vector<int>{8, 1, 0, 2, 5});
}

void test_random_10() {
    assert(test::values(add(test::linked({0}), test::linked({9, 3, 2}))) == vector<int>{9, 3, 2});
}

void test_random_11() {
    assert(test::values(add(test::linked({2, 3}), test::linked({5, 3, 8}))) == vector<int>{7, 6, 8});
}

void test_random_12() {
    assert(test::values(add(test::linked({6}), test::linked({5, 4, 3, 2}))) == vector<int>{1, 5, 3, 2});
}

void test_random_13() {
    assert(test::values(add(test::linked({1, 7, 3}), test::linked({9, 8, 0, 6, 8, 6}))) == vector<int>{0, 6, 4, 6, 8, 6});
}

void test_random_14() {
    assert(test::values(add(test::linked({0, 9, 7, 2, 4}), test::linked({5, 5, 9, 8, 0, 6}))) == vector<int>{5, 4, 7, 1, 5, 6});
}

void test_random_15() {
    assert(test::values(add(test::linked({3, 8, 8, 3, 4}), test::linked({8, 5, 8, 3, 8}))) == vector<int>{1, 4, 7, 7, 2, 1});
}

void test_random_16() {
    assert(test::values(add(test::linked({5, 7}), test::linked({3, 9, 1, 9}))) == vector<int>{8, 6, 2, 9});
}

void test_random_17() {
    assert(test::values(add(test::linked({8}), test::linked({0, 2}))) == vector<int>{8, 2});
}

void test_random_18() {
    assert(test::values(add(test::linked({4, 6, 1, 5, 7}), test::linked({5}))) == vector<int>{9, 6, 1, 5, 7});
}

void test_random_19() {
    assert(test::values(add(test::linked({4}), test::linked({5, 7, 0, 3, 6, 6}))) == vector<int>{9, 7, 0, 3, 6, 6});
}

void test_random_20() {
    assert(test::values(add(test::linked({5, 9, 1, 4, 2, 9}), test::linked({6, 7, 9, 4}))) == vector<int>{1, 7, 1, 9, 2, 9});
}

void test_random_21() {
    assert(test::values(add(test::linked({8}), test::linked({6}))) == vector<int>{4, 1});
}

void test_random_22() {
    assert(test::values(add(test::linked({5, 6, 1, 0, 4, 5}), test::linked({3, 1}))) == vector<int>{8, 7, 1, 0, 4, 5});
}

void test_random_23() {
    assert(test::values(add(test::linked({2, 8, 0, 2, 6, 6}), test::linked({0, 3, 9, 1, 4}))) == vector<int>{2, 1, 0, 4, 0, 7});
}

void test_random_24() {
    assert(test::values(add(test::linked({0, 0, 2, 3, 6, 9}), test::linked({1, 9}))) == vector<int>{1, 9, 2, 3, 6, 9});
}

void test_random_25() {
    assert(test::values(add(test::linked({4, 3, 5}), test::linked({1, 4, 4}))) == vector<int>{5, 7, 9});
}

void test_every_call_starts_fresh() {
    assert(test::values(add(test::linked({0}), test::linked({0}))) == vector<int>{0});
    assert(test::values(add(test::linked({9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9}), test::linked({1}))) == vector<int>{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1});
    assert(test::values(add(test::linked({5}), test::linked({5}))) == vector<int>{0, 1});
    assert(test::values(add(test::linked({9, 9, 9, 9, 9, 9, 9}), test::linked({9, 9, 9, 9}))) == vector<int>{8, 9, 9, 9, 0, 0, 0, 1});
    assert(test::values(add(test::linked({1, 8}), test::linked({0}))) == vector<int>{1, 8});
    assert(test::values(add(test::linked({0}), test::linked({0}))) == vector<int>{0});
    assert(test::values(add(test::linked({9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9}), test::linked({1}))) == vector<int>{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1});
}
