// Tests for kth_largest_element_in_an_array.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../kth_largest_element_in_an_array.cpp"
#include <cassert>

void test_example() {
    vector<int> numbers = {3, 2, 1, 5, 6, 4};
    assert(kth_largest(numbers, 2) == 5);
}

void test_equal_numbers_count() {
    vector<int> numbers = {3, 2, 3, 1, 2, 4, 5, 5, 6};
    assert(kth_largest(numbers, 4) == 4);
}

void test_one_number() {
    vector<int> numbers = {1};
    assert(kth_largest(numbers, 1) == 1);
}

void test_the_smallest() {
    vector<int> numbers = {7, 3, 9};
    assert(kth_largest(numbers, 3) == 3);
}

void test_negative_numbers() {
    vector<int> numbers = {-1, -5, -3};
    assert(kth_largest(numbers, 2) == -3);
}

void test_all_equal() {
    vector<int> numbers = {2, 2, 2};
    assert(kth_largest(numbers, 2) == 2);
}

void test_many_numbers() {
    vector<int> numbers;
    for (long long i = 0; i < 100'003; i++) numbers.push_back(i * 7'919 % 100'003);
    assert(kth_largest(numbers, 1'000) == 99'003);
}

void test_the_biggest() {
    vector<int> numbers = {7, 3, 9};
    assert(kth_largest(numbers, 1) == 9);
}

void test_biggest_is_there_twice() {
    vector<int> numbers = {5, 9, 9, 1};
    assert(kth_largest(numbers, 2) == 9);
}

void test_after_two_equal_ones() {
    vector<int> numbers = {5, 9, 9, 1};
    assert(kth_largest(numbers, 3) == 5);
}

void test_already_in_order() {
    vector<int> numbers = {1, 2, 3, 4, 5};
    assert(kth_largest(numbers, 2) == 4);
}

void test_biggest_and_smallest_numbers() {
    vector<int> numbers = {INT_MIN, 2147483647};
    assert(kth_largest(numbers, 2) == INT_MIN);
}

void test_random_1() {
    vector<int> numbers = {10, -1, 4, 13, 12, 19, 17, 9, 14};
    assert(kth_largest(numbers, 3) == 14);
}

void test_random_2() {
    vector<int> numbers = {-4, 19, 0, 14, -4, 15};
    assert(kth_largest(numbers, 5) == -4);
}

void test_random_3() {
    vector<int> numbers = {20, -1, 7, 14};
    assert(kth_largest(numbers, 3) == 7);
}

void test_random_4() {
    vector<int> numbers = {15, 5, -3, 19, 2, 4, -8, 20, 14, 7, -3};
    assert(kth_largest(numbers, 10) == -3);
}

void test_random_5() {
    vector<int> numbers = {19, 7, 2, 20, 20, 2};
    assert(kth_largest(numbers, 6) == 2);
}

void test_random_6() {
    vector<int> numbers = {10, 6, -5, -6, 7, 13};
    assert(kth_largest(numbers, 6) == -6);
}

void test_random_7() {
    vector<int> numbers = {1, 18, 13};
    assert(kth_largest(numbers, 1) == 18);
}

void test_random_8() {
    vector<int> numbers = {-2, 8, 6, -9, 0, -6};
    assert(kth_largest(numbers, 3) == 0);
}

void test_random_9() {
    vector<int> numbers = {0, -2, 7, 19, -5, 10, 0, -1, -9};
    assert(kth_largest(numbers, 5) == 0);
}

void test_random_10() {
    vector<int> numbers = {15, 11, 7, 12, 14, 16, -4};
    assert(kth_largest(numbers, 4) == 12);
}

void test_random_11() {
    vector<int> numbers = {-1, 3, -3, 12, 3, 1};
    assert(kth_largest(numbers, 4) == 1);
}

void test_random_12() {
    vector<int> numbers = {-4, 6};
    assert(kth_largest(numbers, 2) == -4);
}

void test_random_13() {
    vector<int> numbers = {12, -3, 0, 6, -8};
    assert(kth_largest(numbers, 1) == 12);
}

void test_random_14() {
    vector<int> numbers = {12, -1, 20, -5, 3, 6, 6};
    assert(kth_largest(numbers, 3) == 6);
}

void test_random_15() {
    vector<int> numbers = {16, -6, 10, 9, 10, -2, -1, 8, 17, -3, 7};
    assert(kth_largest(numbers, 5) == 9);
}

void test_random_16() {
    vector<int> numbers = {15, -6, 16, 13, 17, 12, -6};
    assert(kth_largest(numbers, 7) == -6);
}

void test_random_17() {
    vector<int> numbers = {7, 19, 0, 11, -3, 4, -9, 0};
    assert(kth_largest(numbers, 2) == 11);
}

void test_random_18() {
    vector<int> numbers = {11, -4, 19, -6, -9, 12, 11, 0};
    assert(kth_largest(numbers, 7) == -6);
}

void test_random_19() {
    vector<int> numbers = {-6, 14, -8, 5, 18, 17, -9};
    assert(kth_largest(numbers, 7) == -9);
}

void test_random_20() {
    vector<int> numbers = {-5, 13, -9, -5, 8, 17, -2};
    assert(kth_largest(numbers, 4) == -2);
}

void test_random_21() {
    vector<int> numbers = {-8, -2, 9, 19, 1, -8};
    assert(kth_largest(numbers, 6) == -8);
}

void test_random_22() {
    vector<int> numbers = {16, 16, 19, 19, 1};
    assert(kth_largest(numbers, 4) == 16);
}

void test_random_23() {
    vector<int> numbers = {17, 7, 14, -1, 17, 3, -5};
    assert(kth_largest(numbers, 1) == 17);
}

void test_random_24() {
    vector<int> numbers = {8, 19, -8, 6, -3, 4, -5, 0, 19};
    assert(kth_largest(numbers, 2) == 19);
}

void test_random_25() {
    vector<int> numbers = {-1, -6, -4, 17, 9};
    assert(kth_largest(numbers, 3) == -1);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_equal_numbers_count, test_one_number,
                               test_the_smallest, test_negative_numbers, test_all_equal,
                               test_the_biggest, test_biggest_is_there_twice, test_after_two_equal_ones,
                               test_already_in_order, test_biggest_and_smallest_numbers, test_random_1,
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
