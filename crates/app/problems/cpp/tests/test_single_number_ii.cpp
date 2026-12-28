// Tests for single_number_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../single_number_ii.cpp"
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

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    vector<int> numbers = {2, 2, 3, 2};
    assert(find_single(numbers) == 3);
}

void test_at_the_end() {
    vector<int> numbers = {0, 1, 0, 1, 0, 1, 99};
    assert(find_single(numbers) == 99);
}

void test_negative_numbers() {
    vector<int> numbers = {-2, -2, 1, -2};
    assert(find_single(numbers) == 1);
}

void test_negative_answer() {
    vector<int> numbers = {5, 5, -7, 5};
    assert(find_single(numbers) == -7);
}

void test_one_number() {
    vector<int> numbers = {4};
    assert(find_single(numbers) == 4);
}

void test_zero() {
    vector<int> numbers = {3, 0, 3, 3};
    assert(find_single(numbers) == 0);
}

void test_long_list() {
    vector<int> numbers = preon_test::joined(preon_test::repeated(preon_test::range(1, 200'001), 3), {777'777});
    assert(find_single(numbers) == 777'777);
}

void test_at_the_start() {
    vector<int> numbers = {8, 3, 3, 3};
    assert(find_single(numbers) == 8);
}

void test_only_the_sign_differs() {
    vector<int> numbers = {4, 4, -4, 4};
    assert(find_single(numbers) == -4);
}

void test_smallest_possible_number() {
    vector<int> numbers = {1, 1, INT_MIN, 1};
    assert(find_single(numbers) == INT_MIN);
}

void test_biggest_possible_number() {
    vector<int> numbers = {-1, 2147483647, -1, -1};
    assert(find_single(numbers) == 2147483647);
}

void test_one_after_the_other() {
    vector<int> numbers = {5, 6, 5, 6, 9, 5, 6};
    assert(find_single(numbers) == 9);
}

void test_random_1() {
    vector<int> numbers = {9, -12, -12, -6, 9, -26, -26, -6, -6, -9, -26, -12, 9};
    assert(find_single(numbers) == -9);
}

void test_random_2() {
    vector<int> numbers = {11, 0, -19, 0, 0, -19, -19};
    assert(find_single(numbers) == 11);
}

void test_random_3() {
    vector<int> numbers = {-11, -4, -11, -18, -11, -4, -18, -15, -15, -4, -18, -3, -15};
    assert(find_single(numbers) == -3);
}

void test_random_4() {
    vector<int> numbers = {-9, 14, -21, -21, 14, -9, -10, 14, -30, -30, -9, -30, -21};
    assert(find_single(numbers) == -10);
}

void test_random_5() {
    vector<int> numbers = {-17, 10, 10, 19, 19, -19, 19, 10, -6, -17, -17, -6, -6};
    assert(find_single(numbers) == -19);
}

void test_random_6() {
    vector<int> numbers = {2, 2, 2, 19};
    assert(find_single(numbers) == 19);
}

void test_random_7() {
    vector<int> numbers = {30, 22, -6, -6, 22, 22, 30, 18, 30, -6};
    assert(find_single(numbers) == 18);
}

void test_random_8() {
    vector<int> numbers = {30, 30, -10, 30};
    assert(find_single(numbers) == -10);
}

void test_random_9() {
    vector<int> numbers = {28, 0, -4, 0, 28, 28, -4, 24, 0, 24, 24, -4, 23};
    assert(find_single(numbers) == 23);
}

void test_random_10() {
    vector<int> numbers = {21, 21, 21, 24, -10, -10, -18, -10, -18, -18};
    assert(find_single(numbers) == 24);
}

void test_random_11() {
    vector<int> numbers = {29, 18, 13, -6, 29, 29, 13, 18, 18, 13};
    assert(find_single(numbers) == -6);
}

void test_random_12() {
    vector<int> numbers = {27, 27, 2, 19, 27, 19, 19};
    assert(find_single(numbers) == 2);
}

void test_random_13() {
    vector<int> numbers = {-5, 11, -5, 11, -22, -5, 11};
    assert(find_single(numbers) == -22);
}

void test_random_14() {
    vector<int> numbers = {-13, -13, -13, -8};
    assert(find_single(numbers) == -8);
}

void test_random_15() {
    vector<int> numbers = {27, 17, 25, 25, 25, 27, 27};
    assert(find_single(numbers) == 17);
}

void test_random_16() {
    vector<int> numbers = {0, 3, 3, 0, -16, 23, 0, 3, -16, -16};
    assert(find_single(numbers) == 23);
}

void test_random_17() {
    vector<int> numbers = {-18, -24, -15, -24, -24, -15, -15};
    assert(find_single(numbers) == -18);
}

void test_random_18() {
    vector<int> numbers = {18, 7, 18, 18};
    assert(find_single(numbers) == 7);
}

void test_random_19() {
    vector<int> numbers = {-20, -20, 26, -20, 26, 16, 26};
    assert(find_single(numbers) == 16);
}

void test_random_20() {
    vector<int> numbers = {-10, -3, -4, 8, -28, -3, 8, -4, -3, -28, 8, -4, -28};
    assert(find_single(numbers) == -10);
}

void test_random_21() {
    vector<int> numbers = {0, -29, 10, 0, -29, -7, -7, 0, -7, -29};
    assert(find_single(numbers) == 10);
}

void test_random_22() {
    vector<int> numbers = {-1, -1, 8, -1};
    assert(find_single(numbers) == 8);
}

void test_random_23() {
    vector<int> numbers = {-19, 2, 26, -19, 2, 26, -1, 4, -1, 2, 26, -19, -1};
    assert(find_single(numbers) == 4);
}

void test_random_24() {
    vector<int> numbers = {-27, -27, -9, -27};
    assert(find_single(numbers) == -9);
}

void test_random_25() {
    vector<int> numbers = {-27, 30, 3, -27, -27, 11, 30, 3, 11, 11, 3, 30, -28};
    assert(find_single(numbers) == -28);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_at_the_end, test_negative_numbers,
                               test_negative_answer, test_one_number, test_zero, test_at_the_start,
                               test_only_the_sign_differs, test_smallest_possible_number,
                               test_biggest_possible_number, test_one_after_the_other, test_random_1,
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
