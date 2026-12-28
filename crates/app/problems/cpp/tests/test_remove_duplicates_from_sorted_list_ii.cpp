// Tests for remove_duplicates_from_sorted_list_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../remove_duplicates_from_sorted_list_ii.cpp"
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
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 2, 3, 3, 4, 4, 5}))) == vector<int>{1, 2, 5});
}

void test_at_the_start() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 1, 1, 2, 3}))) == vector<int>{2, 3});
}

void test_at_the_end() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 2, 2}))) == vector<int>{1});
}

void test_nothing_repeated() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 2, 3}))) == vector<int>{1, 2, 3});
}

void test_negative_numbers() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -3, -1, 0, 0, 4}))) == vector<int>{-1, 4});
}

void test_everything_or_nothing() {
    assert(preon_test::values(drop_repeated(preon_test::linked({7}))) == vector<int>{7});
    assert(drop_repeated(preon_test::linked({7, 7, 8, 8})) == nullptr);
}

void test_starts_with_zero() {
    assert(preon_test::values(drop_repeated(preon_test::linked({0, 1, 2}))) == vector<int>{0, 1, 2});
}

void test_two_groups_side_by_side() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 2, 2, 3, 3, 4}))) == vector<int>{1, 4});
}

void test_three_groups_and_then_one() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 1, 2, 2, 3, 3, 4}))) == vector<int>{4});
}

void test_only_the_first_is_left() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 2, 2, 3, 3}))) == vector<int>{1});
}

void test_three_of_a_kind() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 2, 2, 2, 3}))) == vector<int>{1, 3});
}

void test_zeros_at_the_start() {
    assert(preon_test::values(drop_repeated(preon_test::linked({0, 0, 1}))) == vector<int>{1});
}

void test_random_1() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -3, -3, -2, -2, 1, 2, 3, 4}))) == vector<int>{1, 2, 3, 4});
}

void test_random_2() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -3, -3, -2, 3, 5}))) == vector<int>{-2, 3, 5});
}

void test_random_3() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 1, 4}))) == vector<int>{4});
}

void test_random_4() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, -1, 0, 2, 4}))) == vector<int>{-2, -1, 0, 2, 4});
}

void test_random_5() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -1, 0, 1, 1, 2, 2, 3, 5, 5}))) == vector<int>{-3, -1, 0, 3});
}

void test_random_6() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, -2, -2, -2, -1, 3, 4}))) == vector<int>{-1, 3, 4});
}

void test_random_7() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -2, 1}))) == vector<int>{-3, -2, 1});
}

void test_random_8() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -3, -3, -2, -2, 0, 2, 2, 3, 4}))) == vector<int>{0, 3, 4});
}

void test_random_9() {
    assert(preon_test::values(drop_repeated(preon_test::linked({1, 2, 2, 5}))) == vector<int>{1, 5});
}

void test_random_10() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, -2, -1, -1, 1, 2, 3, 4}))) == vector<int>{1, 2, 3, 4});
}

void test_random_11() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-1, -1, 0, 0, 1, 4, 4, 4, 5}))) == vector<int>{1, 5});
}

void test_random_12() {
    assert(preon_test::values(drop_repeated(preon_test::linked({0, 1, 3, 3, 5}))) == vector<int>{0, 1, 5});
}

void test_random_13() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -3, -2, 0, 1, 3}))) == vector<int>{-2, 0, 1, 3});
}

void test_random_14() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, -1, 0, 2, 5, 5}))) == vector<int>{-2, -1, 0, 2});
}

void test_random_15() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -3, -3, -1, 0, 2, 2, 4, 5}))) == vector<int>{-1, 0, 4, 5});
}

void test_random_16() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-1, 1, 1, 1, 2, 2, 3, 3, 4}))) == vector<int>{-1, 4});
}

void test_random_17() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -2, -1, -1, 1, 3}))) == vector<int>{-3, -2, 1, 3});
}

void test_random_18() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, 0, 1, 1, 2, 3, 3, 3, 4}))) == vector<int>{-2, 0, 2, 4});
}

void test_random_19() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, 0, 1, 1, 2, 4, 4, 5, 5}))) == vector<int>{-2, 0, 2});
}

void test_random_20() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, -1, 0, 0, 1, 1, 2, 5, 5}))) == vector<int>{-2, -1, 2});
}

void test_random_21() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-1, 0, 4}))) == vector<int>{-1, 0, 4});
}

void test_random_22() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -1, -1, 2, 2, 3, 3, 4, 5}))) == vector<int>{-3, 4, 5});
}

void test_random_23() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-2, -2, 5}))) == vector<int>{5});
}

void test_random_24() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, -1, 1}))) == vector<int>{-3, -1, 1});
}

void test_random_25() {
    assert(preon_test::values(drop_repeated(preon_test::linked({-3, 0, 2, 2, 3, 3, 4, 5}))) == vector<int>{-3, 0, 4, 5});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_at_the_start, test_at_the_end, test_nothing_repeated,
                               test_negative_numbers, test_everything_or_nothing, test_starts_with_zero,
                               test_two_groups_side_by_side, test_three_groups_and_then_one,
                               test_only_the_first_is_left, test_three_of_a_kind,
                               test_zeros_at_the_start, test_random_1, test_random_2, test_random_3,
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
