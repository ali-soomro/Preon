// Tests for sort_colors.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../sort_colors.cpp"
#include <cassert>

namespace test {

vector<int> after(vector<int> colors) {
    sort_colors(colors);
    return colors;
}

}  // namespace test

void test_example() {
    assert(test::after({2, 0, 2, 1, 1, 0}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_one_of_each() {
    assert(test::after({2, 0, 1}) == vector<int>{0, 1, 2});
}

void test_backwards() {
    assert(test::after({2, 2, 1, 1, 0, 0}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_two_colors() {
    assert(test::after({2, 0}) == vector<int>{0, 2});
}

void test_one_missing() {
    assert(test::after({1, 0, 1, 0}) == vector<int>{0, 0, 1, 1});
}

void test_swapped_one_counts_too() {
    assert(test::after({1, 2, 0}) == vector<int>{0, 1, 2});
}

void test_only_the_ends_are_wrong() {
    assert(test::after({2, 1, 1, 1, 0}) == vector<int>{0, 1, 1, 1, 2});
}

void test_no_zeros() {
    assert(test::after({2, 1, 2, 1}) == vector<int>{1, 1, 2, 2});
}

void test_no_ones() {
    assert(test::after({2, 0, 0, 2, 0}) == vector<int>{0, 0, 0, 2, 2});
}

void test_twos_at_the_start() {
    assert(test::after({2, 2, 2, 0}) == vector<int>{0, 2, 2, 2});
}

void test_last_one_is_wrong() {
    assert(test::after({0, 1, 2, 0}) == vector<int>{0, 0, 1, 2});
}

void test_random_1() {
    assert(test::after({1, 1, 0, 0, 1, 1, 1, 2, 0}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2});
}

void test_random_2() {
    assert(test::after({2, 1, 2, 0, 2, 2, 2, 0, 2, 0, 2}) == vector<int>{0, 0, 0, 1, 2, 2, 2, 2, 2, 2, 2});
}

void test_random_3() {
    assert(test::after({0, 0, 1, 1, 0, 0, 1, 2, 0, 0}) == vector<int>{0, 0, 0, 0, 0, 0, 1, 1, 1, 2});
}

void test_random_4() {
    assert(test::after({0, 1, 0, 2, 0, 0, 2, 2, 0, 1, 1}) == vector<int>{0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2});
}

void test_random_5() {
    assert(test::after({2, 2, 1, 2, 0}) == vector<int>{0, 1, 2, 2, 2});
}

void test_random_6() {
    assert(test::after({2, 2, 0, 0, 2}) == vector<int>{0, 0, 2, 2, 2});
}

void test_random_7() {
    assert(test::after({2, 0, 2, 1}) == vector<int>{0, 1, 2, 2});
}

void test_random_8() {
    assert(test::after({2, 0, 1, 2, 2}) == vector<int>{0, 1, 2, 2, 2});
}

void test_random_9() {
    assert(test::after({0, 0, 1, 2, 2, 1, 2, 2, 1, 1, 1, 2}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
}

void test_random_10() {
    assert(test::after({1, 1, 1, 2, 1, 0, 0, 2, 0}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 2, 2});
}

void test_random_11() {
    assert(test::after({0, 2, 0, 0, 1}) == vector<int>{0, 0, 0, 1, 2});
}

void test_random_12() {
    assert(test::after({0, 2, 1, 0, 1}) == vector<int>{0, 0, 1, 1, 2});
}

void test_random_13() {
    assert(test::after({2, 0, 2, 0, 2, 1, 1, 1, 0, 1, 2}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2});
}

void test_random_14() {
    assert(test::after({0, 2, 0, 0, 1, 2}) == vector<int>{0, 0, 0, 1, 2, 2});
}

void test_random_15() {
    assert(test::after({1, 1, 1, 2, 1, 1, 0}) == vector<int>{0, 1, 1, 1, 1, 1, 2});
}

void test_random_16() {
    assert(test::after({0, 2, 2, 0, 2, 1, 0, 1, 0, 1}) == vector<int>{0, 0, 0, 0, 1, 1, 1, 2, 2, 2});
}

void test_random_17() {
    assert(test::after({2, 1, 0, 2, 1, 1, 0, 1, 0, 2, 1}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2});
}

void test_random_18() {
    assert(test::after({2, 1, 1, 2, 1, 0, 1, 0, 1, 2, 0}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2});
}

void test_random_19() {
    assert(test::after({0, 0, 0, 2, 0, 1, 0}) == vector<int>{0, 0, 0, 0, 0, 1, 2});
}

void test_random_20() {
    assert(test::after({0, 2, 2, 0, 0, 1}) == vector<int>{0, 0, 0, 1, 2, 2});
}

void test_random_21() {
    assert(test::after({2, 1, 0, 0, 0, 2, 0}) == vector<int>{0, 0, 0, 0, 1, 2, 2});
}

void test_random_22() {
    assert(test::after({1, 1, 1, 0, 2, 0, 0, 2, 1}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 2, 2});
}

void test_random_23() {
    assert(test::after({2, 1, 2, 2, 1, 2, 1}) == vector<int>{1, 1, 1, 2, 2, 2, 2});
}

void test_random_24() {
    assert(test::after({1, 0, 1, 1}) == vector<int>{0, 1, 1, 1});
}

void test_random_25() {
    assert(test::after({1, 0, 0, 1, 2, 2, 1, 2, 1, 2, 2, 1}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
}

void test_every_call_starts_fresh() {
    assert(test::after({2, 0}) == vector<int>{0, 2});
    assert(test::after({0, 0, 1, 2, 2, 1, 2, 2, 1, 1, 1, 2}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
    assert(test::after({2, 0, 1}) == vector<int>{0, 1, 2});
    assert(test::after({2, 1, 0, 2, 1, 1, 0, 1, 0, 2, 1}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2});
    assert(test::after({1, 0, 1, 0}) == vector<int>{0, 0, 1, 1});
    assert(test::after({2, 0}) == vector<int>{0, 2});
    assert(test::after({0, 0, 1, 2, 2, 1, 2, 2, 1, 1, 1, 2}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
}
