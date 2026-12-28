// Tests for reverse_linked_list_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../reverse_linked_list_ii.cpp"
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
    assert(preon_test::values(reverse_part(preon_test::linked({1, 2, 3, 4, 5}), 2, 4)) == vector<int>{1, 4, 3, 2, 5});
}

void test_all_of_it() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 2, 3}), 1, 3)) == vector<int>{3, 2, 1});
}

void test_from_the_start() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 2, 3}), 1, 2)) == vector<int>{2, 1, 3});
}

void test_to_the_end() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 2, 3}), 2, 3)) == vector<int>{1, 3, 2});
}

void test_one_node() {
    assert(preon_test::values(reverse_part(preon_test::linked({5}), 1, 1)) == vector<int>{5});
}

void test_nothing_to_turn() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 2, 3}), 2, 2)) == vector<int>{1, 2, 3});
}

void test_two_nodes() {
    assert(preon_test::values(reverse_part(preon_test::linked({3, 5}), 1, 2)) == vector<int>{5, 3});
}

void test_only_the_last() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 2, 3}), 3, 3)) == vector<int>{1, 2, 3});
}

void test_neighbours_in_the_middle() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 2, 3, 4}), 2, 3)) == vector<int>{1, 3, 2, 4});
}

void test_equal_values() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 1, 2, 2}), 2, 3)) == vector<int>{1, 2, 1, 2});
}

void test_random_1() {
    assert(preon_test::values(reverse_part(preon_test::linked({-7, 5, -16, 14, 17, 12, 15, -7, 1}), 6, 9)) == vector<int>{-7, 5, -16, 14, 17, 1, -7, 15, 12});
}

void test_random_2() {
    assert(preon_test::values(reverse_part(preon_test::linked({6, -7, -15, 10, 6}), 1, 2)) == vector<int>{-7, 6, -15, 10, 6});
}

void test_random_3() {
    assert(preon_test::values(reverse_part(preon_test::linked({-19, 14, 9, 17}), 1, 4)) == vector<int>{17, 9, 14, -19});
}

void test_random_4() {
    assert(preon_test::values(reverse_part(preon_test::linked({20, 14, 3, -8, 12, 14, -18}), 7, 7)) == vector<int>{20, 14, 3, -8, 12, 14, -18});
}

void test_random_5() {
    assert(preon_test::values(reverse_part(preon_test::linked({-5, 9, 20, -2, 7, 19, 1, 13}), 6, 8)) == vector<int>{-5, 9, 20, -2, 7, 13, 1, 19});
}

void test_random_6() {
    assert(preon_test::values(reverse_part(preon_test::linked({-20, -8, -11, -4, 18, -5, -14}), 1, 6)) == vector<int>{-5, 18, -4, -11, -8, -20, -14});
}

void test_random_7() {
    assert(preon_test::values(reverse_part(preon_test::linked({7, -16, 5, 16, 18}), 3, 4)) == vector<int>{7, -16, 16, 5, 18});
}

void test_random_8() {
    assert(preon_test::values(reverse_part(preon_test::linked({-18, -15, -14}), 2, 3)) == vector<int>{-18, -14, -15});
}

void test_random_9() {
    assert(preon_test::values(reverse_part(preon_test::linked({7, -6, 0, -3, 6, 6, 3}), 2, 4)) == vector<int>{7, -3, 0, -6, 6, 6, 3});
}

void test_random_10() {
    assert(preon_test::values(reverse_part(preon_test::linked({-12, -5, 14, -15, -11}), 2, 5)) == vector<int>{-12, -11, -15, 14, -5});
}

void test_random_11() {
    assert(preon_test::values(reverse_part(preon_test::linked({-6, -17, -7, -7, 3, 16, -1}), 5, 6)) == vector<int>{-6, -17, -7, -7, 16, 3, -1});
}

void test_random_12() {
    assert(preon_test::values(reverse_part(preon_test::linked({19, 10}), 1, 2)) == vector<int>{10, 19});
}

void test_random_13() {
    assert(preon_test::values(reverse_part(preon_test::linked({0, -9}), 2, 2)) == vector<int>{0, -9});
}

void test_random_14() {
    assert(preon_test::values(reverse_part(preon_test::linked({7, -2, -7}), 1, 1)) == vector<int>{7, -2, -7});
}

void test_random_15() {
    assert(preon_test::values(reverse_part(preon_test::linked({-10, 3, 15}), 1, 1)) == vector<int>{-10, 3, 15});
}

void test_random_16() {
    assert(preon_test::values(reverse_part(preon_test::linked({12, 11, 15, 12, -12}), 3, 4)) == vector<int>{12, 11, 12, 15, -12});
}

void test_random_17() {
    assert(preon_test::values(reverse_part(preon_test::linked({-11, -19, -9, 5, 1, -17}), 1, 4)) == vector<int>{5, -9, -19, -11, 1, -17});
}

void test_random_18() {
    assert(preon_test::values(reverse_part(preon_test::linked({1, 20, -18}), 1, 1)) == vector<int>{1, 20, -18});
}

void test_random_19() {
    assert(preon_test::values(reverse_part(preon_test::linked({7, 16, -11, 3, -4}), 3, 5)) == vector<int>{7, 16, -4, 3, -11});
}

void test_random_20() {
    assert(preon_test::values(reverse_part(preon_test::linked({14, -4, 0, -15, 8, -13, -11, -14}), 4, 8)) == vector<int>{14, -4, 0, -14, -11, -13, 8, -15});
}

void test_random_21() {
    assert(preon_test::values(reverse_part(preon_test::linked({-12, 1, 4, 19, 17, 20, -17}), 1, 2)) == vector<int>{1, -12, 4, 19, 17, 20, -17});
}

void test_random_22() {
    assert(preon_test::values(reverse_part(preon_test::linked({-11, 17, -16, -16}), 3, 3)) == vector<int>{-11, 17, -16, -16});
}

void test_random_23() {
    assert(preon_test::values(reverse_part(preon_test::linked({2, -4, -6, 16, -1}), 2, 4)) == vector<int>{2, 16, -6, -4, -1});
}

void test_random_24() {
    assert(preon_test::values(reverse_part(preon_test::linked({-12, -3, -9, -17}), 4, 4)) == vector<int>{-12, -3, -9, -17});
}

void test_random_25() {
    assert(preon_test::values(reverse_part(preon_test::linked({9, 16, -5, -2, 13, -1, 2}), 7, 7)) == vector<int>{9, 16, -5, -2, 13, -1, 2});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_all_of_it, test_from_the_start, test_to_the_end,
                               test_one_node, test_nothing_to_turn, test_two_nodes, test_only_the_last,
                               test_neighbours_in_the_middle, test_equal_values, test_random_1,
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
