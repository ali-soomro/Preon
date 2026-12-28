// Tests for summary_ranges.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../summary_ranges.cpp"
#include <cassert>

void test_example() {
    vector<int> numbers = {0, 1, 2, 4, 5, 7};
    assert(describe(numbers) == vector<string>{"0->2", "4->5", "7"});
}

void test_singles_in_between() {
    vector<int> numbers = {0, 2, 3, 4, 6, 8, 9};
    assert(describe(numbers) == vector<string>{"0", "2->4", "6", "8->9"});
}

void test_empty_list() {
    vector<int> numbers = {};
    assert(describe(numbers) == vector<string>{});
}

void test_one_number() {
    vector<int> numbers = {5};
    assert(describe(numbers) == vector<string>{"5"});
}

void test_one_range() {
    vector<int> numbers = {1, 2, 3};
    assert(describe(numbers) == vector<string>{"1->3"});
}

void test_negative_numbers() {
    vector<int> numbers = {-3, -2, 0};
    assert(describe(numbers) == vector<string>{"-3->-2", "0"});
}

void test_two_that_follow() {
    vector<int> numbers = {4, 5};
    assert(describe(numbers) == vector<string>{"4->5"});
}

void test_two_that_dont() {
    vector<int> numbers = {4, 6};
    assert(describe(numbers) == vector<string>{"4", "6"});
}

void test_one_on_its_own_at_the_start() {
    vector<int> numbers = {1, 3, 4};
    assert(describe(numbers) == vector<string>{"1", "3->4"});
}

void test_one_on_its_own_at_the_end() {
    vector<int> numbers = {1, 2, 4};
    assert(describe(numbers) == vector<string>{"1->2", "4"});
}

void test_through_zero() {
    vector<int> numbers = {-1, 0, 1};
    assert(describe(numbers) == vector<string>{"-1->1"});
}

void test_none_follow() {
    vector<int> numbers = {1, 3, 5, 7};
    assert(describe(numbers) == vector<string>{"1", "3", "5", "7"});
}

void test_smallest_and_biggest_numbers() {
    vector<int> numbers = {INT_MIN, -2147483647, 2147483647};
    assert(describe(numbers) == vector<string>{"-2147483648->-2147483647", "2147483647"});
}

void test_random_1() {
    vector<int> numbers = {-7, -5, -3, 0, 1, 3, 4, 5, 6, 9, 10, 15};
    assert(describe(numbers) == vector<string>{"-7", "-5", "-3", "0->1", "3->6", "9->10", "15"});
}

void test_random_2() {
    vector<int> numbers = {-6, -5, 4, 6, 8, 9, 12, 14};
    assert(describe(numbers) == vector<string>{"-6->-5", "4", "6", "8->9", "12", "14"});
}

void test_random_3() {
    vector<int> numbers = {-3, -1, 5};
    assert(describe(numbers) == vector<string>{"-3", "-1", "5"});
}

void test_random_4() {
    vector<int> numbers = {0, 2, 3, 7, 15};
    assert(describe(numbers) == vector<string>{"0", "2->3", "7", "15"});
}

void test_random_5() {
    vector<int> numbers = {-5, -4, -1, 1, 2, 3, 4, 5, 10, 13, 15};
    assert(describe(numbers) == vector<string>{"-5->-4", "-1", "1->5", "10", "13", "15"});
}

void test_random_6() {
    vector<int> numbers = {-5, 0, 1, 3, 6, 7, 8, 9, 12, 15};
    assert(describe(numbers) == vector<string>{"-5", "0->1", "3", "6->9", "12", "15"});
}

void test_random_7() {
    vector<int> numbers = {3, 7, 12};
    assert(describe(numbers) == vector<string>{"3", "7", "12"});
}

void test_random_8() {
    vector<int> numbers = {-8, -4, 2, 3, 11, 15};
    assert(describe(numbers) == vector<string>{"-8", "-4", "2->3", "11", "15"});
}

void test_random_9() {
    vector<int> numbers = {-5, -3, -2, 1, 6, 9, 10, 11, 13};
    assert(describe(numbers) == vector<string>{"-5", "-3->-2", "1", "6", "9->11", "13"});
}

void test_random_10() {
    vector<int> numbers = {-1, 1, 3, 5, 7, 13, 15};
    assert(describe(numbers) == vector<string>{"-1", "1", "3", "5", "7", "13", "15"});
}

void test_random_11() {
    vector<int> numbers = {-7, -6, -1, 2, 3, 6, 8, 9, 10, 11, 13, 15};
    assert(describe(numbers) == vector<string>{"-7->-6", "-1", "2->3", "6", "8->11", "13", "15"});
}

void test_random_12() {
    vector<int> numbers = {-8, -7, -4, -3, 0, 2, 7, 9, 10, 11, 12, 13};
    assert(describe(numbers) == vector<string>{"-8->-7", "-4->-3", "0", "2", "7", "9->13"});
}

void test_random_13() {
    vector<int> numbers = {-2, 5};
    assert(describe(numbers) == vector<string>{"-2", "5"});
}

void test_random_14() {
    vector<int> numbers = {-8, -7, -4, 1, 2, 4, 5, 11, 13, 14};
    assert(describe(numbers) == vector<string>{"-8->-7", "-4", "1->2", "4->5", "11", "13->14"});
}

void test_random_15() {
    vector<int> numbers = {-6, 0, 2, 3, 9};
    assert(describe(numbers) == vector<string>{"-6", "0", "2->3", "9"});
}

void test_random_16() {
    vector<int> numbers = {-7, -4, -3, -2, 1, 2, 4, 6, 15};
    assert(describe(numbers) == vector<string>{"-7", "-4->-2", "1->2", "4", "6", "15"});
}

void test_random_17() {
    vector<int> numbers = {-7, 12};
    assert(describe(numbers) == vector<string>{"-7", "12"});
}

void test_random_18() {
    vector<int> numbers = {-8, -6, -4, -3, 2, 8};
    assert(describe(numbers) == vector<string>{"-8", "-6", "-4->-3", "2", "8"});
}

void test_random_19() {
    vector<int> numbers = {-5, -4, -2, -1, 0, 1, 3, 6, 12, 14};
    assert(describe(numbers) == vector<string>{"-5->-4", "-2->1", "3", "6", "12", "14"});
}

void test_random_20() {
    vector<int> numbers = {-7, -2, -1, 0, 1, 2, 3, 4, 5, 7, 11, 13};
    assert(describe(numbers) == vector<string>{"-7", "-2->5", "7", "11", "13"});
}

void test_random_21() {
    vector<int> numbers = {-5, 4, 10};
    assert(describe(numbers) == vector<string>{"-5", "4", "10"});
}

void test_random_22() {
    vector<int> numbers = {-8, -6, -5, -4, -2, 0, 1, 2, 3, 12, 13, 15};
    assert(describe(numbers) == vector<string>{"-8", "-6->-4", "-2", "0->3", "12->13", "15"});
}

void test_random_23() {
    vector<int> numbers = {-7, -2, 3, 6, 8, 11, 12, 15};
    assert(describe(numbers) == vector<string>{"-7", "-2", "3", "6", "8", "11->12", "15"});
}

void test_random_24() {
    vector<int> numbers = {-6, -5, -4, -1, 0, 6, 7, 9, 11, 14};
    assert(describe(numbers) == vector<string>{"-6->-4", "-1->0", "6->7", "9", "11", "14"});
}

void test_random_25() {
    vector<int> numbers = {-5, 6};
    assert(describe(numbers) == vector<string>{"-5", "6"});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_singles_in_between, test_empty_list, test_one_number,
                               test_one_range, test_negative_numbers, test_two_that_follow,
                               test_two_that_dont, test_one_on_its_own_at_the_start,
                               test_one_on_its_own_at_the_end, test_through_zero, test_none_follow,
                               test_smallest_and_biggest_numbers, test_random_1, test_random_2,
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
