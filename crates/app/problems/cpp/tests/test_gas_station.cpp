// Tests for gas_station.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../gas_station.cpp"
#include <cassert>

namespace preon_test {

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

}  // namespace preon_test

void test_example() {
    vector<int> gas = {1, 2, 3, 4, 5};
    vector<int> cost = {3, 4, 5, 1, 2};
    assert(start_station(gas, cost) == 3);
}

void test_not_enough() {
    vector<int> gas = {2, 3, 4};
    vector<int> cost = {3, 4, 3};
    assert(start_station(gas, cost) == -1);
}

void test_one_station() {
    vector<int> gas = {5};
    vector<int> cost = {4};
    assert(start_station(gas, cost) == 0);
}

void test_one_station_too_little() {
    vector<int> gas = {4};
    vector<int> cost = {5};
    assert(start_station(gas, cost) == -1);
}

void test_the_last() {
    vector<int> gas = {1, 1, 4};
    vector<int> cost = {2, 2, 1};
    assert(start_station(gas, cost) == 2);
}

void test_exactly_enough() {
    vector<int> gas = {3, 1, 1};
    vector<int> cost = {1, 2, 2};
    assert(start_station(gas, cost) == 0);
}

void test_not_where_you_gain_most() {
    vector<int> gas = {3, 4, 1};
    vector<int> cost = {1, 1, 6};
    assert(start_station(gas, cost) == 0);
}

void test_many_stations() {
    vector<int> gas = preon_test::joined(vector<int>(400'000, 2), {0});
    vector<int> cost = preon_test::joined(vector<int>(400'000, 1), {400'001});
    assert(start_station(gas, cost) == -1);
}

void test_the_first_that_looks_good_isnt() {
    vector<int> gas = {2, 1, 5};
    vector<int> cost = {1, 3, 3};
    assert(start_station(gas, cost) == 2);
}

void test_two_stations() {
    vector<int> gas = {1, 3};
    vector<int> cost = {2, 2};
    assert(start_station(gas, cost) == 1);
}

void test_not_enough_anywhere() {
    vector<int> gas = {1, 1};
    vector<int> cost = {2, 2};
    assert(start_station(gas, cost) == -1);
}

void test_the_last_drive_is_too_long() {
    vector<int> gas = {5, 1, 1};
    vector<int> cost = {1, 1, 6};
    assert(start_station(gas, cost) == -1);
}

void test_nothing_at_the_others() {
    vector<int> gas = {0, 0, 3};
    vector<int> cost = {1, 1, 1};
    assert(start_station(gas, cost) == 2);
}

void test_in_the_middle() {
    vector<int> gas = {1, 5, 1, 1};
    vector<int> cost = {2, 1, 2, 2};
    assert(start_station(gas, cost) == 1);
}

void test_the_first_gain_isnt_enough() {
    vector<int> gas = {5, 8, 2, 8};
    vector<int> cost = {6, 5, 6, 6};
    assert(start_station(gas, cost) == 3);
}

void test_random_1() {
    vector<int> gas = {6, 1, 5, 0, 0, 4};
    vector<int> cost = {5, 3, 5, 8, 7, 6};
    assert(start_station(gas, cost) == -1);
}

void test_random_2() {
    vector<int> gas = {6, 2};
    vector<int> cost = {7, 4};
    assert(start_station(gas, cost) == -1);
}

void test_random_3() {
    vector<int> gas = {2, 2, 1, 8};
    vector<int> cost = {1, 4, 8, 2};
    assert(start_station(gas, cost) == -1);
}

void test_random_4() {
    vector<int> gas = {6, 0, 6, 5, 9};
    vector<int> cost = {8, 1, 7, 7, 1};
    assert(start_station(gas, cost) == 4);
}

void test_random_5() {
    vector<int> gas = {1, 6, 6, 8, 9, 6};
    vector<int> cost = {8, 8, 3, 5, 8, 7};
    assert(start_station(gas, cost) == -1);
}

void test_random_6() {
    vector<int> gas = {0, 6};
    vector<int> cost = {8, 2};
    assert(start_station(gas, cost) == -1);
}

void test_random_7() {
    vector<int> gas = {6, 8, 3};
    vector<int> cost = {7, 4, 5};
    assert(start_station(gas, cost) == 1);
}

void test_random_8() {
    vector<int> gas = {2, 4, 5, 1, 9, 0, 9};
    vector<int> cost = {3, 4, 3, 6, 1, 4, 8};
    assert(start_station(gas, cost) == 4);
}

void test_random_9() {
    vector<int> gas = {9, 2, 7, 9};
    vector<int> cost = {7, 7, 5, 7};
    assert(start_station(gas, cost) == 2);
}

void test_random_10() {
    vector<int> gas = {8, 6, 8, 5, 2, 1, 3};
    vector<int> cost = {1, 6, 3, 4, 7, 4, 8};
    assert(start_station(gas, cost) == 0);
}

void test_random_11() {
    vector<int> gas = {8, 2, 4, 1, 8};
    vector<int> cost = {4, 1, 6, 8, 3};
    assert(start_station(gas, cost) == 4);
}

void test_random_12() {
    vector<int> gas = {5, 8, 1, 7};
    vector<int> cost = {8, 3, 7, 2};
    assert(start_station(gas, cost) == 3);
}

void test_random_13() {
    vector<int> gas = {1, 9, 7, 3};
    vector<int> cost = {5, 1, 6, 5};
    assert(start_station(gas, cost) == 1);
}

void test_random_14() {
    vector<int> gas = {7, 4, 9};
    vector<int> cost = {8, 6, 4};
    assert(start_station(gas, cost) == 2);
}

void test_random_15() {
    vector<int> gas = {7, 0, 4, 8};
    vector<int> cost = {3, 4, 5, 1};
    assert(start_station(gas, cost) == 3);
}

void test_random_16() {
    vector<int> gas = {9, 0, 1};
    vector<int> cost = {2, 1, 5};
    assert(start_station(gas, cost) == 0);
}

void test_random_17() {
    vector<int> gas = {6, 8};
    vector<int> cost = {8, 1};
    assert(start_station(gas, cost) == 1);
}

void test_random_18() {
    vector<int> gas = {8, 2, 4, 6, 4, 1};
    vector<int> cost = {6, 5, 6, 2, 3, 2};
    assert(start_station(gas, cost) == 3);
}

void test_random_19() {
    vector<int> gas = {9, 0, 3, 3, 7, 5, 9};
    vector<int> cost = {5, 1, 5, 3, 8, 7, 4};
    assert(start_station(gas, cost) == 6);
}

void test_random_20() {
    vector<int> gas = {9, 3};
    vector<int> cost = {2, 8};
    assert(start_station(gas, cost) == 0);
}

void test_random_21() {
    vector<int> gas = {4, 9, 0};
    vector<int> cost = {1, 2, 8};
    assert(start_station(gas, cost) == 0);
}

void test_random_22() {
    vector<int> gas = {4, 5, 7, 4, 3};
    vector<int> cost = {5, 6, 1, 5, 6};
    assert(start_station(gas, cost) == 2);
}

void test_random_23() {
    vector<int> gas = {9, 4};
    vector<int> cost = {6, 6};
    assert(start_station(gas, cost) == 0);
}

void test_random_24() {
    vector<int> gas = {2, 6, 4, 9};
    vector<int> cost = {5, 8, 5, 2};
    assert(start_station(gas, cost) == 3);
}

void test_random_25() {
    vector<int> gas = {4, 0, 9, 5};
    vector<int> cost = {2, 6, 5, 2};
    assert(start_station(gas, cost) == 2);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_enough, test_one_station,
                               test_one_station_too_little, test_the_last, test_exactly_enough,
                               test_not_where_you_gain_most, test_the_first_that_looks_good_isnt,
                               test_two_stations, test_not_enough_anywhere,
                               test_the_last_drive_is_too_long, test_nothing_at_the_others,
                               test_in_the_middle, test_the_first_gain_isnt_enough, test_random_1,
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
