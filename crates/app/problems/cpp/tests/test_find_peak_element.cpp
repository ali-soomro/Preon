// Tests for find_peak_element.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../find_peak_element.cpp"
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

void check(const vector<int>& numbers) {
    vector<int> given = numbers;
    int i = find_peak(given), size = numbers.size();
    assert(0 <= i && i < size && "that isn't a position in the list");
    assert((i == 0 || numbers[i - 1] < numbers[i]) && "that isn't a peak");
    assert((i == size - 1 || numbers[i + 1] < numbers[i]) && "that isn't a peak");
}

}  // namespace preon_test

void test_example() {
    preon_test::check({1, 2, 3, 1});
}

void test_two_peaks() {
    preon_test::check({1, 2, 1, 3, 5, 6, 4});
}

void test_one_number() {
    preon_test::check({1});
}

void test_rising() {
    preon_test::check({1, 2, 3});
}

void test_falling() {
    preon_test::check({3, 2, 1});
}

void test_two_numbers() {
    preon_test::check({1, 2});
}

void test_up_and_down() {
    preon_test::check({5, 1, 5, 1, 5, 1});
}

void test_few_looks() {
    vector<int> numbers = preon_test::joined(preon_test::range(0, 700'000), preon_test::range(0, 300'000));
    for (int i = 0; i < 100'000; i++) {
        numbers[699'999] = 1'000'000 + i;
        int found = find_peak(numbers);
        assert(found == 699'999 || found == 999'999);
    }
}

void test_two_falling_numbers() {
    preon_test::check({2, 1});
}

void test_valley() {
    preon_test::check({5, 1, 6});
}

void test_only_the_last() {
    preon_test::check({4, 5, 6, 7, 9});
}

void test_smallest_possible_number() {
    preon_test::check({INT_MIN});
}

void test_smallest_numbers() {
    preon_test::check({INT_MIN, -2147483647, INT_MIN});
}

void test_biggest_at_the_end() {
    preon_test::check({1, 0, 2147483647});
}

void test_random_1() {
    preon_test::check({1, 2, 12, -5, 16, 20, 5});
}

void test_random_2() {
    preon_test::check({-5, -8});
}

void test_random_3() {
    preon_test::check({20, -1, 15, 20, 14, 17, 10, 7, 19, 13});
}

void test_random_4() {
    preon_test::check({9, 16});
}

void test_random_5() {
    preon_test::check({-2, 15, -1});
}

void test_random_6() {
    preon_test::check({-8, 13, 4, 14, 2, 7, -1, 12});
}

void test_random_7() {
    preon_test::check({6, 12, 11, -7});
}

void test_random_8() {
    preon_test::check({10, 11, -7, 2, 19, 12, -3, 2, 7});
}

void test_random_9() {
    preon_test::check({11, 6});
}

void test_random_10() {
    preon_test::check({-4, 5, -5, 7, 5, 8, 15, 20, -5});
}

void test_random_11() {
    preon_test::check({-8, 18, 0, 11, 3, 15, 10});
}

void test_random_12() {
    preon_test::check({10, -6, 2});
}

void test_random_13() {
    preon_test::check({10, 4, -7, 20});
}

void test_random_14() {
    preon_test::check({3, 14, 19, 13, 20, 5, 14, 7});
}

void test_random_15() {
    preon_test::check({-6, -9});
}

void test_random_16() {
    preon_test::check({4, 18, 19});
}

void test_random_17() {
    preon_test::check({19, -8});
}

void test_random_18() {
    preon_test::check({0, -5, -2, -4, 0, 8, 5});
}

void test_random_19() {
    preon_test::check({4, 6, 17, 7, 8, 3});
}

void test_random_20() {
    preon_test::check({8, 13});
}

void test_random_21() {
    preon_test::check({-3, 12, -2, 11, 7, 8, 17, 19});
}

void test_random_22() {
    preon_test::check({-4, 0, 15, -1, 8, -4});
}

void test_random_23() {
    preon_test::check({13, 14, 8, -8, -6});
}

void test_random_24() {
    preon_test::check({14, 0, -2, 11, 15, -5, 14});
}

void test_random_25() {
    preon_test::check({-6, 1, -4, -2, 18, 19, -3, 20});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_peaks, test_one_number, test_rising, test_falling,
                               test_two_numbers, test_up_and_down, test_two_falling_numbers,
                               test_valley, test_only_the_last, test_smallest_possible_number,
                               test_smallest_numbers, test_biggest_at_the_end, test_random_1,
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
