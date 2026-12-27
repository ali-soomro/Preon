// Tests for sort_colors.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../sort_colors.cpp"
#include <cassert>

namespace preon_test {

vector<int> after(vector<int> colors) {
    sort_colors(colors);
    return colors;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::after({2, 0, 2, 1, 1, 0}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_one_of_each() {
    assert(preon_test::after({2, 0, 1}) == vector<int>{0, 1, 2});
}

void test_backwards() {
    assert(preon_test::after({2, 2, 1, 1, 0, 0}) == vector<int>{0, 0, 1, 1, 2, 2});
}

void test_two_colors() {
    assert(preon_test::after({2, 0}) == vector<int>{0, 2});
}

void test_one_missing() {
    assert(preon_test::after({1, 0, 1, 0}) == vector<int>{0, 0, 1, 1});
}

void test_swapped_one_counts_too() {
    assert(preon_test::after({1, 2, 0}) == vector<int>{0, 1, 2});
}

void test_only_the_ends_are_wrong() {
    assert(preon_test::after({2, 1, 1, 1, 0}) == vector<int>{0, 1, 1, 1, 2});
}

void test_no_zeros() {
    assert(preon_test::after({2, 1, 2, 1}) == vector<int>{1, 1, 2, 2});
}

void test_no_ones() {
    assert(preon_test::after({2, 0, 0, 2, 0}) == vector<int>{0, 0, 0, 2, 2});
}

void test_twos_at_the_start() {
    assert(preon_test::after({2, 2, 2, 0}) == vector<int>{0, 2, 2, 2});
}

void test_last_one_is_wrong() {
    assert(preon_test::after({0, 1, 2, 0}) == vector<int>{0, 0, 1, 2});
}

void test_random_1() {
    assert(preon_test::after({1, 1, 0, 0, 1, 1, 1, 2, 0}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2});
}

void test_random_2() {
    assert(preon_test::after({2, 1, 2, 0, 2, 2, 2, 0, 2, 0, 2}) == vector<int>{0, 0, 0, 1, 2, 2, 2, 2, 2, 2, 2});
}

void test_random_3() {
    assert(preon_test::after({0, 0, 1, 1, 0, 0, 1, 2, 0, 0}) == vector<int>{0, 0, 0, 0, 0, 0, 1, 1, 1, 2});
}

void test_random_4() {
    assert(preon_test::after({0, 1, 0, 2, 0, 0, 2, 2, 0, 1, 1}) == vector<int>{0, 0, 0, 0, 0, 1, 1, 1, 2, 2, 2});
}

void test_random_5() {
    assert(preon_test::after({2, 2, 1, 2, 0}) == vector<int>{0, 1, 2, 2, 2});
}

void test_random_6() {
    assert(preon_test::after({2, 2, 0, 0, 2}) == vector<int>{0, 0, 2, 2, 2});
}

void test_random_7() {
    assert(preon_test::after({2, 0, 2, 1}) == vector<int>{0, 1, 2, 2});
}

void test_random_8() {
    assert(preon_test::after({2, 0, 1, 2, 2}) == vector<int>{0, 1, 2, 2, 2});
}

void test_random_9() {
    assert(preon_test::after({0, 0, 1, 2, 2, 1, 2, 2, 1, 1, 1, 2}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
}

void test_random_10() {
    assert(preon_test::after({1, 1, 1, 2, 1, 0, 0, 2, 0}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 2, 2});
}

void test_random_11() {
    assert(preon_test::after({0, 2, 0, 0, 1}) == vector<int>{0, 0, 0, 1, 2});
}

void test_random_12() {
    assert(preon_test::after({0, 2, 1, 0, 1}) == vector<int>{0, 0, 1, 1, 2});
}

void test_random_13() {
    assert(preon_test::after({2, 0, 2, 0, 2, 1, 1, 1, 0, 1, 2}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2});
}

void test_random_14() {
    assert(preon_test::after({0, 2, 0, 0, 1, 2}) == vector<int>{0, 0, 0, 1, 2, 2});
}

void test_random_15() {
    assert(preon_test::after({1, 1, 1, 2, 1, 1, 0}) == vector<int>{0, 1, 1, 1, 1, 1, 2});
}

void test_random_16() {
    assert(preon_test::after({0, 2, 2, 0, 2, 1, 0, 1, 0, 1}) == vector<int>{0, 0, 0, 0, 1, 1, 1, 2, 2, 2});
}

void test_random_17() {
    assert(preon_test::after({2, 1, 0, 2, 1, 1, 0, 1, 0, 2, 1}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2});
}

void test_random_18() {
    assert(preon_test::after({2, 1, 1, 2, 1, 0, 1, 0, 1, 2, 0}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2});
}

void test_random_19() {
    assert(preon_test::after({0, 0, 0, 2, 0, 1, 0}) == vector<int>{0, 0, 0, 0, 0, 1, 2});
}

void test_random_20() {
    assert(preon_test::after({0, 2, 2, 0, 0, 1}) == vector<int>{0, 0, 0, 1, 2, 2});
}

void test_random_21() {
    assert(preon_test::after({2, 1, 0, 0, 0, 2, 0}) == vector<int>{0, 0, 0, 0, 1, 2, 2});
}

void test_random_22() {
    assert(preon_test::after({1, 1, 1, 0, 2, 0, 0, 2, 1}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 2, 2});
}

void test_random_23() {
    assert(preon_test::after({2, 1, 2, 2, 1, 2, 1}) == vector<int>{1, 1, 1, 2, 2, 2, 2});
}

void test_random_24() {
    assert(preon_test::after({1, 0, 1, 1}) == vector<int>{0, 1, 1, 1});
}

void test_random_25() {
    assert(preon_test::after({1, 0, 0, 1, 2, 2, 1, 2, 1, 2, 2, 1}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
}

void test_every_call_starts_fresh() {
    assert(preon_test::after({2, 0}) == vector<int>{0, 2});
    assert(preon_test::after({0, 0, 1, 2, 2, 1, 2, 2, 1, 1, 1, 2}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
    assert(preon_test::after({2, 0, 1}) == vector<int>{0, 1, 2});
    assert(preon_test::after({2, 1, 0, 2, 1, 1, 0, 1, 0, 2, 1}) == vector<int>{0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2});
    assert(preon_test::after({1, 0, 1, 0}) == vector<int>{0, 0, 1, 1});
    assert(preon_test::after({2, 0}) == vector<int>{0, 2});
    assert(preon_test::after({0, 0, 1, 2, 2, 1, 2, 2, 1, 1, 1, 2}) == vector<int>{0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2});
}
