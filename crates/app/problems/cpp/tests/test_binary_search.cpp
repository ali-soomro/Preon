// Tests for binary_search.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../binary_search.cpp"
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
    vector<int> numbers = {-1, 0, 3, 5, 9, 12};
    assert(search(numbers, 9) == 4);
}

void test_not_there() {
    vector<int> numbers = {-1, 0, 3, 5, 9, 12};
    assert(search(numbers, 2) == -1);
}

void test_first() {
    vector<int> numbers = {1, 2, 3};
    assert(search(numbers, 1) == 0);
}

void test_last() {
    vector<int> numbers = {1, 2, 3};
    assert(search(numbers, 3) == 2);
}

void test_one_number() {
    vector<int> numbers = {5};
    assert(search(numbers, -5) == -1);
}

void test_few_looks() {
    vector<int> numbers = preon_test::range(0, 1'000'000);
    for (int i = 0; i < 100'000; i++) assert(search(numbers, i * 10) == i * 10);
}

void test_too_big() {
    vector<int> numbers = {1, 2, 3};
    assert(search(numbers, 4) == -1);
}

void test_empty_list() {
    vector<int> numbers = {};
    assert(search(numbers, 5) == -1);
}

void test_too_small() {
    vector<int> numbers = {1, 2, 3};
    assert(search(numbers, 0) == -1);
}

void test_two_numbers() {
    vector<int> numbers = {1, 3};
    assert(search(numbers, 3) == 1);
}

void test_between_two() {
    vector<int> numbers = {1, 3};
    assert(search(numbers, 2) == -1);
}

void test_every_one() {
    vector<int> numbers = {2, 4, 6, 8, 10, 12};
    assert(search(numbers, 2) == 0);
    vector<int> numbers2 = {2, 4, 6, 8, 10, 12};
    assert(search(numbers2, 4) == 1);
    vector<int> numbers3 = {2, 4, 6, 8, 10, 12};
    assert(search(numbers3, 6) == 2);
    vector<int> numbers4 = {2, 4, 6, 8, 10, 12};
    assert(search(numbers4, 8) == 3);
    vector<int> numbers5 = {2, 4, 6, 8, 10, 12};
    assert(search(numbers5, 10) == 4);
    vector<int> numbers6 = {2, 4, 6, 8, 10, 12};
    assert(search(numbers6, 12) == 5);
}

void test_random_1() {
    vector<int> numbers = {-22};
    assert(search(numbers, -31) == -1);
}

void test_random_2() {
    vector<int> numbers = {6, 33};
    assert(search(numbers, 33) == 1);
}

void test_random_3() {
    vector<int> numbers = {-26, -21, -20, -18};
    assert(search(numbers, 10) == -1);
}

void test_random_4() {
    vector<int> numbers = {-40, -36, -13, -3, -2, 0, 5, 17};
    assert(search(numbers, -40) == 0);
}

void test_random_5() {
    vector<int> numbers = {-32, -17, -14, 0, 2, 14, 22, 29, 37};
    assert(search(numbers, -6) == -1);
}

void test_random_6() {
    vector<int> numbers = {-33, -31, -27, -19, -14, -9, -5, 3, 5, 19};
    assert(search(numbers, 5) == 8);
}

void test_random_7() {
    vector<int> numbers = {-40, -35, -28, -24, -14, -10, 8, 23, 24, 27};
    assert(search(numbers, 23) == 7);
}

void test_random_8() {
    vector<int> numbers = {-35, -18, -6, -4, 4, 22, 26, 27, 39};
    assert(search(numbers, 7) == -1);
}

void test_random_9() {
    vector<int> numbers = {-1, 0, 2, 10, 16, 40};
    assert(search(numbers, 6) == -1);
}

void test_random_10() {
    vector<int> numbers = {-39, -33, 5, 9, 11, 24, 29, 33};
    assert(search(numbers, 24) == 5);
}

void test_random_11() {
    vector<int> numbers = {-28, -14, -9};
    assert(search(numbers, -28) == 0);
}

void test_random_12() {
    vector<int> numbers = {-39, -36, -15, 26, 40};
    assert(search(numbers, 40) == 4);
}

void test_random_13() {
    vector<int> numbers = {-1, 13};
    assert(search(numbers, -1) == 0);
}

void test_random_14() {
    vector<int> numbers = {-22, -12, -11, 3, 5, 14, 27, 28, 36, 37};
    assert(search(numbers, 5) == 4);
}

void test_random_15() {
    vector<int> numbers = {-30, 0, 39};
    assert(search(numbers, 39) == 2);
}

void test_random_16() {
    vector<int> numbers = {-12, -4, 4, 13, 18, 28, 37, 40};
    assert(search(numbers, 40) == 7);
}

void test_random_17() {
    vector<int> numbers = {-34, -30, -3, 25};
    assert(search(numbers, -34) == 0);
}

void test_random_18() {
    vector<int> numbers = {-40, -26, -25, -19, -8, 34, 36};
    assert(search(numbers, -8) == 4);
}

void test_random_19() {
    vector<int> numbers = {-23, 28, 40};
    assert(search(numbers, 40) == 2);
}

void test_random_20() {
    vector<int> numbers = {-28, -25, -12};
    assert(search(numbers, -25) == 1);
}

void test_random_21() {
    vector<int> numbers = {-15};
    assert(search(numbers, -15) == 0);
}

void test_random_22() {
    vector<int> numbers = {-34, -8, 6, 10};
    assert(search(numbers, 6) == 2);
}

void test_random_23() {
    vector<int> numbers = {-38, -23, -18, -16, -12, -5, -2, 21, 34, 40};
    assert(search(numbers, -23) == 1);
}

void test_random_24() {
    vector<int> numbers = {-35, -21, -11, -9, 1, 20};
    assert(search(numbers, -9) == 3);
}

void test_random_25() {
    vector<int> numbers = {0, 4};
    assert(search(numbers, 4) == 1);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_there, test_first, test_last, test_one_number,
                               test_too_big, test_empty_list, test_too_small, test_two_numbers,
                               test_between_two, test_every_one, test_random_1, test_random_2,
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
