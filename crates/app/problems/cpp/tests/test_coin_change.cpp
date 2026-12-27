// Tests for coin_change.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../coin_change.cpp"
#include <cassert>

void test_example() {
    vector<int> coins = {1, 2, 5};
    assert(coin_change(coins, 11) == 3);
}

void test_impossible() {
    vector<int> coins = {2};
    assert(coin_change(coins, 3) == -1);
}

void test_nothing_to_pay() {
    vector<int> coins = {1};
    assert(coin_change(coins, 0) == 0);
}

void test_biggest_first_is_wrong() {
    vector<int> coins = {1, 3, 4};
    assert(coin_change(coins, 6) == 2);
}

void test_not_in_order() {
    vector<int> coins = {5, 2};
    assert(coin_change(coins, 9) == 3);
}

void test_large_amount() {
    vector<int> coins = {186, 419, 83, 408};
    assert(coin_change(coins, 6249) == 20);
}

void test_coin_is_too_big() {
    vector<int> coins = {9};
    assert(coin_change(coins, 7) == -1);
}

void test_exactly_one_coin() {
    vector<int> coins = {3, 7};
    assert(coin_change(coins, 7) == 1);
}

void test_only_small_coins() {
    vector<int> coins = {1};
    assert(coin_change(coins, 25) == 25);
}

void test_one_coin_never_fits() {
    vector<int> coins = {5, 100};
    assert(coin_change(coins, 15) == 3);
}

void test_odd_amount_from_even_coins() {
    vector<int> coins = {2, 4, 6};
    assert(coin_change(coins, 9) == -1);
}

void test_random_1() {
    vector<int> coins = {7, 8, 3, 13};
    assert(coin_change(coins, 59) == 5);
}

void test_random_2() {
    vector<int> coins = {6};
    assert(coin_change(coins, 54) == 9);
}

void test_random_3() {
    vector<int> coins = {5, 6, 13, 3};
    assert(coin_change(coins, 12) == 2);
}

void test_random_4() {
    vector<int> coins = {15, 5, 10, 6};
    assert(coin_change(coins, 27) == 3);
}

void test_random_5() {
    vector<int> coins = {8, 3};
    assert(coin_change(coins, 7) == -1);
}

void test_random_6() {
    vector<int> coins = {5};
    assert(coin_change(coins, 18) == -1);
}

void test_random_7() {
    vector<int> coins = {14};
    assert(coin_change(coins, 37) == -1);
}

void test_random_8() {
    vector<int> coins = {5, 14};
    assert(coin_change(coins, 49) == 8);
}

void test_random_9() {
    vector<int> coins = {4};
    assert(coin_change(coins, 56) == 14);
}

void test_random_10() {
    vector<int> coins = {6, 3, 4, 11};
    assert(coin_change(coins, 2) == -1);
}

void test_random_11() {
    vector<int> coins = {4, 7};
    assert(coin_change(coins, 50) == 8);
}

void test_random_12() {
    vector<int> coins = {14};
    assert(coin_change(coins, 25) == -1);
}

void test_random_13() {
    vector<int> coins = {11};
    assert(coin_change(coins, 11) == 1);
}

void test_random_14() {
    vector<int> coins = {7, 9, 4};
    assert(coin_change(coins, 38) == 5);
}

void test_random_15() {
    vector<int> coins = {11, 10};
    assert(coin_change(coins, 32) == 3);
}

void test_random_16() {
    vector<int> coins = {7, 3};
    assert(coin_change(coins, 3) == 1);
}

void test_random_17() {
    vector<int> coins = {2, 15, 6};
    assert(coin_change(coins, 28) == 6);
}

void test_random_18() {
    vector<int> coins = {14, 2, 7};
    assert(coin_change(coins, 39) == 5);
}

void test_random_19() {
    vector<int> coins = {6, 5, 4};
    assert(coin_change(coins, 8) == 2);
}

void test_random_20() {
    vector<int> coins = {5, 12, 3, 4};
    assert(coin_change(coins, 45) == 5);
}

void test_random_21() {
    vector<int> coins = {10, 14};
    assert(coin_change(coins, 52) == 4);
}

void test_random_22() {
    vector<int> coins = {15, 12, 3, 4};
    assert(coin_change(coins, 12) == 1);
}

void test_random_23() {
    vector<int> coins = {5, 9, 8};
    assert(coin_change(coins, 48) == 6);
}

void test_random_24() {
    vector<int> coins = {2, 5, 9};
    assert(coin_change(coins, 18) == 2);
}

void test_random_25() {
    vector<int> coins = {3, 15, 11};
    assert(coin_change(coins, 60) == 4);
}

void test_every_call_starts_fresh() {
    vector<int> coins = {2};
    assert(coin_change(coins, 3) == -1);
    vector<int> coins2 = {1};
    assert(coin_change(coins2, 25) == 25);
    vector<int> coins3 = {1};
    assert(coin_change(coins3, 0) == 0);
    vector<int> coins4 = {186, 419, 83, 408};
    assert(coin_change(coins4, 6249) == 20);
    vector<int> coins5 = {3, 7};
    assert(coin_change(coins5, 7) == 1);
    vector<int> coins6 = {2};
    assert(coin_change(coins6, 3) == -1);
    vector<int> coins7 = {1};
    assert(coin_change(coins7, 25) == 25);
}
