// Tests for longest_increasing_subsequence.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../longest_increasing_subsequence.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {10, 9, 2, 5, 3, 7, 101, 18};
    assert(longest_rise(numbers) == 4);
}

void test_with_repeats() {
    vector<int> numbers = {0, 1, 0, 3, 2, 3};
    assert(longest_rise(numbers) == 4);
}

void test_all_equal() {
    vector<int> numbers = {7, 7, 7};
    assert(longest_rise(numbers) == 1);
}

void test_falling() {
    vector<int> numbers = {3, 2, 1};
    assert(longest_rise(numbers) == 1);
}

void test_one_number() {
    vector<int> numbers = {4};
    assert(longest_rise(numbers) == 1);
}

void test_a_big_start_isnt_best() {
    vector<int> numbers = {4, 10, 4, 3, 8, 9};
    assert(longest_rise(numbers) == 3);
}

void test_rising() {
    vector<int> numbers = preon_test::range(0, 500);
    assert(longest_rise(numbers) == 500);
}

void test_best_one_ends_early() {
    vector<int> numbers = {1, 2, 0};
    assert(longest_rise(numbers) == 2);
}

void test_two_numbers() {
    vector<int> numbers = {1, 2};
    assert(longest_rise(numbers) == 2);
}

void test_negative_numbers() {
    vector<int> numbers = {-3, -5, -2, -4, -1};
    assert(longest_rise(numbers) == 3);
}

void test_best_one_starts_late() {
    vector<int> numbers = {9, 8, 1, 2, 3};
    assert(longest_rise(numbers) == 3);
}

void test_two_rises_mixed() {
    vector<int> numbers = {10, 1, 11, 2, 12, 3, 4};
    assert(longest_rise(numbers) == 4);
}

void test_a_repeat_in_the_middle() {
    vector<int> numbers = {1, 2, 2, 3};
    assert(longest_rise(numbers) == 3);
}

void test_smallest_possible_number() {
    vector<int> numbers = {INT_MIN, 0, 2147483647};
    assert(longest_rise(numbers) == 3);
}

void test_random_1() {
    vector<int> numbers = {9, 1, -8, -3, 12, -2, 10, 15, 11, -7};
    assert(longest_rise(numbers) == 5);
}

void test_random_2() {
    vector<int> numbers = {7, 17, -1, 17, 12, 15, 9, 9};
    assert(longest_rise(numbers) == 3);
}

void test_random_3() {
    vector<int> numbers = {11, 0, 18, 17, 17, 20, -9, 8, -5, 4, 17, 4};
    assert(longest_rise(numbers) == 4);
}

void test_random_4() {
    vector<int> numbers = {-6, -3, 15, 3, 12, -9, 20, -9, 14, 8, 19};
    assert(longest_rise(numbers) == 6);
}

void test_random_5() {
    vector<int> numbers = {16, -1, 19, 8};
    assert(longest_rise(numbers) == 2);
}

void test_random_6() {
    vector<int> numbers = {-6, 2, 19};
    assert(longest_rise(numbers) == 3);
}

void test_random_7() {
    vector<int> numbers = {0, 13, 5, -5, -2, 11, 16, 8};
    assert(longest_rise(numbers) == 4);
}

void test_random_8() {
    vector<int> numbers = {11, 8, -4, 0, -1, 15, 18};
    assert(longest_rise(numbers) == 4);
}

void test_random_9() {
    vector<int> numbers = {13, 5, -3, -1, 14, 11, -5, -7, 9};
    assert(longest_rise(numbers) == 3);
}

void test_random_10() {
    vector<int> numbers = {-2, 13, 20, 19, 11, 4, -4, 9};
    assert(longest_rise(numbers) == 3);
}

void test_random_11() {
    vector<int> numbers = {-7, 20, 17, 15, -1, 11, -3, 20, 16, 18, 17, -7};
    assert(longest_rise(numbers) == 5);
}

void test_random_12() {
    vector<int> numbers = {4, 6, -9, 11, 0};
    assert(longest_rise(numbers) == 3);
}

void test_random_13() {
    vector<int> numbers = {5, 17, 18, -4, 13, 18, 13, -7, 1, 5, 15};
    assert(longest_rise(numbers) == 4);
}

void test_random_14() {
    vector<int> numbers = {7, 15, 15, 5, -4, 0, 10, 5, 14};
    assert(longest_rise(numbers) == 4);
}

void test_random_15() {
    vector<int> numbers = {-9, -6, 7, 15, 2, 7, -1, 4, -8, 11};
    assert(longest_rise(numbers) == 5);
}

void test_random_16() {
    vector<int> numbers = {10, -3, 11};
    assert(longest_rise(numbers) == 2);
}

void test_random_17() {
    vector<int> numbers = {16, 1, 11, -8, 10};
    assert(longest_rise(numbers) == 2);
}

void test_random_18() {
    vector<int> numbers = {20, 13, 8, 14, 4, 14, -8, 6};
    assert(longest_rise(numbers) == 2);
}

void test_random_19() {
    vector<int> numbers = {16, 0, 7};
    assert(longest_rise(numbers) == 2);
}

void test_random_20() {
    vector<int> numbers = {-5, -3, 7, 3, 18, -7, 16, -7, 10, -3, 6, 10};
    assert(longest_rise(numbers) == 5);
}

void test_random_21() {
    vector<int> numbers = {-9, 0, 16, 14, 11, 3, 8, 19, -1, 6, 11};
    assert(longest_rise(numbers) == 5);
}

void test_random_22() {
    vector<int> numbers = {4, -2, -6};
    assert(longest_rise(numbers) == 1);
}

void test_random_23() {
    vector<int> numbers = {8, -9, 19, -2, 17, -4, -1, 1, 12, 18, 14, -2};
    assert(longest_rise(numbers) == 6);
}

void test_random_24() {
    vector<int> numbers = {15, 9, 9, 6, 0, -4};
    assert(longest_rise(numbers) == 1);
}

void test_random_25() {
    vector<int> numbers = {-2, 1, 0, -2, 12, 8, 7, 4, 17, 18, 7, 19};
    assert(longest_rise(numbers) == 6);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_with_repeats, test_all_equal, test_falling,
                               test_one_number, test_a_big_start_isnt_best, test_best_one_ends_early,
                               test_two_numbers, test_negative_numbers, test_best_one_starts_late,
                               test_two_rises_mixed, test_a_repeat_in_the_middle,
                               test_smallest_possible_number, test_random_1, test_random_2,
                               test_random_3, test_random_4, test_random_5, test_random_6,
                               test_random_7, test_random_8, test_random_9, test_random_10,
                               test_random_11, test_random_12, test_random_13, test_random_14,
                               test_random_15, test_random_16, test_random_17, test_random_18,
                               test_random_19, test_random_20, test_random_21, test_random_22,
                               test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
