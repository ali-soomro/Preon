// Tests for search_insert_position.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../search_insert_position.cpp"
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
    vector<int> numbers = {1, 3, 5, 6};
    assert(insert_position(numbers, 5) == 2);
}

void test_in_between() {
    vector<int> numbers = {1, 3, 5, 6};
    assert(insert_position(numbers, 2) == 1);
}

void test_at_the_end() {
    vector<int> numbers = {1, 3, 5, 6};
    assert(insert_position(numbers, 7) == 4);
}

void test_at_the_start() {
    vector<int> numbers = {1, 3, 5, 6};
    assert(insert_position(numbers, 0) == 0);
}

void test_one_number() {
    vector<int> numbers = {4};
    assert(insert_position(numbers, 4) == 0);
}

void test_the_last() {
    vector<int> numbers = {1, 3};
    assert(insert_position(numbers, 3) == 1);
}

void test_few_looks() {
    vector<int> numbers = preon_test::range(0, 2'000'000, 2);
    for (int i = 0; i < 100'000; i++) assert(insert_position(numbers, i * 20 - 1) == i * 10);
}

void test_after_the_only_one() {
    vector<int> numbers = {4};
    assert(insert_position(numbers, 9) == 1);
}

void test_before_the_only_one() {
    vector<int> numbers = {4};
    assert(insert_position(numbers, 1) == 0);
}

void test_just_before_the_last() {
    vector<int> numbers = {1, 3, 5};
    assert(insert_position(numbers, 4) == 2);
}

void test_biggest_number() {
    vector<int> numbers = {1, 3, 2147483647};
    assert(insert_position(numbers, 2147483647) == 2);
}

void test_every_place() {
    vector<int> numbers = {2, 4, 6, 8};
    for (int n = 1; n < 10; n++) assert(insert_position(numbers, n) == (n - 1) / 2);
}

void test_random_1() {
    vector<int> numbers = {-26, -23, -22, -18, -17, 5, 22, 26};
    assert(insert_position(numbers, -25) == 1);
}

void test_random_2() {
    vector<int> numbers = {-9, -6, 1, 7, 18, 39, 40};
    assert(insert_position(numbers, 7) == 3);
}

void test_random_3() {
    vector<int> numbers = {-35, -29, -28, -16, -9, 0, 12, 15, 34};
    assert(insert_position(numbers, 23) == 8);
}

void test_random_4() {
    vector<int> numbers = {-29, -19, -15, -4, -2, 8, 9, 12, 15, 23};
    assert(insert_position(numbers, -4) == 3);
}

void test_random_5() {
    vector<int> numbers = {-19};
    assert(insert_position(numbers, -3) == 1);
}

void test_random_6() {
    vector<int> numbers = {-39, -23, -11, 5, 9, 13, 15, 31, 33, 36};
    assert(insert_position(numbers, 36) == 9);
}

void test_random_7() {
    vector<int> numbers = {-39, -16, -6, -5, 6, 8, 9, 20, 28};
    assert(insert_position(numbers, -32) == 1);
}

void test_random_8() {
    vector<int> numbers = {-16, -15, -12};
    assert(insert_position(numbers, -15) == 1);
}

void test_random_9() {
    vector<int> numbers = {-26, -19, 3, 4, 6, 9, 11, 39};
    assert(insert_position(numbers, 29) == 7);
}

void test_random_10() {
    vector<int> numbers = {-19, -14, 3, 4, 7, 10, 18, 21, 36, 40};
    assert(insert_position(numbers, 40) == 9);
}

void test_random_11() {
    vector<int> numbers = {-15, -9, 9, 18, 26, 28};
    assert(insert_position(numbers, 26) == 4);
}

void test_random_12() {
    vector<int> numbers = {-35, -29, -28, -22, 20, 21};
    assert(insert_position(numbers, 38) == 6);
}

void test_random_13() {
    vector<int> numbers = {-27, -5, 1, 14};
    assert(insert_position(numbers, 42) == 4);
}

void test_random_14() {
    vector<int> numbers = {-28, -18, 21, 24, 27, 31};
    assert(insert_position(numbers, 32) == 6);
}

void test_random_15() {
    vector<int> numbers = {-35, -31, -17, 11, 29};
    assert(insert_position(numbers, 29) == 4);
}

void test_random_16() {
    vector<int> numbers = {27};
    assert(insert_position(numbers, -29) == 0);
}

void test_random_17() {
    vector<int> numbers = {-18, -10};
    assert(insert_position(numbers, -10) == 1);
}

void test_random_18() {
    vector<int> numbers = {-18, 4, 10, 30, 31};
    assert(insert_position(numbers, 31) == 4);
}

void test_random_19() {
    vector<int> numbers = {-30, -29, -2, 10, 17, 21, 25, 36, 37};
    assert(insert_position(numbers, -2) == 2);
}

void test_random_20() {
    vector<int> numbers = {-35, 22, 24};
    assert(insert_position(numbers, 29) == 3);
}

void test_random_21() {
    vector<int> numbers = {-40, -39, -6, 13, 21, 22, 29, 30, 36, 40};
    assert(insert_position(numbers, -45) == 0);
}

void test_random_22() {
    vector<int> numbers = {-28, -27, -5, -3, 10, 31, 40};
    assert(insert_position(numbers, -31) == 0);
}

void test_random_23() {
    vector<int> numbers = {25};
    assert(insert_position(numbers, 8) == 0);
}

void test_random_24() {
    vector<int> numbers = {-32, -1, 0};
    assert(insert_position(numbers, 40) == 3);
}

void test_random_25() {
    vector<int> numbers = {-40, -34};
    assert(insert_position(numbers, 21) == 2);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_in_between, test_at_the_end, test_at_the_start,
                               test_one_number, test_the_last, test_after_the_only_one,
                               test_before_the_only_one, test_just_before_the_last, test_biggest_number,
                               test_random_1, test_random_2, test_random_3, test_random_4,
                               test_random_5, test_random_6, test_random_7, test_random_8,
                               test_random_9, test_random_10, test_random_11, test_random_12,
                               test_random_13, test_random_14, test_random_15, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
