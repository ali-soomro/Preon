// Tests for contains_duplicate_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../contains_duplicate_ii.cpp"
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
    assert(nearby_duplicate(numbers, 3) == true);
}

void test_next_to_each_other() {
    vector<int> numbers = {1, 0, 1, 1};
    assert(nearby_duplicate(numbers, 1) == true);
}

void test_too_far() {
    vector<int> numbers = {1, 2, 3, 1, 2, 3};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_first_far_and_then_near() {
    vector<int> numbers = {4, 1, 2, 3, 4, 4};
    assert(nearby_duplicate(numbers, 1) == true);
}

void test_one_too_far() {
    vector<int> numbers = {5, 6, 5};
    assert(nearby_duplicate(numbers, 1) == false);
}

void test_zero_apart() {
    vector<int> numbers = {1, 1};
    assert(nearby_duplicate(numbers, 0) == false);
}

void test_one_number() {
    vector<int> numbers = {1};
    assert(nearby_duplicate(numbers, 5) == false);
}

void test_long_list() {
    vector<int> numbers = preon_test::range(0, 400'000);
    assert(nearby_duplicate(numbers, 400'000) == false);
}

void test_exactly_k_apart() {
    vector<int> numbers = {5, 6, 5};
    assert(nearby_duplicate(numbers, 2) == true);
}

void test_k_is_longer_than_the_list() {
    vector<int> numbers = {1, 2, 1};
    assert(nearby_duplicate(numbers, 100) == true);
}

void test_all_different() {
    vector<int> numbers = {1, 2, 3, 4};
    assert(nearby_duplicate(numbers, 3) == false);
}

void test_the_last_two() {
    vector<int> numbers = {1, 2, 3, 4, 4};
    assert(nearby_duplicate(numbers, 1) == true);
}

void test_always_too_far() {
    vector<int> numbers = {1, 2, 3, 1, 2, 3, 1};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_negative_numbers() {
    vector<int> numbers = {-1, 1, -1};
    assert(nearby_duplicate(numbers, 2) == true);
}

void test_only_the_sign_differs() {
    vector<int> numbers = {-1, 1};
    assert(nearby_duplicate(numbers, 1) == false);
}

void test_random_1() {
    vector<int> numbers = {3, 2, 1};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_random_2() {
    vector<int> numbers = {2, 7, 7};
    assert(nearby_duplicate(numbers, 5) == true);
}

void test_random_3() {
    vector<int> numbers = {5, 7, 5};
    assert(nearby_duplicate(numbers, 2) == true);
}

void test_random_4() {
    vector<int> numbers = {2, 5, 3, 5, 3, 2, 6, 3};
    assert(nearby_duplicate(numbers, 5) == true);
}

void test_random_5() {
    vector<int> numbers = {6, 2, 2, 2, 6, 2, 0, 4};
    assert(nearby_duplicate(numbers, 5) == true);
}

void test_random_6() {
    vector<int> numbers = {2, 6, 2, 4};
    assert(nearby_duplicate(numbers, 2) == true);
}

void test_random_7() {
    vector<int> numbers = {3, 6, 4};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_random_8() {
    vector<int> numbers = {0, 3, 2, 5, 4, 6, 7};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_random_9() {
    vector<int> numbers = {0, 4, 1, 1, 0, 2};
    assert(nearby_duplicate(numbers, 4) == true);
}

void test_random_10() {
    vector<int> numbers = {1, 3, 2};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_random_11() {
    vector<int> numbers = {4, 4, 2, 7, 3};
    assert(nearby_duplicate(numbers, 4) == true);
}

void test_random_12() {
    vector<int> numbers = {6, 7, 1, 6};
    assert(nearby_duplicate(numbers, 5) == true);
}

void test_random_13() {
    vector<int> numbers = {6, 6, 2, 7};
    assert(nearby_duplicate(numbers, 3) == true);
}

void test_random_14() {
    vector<int> numbers = {1, 5, 2};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_random_15() {
    vector<int> numbers = {5, 0, 3, 0, 7};
    assert(nearby_duplicate(numbers, 2) == true);
}

void test_random_16() {
    vector<int> numbers = {5, 3, 2, 7, 5, 7, 0, 3};
    assert(nearby_duplicate(numbers, 1) == false);
}

void test_random_17() {
    vector<int> numbers = {3, 1, 5, 6, 2, 6, 1};
    assert(nearby_duplicate(numbers, 1) == false);
}

void test_random_18() {
    vector<int> numbers = {7, 3, 7};
    assert(nearby_duplicate(numbers, 3) == true);
}

void test_random_19() {
    vector<int> numbers = {1, 2, 7, 1, 4, 4, 7, 2};
    assert(nearby_duplicate(numbers, 4) == true);
}

void test_random_20() {
    vector<int> numbers = {6, 0, 4, 3};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_random_21() {
    vector<int> numbers = {2, 3, 2, 2, 0, 7, 5, 5, 1};
    assert(nearby_duplicate(numbers, 4) == true);
}

void test_random_22() {
    vector<int> numbers = {4, 0, 7, 3};
    assert(nearby_duplicate(numbers, 2) == false);
}

void test_random_23() {
    vector<int> numbers = {6, 2, 6, 7, 5};
    assert(nearby_duplicate(numbers, 1) == false);
}

void test_random_24() {
    vector<int> numbers = {0, 2, 1};
    assert(nearby_duplicate(numbers, 5) == false);
}

void test_random_25() {
    vector<int> numbers = {6, 3, 7, 5, 4, 2};
    assert(nearby_duplicate(numbers, 5) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_next_to_each_other, test_too_far,
                               test_first_far_and_then_near, test_one_too_far, test_zero_apart,
                               test_one_number, test_exactly_k_apart, test_k_is_longer_than_the_list,
                               test_all_different, test_the_last_two, test_always_too_far,
                               test_negative_numbers, test_only_the_sign_differs, test_random_1,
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
