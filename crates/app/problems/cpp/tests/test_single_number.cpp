// Tests for single_number.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../single_number.cpp"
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

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {4, 1, 2, 1, 2};
    assert(find_single(numbers) == 4);
}

void test_at_the_end() {
    vector<int> numbers = {2, 2, 1};
    assert(find_single(numbers) == 1);
}

void test_one_number() {
    vector<int> numbers = {1};
    assert(find_single(numbers) == 1);
}

void test_negative_number() {
    vector<int> numbers = {5, -1, 5};
    assert(find_single(numbers) == -1);
}

void test_zero() {
    vector<int> numbers = {7, 0, 7};
    assert(find_single(numbers) == 0);
}

void test_long_list() {
    vector<int> numbers = preon_test::joined(preon_test::joined(preon_test::range(0, 400'000), {999'999}), preon_test::range(0, 400'000));
    assert(find_single(numbers) == 999'999);
}

void test_at_the_start() {
    vector<int> numbers = {8, 3, 3};
    assert(find_single(numbers) == 8);
}

void test_in_the_middle() {
    vector<int> numbers = {3, 8, 3};
    assert(find_single(numbers) == 8);
}

void test_only_the_sign_differs() {
    vector<int> numbers = {4, -4, 4};
    assert(find_single(numbers) == -4);
}

void test_smallest_possible_number() {
    vector<int> numbers = {1, INT_MIN, 1};
    assert(find_single(numbers) == INT_MIN);
}

void test_smaller_than_the_others() {
    vector<int> numbers = {9, 7, 9, 2, 7};
    assert(find_single(numbers) == 2);
}

void test_random_1() {
    vector<int> numbers = {22, -29, 23, 23, 22, 0, 0};
    assert(find_single(numbers) == -29);
}

void test_random_2() {
    vector<int> numbers = {2, -1, -1};
    assert(find_single(numbers) == 2);
}

void test_random_3() {
    vector<int> numbers = {-2, -2, -20, 13, 13, -20, -23, -25, -23, -25, 24};
    assert(find_single(numbers) == 24);
}

void test_random_4() {
    vector<int> numbers = {-28, -28, -23, -14, -14, -22, -22};
    assert(find_single(numbers) == -23);
}

void test_random_5() {
    vector<int> numbers = {15, -9, 15, -9, -28};
    assert(find_single(numbers) == -28);
}

void test_random_6() {
    vector<int> numbers = {-22, 18, 18};
    assert(find_single(numbers) == -22);
}

void test_random_7() {
    vector<int> numbers = {1, -15, 1, -18, -18, 19, -15, 4, 0, 4, 19};
    assert(find_single(numbers) == 0);
}

void test_random_8() {
    vector<int> numbers = {17, -3, -3};
    assert(find_single(numbers) == 17);
}

void test_random_9() {
    vector<int> numbers = {15, 1, 1, -12, 15, 16, -12, 4, 16};
    assert(find_single(numbers) == 4);
}

void test_random_10() {
    vector<int> numbers = {0, 29, -23, 13, 0, 13, 29};
    assert(find_single(numbers) == -23);
}

void test_random_11() {
    vector<int> numbers = {11, -2, 19, 14, 14, 11, -2};
    assert(find_single(numbers) == 19);
}

void test_random_12() {
    vector<int> numbers = {14, -2, -28, 14, -28, 5, 11, 11, 29, 29, -2};
    assert(find_single(numbers) == 5);
}

void test_random_13() {
    vector<int> numbers = {-24, -11, 20, -19, -10, -24, -19, 20, -11};
    assert(find_single(numbers) == -10);
}

void test_random_14() {
    vector<int> numbers = {16, -6, -4, 9, 9, 16, -6, 28, -4};
    assert(find_single(numbers) == 28);
}

void test_random_15() {
    vector<int> numbers = {19, -5, 5, 5, 19, 29, 29, -5, 23};
    assert(find_single(numbers) == 23);
}

void test_random_16() {
    vector<int> numbers = {6, 6, -12, -12, -6};
    assert(find_single(numbers) == -6);
}

void test_random_17() {
    vector<int> numbers = {-13, 0, -28, -13, -28};
    assert(find_single(numbers) == 0);
}

void test_random_18() {
    vector<int> numbers = {-12, -28, -28, 17, -26, 17, -26};
    assert(find_single(numbers) == -12);
}

void test_random_19() {
    vector<int> numbers = {-22, 10, 10, -14, 15, 15, -22, -9, -14};
    assert(find_single(numbers) == -9);
}

void test_random_20() {
    vector<int> numbers = {25, -13, 19, -25, 25, -25, 19};
    assert(find_single(numbers) == -13);
}

void test_random_21() {
    vector<int> numbers = {-13, -7, -21, 2, 2, -13, -7};
    assert(find_single(numbers) == -21);
}

void test_random_22() {
    vector<int> numbers = {11, 5, 8, 21, 11, 8, 21, -22, 30, 30, -22};
    assert(find_single(numbers) == 5);
}

void test_random_23() {
    vector<int> numbers = {12, 13, 1, 29, 12, -16, 13, 29, -16, -30, -30};
    assert(find_single(numbers) == 1);
}

void test_random_24() {
    vector<int> numbers = {-18, 25, -18, 21, -28, 1, -8, 21, -28, 25, 1};
    assert(find_single(numbers) == -8);
}

void test_random_25() {
    vector<int> numbers = {-13, -13, -15};
    assert(find_single(numbers) == -15);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_at_the_end, test_one_number, test_negative_number,
                               test_zero, test_at_the_start, test_in_the_middle,
                               test_only_the_sign_differs, test_smallest_possible_number,
                               test_smaller_than_the_others, test_random_1, test_random_2,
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
