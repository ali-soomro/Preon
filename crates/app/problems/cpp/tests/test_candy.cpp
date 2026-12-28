// Tests for candy.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../candy.cpp"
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
    vector<int> ratings = {1, 0, 2};
    assert(fewest_sweets(ratings) == 5);
}

void test_equal_neighbours() {
    vector<int> ratings = {1, 2, 2};
    assert(fewest_sweets(ratings) == 4);
}

void test_one_child() {
    vector<int> ratings = {3};
    assert(fewest_sweets(ratings) == 1);
}

void test_falling() {
    vector<int> ratings = {5, 4, 3, 2, 1};
    assert(fewest_sweets(ratings) == 15);
}

void test_all_equal() {
    vector<int> ratings = {2, 2, 2};
    assert(fewest_sweets(ratings) == 3);
}

void test_up_and_then_down() {
    vector<int> ratings = {1, 3, 4, 5, 2};
    assert(fewest_sweets(ratings) == 11);
}

void test_two_hills() {
    vector<int> ratings = {1, 2, 87, 87, 87, 2, 1};
    assert(fewest_sweets(ratings) == 13);
}

void test_many_children() {
    vector<int> ratings = preon_test::joined(preon_test::range(20'000, 0, -1), vector<int>(1'000'000, 1));
    assert(fewest_sweets(ratings) == 201'010'000);
}

void test_both_sides_equally_long() {
    vector<int> ratings = {1, 2, 1};
    assert(fewest_sweets(ratings) == 4);
}

void test_two_children() {
    vector<int> ratings = {4, 9};
    assert(fewest_sweets(ratings) == 3);
}

void test_a_valley() {
    vector<int> ratings = {3, 2, 1, 2, 3};
    assert(fewest_sweets(ratings) == 11);
}

void test_longer_way_down() {
    vector<int> ratings = {1, 2, 4, 3, 2, 1};
    assert(fewest_sweets(ratings) == 13);
}

void test_longer_way_up() {
    vector<int> ratings = {1, 2, 3, 4, 2, 1};
    assert(fewest_sweets(ratings) == 13);
}

void test_equal_at_the_top() {
    vector<int> ratings = {1, 3, 3, 1};
    assert(fewest_sweets(ratings) == 6);
}

void test_equal_on_the_way_down() {
    vector<int> ratings = {4, 3, 3, 2};
    assert(fewest_sweets(ratings) == 6);
}

void test_rising() {
    vector<int> ratings = {1, 2, 3, 4};
    assert(fewest_sweets(ratings) == 10);
}

void test_random_1() {
    vector<int> ratings = {3, 5};
    assert(fewest_sweets(ratings) == 3);
}

void test_random_2() {
    vector<int> ratings = {0, 3, 3, 1, 1, 1, 3};
    assert(fewest_sweets(ratings) == 10);
}

void test_random_3() {
    vector<int> ratings = {5, 1, 1, 2, 4};
    assert(fewest_sweets(ratings) == 9);
}

void test_random_4() {
    vector<int> ratings = {4, 6, 6, 4, 6, 5};
    assert(fewest_sweets(ratings) == 9);
}

void test_random_5() {
    vector<int> ratings = {5, 4};
    assert(fewest_sweets(ratings) == 3);
}

void test_random_6() {
    vector<int> ratings = {4, 4, 2, 6, 2, 0, 5, 6, 6};
    assert(fewest_sweets(ratings) == 16);
}

void test_random_7() {
    vector<int> ratings = {1, 5, 5, 6, 5};
    assert(fewest_sweets(ratings) == 7);
}

void test_random_8() {
    vector<int> ratings = {4, 3, 4, 6, 5, 1, 0, 4};
    assert(fewest_sweets(ratings) == 17);
}

void test_random_9() {
    vector<int> ratings = {2, 4, 1, 1, 4, 1};
    assert(fewest_sweets(ratings) == 8);
}

void test_random_10() {
    vector<int> ratings = {2, 4, 5};
    assert(fewest_sweets(ratings) == 6);
}

void test_random_11() {
    vector<int> ratings = {6, 1, 0, 6, 5, 5, 5, 6};
    assert(fewest_sweets(ratings) == 13);
}

void test_random_12() {
    vector<int> ratings = {4, 5, 1, 4};
    assert(fewest_sweets(ratings) == 6);
}

void test_random_13() {
    vector<int> ratings = {3, 5, 6};
    assert(fewest_sweets(ratings) == 6);
}

void test_random_14() {
    vector<int> ratings = {2, 6, 3, 1, 5, 4};
    assert(fewest_sweets(ratings) == 10);
}

void test_random_15() {
    vector<int> ratings = {6, 3, 4, 5, 2, 5, 5};
    assert(fewest_sweets(ratings) == 12);
}

void test_random_16() {
    vector<int> ratings = {4, 5, 2, 4, 5, 0, 4, 2};
    assert(fewest_sweets(ratings) == 13);
}

void test_random_17() {
    vector<int> ratings = {2, 2, 4, 4, 6, 5, 2, 4};
    assert(fewest_sweets(ratings) == 13);
}

void test_random_18() {
    vector<int> ratings = {6, 6, 3, 0, 3, 3, 6, 5, 1};
    assert(fewest_sweets(ratings) == 16);
}

void test_random_19() {
    vector<int> ratings = {2, 6, 0, 2, 4, 5, 1};
    assert(fewest_sweets(ratings) == 14);
}

void test_random_20() {
    vector<int> ratings = {0, 3, 4, 5, 0, 5};
    assert(fewest_sweets(ratings) == 13);
}

void test_random_21() {
    vector<int> ratings = {5, 5, 0, 1, 3, 5};
    assert(fewest_sweets(ratings) == 13);
}

void test_random_22() {
    vector<int> ratings = {5, 6, 5, 0, 0, 4, 5, 5, 4};
    assert(fewest_sweets(ratings) == 16);
}

void test_random_23() {
    vector<int> ratings = {3, 4, 1, 2, 3, 4, 6};
    assert(fewest_sweets(ratings) == 18);
}

void test_random_24() {
    vector<int> ratings = {0, 3, 5, 1, 4, 3, 6};
    assert(fewest_sweets(ratings) == 12);
}

void test_random_25() {
    vector<int> ratings = {6, 1};
    assert(fewest_sweets(ratings) == 3);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_equal_neighbours, test_one_child, test_falling,
                               test_all_equal, test_up_and_then_down, test_two_hills,
                               test_both_sides_equally_long, test_two_children, test_a_valley,
                               test_longer_way_down, test_longer_way_up, test_equal_at_the_top,
                               test_equal_on_the_way_down, test_rising, test_random_1, test_random_2,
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
