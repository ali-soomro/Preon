// Tests for merge_sorted_array.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../merge_sorted_array.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

vector<int> after(vector<int> first, int m, vector<int> second, int n) {
    merge(first, m, second, n);
    return first;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({1, 2, 3, 0, 0, 0}, 3, {2, 5, 6}, 3) == vector<int>{1, 2, 2, 3, 5, 6});
}

void test_only_room() {
    assert(preon_test::after({0}, 0, {1}, 1) == vector<int>{1});
}

void test_second_is_smaller() {
    assert(preon_test::after({4, 5, 6, 0, 0, 0}, 3, {1, 2, 3}, 3) == vector<int>{1, 2, 3, 4, 5, 6});
}

void test_real_zeros() {
    assert(preon_test::after({-3, 0, 9, 0, 0}, 3, {-4, 0}, 2) == vector<int>{-4, -3, 0, 0, 9});
}

void test_second_is_empty() {
    assert(preon_test::after({2, 0}, 1, {1}, 1) == vector<int>{1, 2});
    assert(preon_test::after({1}, 1, {}, 0) == vector<int>{1});
}

void test_all_equal() {
    assert(preon_test::after({2, 2, 0, 0}, 2, {2, 2}, 2) == vector<int>{2, 2, 2, 2});
}

void test_second_is_bigger() {
    assert(preon_test::after({1, 2, 0, 0}, 2, {3, 4}, 2) == vector<int>{1, 2, 3, 4});
}

void test_taking_turns() {
    assert(preon_test::after({1, 3, 5, 0, 0, 0}, 3, {2, 4, 6}, 3) == vector<int>{1, 2, 3, 4, 5, 6});
}

void test_only_negative_numbers() {
    assert(preon_test::after({-5, -1, 0, 0}, 2, {-3, -2}, 2) == vector<int>{-5, -3, -2, -1});
}

void test_second_is_longer() {
    assert(preon_test::after({4, 0, 0, 0}, 1, {1, 5, 9}, 3) == vector<int>{1, 4, 5, 9});
}

void test_long_lists() {
    assert(preon_test::after(preon_test::joined(preon_test::range(0, 400, 2), preon_test::repeated(vector<int>{0}, 200)), 200, preon_test::range(1, 400, 2), 200) == preon_test::range(0, 400));
}

void test_random_1() {
    assert(preon_test::after({-18, -15, 12, 0, 0, 0, 0, 0}, 3, {-19, -17, -15, -10, 18}, 5) == vector<int>{-19, -18, -17, -15, -15, -10, 12, 18});
}

void test_random_2() {
    assert(preon_test::after({-9, 0, 0, 0}, 1, {-11, 4, 12}, 3) == vector<int>{-11, -9, 4, 12});
}

void test_random_3() {
    assert(preon_test::after({0}, 0, {-12}, 1) == vector<int>{-12});
}

void test_random_4() {
    assert(preon_test::after({-1, 1, 11, 19, 0, 0, 0}, 4, {-16, -7, 13}, 3) == vector<int>{-16, -7, -1, 1, 11, 13, 19});
}

void test_random_5() {
    assert(preon_test::after({0, 0, 0, 0}, 0, {-8, -2, 6, 8}, 4) == vector<int>{-8, -2, 6, 8});
}

void test_random_6() {
    assert(preon_test::after({0, 0}, 0, {-13, 19}, 2) == vector<int>{-13, 19});
}

void test_random_7() {
    assert(preon_test::after({-7, 12, 0, 0, 0}, 2, {-17, 7, 15}, 3) == vector<int>{-17, -7, 7, 12, 15});
}

void test_random_8() {
    assert(preon_test::after({-8, 1, 6, 14, 15, 0, 0, 0, 0}, 5, {-20, -9, 1, 17}, 4) == vector<int>{-20, -9, -8, 1, 1, 6, 14, 15, 17});
}

void test_random_9() {
    assert(preon_test::after({-17, -7, 12, 14, 17, 0, 0}, 5, {10, 20}, 2) == vector<int>{-17, -7, 10, 12, 14, 17, 20});
}

void test_random_10() {
    assert(preon_test::after({3, 8, 16, 0, 0, 0, 0}, 3, {-18, -7, 6, 15}, 4) == vector<int>{-18, -7, 3, 6, 8, 15, 16});
}

void test_random_11() {
    assert(preon_test::after({-18, -17, 3, 11, 0, 0, 0, 0}, 4, {-19, 0, 4, 18}, 4) == vector<int>{-19, -18, -17, 0, 3, 4, 11, 18});
}

void test_random_12() {
    assert(preon_test::after({-18, -6, -5, -2, 14, 0, 0, 0, 0, 0}, 5, {-16, -8, 2, 12, 16}, 5) == vector<int>{-18, -16, -8, -6, -5, -2, 2, 12, 14, 16});
}

void test_random_13() {
    assert(preon_test::after({-12, -9, 13, 16, 0, 0}, 4, {14, 19}, 2) == vector<int>{-12, -9, 13, 14, 16, 19});
}

void test_random_14() {
    assert(preon_test::after({-15, -7, -3, 7, 0, 0, 0}, 4, {1, 2, 20}, 3) == vector<int>{-15, -7, -3, 1, 2, 7, 20});
}

void test_random_15() {
    assert(preon_test::after({0, 0}, 0, {-16, 20}, 2) == vector<int>{-16, 20});
}

void test_random_16() {
    assert(preon_test::after({0, 0, 0, 0, 0}, 1, {-20, -8, -5, 13}, 4) == vector<int>{-20, -8, -5, 0, 13});
}

void test_random_17() {
    assert(preon_test::after({-20, -10, 13, 17, 0, 0, 0, 0, 0}, 4, {-17, -14, 4, 11, 11}, 5) == vector<int>{-20, -17, -14, -10, 4, 11, 11, 13, 17});
}

void test_random_18() {
    assert(preon_test::after({-17, -2, 9, 14, 0, 0, 0}, 4, {14, 14, 18}, 3) == vector<int>{-17, -2, 9, 14, 14, 14, 18});
}

void test_random_19() {
    assert(preon_test::after({-7, 16, 17, 0, 0, 0, 0}, 3, {-15, 6, 11, 20}, 4) == vector<int>{-15, -7, 6, 11, 16, 17, 20});
}

void test_random_20() {
    assert(preon_test::after({-17, -14, -13, 12, 0}, 4, {-2}, 1) == vector<int>{-17, -14, -13, -2, 12});
}

void test_random_21() {
    assert(preon_test::after({-15, -3, 5, 0, 0, 0, 0, 0}, 3, {-17, 9, 10, 11, 20}, 5) == vector<int>{-17, -15, -3, 5, 9, 10, 11, 20});
}

void test_random_22() {
    assert(preon_test::after({-20, -8, -7, 10, 19, 0, 0, 0}, 5, {-5, 10, 14}, 3) == vector<int>{-20, -8, -7, -5, 10, 10, 14, 19});
}

void test_random_23() {
    assert(preon_test::after({-20, -12, 5, 0, 0, 0, 0, 0}, 3, {-19, -9, 6, 6, 13}, 5) == vector<int>{-20, -19, -12, -9, 5, 6, 6, 13});
}

void test_random_24() {
    assert(preon_test::after({-16, -14, 14, 0, 0}, 3, {-16, -3}, 2) == vector<int>{-16, -16, -14, -3, 14});
}

void test_random_25() {
    assert(preon_test::after({-18, -15, -11, 0, 0, 0, 0, 0}, 3, {-18, -18, -7, 14, 17}, 5) == vector<int>{-18, -18, -18, -15, -11, -7, 14, 17});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_only_room, test_second_is_smaller, test_real_zeros,
                               test_second_is_empty, test_all_equal, test_second_is_bigger,
                               test_taking_turns, test_only_negative_numbers, test_second_is_longer,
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
