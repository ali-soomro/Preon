// Tests for search_in_rotated_sorted_array.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../search_in_rotated_sorted_array.cpp"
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
    vector<int> numbers = {4, 5, 6, 7, 0, 1, 2};
    assert(search(numbers, 0) == 4);
}

void test_not_there() {
    vector<int> numbers = {4, 5, 6, 7, 0, 1, 2};
    assert(search(numbers, 3) == -1);
}

void test_one_number() {
    vector<int> numbers = {1};
    assert(search(numbers, 1) == 0);
}

void test_not_moved() {
    vector<int> numbers = {1, 2, 3, 4};
    assert(search(numbers, 4) == 3);
}

void test_two_numbers() {
    vector<int> numbers = {3, 1};
    assert(search(numbers, 1) == 1);
}

void test_every_one() {
    vector<int> numbers = {6, 7, 9, 1, 2, 3, 5};
    for (int i = 0; i < 7; i++) assert(search(numbers, numbers[i]) == i);
}

void test_few_looks() {
    vector<int> numbers = preon_test::joined(preon_test::range(500'000, 1'000'000), preon_test::range(0, 500'000));
    for (int i = 0; i < 100'000; i++) assert(search(numbers, i) == 500'000 + i);
}

void test_one_number_not_there() {
    vector<int> numbers = {1};
    assert(search(numbers, 0) == -1);
}

void test_the_smallest() {
    vector<int> numbers = {5, 6, 1, 2, 3};
    assert(search(numbers, 1) == 2);
}

void test_the_biggest() {
    vector<int> numbers = {5, 6, 1, 2, 3};
    assert(search(numbers, 6) == 1);
}

void test_between_the_ends() {
    vector<int> numbers = {5, 6, 1, 2, 3};
    assert(search(numbers, 4) == -1);
}

void test_random_1() {
    vector<int> numbers = {12, 24, -18, -13, -11};
    assert(search(numbers, 24) == 1);
}

void test_random_2() {
    vector<int> numbers = {34, -9, -3, -2, 12, 23};
    assert(search(numbers, -2) == 3);
}

void test_random_3() {
    vector<int> numbers = {33, -20, -19, -15, -6, 20, 25, 26};
    assert(search(numbers, -20) == 1);
}

void test_random_4() {
    vector<int> numbers = {21, 29, -11, -1, 11, 16};
    assert(search(numbers, 29) == 1);
}

void test_random_5() {
    vector<int> numbers = {19, -13, -1, 2, 11};
    assert(search(numbers, -9) == -1);
}

void test_random_6() {
    vector<int> numbers = {11, 15, 39, -14, -12, 9};
    assert(search(numbers, -22) == -1);
}

void test_random_7() {
    vector<int> numbers = {38, -12, -10, -7, -4, 14, 29, 31};
    assert(search(numbers, -4) == 4);
}

void test_random_8() {
    vector<int> numbers = {5, 17, 30, 35, -9, 4};
    assert(search(numbers, -9) == 4);
}

void test_random_9() {
    vector<int> numbers = {8, -13, -10};
    assert(search(numbers, -20) == -1);
}

void test_random_10() {
    vector<int> numbers = {35, -12, -2, 4, 11, 20, 26, 32};
    assert(search(numbers, 39) == -1);
}

void test_random_11() {
    vector<int> numbers = {-2, 13, 39};
    assert(search(numbers, 29) == -1);
}

void test_random_12() {
    vector<int> numbers = {24, -3};
    assert(search(numbers, -3) == 1);
}

void test_random_13() {
    vector<int> numbers = {4, 29, -14, -6};
    assert(search(numbers, 4) == 0);
}

void test_random_14() {
    vector<int> numbers = {-7, 4, 25, 35, 37, -15};
    assert(search(numbers, -15) == 5);
}

void test_random_15() {
    vector<int> numbers = {37, -16, -5, -1, 3, 17, 30};
    assert(search(numbers, -16) == 1);
}

void test_random_16() {
    vector<int> numbers = {40, -10, 20, 33, 36, 37};
    assert(search(numbers, 36) == 4);
}

void test_random_17() {
    vector<int> numbers = {-8, 16, 22, 34, 37, -12};
    assert(search(numbers, 37) == 4);
}

void test_random_18() {
    vector<int> numbers = {0, 5, 37, -6, -5};
    assert(search(numbers, -6) == 3);
}

void test_random_19() {
    vector<int> numbers = {21, 29, 1, 6, 17};
    assert(search(numbers, 17) == 4);
}

void test_random_20() {
    vector<int> numbers = {39, 40, 11, 25, 37};
    assert(search(numbers, 25) == 3);
}

void test_random_21() {
    vector<int> numbers = {13, 34, 39, -13};
    assert(search(numbers, 13) == 0);
}

void test_random_22() {
    vector<int> numbers = {34, 3, 9};
    assert(search(numbers, 9) == 2);
}

void test_random_23() {
    vector<int> numbers = {1, 26, -6, 0};
    assert(search(numbers, -6) == 2);
}

void test_random_24() {
    vector<int> numbers = {30, 31, -18, -5, 6, 10, 23, 26};
    assert(search(numbers, 23) == 6);
}

void test_random_25() {
    vector<int> numbers = {22, 30, 31, 38, -14};
    assert(search(numbers, 22) == 0);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_there, test_one_number, test_not_moved,
                               test_two_numbers, test_one_number_not_there, test_the_smallest,
                               test_the_biggest, test_between_the_ends, test_random_1, test_random_2,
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
