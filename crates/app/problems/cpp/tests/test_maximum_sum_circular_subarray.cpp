// Tests for maximum_sum_circular_subarray.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../maximum_sum_circular_subarray.cpp"
#include <cassert>

namespace preon_test {

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {5, -3, 5};
    assert(best_circle(numbers) == 10);
}

void test_no_need_to_go_round() {
    vector<int> numbers = {1, -2, 3, -2};
    assert(best_circle(numbers) == 3);
}

void test_all_negative() {
    vector<int> numbers = {-3, -2, -3};
    assert(best_circle(numbers) == -2);
}

void test_three_numbers_round_the_end() {
    vector<int> numbers = {3, -1, 2, -1};
    assert(best_circle(numbers) == 4);
}

void test_all_of_them() {
    vector<int> numbers = {1, 2, 3};
    assert(best_circle(numbers) == 6);
}

void test_one_number() {
    vector<int> numbers = {-5};
    assert(best_circle(numbers) == -5);
}

void test_in_the_middle() {
    vector<int> numbers = {-9, 4, 4, -9};
    assert(best_circle(numbers) == 8);
}

void test_long_circle() {
    vector<int> numbers = preon_test::repeated(vector<int>{1, -1}, 150'000);
    assert(best_circle(numbers) == 1);
}

void test_across_the_smallest() {
    vector<int> numbers = {10, -5, 10, -4, -4};
    assert(best_circle(numbers) == 15);
}

void test_two_numbers() {
    vector<int> numbers = {3, -1};
    assert(best_circle(numbers) == 3);
}

void test_only_zeros() {
    vector<int> numbers = {0, 0, 0};
    assert(best_circle(numbers) == 0);
}

void test_zero_and_negative() {
    vector<int> numbers = {-2, 0, -3};
    assert(best_circle(numbers) == 0);
}

void test_nothing_twice() {
    vector<int> numbers = {4, -1, 4};
    assert(best_circle(numbers) == 8);
}

void test_only_the_ends() {
    vector<int> numbers = {6, -20, -20, 7};
    assert(best_circle(numbers) == 13);
}

void test_negative_ends() {
    vector<int> numbers = {-1, 5, 5, -1};
    assert(best_circle(numbers) == 10);
}

void test_random_1() {
    vector<int> numbers = {-3, -3, 6, -6, 0, -5, -2, -7, -2};
    assert(best_circle(numbers) == 6);
}

void test_random_2() {
    vector<int> numbers = {-4, -7, 2, -6, -8, 5, -10, -4, 6, 0};
    assert(best_circle(numbers) == 6);
}

void test_random_3() {
    vector<int> numbers = {-5, -3, -8, 8, 8, 0, 1, 9};
    assert(best_circle(numbers) == 26);
}

void test_random_4() {
    vector<int> numbers = {-2, 8, 0, 2, 2, 5};
    assert(best_circle(numbers) == 17);
}

void test_random_5() {
    vector<int> numbers = {-5, 9, 3, -2, -9, 6};
    assert(best_circle(numbers) == 13);
}

void test_random_6() {
    vector<int> numbers = {-4, 7};
    assert(best_circle(numbers) == 7);
}

void test_random_7() {
    vector<int> numbers = {-9, 5, -10, -9, -8, 5, 9};
    assert(best_circle(numbers) == 14);
}

void test_random_8() {
    vector<int> numbers = {-9, -9, -4, -4};
    assert(best_circle(numbers) == -4);
}

void test_random_9() {
    vector<int> numbers = {-5, -10, 7, 7, -7, 3, -8, -6, -2};
    assert(best_circle(numbers) == 14);
}

void test_random_10() {
    vector<int> numbers = {-2, -4};
    assert(best_circle(numbers) == -2);
}

void test_random_11() {
    vector<int> numbers = {-9, 5, 4, 3, -1, -8, 8};
    assert(best_circle(numbers) == 12);
}

void test_random_12() {
    vector<int> numbers = {0, -5};
    assert(best_circle(numbers) == 0);
}

void test_random_13() {
    vector<int> numbers = {5, -4, 9, 3, -2};
    assert(best_circle(numbers) == 15);
}

void test_random_14() {
    vector<int> numbers = {7, -7, 1, 3, 4, 9};
    assert(best_circle(numbers) == 24);
}

void test_random_15() {
    vector<int> numbers = {1, -9, 9};
    assert(best_circle(numbers) == 10);
}

void test_random_16() {
    vector<int> numbers = {5, -7, 5, -5, -2, 2, -2, 0, -1, 9};
    assert(best_circle(numbers) == 14);
}

void test_random_17() {
    vector<int> numbers = {-9, -7, 3, -3};
    assert(best_circle(numbers) == 3);
}

void test_random_18() {
    vector<int> numbers = {-3, -5, 8, -9, -6, 8};
    assert(best_circle(numbers) == 8);
}

void test_random_19() {
    vector<int> numbers = {-8, 2};
    assert(best_circle(numbers) == 2);
}

void test_random_20() {
    vector<int> numbers = {-2, 2, 6, -7, 3, 9, -1, -7};
    assert(best_circle(numbers) == 13);
}

void test_random_21() {
    vector<int> numbers = {1, 7, 5, -1, 3};
    assert(best_circle(numbers) == 16);
}

void test_random_22() {
    vector<int> numbers = {-1, 8, 4, -1, -3, 8, 7};
    assert(best_circle(numbers) == 26);
}

void test_random_23() {
    vector<int> numbers = {-6, 9};
    assert(best_circle(numbers) == 9);
}

void test_random_24() {
    vector<int> numbers = {0, 8, 1, -9, 7};
    assert(best_circle(numbers) == 16);
}

void test_random_25() {
    vector<int> numbers = {-7, 3, 7, -4};
    assert(best_circle(numbers) == 10);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_no_need_to_go_round, test_all_negative,
                               test_three_numbers_round_the_end, test_all_of_them, test_one_number,
                               test_in_the_middle, test_across_the_smallest, test_two_numbers,
                               test_only_zeros, test_zero_and_negative, test_nothing_twice,
                               test_only_the_ends, test_negative_ends, test_random_1, test_random_2,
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
