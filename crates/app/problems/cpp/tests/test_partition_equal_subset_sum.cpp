// Tests for partition_equal_subset_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../partition_equal_subset_sum.cpp"
#include <cassert>

void test_example() {
    vector<int> numbers = {1, 5, 11, 5};
    assert(can_partition(numbers) == true);
}

void test_impossible() {
    vector<int> numbers = {1, 2, 3, 5};
    assert(can_partition(numbers) == false);
}

void test_two_equal() {
    vector<int> numbers = {4, 4};
    assert(can_partition(numbers) == true);
}

void test_one_number() {
    vector<int> numbers = {2};
    assert(can_partition(numbers) == false);
}

void test_even_but_impossible() {
    vector<int> numbers = {1, 1, 4};
    assert(can_partition(numbers) == false);
}

void test_biggest_first_is_wrong() {
    vector<int> numbers = {2, 2, 2, 2, 3, 3};
    assert(can_partition(numbers) == true);
}

void test_many_numbers() {
    vector<int> numbers = {100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 98};
    assert(can_partition(numbers) == false);
}

void test_not_by_the_biggest_first() {
    vector<int> numbers = {3, 3, 2, 2, 2};
    assert(can_partition(numbers) == true);
}

void test_several_small_ones() {
    vector<int> numbers = {5, 4, 3, 2, 2, 2, 2};
    assert(can_partition(numbers) == true);
}

void test_two_different() {
    vector<int> numbers = {1, 3};
    assert(can_partition(numbers) == false);
}

void test_one_against_all() {
    vector<int> numbers = {10, 1, 2, 3, 4};
    assert(can_partition(numbers) == true);
}

void test_one_is_too_big() {
    vector<int> numbers = {20, 1, 2, 3};
    assert(can_partition(numbers) == false);
}

void test_a_number_only_counts_once() {
    vector<int> numbers = {1, 2, 5};
    assert(can_partition(numbers) == false);
}

void test_only_even_numbers() {
    vector<int> numbers = {2, 4, 4};
    assert(can_partition(numbers) == false);
}

void test_odd_count_of_equal_numbers() {
    vector<int> numbers = {4, 4, 4};
    assert(can_partition(numbers) == false);
}

void test_random_1() {
    vector<int> numbers = {15, 7, 6, 11, 6};
    assert(can_partition(numbers) == false);
}

void test_random_2() {
    vector<int> numbers = {13, 1, 13, 1};
    assert(can_partition(numbers) == true);
}

void test_random_3() {
    vector<int> numbers = {9, 3, 7};
    assert(can_partition(numbers) == false);
}

void test_random_4() {
    vector<int> numbers = {3, 11, 15, 14, 8, 11};
    assert(can_partition(numbers) == false);
}

void test_random_5() {
    vector<int> numbers = {15, 3, 8, 8, 12, 12, 2, 3};
    assert(can_partition(numbers) == false);
}

void test_random_6() {
    vector<int> numbers = {8, 4, 14, 13, 7, 14, 4};
    assert(can_partition(numbers) == true);
}

void test_random_7() {
    vector<int> numbers = {5, 7, 2, 13, 11, 6, 8, 3};
    assert(can_partition(numbers) == false);
}

void test_random_8() {
    vector<int> numbers = {7, 8, 1, 4};
    assert(can_partition(numbers) == false);
}

void test_random_9() {
    vector<int> numbers = {8, 12, 13, 15, 3};
    assert(can_partition(numbers) == false);
}

void test_random_10() {
    vector<int> numbers = {1, 7, 5, 5, 9, 10};
    assert(can_partition(numbers) == false);
}

void test_random_11() {
    vector<int> numbers = {15, 3, 2, 11, 1};
    assert(can_partition(numbers) == true);
}

void test_random_12() {
    vector<int> numbers = {3, 15, 12, 12, 12};
    assert(can_partition(numbers) == true);
}

void test_random_13() {
    vector<int> numbers = {13, 4, 5, 3, 2, 14};
    assert(can_partition(numbers) == false);
}

void test_random_14() {
    vector<int> numbers = {13, 11, 13, 1};
    assert(can_partition(numbers) == false);
}

void test_random_15() {
    vector<int> numbers = {9, 11, 13, 3, 3, 15, 9};
    assert(can_partition(numbers) == false);
}

void test_random_16() {
    vector<int> numbers = {12, 12, 15, 3, 14, 12};
    assert(can_partition(numbers) == false);
}

void test_random_17() {
    vector<int> numbers = {1, 6, 14};
    assert(can_partition(numbers) == false);
}

void test_random_18() {
    vector<int> numbers = {12, 6, 15, 14, 5};
    assert(can_partition(numbers) == true);
}

void test_random_19() {
    vector<int> numbers = {5, 10, 3, 6, 6};
    assert(can_partition(numbers) == true);
}

void test_random_20() {
    vector<int> numbers = {2, 1, 4, 4, 13, 2, 6};
    assert(can_partition(numbers) == true);
}

void test_random_21() {
    vector<int> numbers = {13, 13, 3, 7, 1, 11, 1, 3};
    assert(can_partition(numbers) == true);
}

void test_random_22() {
    vector<int> numbers = {7, 5, 5, 8, 10, 2, 13};
    assert(can_partition(numbers) == true);
}

void test_random_23() {
    vector<int> numbers = {15, 9, 15, 7, 11, 1, 6, 4};
    assert(can_partition(numbers) == true);
}

void test_random_24() {
    vector<int> numbers = {1, 3, 4, 12, 9, 9};
    assert(can_partition(numbers) == true);
}

void test_random_25() {
    vector<int> numbers = {8, 14, 6, 1, 1};
    assert(can_partition(numbers) == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_impossible, test_two_equal, test_one_number,
                               test_even_but_impossible, test_biggest_first_is_wrong, test_many_numbers,
                               test_not_by_the_biggest_first, test_several_small_ones,
                               test_two_different, test_one_against_all, test_one_is_too_big,
                               test_a_number_only_counts_once, test_only_even_numbers,
                               test_odd_count_of_equal_numbers, test_random_1, test_random_2,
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
