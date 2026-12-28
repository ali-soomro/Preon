// Tests for find_first_and_last_position_of_element_in_sorted_array.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../find_first_and_last_position_of_element_in_sorted_array.cpp"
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
    vector<int> numbers = {5, 7, 7, 8, 8, 10};
    assert(positions(numbers, 8) == vector<int>{3, 4});
}

void test_not_there() {
    vector<int> numbers = {5, 7, 7, 8, 8, 10};
    assert(positions(numbers, 6) == vector<int>{-1, -1});
}

void test_empty_list() {
    vector<int> numbers = {};
    assert(positions(numbers, 0) == vector<int>{-1, -1});
}

void test_only_once() {
    vector<int> numbers = {1, 2, 3};
    assert(positions(numbers, 2) == vector<int>{1, 1});
}

void test_all_equal() {
    vector<int> numbers = {2, 2, 2};
    assert(positions(numbers, 2) == vector<int>{0, 2});
}

void test_at_the_end() {
    vector<int> numbers = {1, 4, 4};
    assert(positions(numbers, 4) == vector<int>{1, 2});
}

void test_too_big() {
    vector<int> numbers = {1, 2};
    assert(positions(numbers, 9) == vector<int>{-1, -1});
}

void test_few_looks() {
    vector<int> numbers = preon_test::joined(preon_test::joined({1}, preon_test::repeated(vector<int>{7}, 999'998)), {9});
    for (int i = 0; i < 100'000; i++) {
        // The sevens start one place later every time.
        numbers[i] = 1;
        assert((positions(numbers, 7) == vector<int>{i + 1, 999'998}));
    }
}

void test_few_looks_near_the_end() {
    vector<int> numbers = preon_test::range(0, 1'000'000);
    for (int i = 999'999; i >= 900'000; i--) assert((positions(numbers, i) == vector<int>{i, i}));
    for (int i = 0; i < 100'000; i++) assert((positions(numbers, 1'000'000 + i) == vector<int>{-1, -1}));
}

void test_at_the_start() {
    vector<int> numbers = {3, 3, 4};
    assert(positions(numbers, 3) == vector<int>{0, 1});
}

void test_too_small() {
    vector<int> numbers = {1, 2};
    assert(positions(numbers, 0) == vector<int>{-1, -1});
}

void test_one_number() {
    vector<int> numbers = {5};
    assert(positions(numbers, 5) == vector<int>{0, 0});
}

void test_one_other_number() {
    vector<int> numbers = {5};
    assert(positions(numbers, 4) == vector<int>{-1, -1});
}

void test_negative_numbers() {
    vector<int> numbers = {-3, -3, -3, 0};
    assert(positions(numbers, -3) == vector<int>{0, 2});
}

void test_biggest_number() {
    vector<int> numbers = {1, 2147483647, 2147483647};
    assert(positions(numbers, 2147483647) == vector<int>{1, 2});
}

void test_random_1() {
    vector<int> numbers = {1, 2, 3, 3, 3, 4, 4, 4, 5, 5, 6};
    assert(positions(numbers, 5) == vector<int>{8, 9});
}

void test_random_2() {
    vector<int> numbers = {1, 1, 3, 5, 5, 5, 6, 6};
    assert(positions(numbers, 8) == vector<int>{-1, -1});
}

void test_random_3() {
    vector<int> numbers = {1, 1, 1, 1, 3, 4, 4, 4};
    assert(positions(numbers, 1) == vector<int>{0, 3});
}

void test_random_4() {
    vector<int> numbers = {0, 0, 1, 1, 2, 2, 2, 3, 3, 5, 5, 6};
    assert(positions(numbers, 1) == vector<int>{2, 3});
}

void test_random_5() {
    vector<int> numbers = {1, 4, 5, 6, 6};
    assert(positions(numbers, 1) == vector<int>{0, 0});
}

void test_random_6() {
    vector<int> numbers = {3, 3, 5};
    assert(positions(numbers, 5) == vector<int>{2, 2});
}

void test_random_7() {
    vector<int> numbers = {0, 1, 2, 2, 2, 5, 5, 5, 6, 6};
    assert(positions(numbers, 2) == vector<int>{2, 4});
}

void test_random_8() {
    vector<int> numbers = {0, 1, 1, 2, 3, 3, 6};
    assert(positions(numbers, 0) == vector<int>{0, 0});
}

void test_random_9() {
    vector<int> numbers = {0, 2, 5};
    assert(positions(numbers, 0) == vector<int>{0, 0});
}

void test_random_10() {
    vector<int> numbers = {0, 2, 3, 4, 4, 4, 5, 6, 6};
    assert(positions(numbers, 6) == vector<int>{7, 8});
}

void test_random_11() {
    vector<int> numbers = {1};
    assert(positions(numbers, 1) == vector<int>{0, 0});
}

void test_random_12() {
    vector<int> numbers = {0, 2, 2, 3, 4, 6, 6, 6};
    assert(positions(numbers, 2) == vector<int>{1, 2});
}

void test_random_13() {
    vector<int> numbers = {1, 1, 2, 2, 4, 4, 6};
    assert(positions(numbers, 1) == vector<int>{0, 1});
}

void test_random_14() {
    vector<int> numbers = {3};
    assert(positions(numbers, 3) == vector<int>{0, 0});
}

void test_random_15() {
    vector<int> numbers = {3, 5, 5};
    assert(positions(numbers, 5) == vector<int>{1, 2});
}

void test_random_16() {
    vector<int> numbers = {0, 0, 0, 1, 2, 5, 6};
    assert(positions(numbers, 1) == vector<int>{3, 3});
}

void test_random_17() {
    vector<int> numbers = {1, 1, 1, 5, 6, 6};
    assert(positions(numbers, 1) == vector<int>{0, 2});
}

void test_random_18() {
    vector<int> numbers = {0, 1, 1, 3, 4};
    assert(positions(numbers, 3) == vector<int>{3, 3});
}

void test_random_19() {
    vector<int> numbers = {3, 5, 6, 6};
    assert(positions(numbers, 6) == vector<int>{2, 3});
}

void test_random_20() {
    vector<int> numbers = {0, 0, 3, 4, 4};
    assert(positions(numbers, 3) == vector<int>{2, 2});
}

void test_random_21() {
    vector<int> numbers = {0, 1, 1, 1, 2, 3, 4, 4};
    assert(positions(numbers, 4) == vector<int>{6, 7});
}

void test_random_22() {
    vector<int> numbers = {0, 0, 1, 2, 2, 2, 3, 3, 4, 4, 5, 6};
    assert(positions(numbers, 1) == vector<int>{2, 2});
}

void test_random_23() {
    vector<int> numbers = {0, 0, 1, 2, 2, 2, 2, 3, 5, 5, 5, 6};
    assert(positions(numbers, 0) == vector<int>{0, 1});
}

void test_random_24() {
    vector<int> numbers = {0, 1, 2, 2, 4, 4, 5, 5, 5, 6, 6, 6};
    assert(positions(numbers, 4) == vector<int>{4, 5});
}

void test_random_25() {
    vector<int> numbers = {4};
    assert(positions(numbers, 8) == vector<int>{-1, -1});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_there, test_empty_list, test_only_once,
                               test_all_equal, test_at_the_end, test_too_big, test_at_the_start,
                               test_too_small, test_one_number, test_one_other_number,
                               test_negative_numbers, test_biggest_number, test_random_1, test_random_2,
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
