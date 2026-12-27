// Tests for merge_two_sorted_lists.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../merge_two_sorted_lists.cpp"
#include <cassert>

namespace test {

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

}  // namespace test

void test_example() {
    assert(test::values(merge(test::linked({1, 2, 4}), test::linked({1, 3, 4}))) == vector<int>{1, 1, 2, 3, 4, 4});
}

void test_one_is_empty() {
    assert(test::values(merge(nullptr, test::linked({0}))) == vector<int>{0});
}

void test_all_smaller() {
    assert(test::values(merge(test::linked({5, 6}), test::linked({1, 2}))) == vector<int>{1, 2, 5, 6});
}

void test_negative_numbers() {
    assert(test::values(merge(test::linked({-9, 3}), test::linked({-5, 7, 8}))) == vector<int>{-9, -5, 3, 7, 8});
}

void test_different_lengths() {
    assert(test::values(merge(test::linked({2}), test::linked({1, 3, 5, 7}))) == vector<int>{1, 2, 3, 5, 7});
}

void test_second_is_empty() {
    assert(test::values(merge(test::linked({0}), nullptr)) == vector<int>{0});
}

void test_both_empty_or_not() {
    assert(test::values(merge(test::linked({1}), test::linked({2}))) == vector<int>{1, 2});
    assert(merge(nullptr, nullptr) == nullptr);
}

void test_all_equal() {
    assert(test::values(merge(test::linked({2, 2}), test::linked({2, 2, 2}))) == vector<int>{2, 2, 2, 2, 2});
}

void test_taking_turns() {
    assert(test::values(merge(test::linked({1, 3, 5}), test::linked({2, 4, 6}))) == vector<int>{1, 2, 3, 4, 5, 6});
}

void test_all_bigger() {
    assert(test::values(merge(test::linked({1, 2}), test::linked({5, 6}))) == vector<int>{1, 2, 5, 6});
}

void test_longer() {
    assert(test::values(merge(test::linked(test::range(0, 400, 2)), test::linked(test::range(1, 400, 2)))) == test::range(0, 400));
}

void test_random_1() {
    assert(test::values(merge(nullptr, test::linked({-15, 10}))) == vector<int>{-15, 10});
}

void test_random_2() {
    assert(test::values(merge(test::linked({-17, -9, -5, 4}), test::linked({-9, 4, 15}))) == vector<int>{-17, -9, -9, -5, 4, 4, 15});
}

void test_random_3() {
    assert(test::values(merge(nullptr, test::linked({-19, -10, 2, 17}))) == vector<int>{-19, -10, 2, 17});
}

void test_random_4() {
    assert(test::values(merge(test::linked({-8, -2, 7, 15, 17, 18}), nullptr)) == vector<int>{-8, -2, 7, 15, 17, 18});
}

void test_random_5() {
    assert(test::values(merge(test::linked({-12, -3}), test::linked({-15, -10, 0, 4, 12, 16}))) == vector<int>{-15, -12, -10, -3, 0, 4, 12, 16});
}

void test_random_6() {
    assert(test::values(merge(test::linked({-8}), nullptr)) == vector<int>{-8});
}

void test_random_7() {
    assert(test::values(merge(nullptr, test::linked({-19, 11, 20}))) == vector<int>{-19, 11, 20});
}

void test_random_8() {
    assert(test::values(merge(test::linked({-15}), nullptr)) == vector<int>{-15});
}

void test_random_9() {
    assert(test::values(merge(test::linked({-18}), test::linked({-11, -5, -3}))) == vector<int>{-18, -11, -5, -3});
}

void test_random_10() {
    assert(test::values(merge(test::linked({-13, 8, 10}), test::linked({-17, -5, -4, -2}))) == vector<int>{-17, -13, -5, -4, -2, 8, 10});
}

void test_random_11() {
    assert(test::values(merge(test::linked({-6, -2, 5}), test::linked({0}))) == vector<int>{-6, -2, 0, 5});
}

void test_random_12() {
    assert(test::values(merge(test::linked({-19, 4}), test::linked({-7, 12}))) == vector<int>{-19, -7, 4, 12});
}

void test_random_13() {
    assert(test::values(merge(test::linked({-15, -3, -2, 0, 8}), test::linked({-10}))) == vector<int>{-15, -10, -3, -2, 0, 8});
}

void test_random_14() {
    assert(test::values(merge(test::linked({-10, 0, 15, 16, 20}), test::linked({-17, -15, -10, 14, 15}))) == vector<int>{-17, -15, -10, -10, 0, 14, 15, 15, 16, 20});
}

void test_random_15() {
    assert(test::values(merge(test::linked({11}), nullptr)) == vector<int>{11});
}

void test_random_16() {
    assert(test::values(merge(test::linked({1, 4, 10, 11, 12, 20}), nullptr)) == vector<int>{1, 4, 10, 11, 12, 20});
}

void test_random_17() {
    assert(test::values(merge(test::linked({-13, 5, 9, 12, 15, 18}), test::linked({-12, 9, 9}))) == vector<int>{-13, -12, 5, 9, 9, 9, 12, 15, 18});
}

void test_random_18() {
    assert(test::values(merge(test::linked({-9, 8, 12}), test::linked({-19, -8, 18}))) == vector<int>{-19, -9, -8, 8, 12, 18});
}

void test_random_19() {
    assert(test::values(merge(test::linked({-19, -19, -12, 11}), test::linked({-20, -18, -3, 4}))) == vector<int>{-20, -19, -19, -18, -12, -3, 4, 11});
}

void test_random_20() {
    assert(test::values(merge(test::linked({1}), test::linked({-19, -15, -12, -1}))) == vector<int>{-19, -15, -12, -1, 1});
}

void test_random_21() {
    assert(test::values(merge(test::linked({-2}), test::linked({-17}))) == vector<int>{-17, -2});
}

void test_random_22() {
    assert(test::values(merge(nullptr, test::linked({-17, -4, 7, 7, 14, 14}))) == vector<int>{-17, -4, 7, 7, 14, 14});
}

void test_random_23() {
    assert(test::values(merge(test::linked({-13, -3, 4, 19}), test::linked({-20, -16, 7, 10}))) == vector<int>{-20, -16, -13, -3, 4, 7, 10, 19});
}

void test_random_24() {
    assert(test::values(merge(test::linked({8, 10, 12}), test::linked({-8, -4, 1, 10}))) == vector<int>{-8, -4, 1, 8, 10, 10, 12});
}

void test_random_25() {
    assert(test::values(merge(nullptr, test::linked({-4, 2}))) == vector<int>{-4, 2});
}

void test_every_call_starts_fresh() {
    assert(test::values(merge(nullptr, test::linked({0}))) == vector<int>{0});
    assert(test::values(merge(test::linked(test::range(0, 400, 2)), test::linked(test::range(1, 400, 2)))) == test::range(0, 400));
    assert(test::values(merge(test::linked({-8}), nullptr)) == vector<int>{-8});
    assert(test::values(merge(test::linked({-10, 0, 15, 16, 20}), test::linked({-17, -15, -10, 14, 15}))) == vector<int>{-17, -15, -10, -10, 0, 14, 15, 15, 16, 20});
    assert(test::values(merge(test::linked({-15}), nullptr)) == vector<int>{-15});
    assert(test::values(merge(nullptr, test::linked({0}))) == vector<int>{0});
    assert(test::values(merge(test::linked(test::range(0, 400, 2)), test::linked(test::range(1, 400, 2)))) == test::range(0, 400));
}
