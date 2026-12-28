// Tests for plus_one.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../plus_one.cpp"
#include <cassert>

void test_example() {
    vector<int> digits = {1, 2, 9};
    assert(add_one(digits) == vector<int>{1, 3, 0});
}

void test_simple() {
    vector<int> digits = {4, 3, 2, 1};
    assert(add_one(digits) == vector<int>{4, 3, 2, 2});
}

void test_one_more_digit() {
    vector<int> digits = {9};
    assert(add_one(digits) == vector<int>{1, 0});
}

void test_all_nines() {
    vector<int> digits = {9, 9, 9};
    assert(add_one(digits) == vector<int>{1, 0, 0, 0});
}

void test_zero() {
    vector<int> digits = {0};
    assert(add_one(digits) == vector<int>{1});
}

void test_carrying_on() {
    vector<int> digits = {8, 9, 9, 9};
    assert(add_one(digits) == vector<int>{9, 0, 0, 0});
}

void test_zeros_stay() {
    vector<int> digits = {1, 0, 0};
    assert(add_one(digits) == vector<int>{1, 0, 1});
}

void test_nine_in_the_middle() {
    vector<int> digits = {1, 9, 1};
    assert(add_one(digits) == vector<int>{1, 9, 2});
}

void test_nine_at_the_start() {
    vector<int> digits = {9, 8};
    assert(add_one(digits) == vector<int>{9, 9});
}

void test_nine_before_a_carry() {
    vector<int> digits = {9, 0, 9};
    assert(add_one(digits) == vector<int>{9, 1, 0});
}

void test_too_long_for_an_ordinary_number() {
    vector<int> digits = {9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9};
    assert(add_one(digits) == vector<int>{1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0});
}

void test_random_1() {
    vector<int> digits = {1, 3, 1, 0, 9, 9, 9};
    assert(add_one(digits) == vector<int>{1, 3, 1, 1, 0, 0, 0});
}

void test_random_2() {
    vector<int> digits = {1, 0, 8, 9};
    assert(add_one(digits) == vector<int>{1, 0, 9, 0});
}

void test_random_3() {
    vector<int> digits = {1, 1, 1, 6, 9, 9};
    assert(add_one(digits) == vector<int>{1, 1, 1, 7, 0, 0});
}

void test_random_4() {
    vector<int> digits = {1, 9, 9};
    assert(add_one(digits) == vector<int>{2, 0, 0});
}

void test_random_5() {
    vector<int> digits = {3, 9, 6, 8, 1, 9};
    assert(add_one(digits) == vector<int>{3, 9, 6, 8, 2, 0});
}

void test_random_6() {
    vector<int> digits = {4, 4};
    assert(add_one(digits) == vector<int>{4, 5});
}

void test_random_7() {
    vector<int> digits = {9, 5};
    assert(add_one(digits) == vector<int>{9, 6});
}

void test_random_8() {
    vector<int> digits = {3, 8, 9, 9};
    assert(add_one(digits) == vector<int>{3, 9, 0, 0});
}

void test_random_9() {
    vector<int> digits = {3, 1, 9};
    assert(add_one(digits) == vector<int>{3, 2, 0});
}

void test_random_10() {
    vector<int> digits = {2, 9, 9};
    assert(add_one(digits) == vector<int>{3, 0, 0});
}

void test_random_11() {
    vector<int> digits = {7, 8, 1, 0, 9, 9};
    assert(add_one(digits) == vector<int>{7, 8, 1, 1, 0, 0});
}

void test_random_12() {
    vector<int> digits = {5, 7, 7};
    assert(add_one(digits) == vector<int>{5, 7, 8});
}

void test_random_13() {
    vector<int> digits = {3, 2, 2, 2, 9, 9, 9};
    assert(add_one(digits) == vector<int>{3, 2, 2, 3, 0, 0, 0});
}

void test_random_14() {
    vector<int> digits = {4, 1, 9, 9, 9};
    assert(add_one(digits) == vector<int>{4, 2, 0, 0, 0});
}

void test_random_15() {
    vector<int> digits = {9, 0, 9, 9, 9};
    assert(add_one(digits) == vector<int>{9, 1, 0, 0, 0});
}

void test_random_16() {
    vector<int> digits = {6, 6, 9};
    assert(add_one(digits) == vector<int>{6, 7, 0});
}

void test_random_17() {
    vector<int> digits = {8, 5, 1, 3, 9, 9, 9};
    assert(add_one(digits) == vector<int>{8, 5, 1, 4, 0, 0, 0});
}

void test_random_18() {
    vector<int> digits = {9, 4, 4, 1, 0, 9, 9, 9};
    assert(add_one(digits) == vector<int>{9, 4, 4, 1, 1, 0, 0, 0});
}

void test_random_19() {
    vector<int> digits = {5, 0, 2, 1, 9};
    assert(add_one(digits) == vector<int>{5, 0, 2, 2, 0});
}

void test_random_20() {
    vector<int> digits = {9, 5, 7, 6};
    assert(add_one(digits) == vector<int>{9, 5, 7, 7});
}

void test_random_21() {
    vector<int> digits = {6, 3, 9, 9};
    assert(add_one(digits) == vector<int>{6, 4, 0, 0});
}

void test_random_22() {
    vector<int> digits = {3, 2, 9, 9, 9};
    assert(add_one(digits) == vector<int>{3, 3, 0, 0, 0});
}

void test_random_23() {
    vector<int> digits = {5, 9, 9, 9};
    assert(add_one(digits) == vector<int>{6, 0, 0, 0});
}

void test_random_24() {
    vector<int> digits = {4, 9, 8, 9, 9, 9};
    assert(add_one(digits) == vector<int>{4, 9, 9, 0, 0, 0});
}

void test_random_25() {
    vector<int> digits = {2, 8, 1, 7, 5, 9, 9, 9};
    assert(add_one(digits) == vector<int>{2, 8, 1, 7, 6, 0, 0, 0});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_simple, test_one_more_digit, test_all_nines,
                               test_zero, test_carrying_on, test_zeros_stay, test_nine_in_the_middle,
                               test_nine_at_the_start, test_nine_before_a_carry,
                               test_too_long_for_an_ordinary_number, test_random_1, test_random_2,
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
