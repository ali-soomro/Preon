// Tests for best_time_to_buy_and_sell_stock_iii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../best_time_to_buy_and_sell_stock_iii.cpp"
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
    vector<int> prices = {3, 3, 5, 0, 0, 3, 1, 4};
    assert(max_profit(prices) == 6);
}

void test_once_is_enough() {
    vector<int> prices = {1, 2, 3, 4, 5};
    assert(max_profit(prices) == 4);
}

void test_only_falling() {
    vector<int> prices = {7, 6, 4, 3, 1};
    assert(max_profit(prices) == 0);
}

void test_one_day() {
    vector<int> prices = {1};
    assert(max_profit(prices) == 0);
}

void test_the_best_two_of_three() {
    vector<int> prices = {1, 5, 1, 6, 1, 9};
    assert(max_profit(prices) == 13);
}

void test_better_to_wait_through_a_dip() {
    vector<int> prices = {1, 5, 4, 9, 2, 8};
    assert(max_profit(prices) == 14);
}

void test_twice_beats_once() {
    vector<int> prices = {1, 4, 2, 7};
    assert(max_profit(prices) == 8);
}

void test_many_days() {
    vector<int> prices = preon_test::range(0, 4000);
    assert(max_profit(prices) == 3999);
}

void test_two_days() {
    vector<int> prices = {2, 9};
    assert(max_profit(prices) == 7);
}

void test_two_falling_days() {
    vector<int> prices = {9, 2};
    assert(max_profit(prices) == 0);
}

void test_never_changes() {
    vector<int> prices = {4, 4, 4};
    assert(max_profit(prices) == 0);
}

void test_three_equal_rises() {
    vector<int> prices = {1, 3, 1, 3, 1, 3};
    assert(max_profit(prices) == 4);
}

void test_one_rise_split_in_two() {
    vector<int> prices = {1, 10, 9, 20};
    assert(max_profit(prices) == 20);
}

void test_the_big_one_is_last() {
    vector<int> prices = {5, 6, 1, 2, 0, 9};
    assert(max_profit(prices) == 10);
}

void test_random_1() {
    vector<int> prices = {3, 4, 0};
    assert(max_profit(prices) == 1);
}

void test_random_2() {
    vector<int> prices = {10, 2, 8};
    assert(max_profit(prices) == 6);
}

void test_random_3() {
    vector<int> prices = {4, 10, 9};
    assert(max_profit(prices) == 6);
}

void test_random_4() {
    vector<int> prices = {8, 13, 8, 19, 12, 5, 3, 0};
    assert(max_profit(prices) == 16);
}

void test_random_5() {
    vector<int> prices = {2, 11, 17, 9, 17, 3, 5, 7, 14, 9};
    assert(max_profit(prices) == 26);
}

void test_random_6() {
    vector<int> prices = {8, 4, 4, 2, 7, 11};
    assert(max_profit(prices) == 9);
}

void test_random_7() {
    vector<int> prices = {6, 10, 10, 17, 11, 4, 14, 9};
    assert(max_profit(prices) == 21);
}

void test_random_8() {
    vector<int> prices = {6, 19, 5, 4, 9, 1, 17, 13, 8};
    assert(max_profit(prices) == 29);
}

void test_random_9() {
    vector<int> prices = {13, 13, 1, 4, 4, 4, 9, 19, 20, 15};
    assert(max_profit(prices) == 19);
}

void test_random_10() {
    vector<int> prices = {14, 14, 13, 16};
    assert(max_profit(prices) == 3);
}

void test_random_11() {
    vector<int> prices = {12, 16, 0, 5, 1, 2};
    assert(max_profit(prices) == 9);
}

void test_random_12() {
    vector<int> prices = {20, 19, 12, 20, 20, 3, 1, 14, 15};
    assert(max_profit(prices) == 22);
}

void test_random_13() {
    vector<int> prices = {10, 6, 15};
    assert(max_profit(prices) == 9);
}

void test_random_14() {
    vector<int> prices = {9, 17, 8};
    assert(max_profit(prices) == 8);
}

void test_random_15() {
    vector<int> prices = {20, 9, 13, 1, 6, 8};
    assert(max_profit(prices) == 11);
}

void test_random_16() {
    vector<int> prices = {19, 1, 18, 1, 8};
    assert(max_profit(prices) == 24);
}

void test_random_17() {
    vector<int> prices = {13, 18, 18, 13, 6, 10, 13, 16, 20};
    assert(max_profit(prices) == 19);
}

void test_random_18() {
    vector<int> prices = {18, 12, 0, 11, 9, 11, 15, 16};
    assert(max_profit(prices) == 18);
}

void test_random_19() {
    vector<int> prices = {11, 4, 13, 11, 19, 0, 15, 8, 20};
    assert(max_profit(prices) == 35);
}

void test_random_20() {
    vector<int> prices = {8, 6, 14, 17, 13, 18, 17, 12};
    assert(max_profit(prices) == 16);
}

void test_random_21() {
    vector<int> prices = {18, 14, 9, 3, 9};
    assert(max_profit(prices) == 6);
}

void test_random_22() {
    vector<int> prices = {10, 16, 3, 15, 13, 0, 3, 4};
    assert(max_profit(prices) == 18);
}

void test_random_23() {
    vector<int> prices = {7, 6, 1, 12, 2, 19, 5, 14, 7, 18};
    assert(max_profit(prices) == 31);
}

void test_random_24() {
    vector<int> prices = {14, 20, 9, 13, 20, 15};
    assert(max_profit(prices) == 17);
}

void test_random_25() {
    vector<int> prices = {18, 6, 10, 5, 13, 15, 3, 5, 6};
    assert(max_profit(prices) == 14);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_once_is_enough, test_only_falling, test_one_day,
                               test_the_best_two_of_three, test_better_to_wait_through_a_dip,
                               test_twice_beats_once, test_two_days, test_two_falling_days,
                               test_never_changes, test_three_equal_rises, test_one_rise_split_in_two,
                               test_the_big_one_is_last, test_random_1, test_random_2, test_random_3,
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
