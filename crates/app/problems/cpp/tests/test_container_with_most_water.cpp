// Tests for container_with_most_water.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../container_with_most_water.cpp"
#include <cassert>

void test_example() {
    vector<int> heights = {1, 8, 6, 2, 5, 4, 8, 3, 7};
    assert(most_water(heights) == 49);
}

void test_two_walls() {
    vector<int> heights = {1, 1};
    assert(most_water(heights) == 1);
}

void test_not_the_highest() {
    vector<int> heights = {1, 2, 4, 3};
    assert(most_water(heights) == 4);
}

void test_far_apart() {
    vector<int> heights = {4, 3, 2, 1, 4};
    assert(most_water(heights) == 16);
}

void test_long_row() {
    vector<int> heights(300'000, 1);
    assert(most_water(heights) == 299'999);
}

void test_both_walls_inside() {
    vector<int> heights = {1, 9, 8, 1};
    assert(most_water(heights) == 8);
}

void test_two_different_walls() {
    vector<int> heights = {2, 9};
    assert(most_water(heights) == 2);
}

void test_one_has_no_height() {
    vector<int> heights = {0, 5};
    assert(most_water(heights) == 0);
}

void test_rising() {
    vector<int> heights = {1, 2, 3, 4, 5};
    assert(most_water(heights) == 6);
}

void test_falling() {
    vector<int> heights = {5, 4, 3, 2, 1};
    assert(most_water(heights) == 6);
}

void test_high_ones_next_to_each_other() {
    vector<int> heights = {1, 2, 50, 50, 2, 1};
    assert(most_water(heights) == 50);
}

void test_walls_in_between_dont_matter() {
    vector<int> heights = {3, 9, 9, 3};
    assert(most_water(heights) == 9);
}

void test_random_1() {
    vector<int> heights = {17, 8, 12};
    assert(most_water(heights) == 24);
}

void test_random_2() {
    vector<int> heights = {13, 9, 10};
    assert(most_water(heights) == 20);
}

void test_random_3() {
    vector<int> heights = {4, 6, 4, 13, 16, 4, 2};
    assert(most_water(heights) == 20);
}

void test_random_4() {
    vector<int> heights = {18, 9, 6};
    assert(most_water(heights) == 12);
}

void test_random_5() {
    vector<int> heights = {20, 0, 12, 9, 6};
    assert(most_water(heights) == 27);
}

void test_random_6() {
    vector<int> heights = {11, 19, 12, 0, 3, 2, 16, 2, 19, 6};
    assert(most_water(heights) == 133);
}

void test_random_7() {
    vector<int> heights = {3, 1, 9, 5, 3, 13, 0};
    assert(most_water(heights) == 27);
}

void test_random_8() {
    vector<int> heights = {9, 6, 19, 14, 4, 5, 5, 8, 18, 3};
    assert(most_water(heights) == 108);
}

void test_random_9() {
    vector<int> heights = {1, 6, 4, 14, 3, 6, 3, 9, 17, 3};
    assert(most_water(heights) == 70);
}

void test_random_10() {
    vector<int> heights = {9, 6, 13, 5, 0, 12, 3, 19, 2};
    assert(most_water(heights) == 65);
}

void test_random_11() {
    vector<int> heights = {14, 18, 14, 11, 20, 4};
    assert(most_water(heights) == 56);
}

void test_random_12() {
    vector<int> heights = {5, 10, 18, 3, 9, 17, 7, 18, 15, 16};
    assert(most_water(heights) == 112);
}

void test_random_13() {
    vector<int> heights = {14, 4};
    assert(most_water(heights) == 4);
}

void test_random_14() {
    vector<int> heights = {16, 13, 14};
    assert(most_water(heights) == 28);
}

void test_random_15() {
    vector<int> heights = {0, 4, 16, 6, 8, 20, 1, 19, 6, 6};
    assert(most_water(heights) == 80);
}

void test_random_16() {
    vector<int> heights = {8, 11};
    assert(most_water(heights) == 8);
}

void test_random_17() {
    vector<int> heights = {14, 9, 1};
    assert(most_water(heights) == 9);
}

void test_random_18() {
    vector<int> heights = {1, 15, 11, 5};
    assert(most_water(heights) == 11);
}

void test_random_19() {
    vector<int> heights = {6, 17, 12, 18, 15, 11, 9};
    assert(most_water(heights) == 45);
}

void test_random_20() {
    vector<int> heights = {10, 8};
    assert(most_water(heights) == 8);
}

void test_random_21() {
    vector<int> heights = {2, 1, 3, 9};
    assert(most_water(heights) == 6);
}

void test_random_22() {
    vector<int> heights = {1, 10, 2, 3, 2, 1, 11, 11, 17};
    assert(most_water(heights) == 70);
}

void test_random_23() {
    vector<int> heights = {7, 4, 1};
    assert(most_water(heights) == 4);
}

void test_random_24() {
    vector<int> heights = {9, 1, 0, 15, 15, 4, 9, 10, 10, 18};
    assert(most_water(heights) == 90);
}

void test_random_25() {
    vector<int> heights = {10, 2, 7};
    assert(most_water(heights) == 14);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_walls, test_not_the_highest, test_far_apart,
                               test_both_walls_inside, test_two_different_walls, test_one_has_no_height,
                               test_rising, test_falling, test_high_ones_next_to_each_other,
                               test_walls_in_between_dont_matter, test_random_1, test_random_2,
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
