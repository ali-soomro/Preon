// Tests for best_time_to_buy_and_sell_stock_iv.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../best_time_to_buy_and_sell_stock_iv.cpp"
#include <cassert>

void test_example() {
    vector<int> prices = {3, 2, 6, 5, 0, 3};
    assert(max_profit(2, prices) == 7);
}

void test_once_is_enough() {
    vector<int> prices = {2, 4, 1};
    assert(max_profit(2, prices) == 2);
}

void test_more_than_needed() {
    vector<int> prices = {1, 2, 1, 2, 1, 2};
    assert(max_profit(100, prices) == 3);
}

void test_not_allowed_to_buy() {
    vector<int> prices = {1, 9};
    assert(max_profit(0, prices) == 0);
}

void test_only_once() {
    vector<int> prices = {1, 5, 1, 6};
    assert(max_profit(1, prices) == 5);
}

void test_better_to_wait_through_a_dip() {
    vector<int> prices = {1, 5, 4, 9, 2, 8};
    assert(max_profit(2, prices) == 14);
}

void test_three_times() {
    vector<int> prices = {1, 5, 1, 6, 1, 9};
    assert(max_profit(3, prices) == 17);
}

void test_one_day() {
    vector<int> prices = {5};
    assert(max_profit(1, prices) == 0);
}

void test_twice_beats_once() {
    vector<int> prices = {1, 4, 2, 7};
    assert(max_profit(2, prices) == 8);
}

void test_only_falling() {
    vector<int> prices = {9, 6, 4, 1};
    assert(max_profit(3, prices) == 0);
}

void test_exactly_enough() {
    vector<int> prices = {1, 2, 1, 2, 1, 2};
    assert(max_profit(3, prices) == 3);
}

void test_one_too_few() {
    vector<int> prices = {1, 2, 1, 4, 1, 3};
    assert(max_profit(2, prices) == 5);
}

void test_once_through_everything() {
    vector<int> prices = {1, 5, 4, 9, 2, 8};
    assert(max_profit(1, prices) == 8);
}

void test_never_changes() {
    vector<int> prices = {4, 4, 4};
    assert(max_profit(2, prices) == 0);
}

void test_joining_two_rises() {
    vector<int> prices = {1, 5, 4, 9, 0, 3};
    assert(max_profit(2, prices) == 11);
}

void test_random_1() {
    vector<int> prices = {2, 15, 9};
    assert(max_profit(3, prices) == 13);
}

void test_random_2() {
    vector<int> prices = {4, 17, 9, 13};
    assert(max_profit(3, prices) == 17);
}

void test_random_3() {
    vector<int> prices = {20, 11, 16, 6, 5, 11};
    assert(max_profit(2, prices) == 11);
}

void test_random_4() {
    vector<int> prices = {7, 20, 8, 7, 3};
    assert(max_profit(4, prices) == 13);
}

void test_random_5() {
    vector<int> prices = {15, 3, 10, 3, 4, 6, 14, 11};
    assert(max_profit(1, prices) == 11);
}

void test_random_6() {
    vector<int> prices = {0, 18, 7, 6, 3, 3, 13, 7, 12};
    assert(max_profit(1, prices) == 18);
}

void test_random_7() {
    vector<int> prices = {2, 14, 7, 7, 20, 0, 13, 4};
    assert(max_profit(1, prices) == 18);
}

void test_random_8() {
    vector<int> prices = {6, 1, 3, 0, 20, 3, 18, 15, 12};
    assert(max_profit(1, prices) == 20);
}

void test_random_9() {
    vector<int> prices = {1, 7, 17, 10};
    assert(max_profit(4, prices) == 16);
}

void test_random_10() {
    vector<int> prices = {1, 15, 7, 8, 2, 0, 3, 20};
    assert(max_profit(2, prices) == 34);
}

void test_random_11() {
    vector<int> prices = {5, 4, 19, 1, 17, 13, 1, 1, 2, 18};
    assert(max_profit(4, prices) == 48);
}

void test_random_12() {
    vector<int> prices = {9, 9, 8, 4, 16, 12};
    assert(max_profit(1, prices) == 12);
}

void test_random_13() {
    vector<int> prices = {9, 20, 3, 0};
    assert(max_profit(2, prices) == 11);
}

void test_random_14() {
    vector<int> prices = {17, 20, 16, 8, 3, 3, 20, 15, 18, 3, 7};
    assert(max_profit(2, prices) == 21);
}

void test_random_15() {
    vector<int> prices = {13, 7, 20, 8, 11, 14, 3, 15, 11};
    assert(max_profit(3, prices) == 31);
}

void test_random_16() {
    vector<int> prices = {8, 2, 19, 13, 4, 17, 8};
    assert(max_profit(2, prices) == 30);
}

void test_random_17() {
    vector<int> prices = {5, 2, 11, 1, 7, 19, 4, 16, 15, 6, 13};
    assert(max_profit(4, prices) == 46);
}

void test_random_18() {
    vector<int> prices = {1, 11, 2};
    assert(max_profit(1, prices) == 10);
}

void test_random_19() {
    vector<int> prices = {18, 4, 19, 16, 20, 4};
    assert(max_profit(2, prices) == 19);
}

void test_random_20() {
    vector<int> prices = {18, 15, 1, 13, 17, 16, 3, 1, 6};
    assert(max_profit(1, prices) == 16);
}

void test_random_21() {
    vector<int> prices = {7, 3, 11, 4, 8, 11, 17, 4};
    assert(max_profit(2, prices) == 21);
}

void test_random_22() {
    vector<int> prices = {4, 3, 1, 7, 16, 5, 14};
    assert(max_profit(3, prices) == 24);
}

void test_random_23() {
    vector<int> prices = {9, 10, 12, 18, 10};
    assert(max_profit(4, prices) == 9);
}

void test_random_24() {
    vector<int> prices = {3, 9, 11};
    assert(max_profit(1, prices) == 8);
}

void test_random_25() {
    vector<int> prices = {20, 11, 12, 2, 20, 19, 2, 11, 10, 12, 20};
    assert(max_profit(4, prices) == 38);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_once_is_enough, test_more_than_needed,
                               test_not_allowed_to_buy, test_only_once,
                               test_better_to_wait_through_a_dip, test_three_times, test_one_day,
                               test_twice_beats_once, test_only_falling, test_exactly_enough,
                               test_one_too_few, test_once_through_everything, test_never_changes,
                               test_joining_two_rises, test_random_1, test_random_2, test_random_3,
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
