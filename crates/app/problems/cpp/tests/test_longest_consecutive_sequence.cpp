// Tests for longest_consecutive_sequence.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../longest_consecutive_sequence.cpp"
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
    vector<int> numbers = {100, 4, 200, 1, 3, 2};
    assert(longest_run(numbers) == 4);
}

void test_longer() {
    vector<int> numbers = {0, 3, 7, 2, 5, 8, 4, 6, 0, 1};
    assert(longest_run(numbers) == 9);
}

void test_empty_list() {
    vector<int> numbers = {};
    assert(longest_run(numbers) == 0);
}

void test_the_same_number_twice() {
    vector<int> numbers = {1, 2, 0, 1};
    assert(longest_run(numbers) == 3);
}

void test_negative_numbers() {
    vector<int> numbers = {-2, 5, 0, -1};
    assert(longest_run(numbers) == 3);
}

void test_one_number() {
    vector<int> numbers = {9};
    assert(longest_run(numbers) == 1);
}

void test_nothing_follows() {
    vector<int> numbers = {10, 5, 1};
    assert(longest_run(numbers) == 1);
}

void test_long_list() {
    vector<int> numbers = preon_test::range(300'000, 0, -1);
    assert(longest_run(numbers) == 300'000);
}

void test_all_equal() {
    vector<int> numbers = {4, 4, 4};
    assert(longest_run(numbers) == 1);
}

void test_two_equally_long() {
    vector<int> numbers = {1, 2, 10, 11};
    assert(longest_run(numbers) == 2);
}

void test_the_second_run_is_longer() {
    vector<int> numbers = {1, 2, 3, 10, 11, 12, 13};
    assert(longest_run(numbers) == 4);
}

void test_through_zero() {
    vector<int> numbers = {1, -1, 0, -2, 2};
    assert(longest_run(numbers) == 5);
}

void test_every_other_number() {
    vector<int> numbers = {2, 4, 6, 8};
    assert(longest_run(numbers) == 1);
}

void test_joined_by_the_last_one() {
    vector<int> numbers = {1, 2, 4, 5, 3};
    assert(longest_run(numbers) == 5);
}

void test_big_numbers() {
    vector<int> numbers = {1000000000, -1000000000, 999999999};
    assert(longest_run(numbers) == 2);
}

void test_random_1() {
    vector<int> numbers = {0, 6, 6, 6, -4, 0};
    assert(longest_run(numbers) == 1);
}

void test_random_2() {
    vector<int> numbers = {11, 10, -2};
    assert(longest_run(numbers) == 2);
}

void test_random_3() {
    vector<int> numbers = {6, 1, -4, 5, -1};
    assert(longest_run(numbers) == 2);
}

void test_random_4() {
    vector<int> numbers = {-4, -3, 10, 3, 0, 9, -5, 4, 9, 8};
    assert(longest_run(numbers) == 3);
}

void test_random_5() {
    vector<int> numbers = {4, -1, 7, 11, 11, 0, 1, 5};
    assert(longest_run(numbers) == 3);
}

void test_random_6() {
    vector<int> numbers = {7, -3, 2, 1, -2, 8, 3, 4};
    assert(longest_run(numbers) == 4);
}

void test_random_7() {
    vector<int> numbers = {-1, 6, 3};
    assert(longest_run(numbers) == 1);
}

void test_random_8() {
    vector<int> numbers = {8, 4, 6, 0, 8, -3, 10, 10, -4};
    assert(longest_run(numbers) == 2);
}

void test_random_9() {
    vector<int> numbers = {6, -5, 3, -4};
    assert(longest_run(numbers) == 2);
}

void test_random_10() {
    vector<int> numbers = {4, 12, 0, 5, -1, 3, 8, 7, 1, 2, 1};
    assert(longest_run(numbers) == 7);
}

void test_random_11() {
    vector<int> numbers = {9, 11, 1, -5, 5, -2, 4, -1, 12, 11, 5};
    assert(longest_run(numbers) == 2);
}

void test_random_12() {
    vector<int> numbers = {-3, 1, -3, 2, 8, 10, 12, 10, 11, -2, 0};
    assert(longest_run(numbers) == 3);
}

void test_random_13() {
    vector<int> numbers = {5, 1, 3, -1, 2, 10, 2, 8, 9, 11, 8, 0};
    assert(longest_run(numbers) == 5);
}

void test_random_14() {
    vector<int> numbers = {2, 11, 9, -4, 0, -4, 6, 10, 10, 10, 0, 10};
    assert(longest_run(numbers) == 3);
}

void test_random_15() {
    vector<int> numbers = {1, 8, 4};
    assert(longest_run(numbers) == 1);
}

void test_random_16() {
    vector<int> numbers = {-2, 7, 1, 10, 4, 1, 7, -1, -1, -3, 8, 1};
    assert(longest_run(numbers) == 3);
}

void test_random_17() {
    vector<int> numbers = {5, 0, -5, -2, 6, 2, 5, -1, 1, -3};
    assert(longest_run(numbers) == 6);
}

void test_random_18() {
    vector<int> numbers = {-3, 8, 5, 2, 2, -5};
    assert(longest_run(numbers) == 1);
}

void test_random_19() {
    vector<int> numbers = {12, -5, 12, 1};
    assert(longest_run(numbers) == 1);
}

void test_random_20() {
    vector<int> numbers = {3, 10, 11, -4, 2, 4, -5, 4, 3, 1};
    assert(longest_run(numbers) == 4);
}

void test_random_21() {
    vector<int> numbers = {-3, 9, 8, 3, 10, 8, 9, 5, 4, 11};
    assert(longest_run(numbers) == 4);
}

void test_random_22() {
    vector<int> numbers = {3, 1, 8, 7, 2, 3, 9, 3, 4};
    assert(longest_run(numbers) == 4);
}

void test_random_23() {
    vector<int> numbers = {-2, -4, 9, 2, 3, -5, 11, -3, 8, 8, 8};
    assert(longest_run(numbers) == 4);
}

void test_random_24() {
    vector<int> numbers = {9, 3, 2, 11, 5, -4, 3, 6, 11, 4, -1, 2};
    assert(longest_run(numbers) == 5);
}

void test_random_25() {
    vector<int> numbers = {1, 3, -3, 4, 11, -4, 1, 9, 2, 5, 1, 4};
    assert(longest_run(numbers) == 5);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_longer, test_empty_list, test_the_same_number_twice,
                               test_negative_numbers, test_one_number, test_nothing_follows,
                               test_all_equal, test_two_equally_long, test_the_second_run_is_longer,
                               test_through_zero, test_every_other_number, test_joined_by_the_last_one,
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
