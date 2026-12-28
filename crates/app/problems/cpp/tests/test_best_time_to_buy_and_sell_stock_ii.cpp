// Tests for best_time_to_buy_and_sell_stock_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../best_time_to_buy_and_sell_stock_ii.cpp"
#include <cassert>

void test_example() {
    vector<int> prices = {7, 1, 5, 3, 6, 4};
    assert(max_profit(prices) == 7);
}

void test_only_rising() {
    vector<int> prices = {1, 2, 3, 4, 5};
    assert(max_profit(prices) == 4);
}

void test_only_falling() {
    vector<int> prices = {7, 6, 4, 3, 1};
    assert(max_profit(prices) == 0);
}

void test_one_day() {
    vector<int> prices = {5};
    assert(max_profit(prices) == 0);
}

void test_never_changes() {
    vector<int> prices = {3, 3, 3};
    assert(max_profit(prices) == 0);
}

void test_up_and_down() {
    vector<int> prices = {1, 9, 1, 9};
    assert(max_profit(prices) == 16);
}

void test_flat_in_the_middle() {
    vector<int> prices = {2, 5, 5, 8};
    assert(max_profit(prices) == 6);
}

void test_two_days() {
    vector<int> prices = {3, 8};
    assert(max_profit(prices) == 5);
}

void test_two_falling_days() {
    vector<int> prices = {8, 3};
    assert(max_profit(prices) == 0);
}

void test_falls_and_then_rises() {
    vector<int> prices = {5, 3, 1, 4, 6};
    assert(max_profit(prices) == 5);
}

void test_small_dips() {
    vector<int> prices = {1, 4, 3, 6, 5, 9};
    assert(max_profit(prices) == 10);
}

void test_free_shares() {
    vector<int> prices = {0, 5, 0, 5};
    assert(max_profit(prices) == 10);
}

void test_many_days() {
    vector<int> prices = {1, 2, 4, 2, 5, 7, 2, 4, 9, 0};
    assert(max_profit(prices) == 15);
}

void test_random_1() {
    vector<int> prices = {3, 6, 11, 16, 13};
    assert(max_profit(prices) == 13);
}

void test_random_2() {
    vector<int> prices = {8, 15, 8, 1, 11, 6, 15};
    assert(max_profit(prices) == 26);
}

void test_random_3() {
    vector<int> prices = {5, 14, 1, 12, 10, 10};
    assert(max_profit(prices) == 20);
}

void test_random_4() {
    vector<int> prices = {8, 0, 8, 10};
    assert(max_profit(prices) == 10);
}

void test_random_5() {
    vector<int> prices = {12, 5};
    assert(max_profit(prices) == 0);
}

void test_random_6() {
    vector<int> prices = {14, 4, 15, 12};
    assert(max_profit(prices) == 11);
}

void test_random_7() {
    vector<int> prices = {7, 10, 11, 12, 4, 18, 17};
    assert(max_profit(prices) == 19);
}

void test_random_8() {
    vector<int> prices = {11, 11, 6, 1, 8, 16};
    assert(max_profit(prices) == 15);
}

void test_random_9() {
    vector<int> prices = {10, 14, 10, 11, 11, 10, 4, 13, 8};
    assert(max_profit(prices) == 14);
}

void test_random_10() {
    vector<int> prices = {13, 11, 1, 4, 12, 3, 17};
    assert(max_profit(prices) == 25);
}

void test_random_11() {
    vector<int> prices = {12, 11, 4};
    assert(max_profit(prices) == 0);
}

void test_random_12() {
    vector<int> prices = {5, 17};
    assert(max_profit(prices) == 12);
}

void test_random_13() {
    vector<int> prices = {12, 10, 12};
    assert(max_profit(prices) == 2);
}

void test_random_14() {
    vector<int> prices = {14, 3, 11};
    assert(max_profit(prices) == 8);
}

void test_random_15() {
    vector<int> prices = {13, 19, 7};
    assert(max_profit(prices) == 6);
}

void test_random_16() {
    vector<int> prices = {4, 18, 1, 19, 10, 11, 8};
    assert(max_profit(prices) == 33);
}

void test_random_17() {
    vector<int> prices = {7, 17, 16, 4, 16, 3, 15};
    assert(max_profit(prices) == 34);
}

void test_random_18() {
    vector<int> prices = {20, 16, 13, 7, 5};
    assert(max_profit(prices) == 0);
}

void test_random_19() {
    vector<int> prices = {13, 18};
    assert(max_profit(prices) == 5);
}

void test_random_20() {
    vector<int> prices = {4, 9, 11};
    assert(max_profit(prices) == 7);
}

void test_random_21() {
    vector<int> prices = {9, 9, 16, 18, 17};
    assert(max_profit(prices) == 9);
}

void test_random_22() {
    vector<int> prices = {17, 8, 17, 2, 9, 19, 4, 0};
    assert(max_profit(prices) == 26);
}

void test_random_23() {
    vector<int> prices = {9, 20, 12, 6, 10, 13, 16, 7, 13};
    assert(max_profit(prices) == 27);
}

void test_random_24() {
    vector<int> prices = {11, 5, 4, 15, 11};
    assert(max_profit(prices) == 11);
}

void test_random_25() {
    vector<int> prices = {3, 11, 2, 12, 13, 14, 17};
    assert(max_profit(prices) == 23);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_only_rising, test_only_falling, test_one_day,
                               test_never_changes, test_up_and_down, test_flat_in_the_middle,
                               test_two_days, test_two_falling_days, test_falls_and_then_rises,
                               test_small_dips, test_free_shares, test_many_days, test_random_1,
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
