// Tests for two_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../two_sum.cpp"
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

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {2, 7, 11, 15};
    assert(preon_test::sorted(two_sum(numbers, 9)) == vector<int>{0, 1});
}

void test_not_at_the_start() {
    vector<int> numbers = {3, 2, 4};
    assert(preon_test::sorted(two_sum(numbers, 6)) == vector<int>{1, 2});
}

void test_same_number_twice() {
    vector<int> numbers = {3, 3};
    assert(preon_test::sorted(two_sum(numbers, 6)) == vector<int>{0, 1});
}

void test_negative_numbers() {
    vector<int> numbers = {-1, -2, -3, -4, -5};
    assert(preon_test::sorted(two_sum(numbers, -8)) == vector<int>{2, 4});
}

void test_zeros() {
    vector<int> numbers = {0, 4, 3, 0};
    assert(preon_test::sorted(two_sum(numbers, 0)) == vector<int>{0, 3});
}

void test_long_list() {
    vector<int> numbers = preon_test::joined(preon_test::range(0, 400'000), {1'000'000, 2'000'000});
    assert(preon_test::sorted(two_sum(numbers, 3'000'000)) == vector<int>{400'000, 400'001});
}

void test_two_numbers() {
    vector<int> numbers = {1, 2};
    assert(preon_test::sorted(two_sum(numbers, 3)) == vector<int>{0, 1});
}

void test_at_both_ends() {
    vector<int> numbers = {10, 1, 2, 3, -10};
    assert(preon_test::sorted(two_sum(numbers, 0)) == vector<int>{0, 4});
}

void test_half_of_the_target_is_there_once() {
    vector<int> numbers = {5, 1, 9};
    assert(preon_test::sorted(two_sum(numbers, 10)) == vector<int>{1, 2});
}

void test_big_numbers() {
    vector<int> numbers = {1000000000, 5, -1000000000, 7};
    assert(preon_test::sorted(two_sum(numbers, 0)) == vector<int>{0, 2});
}

void test_random_1() {
    vector<int> numbers = {-11, 24, -7, -16};
    assert(preon_test::sorted(two_sum(numbers, -18)) == vector<int>{0, 2});
}

void test_random_2() {
    vector<int> numbers = {-12, 15, 13, 24, 28, -16, -15, -18, -24};
    assert(preon_test::sorted(two_sum(numbers, -42)) == vector<int>{7, 8});
}

void test_random_3() {
    vector<int> numbers = {-28, -30, 24, -22, 1, 2, -25, 29};
    assert(preon_test::sorted(two_sum(numbers, 3)) == vector<int>{4, 5});
}

void test_random_4() {
    vector<int> numbers = {23, -5, -22};
    assert(preon_test::sorted(two_sum(numbers, 18)) == vector<int>{0, 1});
}

void test_random_5() {
    vector<int> numbers = {-13, -12};
    assert(preon_test::sorted(two_sum(numbers, -25)) == vector<int>{0, 1});
}

void test_random_6() {
    vector<int> numbers = {-25, 18};
    assert(preon_test::sorted(two_sum(numbers, -7)) == vector<int>{0, 1});
}

void test_random_7() {
    vector<int> numbers = {17, -30, -12, -9, -10, 2, 9, 30};
    assert(preon_test::sorted(two_sum(numbers, 19)) == vector<int>{0, 5});
}

void test_random_8() {
    vector<int> numbers = {4, 16, 18};
    assert(preon_test::sorted(two_sum(numbers, 34)) == vector<int>{1, 2});
}

void test_random_9() {
    vector<int> numbers = {17, 28, 30, -21, 20, 4, -25};
    assert(preon_test::sorted(two_sum(numbers, 24)) == vector<int>{4, 5});
}

void test_random_10() {
    vector<int> numbers = {19, -6, 23, 22, 17, -15, 13};
    assert(preon_test::sorted(two_sum(numbers, -21)) == vector<int>{1, 5});
}

void test_random_11() {
    vector<int> numbers = {12, 20, -18};
    assert(preon_test::sorted(two_sum(numbers, -6)) == vector<int>{0, 2});
}

void test_random_12() {
    vector<int> numbers = {2, -22, -14, -21, -4, -2, 22, 12};
    assert(preon_test::sorted(two_sum(numbers, -9)) == vector<int>{3, 7});
}

void test_random_13() {
    vector<int> numbers = {29, 16, 25, -29, -28, -18, 6, -4};
    assert(preon_test::sorted(two_sum(numbers, 41)) == vector<int>{1, 2});
}

void test_random_14() {
    vector<int> numbers = {29, -4, 20, -5, -24, -17};
    assert(preon_test::sorted(two_sum(numbers, -21)) == vector<int>{1, 5});
}

void test_random_15() {
    vector<int> numbers = {-14, 17, 2, -25};
    assert(preon_test::sorted(two_sum(numbers, -12)) == vector<int>{0, 2});
}

void test_random_16() {
    vector<int> numbers = {-11, -26, -21, -13, -29};
    assert(preon_test::sorted(two_sum(numbers, -55)) == vector<int>{1, 4});
}

void test_random_17() {
    vector<int> numbers = {12, -23, 0, -19, -8, -9, 19, 13};
    assert(preon_test::sorted(two_sum(numbers, 0)) == vector<int>{3, 6});
}

void test_random_18() {
    vector<int> numbers = {21, -30, -16};
    assert(preon_test::sorted(two_sum(numbers, -9)) == vector<int>{0, 1});
}

void test_random_19() {
    vector<int> numbers = {19, -4, 8, -22, 27, 13, 14, -26, 10};
    assert(preon_test::sorted(two_sum(numbers, 1)) == vector<int>{4, 7});
}

void test_random_20() {
    vector<int> numbers = {-20, 20, 1, 6, -21, -12, 22};
    assert(preon_test::sorted(two_sum(numbers, -11)) == vector<int>{2, 5});
}

void test_random_21() {
    vector<int> numbers = {5, 4, -18};
    assert(preon_test::sorted(two_sum(numbers, -13)) == vector<int>{0, 2});
}

void test_random_22() {
    vector<int> numbers = {9, 4, 6, 14, 3, -20};
    assert(preon_test::sorted(two_sum(numbers, 23)) == vector<int>{0, 3});
}

void test_random_23() {
    vector<int> numbers = {0, 10, 6, -25, 23, -12, -20, -26};
    assert(preon_test::sorted(two_sum(numbers, -15)) == vector<int>{1, 3});
}

void test_random_24() {
    vector<int> numbers = {7, -1, -24};
    assert(preon_test::sorted(two_sum(numbers, -25)) == vector<int>{1, 2});
}

void test_random_25() {
    vector<int> numbers = {30, -19, 28, 27, 29, -12, -29, 25};
    assert(preon_test::sorted(two_sum(numbers, -41)) == vector<int>{5, 6});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_at_the_start, test_same_number_twice,
                               test_negative_numbers, test_zeros, test_two_numbers, test_at_both_ends,
                               test_half_of_the_target_is_there_once, test_random_1, test_random_2,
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
