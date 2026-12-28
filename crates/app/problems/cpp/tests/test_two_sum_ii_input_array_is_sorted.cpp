// Tests for two_sum_ii_input_array_is_sorted.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../two_sum_ii_input_array_is_sorted.cpp"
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

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {2, 7, 11, 15};
    assert(two_sum(numbers, 9) == vector<int>{1, 2});
}

void test_first_and_last() {
    vector<int> numbers = {2, 3, 4};
    assert(two_sum(numbers, 6) == vector<int>{1, 3});
}

void test_negative_numbers() {
    vector<int> numbers = {-1, 0};
    assert(two_sum(numbers, -1) == vector<int>{1, 2});
}

void test_same_number_twice() {
    vector<int> numbers = {1, 3, 3, 8};
    assert(two_sum(numbers, 6) == vector<int>{2, 3});
}

void test_at_the_end() {
    vector<int> numbers = {1, 2, 3, 4, 100};
    assert(two_sum(numbers, 104) == vector<int>{4, 5});
}

void test_long_list() {
    vector<int> numbers = preon_test::joined(preon_test::range(0, 400'000), {1'000'000, 2'000'000});
    assert(two_sum(numbers, 3'000'000) == vector<int>{400'001, 400'002});
}

void test_two_zeros() {
    vector<int> numbers = {0, 0, 3, 4};
    assert(two_sum(numbers, 0) == vector<int>{1, 2});
}

void test_on_both_sides_of_zero() {
    vector<int> numbers = {-5, -3, 0, 2, 9};
    assert(two_sum(numbers, 6) == vector<int>{2, 5});
}

void test_in_the_middle() {
    vector<int> numbers = {1, 2, 6, 7, 20};
    assert(two_sum(numbers, 13) == vector<int>{3, 4});
}

void test_half_of_the_target_is_there_once() {
    vector<int> numbers = {1, 5, 9};
    assert(two_sum(numbers, 10) == vector<int>{1, 3});
}

void test_two_equal_numbers_at_the_end() {
    vector<int> numbers = {1, 2, 8, 8};
    assert(two_sum(numbers, 16) == vector<int>{3, 4});
}

void test_big_numbers() {
    vector<int> numbers = {-1000000000, 5, 7, 1000000000};
    assert(two_sum(numbers, 0) == vector<int>{1, 4});
}

void test_random_1() {
    vector<int> numbers = {-19, 0, 5, 23, 28};
    assert(two_sum(numbers, 4) == vector<int>{1, 4});
}

void test_random_2() {
    vector<int> numbers = {-11, -10, -4, 0, 23, 24};
    assert(two_sum(numbers, 12) == vector<int>{1, 5});
}

void test_random_3() {
    vector<int> numbers = {-17, 14, 25};
    assert(two_sum(numbers, 39) == vector<int>{2, 3});
}

void test_random_4() {
    vector<int> numbers = {-17, -10, -4, -2, -1, 0, 2, 23};
    assert(two_sum(numbers, -15) == vector<int>{1, 7});
}

void test_random_5() {
    vector<int> numbers = {-18, -11, -5, -1};
    assert(two_sum(numbers, -29) == vector<int>{1, 2});
}

void test_random_6() {
    vector<int> numbers = {-19, -13, -3, 18, 20, 27};
    assert(two_sum(numbers, -32) == vector<int>{1, 2});
}

void test_random_7() {
    vector<int> numbers = {-2, 4, 21, 22};
    assert(two_sum(numbers, 20) == vector<int>{1, 4});
}

void test_random_8() {
    vector<int> numbers = {-19, -18, -7, -4, 7, 8, 15, 20, 27};
    assert(two_sum(numbers, 4) == vector<int>{4, 6});
}

void test_random_9() {
    vector<int> numbers = {-7, 27, 30};
    assert(two_sum(numbers, 23) == vector<int>{1, 3});
}

void test_random_10() {
    vector<int> numbers = {-17, 18};
    assert(two_sum(numbers, 1) == vector<int>{1, 2});
}

void test_random_11() {
    vector<int> numbers = {-9, -7, 4, 10};
    assert(two_sum(numbers, -3) == vector<int>{2, 3});
}

void test_random_12() {
    vector<int> numbers = {-15, 2, 5, 6};
    assert(two_sum(numbers, 7) == vector<int>{2, 3});
}

void test_random_13() {
    vector<int> numbers = {-8, -7, 9, 16, 24, 24, 28, 30};
    assert(two_sum(numbers, 58) == vector<int>{7, 8});
}

void test_random_14() {
    vector<int> numbers = {-17, -8, -3, 0, 1, 7, 16};
    assert(two_sum(numbers, -7) == vector<int>{2, 5});
}

void test_random_15() {
    vector<int> numbers = {-3, 4, 26};
    assert(two_sum(numbers, 30) == vector<int>{2, 3});
}

void test_random_16() {
    vector<int> numbers = {-20, -19, -1, 4, 21, 23};
    assert(two_sum(numbers, 27) == vector<int>{4, 6});
}

void test_random_17() {
    vector<int> numbers = {-19, 10, 14, 22, 23, 27, 27, 28};
    assert(two_sum(numbers, 42) == vector<int>{3, 8});
}

void test_random_18() {
    vector<int> numbers = {-18, -12, -3, 25, 26};
    assert(two_sum(numbers, 23) == vector<int>{3, 5});
}

void test_random_19() {
    vector<int> numbers = {-14, -3, -2, 3, 10, 11, 28};
    assert(two_sum(numbers, 13) == vector<int>{4, 5});
}

void test_random_20() {
    vector<int> numbers = {13, 22, 28};
    assert(two_sum(numbers, 41) == vector<int>{1, 3});
}

void test_random_21() {
    vector<int> numbers = {-15, 8, 9};
    assert(two_sum(numbers, -7) == vector<int>{1, 2});
}

void test_random_22() {
    vector<int> numbers = {-20, -16, -11, -10, 9, 16, 17, 21};
    assert(two_sum(numbers, 37) == vector<int>{6, 8});
}

void test_random_23() {
    vector<int> numbers = {0, 17};
    assert(two_sum(numbers, 17) == vector<int>{1, 2});
}

void test_random_24() {
    vector<int> numbers = {-17, -15, -11, -4, 0, 27, 28, 28};
    assert(two_sum(numbers, -28) == vector<int>{1, 3});
}

void test_random_25() {
    vector<int> numbers = {-19, -15, -7, -4, 2, 9, 19, 21, 21};
    assert(two_sum(numbers, -6) == vector<int>{2, 6});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_first_and_last, test_negative_numbers,
                               test_same_number_twice, test_at_the_end, test_two_zeros,
                               test_on_both_sides_of_zero, test_in_the_middle,
                               test_half_of_the_target_is_there_once, test_two_equal_numbers_at_the_end,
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
