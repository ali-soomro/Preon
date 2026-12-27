// Tests for house_robber.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../house_robber.cpp"
#include <cassert>

void test_example() {
    vector<int> houses = {1, 2, 3, 1};
    assert(best_loot(houses) == 4);
}

void test_five_houses() {
    vector<int> houses = {2, 7, 9, 3, 1};
    assert(best_loot(houses) == 12);
}

void test_one_house() {
    vector<int> houses = {5};
    assert(best_loot(houses) == 5);
}

void test_two_houses() {
    vector<int> houses = {2, 1};
    assert(best_loot(houses) == 2);
}

void test_two_in_between() {
    vector<int> houses = {2, 1, 1, 2};
    assert(best_loot(houses) == 4);
}

void test_nothing_there() {
    vector<int> houses = {0, 0};
    assert(best_loot(houses) == 0);
}

void test_long_street() {
    vector<int> houses = {1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1};
    assert(best_loot(houses) == 30);
}

void test_the_richest_isnt_best() {
    vector<int> houses = {4, 5, 4};
    assert(best_loot(houses) == 8);
}

void test_three_houses() {
    vector<int> houses = {1, 9, 1};
    assert(best_loot(houses) == 9);
}

void test_first_and_last() {
    vector<int> houses = {9, 1, 1, 9};
    assert(best_loot(houses) == 18);
}

void test_three_in_between() {
    vector<int> houses = {8, 1, 1, 1, 8};
    assert(best_loot(houses) == 17);
}

void test_equal_houses() {
    vector<int> houses = {5, 5, 5};
    assert(best_loot(houses) == 10);
}

void test_different_gaps() {
    vector<int> houses = {6, 1, 1, 6, 1, 6};
    assert(best_loot(houses) == 18);
}

void test_random_1() {
    vector<int> houses = {17, 10};
    assert(best_loot(houses) == 17);
}

void test_random_2() {
    vector<int> houses = {6, 16, 14, 9, 20, 3, 17, 6};
    assert(best_loot(houses) == 57);
}

void test_random_3() {
    vector<int> houses = {19, 16, 1, 17, 1, 20, 5, 16, 7};
    assert(best_loot(houses) == 72);
}

void test_random_4() {
    vector<int> houses = {3, 2};
    assert(best_loot(houses) == 3);
}

void test_random_5() {
    vector<int> houses = {4, 3, 20, 19};
    assert(best_loot(houses) == 24);
}

void test_random_6() {
    vector<int> houses = {11, 2, 17, 14, 12};
    assert(best_loot(houses) == 40);
}

void test_random_7() {
    vector<int> houses = {1, 6, 6, 16, 4, 18, 10, 2, 17};
    assert(best_loot(houses) == 57);
}

void test_random_8() {
    vector<int> houses = {1, 1, 16, 17, 11, 18};
    assert(best_loot(houses) == 36);
}

void test_random_9() {
    vector<int> houses = {14, 1};
    assert(best_loot(houses) == 14);
}

void test_random_10() {
    vector<int> houses = {4, 17};
    assert(best_loot(houses) == 17);
}

void test_random_11() {
    vector<int> houses = {5, 17};
    assert(best_loot(houses) == 17);
}

void test_random_12() {
    vector<int> houses = {4, 11, 4};
    assert(best_loot(houses) == 11);
}

void test_random_13() {
    vector<int> houses = {12, 7, 1, 0, 2, 19, 18};
    assert(best_loot(houses) == 33);
}

void test_random_14() {
    vector<int> houses = {11, 9, 3, 0, 4, 13, 1, 1, 10};
    assert(best_loot(houses) == 37);
}

void test_random_15() {
    vector<int> houses = {2, 5, 8, 0, 8, 0, 12};
    assert(best_loot(houses) == 30);
}

void test_random_16() {
    vector<int> houses = {20, 2, 0, 12};
    assert(best_loot(houses) == 32);
}

void test_random_17() {
    vector<int> houses = {16, 17, 13, 7, 13, 12, 6, 19, 1};
    assert(best_loot(houses) == 61);
}

void test_random_18() {
    vector<int> houses = {8, 0, 19, 5, 9, 11, 7, 7, 20};
    assert(best_loot(houses) == 63);
}

void test_random_19() {
    vector<int> houses = {3, 20, 6, 12, 2, 19, 3, 12, 0};
    assert(best_loot(houses) == 63);
}

void test_random_20() {
    vector<int> houses = {2, 0, 16};
    assert(best_loot(houses) == 18);
}

void test_random_21() {
    vector<int> houses = {2, 18, 0, 12, 3};
    assert(best_loot(houses) == 30);
}

void test_random_22() {
    vector<int> houses = {8, 11, 19, 1, 0, 5, 16};
    assert(best_loot(houses) == 43);
}

void test_random_23() {
    vector<int> houses = {2, 15, 3, 8, 18};
    assert(best_loot(houses) == 33);
}

void test_random_24() {
    vector<int> houses = {0, 4, 20, 11, 8, 13, 1, 11, 15};
    assert(best_loot(houses) == 48);
}

void test_random_25() {
    vector<int> houses = {3, 10, 20, 1, 7, 16, 4, 12};
    assert(best_loot(houses) == 51);
}

void test_every_call_starts_fresh() {
    vector<int> houses = {0, 0};
    assert(best_loot(houses) == 0);
    vector<int> houses2 = {19, 16, 1, 17, 1, 20, 5, 16, 7};
    assert(best_loot(houses2) == 72);
    vector<int> houses3 = {2, 1};
    assert(best_loot(houses3) == 2);
    vector<int> houses4 = {8, 0, 19, 5, 9, 11, 7, 7, 20};
    assert(best_loot(houses4) == 63);
    vector<int> houses5 = {3, 2};
    assert(best_loot(houses5) == 3);
    vector<int> houses6 = {0, 0};
    assert(best_loot(houses6) == 0);
    vector<int> houses7 = {19, 16, 1, 17, 1, 20, 5, 16, 7};
    assert(best_loot(houses7) == 72);
}
