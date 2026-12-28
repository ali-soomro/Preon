// Tests for maximum_subarray.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../maximum_subarray.cpp"
#include <cassert>

namespace preon_test {

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {-2, 1, -3, 4, -1, 2, 1, -5, 4};
    assert(max_sum(numbers) == 6);
}

void test_one_number() {
    vector<int> numbers = {1};
    assert(max_sum(numbers) == 1);
}

void test_all_of_them() {
    vector<int> numbers = {5, 4, -1, 7, 8};
    assert(max_sum(numbers) == 23);
}

void test_only_negative() {
    vector<int> numbers = {-3, -1, -2};
    assert(max_sum(numbers) == -1);
}

void test_two_groups() {
    vector<int> numbers = {8, -20, 5, 5};
    assert(max_sum(numbers) == 10);
}

void test_long_list() {
    vector<int> numbers = preon_test::joined(preon_test::repeated(vector<int>{1, -2}, 200'000), {3, 4});
    assert(max_sum(numbers) == 7);
}

void test_one_negative_number() {
    vector<int> numbers = {-4};
    assert(max_sum(numbers) == -4);
}

void test_only_zeros() {
    vector<int> numbers = {0, 0};
    assert(max_sum(numbers) == 0);
}

void test_through_a_small_dip() {
    vector<int> numbers = {4, -1, 5};
    assert(max_sum(numbers) == 8);
}

void test_at_the_start() {
    vector<int> numbers = {6, 2, -9, 3};
    assert(max_sum(numbers) == 8);
}

void test_zero_beats_negative() {
    vector<int> numbers = {-2, 0, -1};
    assert(max_sum(numbers) == 0);
}

void test_random_1() {
    vector<int> numbers = {8, 3, 5, 2, -8, -3, 4, -6, 1, 0};
    assert(max_sum(numbers) == 18);
}

void test_random_2() {
    vector<int> numbers = {1, 3, -9};
    assert(max_sum(numbers) == 4);
}

void test_random_3() {
    vector<int> numbers = {-7, 6, 8, 2, -4, -10, 8};
    assert(max_sum(numbers) == 16);
}

void test_random_4() {
    vector<int> numbers = {-4, -5, -10, 5};
    assert(max_sum(numbers) == 5);
}

void test_random_5() {
    vector<int> numbers = {4, -8, -11, -11, 6, -3, 5, -7, -6};
    assert(max_sum(numbers) == 8);
}

void test_random_6() {
    vector<int> numbers = {-5, -3, 4, 7, -4, 7, -4, -10, -11};
    assert(max_sum(numbers) == 14);
}

void test_random_7() {
    vector<int> numbers = {9, 0};
    assert(max_sum(numbers) == 9);
}

void test_random_8() {
    vector<int> numbers = {-11, 1, -5, 5, -11};
    assert(max_sum(numbers) == 5);
}

void test_random_9() {
    vector<int> numbers = {-9, -2, 0, -7, 7, 4, -5, -7, 3, 5};
    assert(max_sum(numbers) == 11);
}

void test_random_10() {
    vector<int> numbers = {0, -2, -5, -1, -4, -9, -8};
    assert(max_sum(numbers) == 0);
}

void test_random_11() {
    vector<int> numbers = {4, -3, -3, 0, 7, 0, -12, -11, 2, -9};
    assert(max_sum(numbers) == 7);
}

void test_random_12() {
    vector<int> numbers = {-8, 9, 9};
    assert(max_sum(numbers) == 18);
}

void test_random_13() {
    vector<int> numbers = {7, -2, 2, -7, -4, 1, -10};
    assert(max_sum(numbers) == 7);
}

void test_random_14() {
    vector<int> numbers = {8, -10, 7};
    assert(max_sum(numbers) == 8);
}

void test_random_15() {
    vector<int> numbers = {-2, -10, 6, -5, -2, -12, -9, -4, 2, 7};
    assert(max_sum(numbers) == 9);
}

void test_random_16() {
    vector<int> numbers = {-11, 8, -1, 7, 9, -6};
    assert(max_sum(numbers) == 23);
}

void test_random_17() {
    vector<int> numbers = {-2, -1};
    assert(max_sum(numbers) == -1);
}

void test_random_18() {
    vector<int> numbers = {-2, 5, -1, 2, 5, -7, 1, -8, -11, 7};
    assert(max_sum(numbers) == 11);
}

void test_random_19() {
    vector<int> numbers = {6, 2};
    assert(max_sum(numbers) == 8);
}

void test_random_20() {
    vector<int> numbers = {4, -10, 2, -3, -1, -2, 3, -9, 6, 8};
    assert(max_sum(numbers) == 14);
}

void test_random_21() {
    vector<int> numbers = {-3, 7, 5, -9, -10, -2, -9, -1, 1, -4};
    assert(max_sum(numbers) == 12);
}

void test_random_22() {
    vector<int> numbers = {2, -4, -11, -8, 6, -10, 1};
    assert(max_sum(numbers) == 6);
}

void test_random_23() {
    vector<int> numbers = {0, 6, -7, 5, 6};
    assert(max_sum(numbers) == 11);
}

void test_random_24() {
    vector<int> numbers = {-2, 1};
    assert(max_sum(numbers) == 1);
}

void test_random_25() {
    vector<int> numbers = {-12, 7, 8, -8, 2, -2, -2, 3, -5};
    assert(max_sum(numbers) == 15);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_number, test_all_of_them, test_only_negative,
                               test_two_groups, test_one_negative_number, test_only_zeros,
                               test_through_a_small_dip, test_at_the_start, test_zero_beats_negative,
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
