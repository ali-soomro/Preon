// Tests for merge_k_sorted_lists.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../merge_k_sorted_lists.cpp"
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

// merged({{1, 4}, {2}}) joins 1 -> 4 and 2, and returns the values.
vector<int> merged(const vector<vector<int>>& lists) {
    vector<ListNode*> heads;
    for (auto& items : lists) heads.push_back(preon_test::linked(items));
    return preon_test::values(merge_all(heads));
}

}  // namespace preon_test

void test_example() {
    assert((preon_test::merged({{1, 4, 5}, {1, 3, 4}, {2, 6}}) == vector<int>{1, 1, 2, 3, 4, 4, 5, 6}));
}

void test_one_list() {
    vector<ListNode*> lists = {preon_test::linked({7, 8})};
    assert(preon_test::values(merge_all(lists)) == vector<int>{7, 8});
}

void test_nothing_in_them() {
    vector<ListNode*> lists = {nullptr, preon_test::linked({3})}, one = {nullptr}, none;
    assert(preon_test::values(merge_all(lists)) == vector<int>{3});
    assert(merge_all(one) == nullptr);
    assert(merge_all(none) == nullptr);
}

void test_some_are_empty() {
    vector<ListNode*> lists = {nullptr, preon_test::linked({2}), nullptr, preon_test::linked({1})};
    assert(preon_test::values(merge_all(lists)) == vector<int>{1, 2});
}

void test_many_lists() {
    vector<ListNode*> lists;
    for (int i = 0; i < 250; i++) lists.push_back(preon_test::linked({i, i + 250}));
    assert(preon_test::values(merge_all(lists)) == preon_test::range(0, 500));
}

void test_negative_numbers() {
    vector<ListNode*> lists = {preon_test::linked({-3, 0}), preon_test::linked({-5, 2})};
    assert(preon_test::values(merge_all(lists)) == vector<int>{-5, -3, 0, 2});
}

void test_all_equal() {
    assert(preon_test::merged({{1, 1}, {1}, {1, 1}}) == vector<int>{1, 1, 1, 1, 1});
}

void test_one_after_the_other() {
    assert(preon_test::merged({{1, 2}, {3, 4}, {5, 6}}) == vector<int>{1, 2, 3, 4, 5, 6});
}

void test_last_list_is_smallest() {
    assert(preon_test::merged({{7, 8}, {4, 5}, {1}}) == vector<int>{1, 4, 5, 7, 8});
}

void test_very_different_lengths() {
    assert(preon_test::merged({{5}, {1, 2, 3, 4, 6, 7, 8}, {0}}) == vector<int>{0, 1, 2, 3, 4, 5, 6, 7, 8});
}

void test_first_is_empty() {
    assert(preon_test::merged({{}, {1, 3}, {2}}) == vector<int>{1, 2, 3});
}

void test_last_is_empty() {
    assert(preon_test::merged({{2}, {1, 3}, {}}) == vector<int>{1, 2, 3});
}

void test_random_1() {
    assert(preon_test::merged({{0, 9, 13, 19, 21}}) == vector<int>{0, 9, 13, 19, 21});
}

void test_random_2() {
    assert(preon_test::merged({{}, {}, {10}, {24}, {-12, -1, 22}}) == vector<int>{-12, -1, 10, 22, 24});
}

void test_random_3() {
    assert(preon_test::merged({{4}, {}, {3, 11, 14, 21}, {5, 17}, {}}) == vector<int>{3, 4, 5, 11, 14, 17, 21});
}

void test_random_4() {
    assert(preon_test::merged({{}, {-14, 13, 17}, {16, 17}}) == vector<int>{-14, 13, 16, 17, 17});
}

void test_random_5() {
    assert(preon_test::merged({{-10, 20, 21, 21}, {}}) == vector<int>{-10, 20, 21, 21});
}

void test_random_6() {
    assert(preon_test::merged({{}, {-11, 6, 18, 23}, {-7, -1, 23, 26}, {-8, 17, 21}}) == vector<int>{-11, -8, -7, -1, 6, 17, 18, 21, 23, 23, 26});
}

void test_random_7() {
    assert(preon_test::merged({{-5, -2}}) == vector<int>{-5, -2});
}

void test_random_8() {
    assert(preon_test::merged({{-8, 7, 14, 22, 28}, {4}, {4}}) == vector<int>{-8, 4, 4, 7, 14, 22, 28});
}

void test_random_9() {
    assert(preon_test::merged({{21}, {8, 13}, {}, {-11, -11, 4, 7}, {}}) == vector<int>{-11, -11, 4, 7, 8, 13, 21});
}

void test_random_10() {
    assert(preon_test::merged({{-14, -11, -6}, {-13}, {}, {0, 17, 20, 26, 30}}) == vector<int>{-14, -13, -11, -6, 0, 17, 20, 26, 30});
}

void test_random_11() {
    assert(preon_test::merged({{-8, -6, -1}, {-4, 6, 14, 22, 30}, {-4, 0, 25}}) == vector<int>{-8, -6, -4, -4, -1, 0, 6, 14, 22, 25, 30});
}

void test_random_12() {
    assert(preon_test::merged({{}, {5, 7, 10, 21}, {-10, -8, 5, 14}, {-13, -9, 5, 8, 25}, {20, 20}}) == vector<int>{-13, -10, -9, -8, 5, 5, 5, 7, 8, 10, 14, 20, 20, 21, 25});
}

void test_random_13() {
    assert(preon_test::merged({{-7, -3, 12}, {-4, -1, 3, 19}, {}, {0, 15, 20}, {-10, -9, 14, 14}}) == vector<int>{-10, -9, -7, -4, -3, -1, 0, 3, 12, 14, 14, 15, 19, 20});
}

void test_random_14() {
    assert(preon_test::merged({{4, 22, 30}}) == vector<int>{4, 22, 30});
}

void test_random_15() {
    assert(preon_test::merged({{2, 5, 27, 29, 29}, {-7, -6, 2, 11, 29}, {}, {0}, {-11, 6, 20}}) == vector<int>{-11, -7, -6, 0, 2, 2, 5, 6, 11, 20, 27, 29, 29, 29});
}

void test_random_16() {
    assert(preon_test::merged({{-3, -2, 4, 5, 8}}) == vector<int>{-3, -2, 4, 5, 8});
}

void test_random_17() {
    assert(preon_test::merged({{}, {-2, 13, 26}}) == vector<int>{-2, 13, 26});
}

void test_random_18() {
    assert(preon_test::merged({{-5, -1}, {-8}}) == vector<int>{-8, -5, -1});
}

void test_random_19() {
    assert(preon_test::merged({{-6, 0, 18, 25, 26}, {-14, 0, 17, 18, 25}, {0, 30}, {-13, 4, 13, 14, 16}, {-15, 9}}) == vector<int>{-15, -14, -13, -6, 0, 0, 0, 4, 9, 13, 14, 16, 17, 18, 18, 25, 25, 26, 30});
}

void test_random_20() {
    assert(preon_test::merged({{-13, -9, 1, 6, 25}, {}, {}, {0, 11, 22}}) == vector<int>{-13, -9, 0, 1, 6, 11, 22, 25});
}

void test_random_21() {
    assert(preon_test::merged({{-8}, {14, 15}, {8}, {-10, 3, 9, 17, 30}}) == vector<int>{-10, -8, 3, 8, 9, 14, 15, 17, 30});
}

void test_random_22() {
    assert(preon_test::merged({{-13, -11, -1, 0, 9}, {}, {-12, -3, -1, 7, 27}}) == vector<int>{-13, -12, -11, -3, -1, -1, 0, 7, 9, 27});
}

void test_random_23() {
    assert(preon_test::merged({{}, {-9, 2, 27}, {-15, 20}}) == vector<int>{-15, -9, 2, 20, 27});
}

void test_random_24() {
    assert(preon_test::merged({{-11}, {14, 23}, {8, 21}}) == vector<int>{-11, 8, 14, 21, 23});
}

void test_random_25() {
    assert(preon_test::merged({{}, {}, {-11, 7, 29}, {-14, -3, 5, 18, 29}}) == vector<int>{-14, -11, -3, 5, 7, 18, 29, 29});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_all_equal, test_one_after_the_other, test_last_list_is_smallest,
                               test_very_different_lengths, test_first_is_empty, test_last_is_empty,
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
