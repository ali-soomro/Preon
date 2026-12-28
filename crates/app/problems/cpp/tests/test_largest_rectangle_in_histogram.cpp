// Tests for largest_rectangle_in_histogram.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../largest_rectangle_in_histogram.cpp"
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
    vector<int> heights = {2, 1, 5, 6, 2, 3};
    assert(largest(heights) == 10);
}

void test_two_bars() {
    vector<int> heights = {2, 4};
    assert(largest(heights) == 4);
}

void test_low_but_wide() {
    vector<int> heights = {1, 1, 1, 1, 3};
    assert(largest(heights) == 5);
}

void test_one_bar() {
    vector<int> heights = {7};
    assert(largest(heights) == 7);
}

void test_with_a_gap() {
    vector<int> heights = {5, 0, 5};
    assert(largest(heights) == 5);
}

void test_rising() {
    vector<int> heights = {1, 2, 3, 4, 5};
    assert(largest(heights) == 9);
}

void test_long_row() {
    vector<int> heights = preon_test::joined(preon_test::range(1, 1'000), vector<int>(300'000, 1'000));
    assert(largest(heights) == 300'000'000);
}

void test_low_in_the_middle() {
    vector<int> heights = {2, 1, 2};
    assert(largest(heights) == 3);
}

void test_falling() {
    vector<int> heights = {5, 4, 3, 2, 1};
    assert(largest(heights) == 9);
}

void test_all_equal() {
    vector<int> heights = {3, 3, 3, 3};
    assert(largest(heights) == 12);
}

void test_a_hill() {
    vector<int> heights = {1, 3, 5, 3, 1};
    assert(largest(heights) == 9);
}

void test_a_dip_in_the_middle() {
    vector<int> heights = {6, 6, 2, 6, 6};
    assert(largest(heights) == 12);
}

void test_wide_across_a_dip() {
    vector<int> heights = {4, 4, 3, 4, 4};
    assert(largest(heights) == 15);
}

void test_only_flat_ground() {
    vector<int> heights = {0, 0, 1};
    assert(largest(heights) == 1);
}

void test_random_1() {
    vector<int> heights = {0, 4, 7, 3, 0, 7, 10, 4, 6, 5};
    assert(largest(heights) == 20);
}

void test_random_2() {
    vector<int> heights = {8, 6, 3, 5, 5, 2, 4, 2};
    assert(largest(heights) == 16);
}

void test_random_3() {
    vector<int> heights = {2, 2, 4, 10, 10, 9, 9, 12};
    assert(largest(heights) == 45);
}

void test_random_4() {
    vector<int> heights = {10, 1, 0, 1, 9, 2};
    assert(largest(heights) == 10);
}

void test_random_5() {
    vector<int> heights = {0, 11, 1, 6, 5, 5, 2, 10};
    assert(largest(heights) == 15);
}

void test_random_6() {
    vector<int> heights = {1, 10, 2, 10, 6, 9};
    assert(largest(heights) == 18);
}

void test_random_7() {
    vector<int> heights = {9, 1, 8};
    assert(largest(heights) == 9);
}

void test_random_8() {
    vector<int> heights = {6, 12, 11, 9, 6, 11, 11, 9, 9, 5};
    assert(largest(heights) == 54);
}

void test_random_9() {
    vector<int> heights = {7, 1, 1, 9, 7, 1, 2, 6, 9};
    assert(largest(heights) == 14);
}

void test_random_10() {
    vector<int> heights = {9, 12, 7, 5, 10, 10, 12, 1, 6};
    assert(largest(heights) == 35);
}

void test_random_11() {
    vector<int> heights = {6, 2, 11, 8, 10, 0, 6, 12, 10, 11, 0};
    assert(largest(heights) == 30);
}

void test_random_12() {
    vector<int> heights = {3, 2, 3, 12, 0, 7, 7, 1, 11};
    assert(largest(heights) == 14);
}

void test_random_13() {
    vector<int> heights = {0, 9, 9, 1, 6, 12};
    assert(largest(heights) == 18);
}

void test_random_14() {
    vector<int> heights = {10, 10, 2, 8, 5, 3, 11, 3, 3};
    assert(largest(heights) == 20);
}

void test_random_15() {
    vector<int> heights = {6, 1, 5};
    assert(largest(heights) == 6);
}

void test_random_16() {
    vector<int> heights = {0, 10, 10, 0, 3, 8, 8, 3, 5};
    assert(largest(heights) == 20);
}

void test_random_17() {
    vector<int> heights = {4, 0, 2, 11, 3, 4, 9};
    assert(largest(heights) == 12);
}

void test_random_18() {
    vector<int> heights = {8, 11, 1, 7};
    assert(largest(heights) == 16);
}

void test_random_19() {
    vector<int> heights = {3, 7, 7, 2, 6, 6};
    assert(largest(heights) == 14);
}

void test_random_20() {
    vector<int> heights = {10, 8};
    assert(largest(heights) == 16);
}

void test_random_21() {
    vector<int> heights = {1, 0, 4, 11, 11, 10, 1, 1, 8, 5};
    assert(largest(heights) == 30);
}

void test_random_22() {
    vector<int> heights = {5, 4, 11, 2, 11, 0, 12, 1, 0, 10};
    assert(largest(heights) == 12);
}

void test_random_23() {
    vector<int> heights = {10, 3, 8, 6};
    assert(largest(heights) == 12);
}

void test_random_24() {
    vector<int> heights = {6, 0, 12, 12, 12, 11, 6, 3};
    assert(largest(heights) == 44);
}

void test_random_25() {
    vector<int> heights = {11, 11, 7, 8, 2, 7, 2, 8, 1, 4, 6};
    assert(largest(heights) == 28);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_bars, test_low_but_wide, test_one_bar,
                               test_with_a_gap, test_rising, test_low_in_the_middle, test_falling,
                               test_all_equal, test_a_hill, test_a_dip_in_the_middle,
                               test_wide_across_a_dip, test_only_flat_ground, test_random_1,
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
