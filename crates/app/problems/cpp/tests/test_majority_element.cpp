// Tests for majority_element.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../majority_element.cpp"
#include <cassert>

void test_example() {
    vector<int> numbers = {2, 2, 1, 1, 1, 2, 2};
    assert(majority(numbers) == 2);
}

void test_three() {
    vector<int> numbers = {3, 2, 3};
    assert(majority(numbers) == 3);
}

void test_one_number() {
    vector<int> numbers = {9};
    assert(majority(numbers) == 9);
}

void test_not_at_the_start() {
    vector<int> numbers = {1, 1, 5, 5, 5};
    assert(majority(numbers) == 5);
}

void test_negative() {
    vector<int> numbers = {-1, 4, -1};
    assert(majority(numbers) == -1);
}

void test_not_at_the_end() {
    vector<int> numbers = {1, 1, 2};
    assert(majority(numbers) == 1);
}

void test_spread_out() {
    vector<int> numbers = {6, 5, 6, 4, 6, 6, 5};
    assert(majority(numbers) == 6);
}

void test_zero_counts() {
    vector<int> numbers = {0, 0, 1};
    assert(majority(numbers) == 0);
}

void test_two_equal() {
    vector<int> numbers = {6, 6};
    assert(majority(numbers) == 6);
}

void test_all_equal() {
    vector<int> numbers = {5, 5, 5, 5};
    assert(majority(numbers) == 5);
}

void test_others_first() {
    vector<int> numbers = {1, 2, 3, 9, 9, 9, 9};
    assert(majority(numbers) == 9);
}

void test_taking_turns() {
    vector<int> numbers = {7, 1, 7, 2, 7};
    assert(majority(numbers) == 7);
}

void test_not_the_biggest() {
    vector<int> numbers = {100, 2, 2};
    assert(majority(numbers) == 2);
}

void test_big_numbers() {
    vector<int> numbers = {-1000000000, 1000000000, -1000000000};
    assert(majority(numbers) == -1000000000);
}

void test_random_1() {
    vector<int> numbers = {3};
    assert(majority(numbers) == 3);
}

void test_random_2() {
    vector<int> numbers = {7, 7, 3, -4, 7, 19, 7, 7};
    assert(majority(numbers) == 7);
}

void test_random_3() {
    vector<int> numbers = {0, -6, 17, -6, -6, 2, -6, 13, 5, -6, -6, -7, -6};
    assert(majority(numbers) == -6);
}

void test_random_4() {
    vector<int> numbers = {15, -7, 15, -7, 15, 15, 10, -8, 15, 15};
    assert(majority(numbers) == 15);
}

void test_random_5() {
    vector<int> numbers = {-4, 16, -4, 10, 17, -4, 2, -4, -4};
    assert(majority(numbers) == -4);
}

void test_random_6() {
    vector<int> numbers = {2, 2, 2, 2, 17, -5, 2, 5, -6};
    assert(majority(numbers) == 2);
}

void test_random_7() {
    vector<int> numbers = {19, 1, 11, 12, 1, -5, 1, 1, 1, 7, 1, 1};
    assert(majority(numbers) == 1);
}

void test_random_8() {
    vector<int> numbers = {17, 6, 17};
    assert(majority(numbers) == 17);
}

void test_random_9() {
    vector<int> numbers = {-6, 19, -6, -6, -6, 13, -6, -6, -6, -6, -6, -6, 15, 10};
    assert(majority(numbers) == -6);
}

void test_random_10() {
    vector<int> numbers = {20, 16, 16, 16, 9, 16, 20, 17, 16, 16};
    assert(majority(numbers) == 16);
}

void test_random_11() {
    vector<int> numbers = {13, 15, 13};
    assert(majority(numbers) == 13);
}

void test_random_12() {
    vector<int> numbers = {-6, -6, -6, -4, 2, 2, -6};
    assert(majority(numbers) == -6);
}

void test_random_13() {
    vector<int> numbers = {5, 5, 10, -7, 5, 6, 5, 5, 5, 0, 5, 5, 5, 17};
    assert(majority(numbers) == 5);
}

void test_random_14() {
    vector<int> numbers = {-9, -9, -9, -8, 5, 0, 19, -9, -9, -9, -6};
    assert(majority(numbers) == -9);
}

void test_random_15() {
    vector<int> numbers = {2, 14, 7, 11, 2, 2, 2, 2, 2, 2, 19};
    assert(majority(numbers) == 2);
}

void test_random_16() {
    vector<int> numbers = {-2, 4, -2, -2, 9};
    assert(majority(numbers) == -2);
}

void test_random_17() {
    vector<int> numbers = {-6, 0, 0, 0, 0};
    assert(majority(numbers) == 0);
}

void test_random_18() {
    vector<int> numbers = {4};
    assert(majority(numbers) == 4);
}

void test_random_19() {
    vector<int> numbers = {-4, 7, -5, -4, -4, -4, 8, -7, -4};
    assert(majority(numbers) == -4);
}

void test_random_20() {
    vector<int> numbers = {-6, -6, 9, -6};
    assert(majority(numbers) == -6);
}

void test_random_21() {
    vector<int> numbers = {1, -3, 1, 1, 4, 1, 1, 1, 2, 1, 20, 13};
    assert(majority(numbers) == 1);
}

void test_random_22() {
    vector<int> numbers = {15, 15, -2, 15, 15, -8, 15, -6};
    assert(majority(numbers) == 15);
}

void test_random_23() {
    vector<int> numbers = {-6, -6, 20, -6, -6, -7, 11, -6};
    assert(majority(numbers) == -6);
}

void test_random_24() {
    vector<int> numbers = {-1, 7, 7, 7};
    assert(majority(numbers) == 7);
}

void test_random_25() {
    vector<int> numbers = {10, 10};
    assert(majority(numbers) == 10);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_three, test_one_number, test_not_at_the_start,
                               test_negative, test_not_at_the_end, test_spread_out, test_zero_counts,
                               test_two_equal, test_all_equal, test_others_first, test_taking_turns,
                               test_not_the_biggest, test_random_1, test_random_2, test_random_3,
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
