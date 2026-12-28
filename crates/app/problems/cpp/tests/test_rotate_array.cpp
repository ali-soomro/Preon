// Tests for rotate_array.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../rotate_array.cpp"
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

vector<int> after(vector<int> numbers, int k) {
    rotate(numbers, k);
    return numbers;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({1, 2, 3, 4, 5, 6, 7}, 3) == vector<int>{5, 6, 7, 1, 2, 3, 4});
}

void test_half_way() {
    assert(preon_test::after({-1, -100, 3, 99}, 2) == vector<int>{3, 99, -1, -100});
}

void test_more_than_the_length() {
    assert(preon_test::after({1, 2, 3}, 4) == vector<int>{3, 1, 2});
}

void test_two_numbers() {
    assert(preon_test::after({1, 2}, 1) == vector<int>{2, 1});
}

void test_full_circle() {
    assert(preon_test::after({1, 2, 3}, 5) == vector<int>{2, 3, 1});
    assert(preon_test::after({1, 2, 3}, 3) == vector<int>{1, 2, 3});
    assert(preon_test::after({1, 2, 3}, 0) == vector<int>{1, 2, 3});
}

void test_long_list() {
    assert(preon_test::after(preon_test::range(0, 400'000), 200'000) == preon_test::joined(preon_test::range(200'000, 400'000), preon_test::range(0, 200'000)));
}

void test_by_one() {
    assert(preon_test::after({1, 2, 3, 4}, 1) == vector<int>{4, 1, 2, 3});
}

void test_all_but_one() {
    assert(preon_test::after({1, 2, 3, 4}, 3) == vector<int>{2, 3, 4, 1});
}

void test_many_times_round() {
    assert(preon_test::after({1, 2, 3}, 100) == vector<int>{3, 1, 2});
}

void test_equal_numbers() {
    assert(preon_test::after({1, 1, 2}, 1) == vector<int>{2, 1, 1});
}

void test_big_k() {
    assert(preon_test::after({1, 2}, 1000001) == vector<int>{2, 1});
}

void test_random_1() {
    assert(preon_test::after({-3, 19, -2, -7, 21}, 4) == vector<int>{19, -2, -7, 21, -3});
}

void test_random_2() {
    assert(preon_test::after({11, -6, 15, -18, 16}, 4) == vector<int>{-6, 15, -18, 16, 11});
}

void test_random_3() {
    assert(preon_test::after({8, 6, 9, 0, 17}, 8) == vector<int>{9, 0, 17, 8, 6});
}

void test_random_4() {
    assert(preon_test::after({13, 6, 16, 15, 30, 29, 8, 9}, 3) == vector<int>{29, 8, 9, 13, 6, 16, 15, 30});
}

void test_random_5() {
    assert(preon_test::after({-4, -14, 1, 11, 28, 15, 14, -13}, 7) == vector<int>{-14, 1, 11, 28, 15, 14, -13, -4});
}

void test_random_6() {
    assert(preon_test::after({-6, 2, -20, -13, 7, 18, -19, 26}, 6) == vector<int>{-20, -13, 7, 18, -19, 26, -6, 2});
}

void test_random_7() {
    assert(preon_test::after({-2, -13, 7, -17, 10, 18}, 1) == vector<int>{18, -2, -13, 7, -17, 10});
}

void test_random_8() {
    assert(preon_test::after({30, 7, -13, 8, -6, 3, -8}, 9) == vector<int>{3, -8, 30, 7, -13, 8, -6});
}

void test_random_9() {
    assert(preon_test::after({-1, 15, 16, -15, -20, -3, 11, 28}, 7) == vector<int>{15, 16, -15, -20, -3, 11, 28, -1});
}

void test_random_10() {
    assert(preon_test::after({22, 30, -2, -15, -6, 13, -5}, 12) == vector<int>{-2, -15, -6, 13, -5, 22, 30});
}

void test_random_11() {
    assert(preon_test::after({-18, 11, 19}, 11) == vector<int>{11, 19, -18});
}

void test_random_12() {
    assert(preon_test::after({11, -17}, 1) == vector<int>{-17, 11});
}

void test_random_13() {
    assert(preon_test::after({0, 30, 15, 27, -17}, 11) == vector<int>{-17, 0, 30, 15, 27});
}

void test_random_14() {
    assert(preon_test::after({-7, 4, 3}, 7) == vector<int>{3, -7, 4});
}

void test_random_15() {
    assert(preon_test::after({7, 0, 19, -9, 17, -1, 10}, 8) == vector<int>{10, 7, 0, 19, -9, 17, -1});
}

void test_random_16() {
    assert(preon_test::after({28, 21, -18, -9, 26, -17}, 2) == vector<int>{26, -17, 28, 21, -18, -9});
}

void test_random_17() {
    assert(preon_test::after({11, -20, -4, 15}, 11) == vector<int>{-20, -4, 15, 11});
}

void test_random_18() {
    assert(preon_test::after({8, 23, 9}, 5) == vector<int>{23, 9, 8});
}

void test_random_19() {
    assert(preon_test::after({-19, 22, 19, 7, 6}, 7) == vector<int>{7, 6, -19, 22, 19});
}

void test_random_20() {
    assert(preon_test::after({0, 9, 8, -13, 6, 25, 14, 3}, 4) == vector<int>{6, 25, 14, 3, 0, 9, 8, -13});
}

void test_random_21() {
    assert(preon_test::after({18, 13}, 3) == vector<int>{13, 18});
}

void test_random_22() {
    assert(preon_test::after({27, 25, 30, 14, 21, -1, -7}, 12) == vector<int>{30, 14, 21, -1, -7, 27, 25});
}

void test_random_23() {
    assert(preon_test::after({25, -19, -7, 9}, 3) == vector<int>{-19, -7, 9, 25});
}

void test_random_24() {
    assert(preon_test::after({-16, -3, 5, 25}, 6) == vector<int>{5, 25, -16, -3});
}

void test_random_25() {
    assert(preon_test::after({-18, 19, 4}, 4) == vector<int>{4, -18, 19});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_half_way, test_more_than_the_length, test_two_numbers,
                               test_full_circle, test_by_one, test_all_but_one, test_many_times_round,
                               test_equal_numbers, test_random_1, test_random_2, test_random_3,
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
