// Tests for best_time_to_buy_and_sell_stock.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../best_time_to_buy_and_sell_stock.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

}  // namespace preon_test

void test_example() {
    vector<int> prices = {7, 1, 5, 3, 6, 4};
    assert(max_profit(prices) == 5);
}

void test_only_falling() {
    vector<int> prices = {7, 6, 4, 3, 1};
    assert(max_profit(prices) == 0);
}

void test_lowest_comes_last() {
    vector<int> prices = {3, 8, 1};
    assert(max_profit(prices) == 5);
}

void test_one_day() {
    vector<int> prices = {5};
    assert(max_profit(prices) == 0);
}

void test_best_after_new_low() {
    vector<int> prices = {4, 6, 1, 2, 9};
    assert(max_profit(prices) == 8);
}

void test_many_days() {
    vector<int> prices = preon_test::joined(preon_test::range(400'000, 0, -1), {50'000});
    assert(max_profit(prices) == 49'999);
}

void test_neither_the_lowest_nor_the_highest() {
    vector<int> prices = {9, 3, 8, 1, 2};
    assert(max_profit(prices) == 5);
}

void test_only_rising() {
    vector<int> prices = {1, 2, 3, 4};
    assert(max_profit(prices) == 3);
}

void test_never_changes() {
    vector<int> prices = {7, 7, 7};
    assert(max_profit(prices) == 0);
}

void test_two_days() {
    vector<int> prices = {2, 9};
    assert(max_profit(prices) == 7);
}

void test_two_falling_days() {
    vector<int> prices = {9, 2};
    assert(max_profit(prices) == 0);
}

void test_best_before_the_low() {
    vector<int> prices = {2, 10, 1, 4};
    assert(max_profit(prices) == 8);
}

void test_random_1() {
    vector<int> prices = {31, 54, 6, 46};
    assert(max_profit(prices) == 40);
}

void test_random_2() {
    vector<int> prices = {4, 43, 0, 11, 31, 40, 42, 4, 18, 32};
    assert(max_profit(prices) == 42);
}

void test_random_3() {
    vector<int> prices = {36, 56, 16, 38, 17, 12, 7, 47, 34, 16};
    assert(max_profit(prices) == 40);
}

void test_random_4() {
    vector<int> prices = {24, 59, 13};
    assert(max_profit(prices) == 35);
}

void test_random_5() {
    vector<int> prices = {17, 34, 45, 52, 25, 26, 3, 34, 40};
    assert(max_profit(prices) == 37);
}

void test_random_6() {
    vector<int> prices = {14, 44, 49, 2, 18, 9, 34, 49};
    assert(max_profit(prices) == 47);
}

void test_random_7() {
    vector<int> prices = {38, 12, 45, 2, 23, 22, 57, 42, 49, 2};
    assert(max_profit(prices) == 55);
}

void test_random_8() {
    vector<int> prices = {37, 36, 28, 57, 38, 8, 0};
    assert(max_profit(prices) == 29);
}

void test_random_9() {
    vector<int> prices = {55, 45, 42};
    assert(max_profit(prices) == 0);
}

void test_random_10() {
    vector<int> prices = {52, 23, 49, 17};
    assert(max_profit(prices) == 26);
}

void test_random_11() {
    vector<int> prices = {42, 1, 21, 28, 50, 5};
    assert(max_profit(prices) == 49);
}

void test_random_12() {
    vector<int> prices = {56, 32, 26};
    assert(max_profit(prices) == 0);
}

void test_random_13() {
    vector<int> prices = {11, 1, 55, 26, 39, 58};
    assert(max_profit(prices) == 57);
}

void test_random_14() {
    vector<int> prices = {43, 12, 48, 43, 49, 60, 15, 10, 58, 26};
    assert(max_profit(prices) == 48);
}

void test_random_15() {
    vector<int> prices = {19, 52, 39, 49, 40, 17};
    assert(max_profit(prices) == 33);
}

void test_random_16() {
    vector<int> prices = {48, 19, 46, 27, 54};
    assert(max_profit(prices) == 35);
}

void test_random_17() {
    vector<int> prices = {16, 34, 47};
    assert(max_profit(prices) == 31);
}

void test_random_18() {
    vector<int> prices = {45, 49, 26, 45, 23, 38, 33, 41};
    assert(max_profit(prices) == 19);
}

void test_random_19() {
    vector<int> prices = {18, 15, 54, 53, 52};
    assert(max_profit(prices) == 39);
}

void test_random_20() {
    vector<int> prices = {28, 37, 28, 52, 59, 25, 57};
    assert(max_profit(prices) == 32);
}

void test_random_21() {
    vector<int> prices = {42, 56, 7, 34};
    assert(max_profit(prices) == 27);
}

void test_random_22() {
    vector<int> prices = {59, 1, 43, 24, 60, 18, 31};
    assert(max_profit(prices) == 59);
}

void test_random_23() {
    vector<int> prices = {59, 8, 19, 54, 45, 38, 4};
    assert(max_profit(prices) == 46);
}

void test_random_24() {
    vector<int> prices = {53, 3, 27, 57, 52, 35, 38, 47, 0};
    assert(max_profit(prices) == 54);
}

void test_random_25() {
    vector<int> prices = {22, 53, 53, 29, 41};
    assert(max_profit(prices) == 31);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_only_falling, test_lowest_comes_last, test_one_day,
                               test_best_after_new_low, test_neither_the_lowest_nor_the_highest,
                               test_only_rising, test_never_changes, test_two_days,
                               test_two_falling_days, test_best_before_the_low, test_random_1,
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
