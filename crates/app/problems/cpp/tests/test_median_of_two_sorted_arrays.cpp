// Tests for median_of_two_sorted_arrays.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../median_of_two_sorted_arrays.cpp"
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
    vector<int> first = {1, 3};
    vector<int> second = {2};
    assert(median(first, second) == 2.0);
}

void test_between_two() {
    vector<int> first = {1, 2};
    vector<int> second = {3, 4};
    assert(median(first, second) == 2.5);
}

void test_one_is_empty() {
    vector<int> first = {};
    vector<int> second = {1};
    assert(median(first, second) == 1.0);
}

void test_the_other_is_empty() {
    vector<int> first = {2, 3};
    vector<int> second = {};
    assert(median(first, second) == 2.5);
}

void test_all_equal() {
    vector<int> first = {0, 0};
    vector<int> second = {0, 0};
    assert(median(first, second) == 0.0);
}

void test_very_different_lengths() {
    vector<int> first = {1};
    vector<int> second = {2, 3, 4, 5, 6};
    assert(median(first, second) == 3.5);
}

void test_far_apart() {
    vector<int> first = {100, 200};
    vector<int> second = {1, 2, 3};
    assert(median(first, second) == 3.0);
}

void test_negative_numbers() {
    vector<int> first = {-5, -1};
    vector<int> second = {-3};
    assert(median(first, second) == -3.0);
}

void test_few_looks() {
    vector<int> first = preon_test::range(0, 1'000'000, 2), second = preon_test::range(1, 1'000'000, 2);
    for (int i = 0; i < 100'000; i++) {
        first[0] = -i;
        assert(median(first, second) == 499'999.5);
    }
}

void test_first_is_much_longer() {
    vector<int> first = {1, 2, 3, 4, 5, 6};
    vector<int> second = {100};
    assert(median(first, second) == 4.0);
}

void test_one_each() {
    vector<int> first = {1};
    vector<int> second = {2};
    assert(median(first, second) == 1.5);
}

void test_all_of_the_second_is_smaller() {
    vector<int> first = {5, 6, 7};
    vector<int> second = {1, 2};
    assert(median(first, second) == 5.0);
}

void test_inside_the_other() {
    vector<int> first = {1, 9};
    vector<int> second = {4, 5};
    assert(median(first, second) == 4.5);
}

void test_negative_average() {
    vector<int> first = {-3};
    vector<int> second = {-2};
    assert(median(first, second) == -2.5);
}

void test_around_zero() {
    vector<int> first = {-1};
    vector<int> second = {2};
    assert(median(first, second) == 0.5);
}

void test_very_big_numbers() {
    vector<int> first = {2147483647};
    vector<int> second = {2147483645};
    assert(median(first, second) == 2147483646.0);
}

void test_random_1() {
    vector<int> first = {-9, -5, 10, 21, 28};
    vector<int> second = {-14, -13, 0, 13, 22};
    assert(median(first, second) == 5.0);
}

void test_random_2() {
    vector<int> first = {-10, 10, 18, 24, 28};
    vector<int> second = {-3, 0, 2, 3, 19};
    assert(median(first, second) == 6.5);
}

void test_random_3() {
    vector<int> first = {8, 11, 16, 16, 22, 26};
    vector<int> second = {-12, -5, 0, 11, 21, 29, 30};
    assert(median(first, second) == 16.0);
}

void test_random_4() {
    vector<int> first = {17};
    vector<int> second = {-10, -3, 1, 8, 11, 25, 26};
    assert(median(first, second) == 9.5);
}

void test_random_5() {
    vector<int> first = {-4, 0, 3};
    vector<int> second = {-19, -17, -11, 0, 15, 17, 26};
    assert(median(first, second) == 0.0);
}

void test_random_6() {
    vector<int> first = {};
    vector<int> second = {1, 18};
    assert(median(first, second) == 9.5);
}

void test_random_7() {
    vector<int> first = {-16, -16, 4, 7, 20};
    vector<int> second = {-14, -14, 6, 12, 23};
    assert(median(first, second) == 5.0);
}

void test_random_8() {
    vector<int> first = {-16, -2, 1, 11, 26, 27, 29};
    vector<int> second = {-11, -5, 16, 19, 29, 30};
    assert(median(first, second) == 16.0);
}

void test_random_9() {
    vector<int> first = {};
    vector<int> second = {-6, -2, 6};
    assert(median(first, second) == -2.0);
}

void test_random_10() {
    vector<int> first = {6, 19};
    vector<int> second = {-18, 17};
    assert(median(first, second) == 11.5);
}

void test_random_11() {
    vector<int> first = {};
    vector<int> second = {-20, -5, 26};
    assert(median(first, second) == -5.0);
}

void test_random_12() {
    vector<int> first = {-16, -10, 5, 25, 26};
    vector<int> second = {-2, 7, 14, 15, 19};
    assert(median(first, second) == 10.5);
}

void test_random_13() {
    vector<int> first = {-15, 9, 27};
    vector<int> second = {-17, -14};
    assert(median(first, second) == -14.0);
}

void test_random_14() {
    vector<int> first = {-7, 4};
    vector<int> second = {-7, -2};
    assert(median(first, second) == -4.5);
}

void test_random_15() {
    vector<int> first = {-13, -6, -6, 1, 3, 8};
    vector<int> second = {-13, 3, 4, 5, 11};
    assert(median(first, second) == 3.0);
}

void test_random_16() {
    vector<int> first = {-14, -11};
    vector<int> second = {-7};
    assert(median(first, second) == -11.0);
}

void test_random_17() {
    vector<int> first = {-6, 7, 9, 11};
    vector<int> second = {-13};
    assert(median(first, second) == 7.0);
}

void test_random_18() {
    vector<int> first = {24};
    vector<int> second = {-13, -5, 15, 24, 30};
    assert(median(first, second) == 19.5);
}

void test_random_19() {
    vector<int> first = {-19, 3, 4, 12, 21, 26};
    vector<int> second = {9, 18};
    assert(median(first, second) == 10.5);
}

void test_random_20() {
    vector<int> first = {-14, 24};
    vector<int> second = {-17, 1, 9, 18, 21, 23, 30};
    assert(median(first, second) == 18.0);
}

void test_random_21() {
    vector<int> first = {26};
    vector<int> second = {-17, -13, -9, 0, 5, 13, 20};
    assert(median(first, second) == 2.5);
}

void test_random_22() {
    vector<int> first = {26};
    vector<int> second = {-15, 27};
    assert(median(first, second) == 26.0);
}

void test_random_23() {
    vector<int> first = {};
    vector<int> second = {-18, 8, 20, 21, 23, 29};
    assert(median(first, second) == 20.5);
}

void test_random_24() {
    vector<int> first = {-3, 1, 12};
    vector<int> second = {};
    assert(median(first, second) == 1.0);
}

void test_random_25() {
    vector<int> first = {19};
    vector<int> second = {3, 24};
    assert(median(first, second) == 19.0);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_between_two, test_one_is_empty,
                               test_the_other_is_empty, test_all_equal, test_very_different_lengths,
                               test_far_apart, test_negative_numbers, test_first_is_much_longer,
                               test_one_each, test_all_of_the_second_is_smaller, test_inside_the_other,
                               test_negative_average, test_around_zero, test_very_big_numbers,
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
