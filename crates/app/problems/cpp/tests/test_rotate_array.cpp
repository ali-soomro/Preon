// Tests for rotate_array.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../rotate_array.cpp"
#include <cassert>

namespace test {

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

}  // namespace test

void test_example() {
    assert(test::after({1, 2, 3, 4, 5, 6, 7}, 3) == vector<int>{5, 6, 7, 1, 2, 3, 4});
}

void test_half_way() {
    assert(test::after({-1, -100, 3, 99}, 2) == vector<int>{3, 99, -1, -100});
}

void test_more_than_the_length() {
    assert(test::after({1, 2, 3}, 4) == vector<int>{3, 1, 2});
}

void test_two_numbers() {
    assert(test::after({1, 2}, 1) == vector<int>{2, 1});
}

void test_full_circle() {
    assert(test::after({1, 2, 3}, 5) == vector<int>{2, 3, 1});
    assert(test::after({1, 2, 3}, 3) == vector<int>{1, 2, 3});
    assert(test::after({1, 2, 3}, 0) == vector<int>{1, 2, 3});
}

void test_long_list() {
    assert(test::after(test::range(0, 400'000), 200'000) == test::joined(test::range(200'000, 400'000), test::range(0, 200'000)));
}

void test_by_one() {
    assert(test::after({1, 2, 3, 4}, 1) == vector<int>{4, 1, 2, 3});
}

void test_all_but_one() {
    assert(test::after({1, 2, 3, 4}, 3) == vector<int>{2, 3, 4, 1});
}

void test_many_times_round() {
    assert(test::after({1, 2, 3}, 100) == vector<int>{3, 1, 2});
}

void test_equal_numbers() {
    assert(test::after({1, 1, 2}, 1) == vector<int>{2, 1, 1});
}

void test_big_k() {
    assert(test::after({1, 2}, 1000001) == vector<int>{2, 1});
}

void test_random_1() {
    assert(test::after({-3, 19, -2, -7, 21}, 4) == vector<int>{19, -2, -7, 21, -3});
}

void test_random_2() {
    assert(test::after({11, -6, 15, -18, 16}, 4) == vector<int>{-6, 15, -18, 16, 11});
}

void test_random_3() {
    assert(test::after({8, 6, 9, 0, 17}, 8) == vector<int>{9, 0, 17, 8, 6});
}

void test_random_4() {
    assert(test::after({13, 6, 16, 15, 30, 29, 8, 9}, 3) == vector<int>{29, 8, 9, 13, 6, 16, 15, 30});
}

void test_random_5() {
    assert(test::after({-4, -14, 1, 11, 28, 15, 14, -13}, 7) == vector<int>{-14, 1, 11, 28, 15, 14, -13, -4});
}

void test_random_6() {
    assert(test::after({-6, 2, -20, -13, 7, 18, -19, 26}, 6) == vector<int>{-20, -13, 7, 18, -19, 26, -6, 2});
}

void test_random_7() {
    assert(test::after({-2, -13, 7, -17, 10, 18}, 1) == vector<int>{18, -2, -13, 7, -17, 10});
}

void test_random_8() {
    assert(test::after({30, 7, -13, 8, -6, 3, -8}, 9) == vector<int>{3, -8, 30, 7, -13, 8, -6});
}

void test_random_9() {
    assert(test::after({-1, 15, 16, -15, -20, -3, 11, 28}, 7) == vector<int>{15, 16, -15, -20, -3, 11, 28, -1});
}

void test_random_10() {
    assert(test::after({22, 30, -2, -15, -6, 13, -5}, 12) == vector<int>{-2, -15, -6, 13, -5, 22, 30});
}

void test_random_11() {
    assert(test::after({-18, 11, 19}, 11) == vector<int>{11, 19, -18});
}

void test_random_12() {
    assert(test::after({11, -17}, 1) == vector<int>{-17, 11});
}

void test_random_13() {
    assert(test::after({0, 30, 15, 27, -17}, 11) == vector<int>{-17, 0, 30, 15, 27});
}

void test_random_14() {
    assert(test::after({-7, 4, 3}, 7) == vector<int>{3, -7, 4});
}

void test_random_15() {
    assert(test::after({7, 0, 19, -9, 17, -1, 10}, 8) == vector<int>{10, 7, 0, 19, -9, 17, -1});
}

void test_random_16() {
    assert(test::after({28, 21, -18, -9, 26, -17}, 2) == vector<int>{26, -17, 28, 21, -18, -9});
}

void test_random_17() {
    assert(test::after({11, -20, -4, 15}, 11) == vector<int>{-20, -4, 15, 11});
}

void test_random_18() {
    assert(test::after({8, 23, 9}, 5) == vector<int>{23, 9, 8});
}

void test_random_19() {
    assert(test::after({-19, 22, 19, 7, 6}, 7) == vector<int>{7, 6, -19, 22, 19});
}

void test_random_20() {
    assert(test::after({0, 9, 8, -13, 6, 25, 14, 3}, 4) == vector<int>{6, 25, 14, 3, 0, 9, 8, -13});
}

void test_random_21() {
    assert(test::after({18, 13}, 3) == vector<int>{13, 18});
}

void test_random_22() {
    assert(test::after({27, 25, 30, 14, 21, -1, -7}, 12) == vector<int>{30, 14, 21, -1, -7, 27, 25});
}

void test_random_23() {
    assert(test::after({25, -19, -7, 9}, 3) == vector<int>{-19, -7, 9, 25});
}

void test_random_24() {
    assert(test::after({-16, -3, 5, 25}, 6) == vector<int>{5, 25, -16, -3});
}

void test_random_25() {
    assert(test::after({-18, 19, 4}, 4) == vector<int>{4, -18, 19});
}

void test_every_call_starts_fresh() {
    assert(test::after({1, 2}, 1) == vector<int>{2, 1});
    assert(test::after({0, 9, 8, -13, 6, 25, 14, 3}, 4) == vector<int>{6, 25, 14, 3, 0, 9, 8, -13});
    assert(test::after({11, -17}, 1) == vector<int>{-17, 11});
    assert(test::after({-1, 15, 16, -15, -20, -3, 11, 28}, 7) == vector<int>{15, 16, -15, -20, -3, 11, 28, -1});
    assert(test::after({18, 13}, 3) == vector<int>{13, 18});
    assert(test::after({1, 2}, 1) == vector<int>{2, 1});
    assert(test::after({0, 9, 8, -13, 6, 25, 14, 3}, 4) == vector<int>{6, 25, 14, 3, 0, 9, 8, -13});
}
