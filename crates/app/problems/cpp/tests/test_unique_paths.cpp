// Tests for unique_paths.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../unique_paths.cpp"
#include <cassert>

void test_example() {
    assert(paths(3, 7) == 28);
}

void test_small() {
    assert(paths(2, 3) == 3);
}

void test_one_row() {
    assert(paths(1, 9) == 1);
}

void test_one_cell() {
    assert(paths(1, 1) == 1);
}

void test_square() {
    assert(paths(3, 3) == 6);
}

void test_big_grid() {
    assert(paths(18, 18) == 2333606220LL);
}

void test_taller_than_wide() {
    assert(paths(7, 3) == 28);
}

void test_very_big() {
    // Python's test has a grid with more ways than fit in a long long.
    assert(paths(30, 30) == 30'067'266'499'541'040LL);
}

void test_one_column() {
    assert(paths(12, 1) == 1);
}

void test_two_by_two() {
    assert(paths(2, 2) == 2);
}

void test_two_columns() {
    assert(paths(10, 2) == 10);
}

void test_ten_by_ten() {
    assert(paths(10, 10) == 48620);
}

void test_same_both_ways() {
    assert(paths(4, 6) == 56);
    assert(paths(6, 4) == 56);
}

void test_random_1() {
    assert(paths(3, 2) == 3);
}

void test_random_2() {
    assert(paths(6, 4) == 56);
}

void test_random_3() {
    assert(paths(5, 8) == 330);
}

void test_random_4() {
    assert(paths(4, 5) == 35);
}

void test_random_5() {
    assert(paths(8, 2) == 8);
}

void test_random_6() {
    assert(paths(8, 6) == 792);
}

void test_random_7() {
    assert(paths(2, 9) == 9);
}

void test_random_8() {
    assert(paths(9, 5) == 495);
}

void test_random_9() {
    assert(paths(5, 5) == 70);
}

void test_random_10() {
    assert(paths(3, 1) == 1);
}

void test_random_11() {
    assert(paths(4, 1) == 1);
}

void test_random_12() {
    assert(paths(1, 6) == 1);
}

void test_random_13() {
    assert(paths(9, 8) == 6435);
}

void test_random_14() {
    assert(paths(5, 6) == 126);
}

void test_random_15() {
    assert(paths(5, 4) == 35);
}

void test_random_16() {
    assert(paths(6, 9) == 1287);
}

void test_random_17() {
    assert(paths(6, 5) == 126);
}

void test_random_18() {
    assert(paths(6, 8) == 792);
}

void test_random_19() {
    assert(paths(5, 3) == 15);
}

void test_random_20() {
    assert(paths(3, 5) == 15);
}

void test_random_21() {
    assert(paths(5, 2) == 5);
}

void test_random_22() {
    assert(paths(5, 9) == 495);
}

void test_random_23() {
    assert(paths(2, 7) == 7);
}

void test_random_24() {
    assert(paths(3, 4) == 10);
}

void test_random_25() {
    assert(paths(7, 6) == 462);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_small, test_one_row, test_one_cell, test_square,
                               test_big_grid, test_taller_than_wide, test_one_column, test_two_by_two,
                               test_two_columns, test_ten_by_ten, test_same_both_ways, test_random_1,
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
