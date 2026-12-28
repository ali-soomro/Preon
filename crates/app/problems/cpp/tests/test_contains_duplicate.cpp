// Tests for contains_duplicate.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../contains_duplicate.cpp"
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
    vector<int> numbers = {1, 2, 3, 1};
    assert(has_duplicate(numbers) == true);
}

void test_all_different() {
    vector<int> numbers = {1, 2, 3, 4};
    assert(has_duplicate(numbers) == false);
}

void test_several() {
    vector<int> numbers = {1, 1, 1, 3, 3};
    assert(has_duplicate(numbers) == true);
}

void test_not_the_first() {
    vector<int> numbers = {1, 2, 2};
    assert(has_duplicate(numbers) == true);
}

void test_apart() {
    vector<int> numbers = {1, 2, 3, 4, 2};
    assert(has_duplicate(numbers) == true);
}

void test_one_number() {
    vector<int> numbers = {5};
    assert(has_duplicate(numbers) == false);
}

void test_long_list() {
    vector<int> numbers = preon_test::range(0, 400'000);
    assert(has_duplicate(numbers) == false);
}

void test_negative_isnt_the_last() {
    vector<int> numbers = {-1, 0, 1};
    assert(has_duplicate(numbers) == false);
}

void test_two_equal() {
    vector<int> numbers = {4, 4};
    assert(has_duplicate(numbers) == true);
}

void test_two_different() {
    vector<int> numbers = {4, 5};
    assert(has_duplicate(numbers) == false);
}

void test_first_and_last() {
    vector<int> numbers = {9, 1, 2, 3, 9};
    assert(has_duplicate(numbers) == true);
}

void test_opposite_signs() {
    vector<int> numbers = {-3, 3};
    assert(has_duplicate(numbers) == false);
}

void test_zero_twice() {
    vector<int> numbers = {0, 5, 0};
    assert(has_duplicate(numbers) == true);
}

void test_big_numbers() {
    vector<int> numbers = {1000000000, -1000000000, 999999999};
    assert(has_duplicate(numbers) == false);
}

void test_random_1() {
    vector<int> numbers = {10, -3, 32, 11, -19, 40, 12, -13, -3};
    assert(has_duplicate(numbers) == true);
}

void test_random_2() {
    vector<int> numbers = {8, -11, 8, 25};
    assert(has_duplicate(numbers) == true);
}

void test_random_3() {
    vector<int> numbers = {36, 15, 21, -10, 40, -14, 13, 10, 12};
    assert(has_duplicate(numbers) == false);
}

void test_random_4() {
    vector<int> numbers = {-17, -16, 29, 11, 36, 33, 7, -4, -17, 30};
    assert(has_duplicate(numbers) == true);
}

void test_random_5() {
    vector<int> numbers = {-1, 33, 0, 27, 35};
    assert(has_duplicate(numbers) == false);
}

void test_random_6() {
    vector<int> numbers = {3, 3, -18, 36, -17, -2};
    assert(has_duplicate(numbers) == true);
}

void test_random_7() {
    vector<int> numbers = {26, 26, 38, 0, -6, 14, 37, 21};
    assert(has_duplicate(numbers) == true);
}

void test_random_8() {
    vector<int> numbers = {34, 35, 23, 40, 20, 17, 8, 38, 3};
    assert(has_duplicate(numbers) == false);
}

void test_random_9() {
    vector<int> numbers = {-18, -11, 6, 20, -6, 4, 23, 4, 5, 19, 36};
    assert(has_duplicate(numbers) == true);
}

void test_random_10() {
    vector<int> numbers = {33, 35, 24, -1, -4, 8, 36};
    assert(has_duplicate(numbers) == false);
}

void test_random_11() {
    vector<int> numbers = {30, 34, -16, 40, 34, 19, -12, 25};
    assert(has_duplicate(numbers) == true);
}

void test_random_12() {
    vector<int> numbers = {14, -2, -12, -17, 24, -6, -2, -5, 40};
    assert(has_duplicate(numbers) == true);
}

void test_random_13() {
    vector<int> numbers = {31, 5, -13, 12, 4, -6, -15, 31, -3, 17};
    assert(has_duplicate(numbers) == true);
}

void test_random_14() {
    vector<int> numbers = {19, -4, 14, 0, 8, -19, 0};
    assert(has_duplicate(numbers) == true);
}

void test_random_15() {
    vector<int> numbers = {25, 8, 4, 8, -14, 26, 17, -10, -16};
    assert(has_duplicate(numbers) == true);
}

void test_random_16() {
    vector<int> numbers = {29, 5, 2, 21, 24, 5, 20, 38, -13, 28, -6};
    assert(has_duplicate(numbers) == true);
}

void test_random_17() {
    vector<int> numbers = {39, 26, 16, 4, -9, -16, -7};
    assert(has_duplicate(numbers) == false);
}

void test_random_18() {
    vector<int> numbers = {15, 18, 23, 21, 14, 9, -17, 4};
    assert(has_duplicate(numbers) == false);
}

void test_random_19() {
    vector<int> numbers = {-6, 28, -20, -6, 13, -2, -5};
    assert(has_duplicate(numbers) == true);
}

void test_random_20() {
    vector<int> numbers = {30, -2, 14, 15, 1};
    assert(has_duplicate(numbers) == false);
}

void test_random_21() {
    vector<int> numbers = {33, 19, 24, 34, -4, 28};
    assert(has_duplicate(numbers) == false);
}

void test_random_22() {
    vector<int> numbers = {31, 36, 16, -7, -12, 26};
    assert(has_duplicate(numbers) == false);
}

void test_random_23() {
    vector<int> numbers = {9, 37, 12, 4, 38, 1, 11, 27};
    assert(has_duplicate(numbers) == false);
}

void test_random_24() {
    vector<int> numbers = {-19, -3, -18, 31, 8, -17, 0, 18, -2};
    assert(has_duplicate(numbers) == false);
}

void test_random_25() {
    vector<int> numbers = {28, 39, 19, -5, -1, 18, 38, 30, 0};
    assert(has_duplicate(numbers) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_all_different, test_several, test_not_the_first,
                               test_apart, test_one_number, test_negative_isnt_the_last, test_two_equal,
                               test_two_different, test_first_and_last, test_opposite_signs,
                               test_zero_twice, test_random_1, test_random_2, test_random_3,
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
