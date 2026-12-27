// Tests for trapping_rain_water.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../trapping_rain_water.cpp"
#include <cassert>

namespace preon_test {

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

}  // namespace preon_test

void test_example() {
    vector<int> heights = {0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1};
    assert(water(heights) == 6);
}

void test_one_big_gap() {
    vector<int> heights = {4, 2, 0, 3, 2, 5};
    assert(water(heights) == 9);
}

void test_only_up() {
    vector<int> heights = {1, 2, 3};
    assert(water(heights) == 0);
}

void test_nothing_there() {
    vector<int> heights = {};
    assert(water(heights) == 0);
}

void test_flat() {
    vector<int> heights = {2, 2, 2};
    assert(water(heights) == 0);
}

void test_long_wall() {
    vector<int> heights = preon_test::joined(preon_test::joined({1'000}, vector<int>(299'998, 0)), {1});
    assert(water(heights) == 299'998);
}

void test_two_equal_walls() {
    vector<int> heights = {3, 3, 1, 5};
    assert(water(heights) == 2);
}

void test_only_down() {
    vector<int> heights = {3, 2, 1};
    assert(water(heights) == 0);
}

void test_one_wall() {
    vector<int> heights = {5};
    assert(water(heights) == 0);
}

void test_two_walls() {
    vector<int> heights = {5, 5};
    assert(water(heights) == 0);
}

void test_a_hill() {
    vector<int> heights = {1, 3, 1};
    assert(water(heights) == 0);
}

void test_smaller_walls_under_water() {
    vector<int> heights = {5, 1, 3, 1, 5};
    assert(water(heights) == 10);
}

void test_steps_inside() {
    vector<int> heights = {5, 2, 1, 2, 4};
    assert(water(heights) == 7);
}

void test_highest_in_the_middle() {
    vector<int> heights = {2, 0, 5, 0, 3};
    assert(water(heights) == 5);
}

void test_random_1() {
    vector<int> heights = {5, 7, 4, 2, 0, 3, 7, 1, 1, 5};
    assert(water(heights) == 27);
}

void test_random_2() {
    vector<int> heights = {7, 7, 3, 3, 3, 1, 6, 3};
    assert(water(heights) == 14);
}

void test_random_3() {
    vector<int> heights = {0, 5, 5, 3, 0, 4, 5, 7};
    assert(water(heights) == 8);
}

void test_random_4() {
    vector<int> heights = {2, 5, 4, 4};
    assert(water(heights) == 0);
}

void test_random_5() {
    vector<int> heights = {0, 3, 3, 5, 6};
    assert(water(heights) == 0);
}

void test_random_6() {
    vector<int> heights = {3, 2, 6, 1, 4, 0, 2, 3, 6};
    assert(water(heights) == 21);
}

void test_random_7() {
    vector<int> heights = {2, 4, 4, 4, 2, 2, 4, 4, 2, 5};
    assert(water(heights) == 6);
}

void test_random_8() {
    vector<int> heights = {7, 5, 0, 5, 7, 1, 4, 2, 4, 4, 4, 5};
    assert(water(heights) == 22);
}

void test_random_9() {
    vector<int> heights = {6, 2, 7, 4, 1};
    assert(water(heights) == 4);
}

void test_random_10() {
    vector<int> heights = {4, 7, 5, 1, 0, 2, 5, 6, 3};
    assert(water(heights) == 17);
}

void test_random_11() {
    vector<int> heights = {0, 6, 6, 4, 1, 4, 5, 1, 7, 7, 0};
    assert(water(heights) == 15);
}

void test_random_12() {
    vector<int> heights = {0, 5, 6, 5, 7, 3, 3, 1, 7};
    assert(water(heights) == 15);
}

void test_random_13() {
    vector<int> heights = {6, 5, 4, 7, 0, 3, 1};
    assert(water(heights) == 6);
}

void test_random_14() {
    vector<int> heights = {7, 5, 6, 0};
    assert(water(heights) == 1);
}

void test_random_15() {
    vector<int> heights = {1, 0, 7, 1, 6, 2};
    assert(water(heights) == 6);
}

void test_random_16() {
    vector<int> heights = {4, 0, 1, 6, 3, 5, 2, 2, 4, 0, 4};
    assert(water(heights) == 17);
}

void test_random_17() {
    vector<int> heights = {1, 5, 7, 6, 6, 1, 1, 5, 7};
    assert(water(heights) == 16);
}

void test_random_18() {
    vector<int> heights = {1, 6, 2, 5, 2, 0, 4, 7, 0, 1, 3};
    assert(water(heights) == 22);
}

void test_random_19() {
    vector<int> heights = {5, 4, 1, 2};
    assert(water(heights) == 1);
}

void test_random_20() {
    vector<int> heights = {2, 7, 6, 3, 2, 1, 3};
    assert(water(heights) == 3);
}

void test_random_21() {
    vector<int> heights = {3, 1, 2, 6, 5, 4, 2, 0, 3, 3};
    assert(water(heights) == 7);
}

void test_random_22() {
    vector<int> heights = {6, 0, 1, 2};
    assert(water(heights) == 3);
}

void test_random_23() {
    vector<int> heights = {7, 7, 6, 4, 0, 0};
    assert(water(heights) == 0);
}

void test_random_24() {
    vector<int> heights = {0, 3, 5, 5, 3, 1, 1, 2};
    assert(water(heights) == 2);
}

void test_random_25() {
    vector<int> heights = {7, 2, 2, 7, 4, 1};
    assert(water(heights) == 10);
}

void test_every_call_starts_fresh() {
    vector<int> heights = {1, 2, 3};
    assert(water(heights) == 0);
    vector<int> heights2 = {5, 7, 4, 2, 0, 3, 7, 1, 1, 5};
    assert(water(heights2) == 27);
    vector<int> heights3 = {7, 5, 6, 0};
    assert(water(heights3) == 1);
    vector<int> heights4 = {7, 5, 0, 5, 7, 1, 4, 2, 4, 4, 4, 5};
    assert(water(heights4) == 22);
    vector<int> heights5 = {3, 3, 1, 5};
    assert(water(heights5) == 2);
    vector<int> heights6 = {1, 2, 3};
    assert(water(heights6) == 0);
    vector<int> heights7 = {5, 7, 4, 2, 0, 3, 7, 1, 1, 5};
    assert(water(heights7) == 27);
}
