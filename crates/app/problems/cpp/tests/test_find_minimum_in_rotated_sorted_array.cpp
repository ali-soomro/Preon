// Tests for find_minimum_in_rotated_sorted_array.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../find_minimum_in_rotated_sorted_array.cpp"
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
    vector<int> numbers = {3, 4, 5, 1, 2};
    assert(smallest(numbers) == 1);
}

void test_moved_further() {
    vector<int> numbers = {4, 5, 6, 7, 0, 1, 2};
    assert(smallest(numbers) == 0);
}

void test_nothing_moved() {
    vector<int> numbers = {11, 13, 15, 17};
    assert(smallest(numbers) == 11);
}

void test_one_number() {
    vector<int> numbers = {1};
    assert(smallest(numbers) == 1);
}

void test_two_numbers() {
    vector<int> numbers = {2, 1};
    assert(smallest(numbers) == 1);
}

void test_smallest_comes_last() {
    vector<int> numbers = {2, 3, 4, 5, -1};
    assert(smallest(numbers) == -1);
}

void test_smallest_comes_second() {
    vector<int> numbers = {9, 1, 2, 3, 4};
    assert(smallest(numbers) == 1);
}

void test_few_looks() {
    vector<int> numbers = preon_test::joined(preon_test::range(600'000, 1'000'000), preon_test::range(0, 600'000));
    for (int i = 0; i < 100'000; i++) {
        numbers[400'000] = -i;
        assert(smallest(numbers) == -i);
    }
}

void test_two_in_order() {
    vector<int> numbers = {1, 2};
    assert(smallest(numbers) == 1);
}

void test_three_numbers() {
    vector<int> numbers = {3, 1, 2};
    assert(smallest(numbers) == 1);
}

void test_smallest_in_the_middle() {
    vector<int> numbers = {5, 6, 1, 2, 3};
    assert(smallest(numbers) == 1);
}

void test_negative_numbers() {
    vector<int> numbers = {-1, 4, -9, -5};
    assert(smallest(numbers) == -9);
}

void test_biggest_and_smallest_numbers() {
    vector<int> numbers = {0, 2147483647, INT_MIN};
    assert(smallest(numbers) == INT_MIN);
}

void test_random_1() {
    vector<int> numbers = {-6, 23, 26, 30, -20, -16};
    assert(smallest(numbers) == -20);
}

void test_random_2() {
    vector<int> numbers = {5, 21, 22, 24, 35, -9};
    assert(smallest(numbers) == -9);
}

void test_random_3() {
    vector<int> numbers = {-20, -19, -15, -9, 1, 15, 16, 19, 27, 30, 34};
    assert(smallest(numbers) == -20);
}

void test_random_4() {
    vector<int> numbers = {10, 34, 38, -13, -11, -4, 2, 3, 4};
    assert(smallest(numbers) == -13);
}

void test_random_5() {
    vector<int> numbers = {-16, -12, 10};
    assert(smallest(numbers) == -16);
}

void test_random_6() {
    vector<int> numbers = {37, 40, 11, 26, 33};
    assert(smallest(numbers) == 11);
}

void test_random_7() {
    vector<int> numbers = {23, 28, 36, -19, 20};
    assert(smallest(numbers) == -19);
}

void test_random_8() {
    vector<int> numbers = {24, -19, -18, -4, -2, 0, 17, 19};
    assert(smallest(numbers) == -19);
}

void test_random_9() {
    vector<int> numbers = {-9, 25};
    assert(smallest(numbers) == -9);
}

void test_random_10() {
    vector<int> numbers = {-6, -1, 7, 17, 35, 39, -9};
    assert(smallest(numbers) == -9);
}

void test_random_11() {
    vector<int> numbers = {23, 31, -6, -5, 14, 21};
    assert(smallest(numbers) == -6);
}

void test_random_12() {
    vector<int> numbers = {3, 11, 18, -6};
    assert(smallest(numbers) == -6);
}

void test_random_13() {
    vector<int> numbers = {19, 23, 29, 40, -19, -12, -4, -2, 5, 12};
    assert(smallest(numbers) == -19);
}

void test_random_14() {
    vector<int> numbers = {14, 32, 34, 36, -6, -4, -1, 12};
    assert(smallest(numbers) == -6);
}

void test_random_15() {
    vector<int> numbers = {11, 18, 19, 21, 27, 29, -20, -13, -1, 0, 2};
    assert(smallest(numbers) == -20);
}

void test_random_16() {
    vector<int> numbers = {-8, 5, 7, 11, 25, 37};
    assert(smallest(numbers) == -8);
}

void test_random_17() {
    vector<int> numbers = {13, 22, 29, 30, 31, 34, 40, 4, 7, 12};
    assert(smallest(numbers) == 4);
}

void test_random_18() {
    vector<int> numbers = {-15, -11, -5, -20, -17};
    assert(smallest(numbers) == -20);
}

void test_random_19() {
    vector<int> numbers = {29, 38, -10, -6, -3};
    assert(smallest(numbers) == -10);
}

void test_random_20() {
    vector<int> numbers = {37, -9, -8, -6, 21, 22, 26, 31};
    assert(smallest(numbers) == -9);
}

void test_random_21() {
    vector<int> numbers = {4, 5, 7, 19, 27, 33, -18, -16, -14, -6, 3};
    assert(smallest(numbers) == -18);
}

void test_random_22() {
    vector<int> numbers = {-13, -4, -1, 7};
    assert(smallest(numbers) == -13);
}

void test_random_23() {
    vector<int> numbers = {37, -13, 8, 24, 31, 33, 35};
    assert(smallest(numbers) == -13);
}

void test_random_24() {
    vector<int> numbers = {-3, 0, 3, 15, 34, 38, 40, -16, -15};
    assert(smallest(numbers) == -16);
}

void test_random_25() {
    vector<int> numbers = {39, 38};
    assert(smallest(numbers) == 38);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_moved_further, test_nothing_moved, test_one_number,
                               test_two_numbers, test_smallest_comes_last, test_smallest_comes_second,
                               test_two_in_order, test_three_numbers, test_smallest_in_the_middle,
                               test_negative_numbers, test_biggest_and_smallest_numbers, test_random_1,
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
