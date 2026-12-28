// Tests for insert_interval.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../insert_interval.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> intervals = {{1, 3}, {6, 9}};
    vector<int> added = {2, 5};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 5}, {6, 9}});
}

void test_joins_several() {
    vector<vector<int>> intervals = {{1, 2}, {3, 5}, {6, 7}, {8, 10}, {12, 16}};
    vector<int> added = {4, 8};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 2}, {3, 10}, {12, 16}});
}

void test_first_one() {
    vector<vector<int>> intervals = {};
    vector<int> added = {5, 7};
    assert(insert(intervals, added) == vector<vector<int>>{{5, 7}});
}

void test_fits_inside() {
    vector<vector<int>> intervals = {{1, 9}};
    vector<int> added = {2, 3};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 9}});
}

void test_at_the_start() {
    vector<vector<int>> intervals = {{5, 6}};
    vector<int> added = {1, 2};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 2}, {5, 6}});
}

void test_at_the_end() {
    vector<vector<int>> intervals = {{1, 2}};
    vector<int> added = {5, 6};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 2}, {5, 6}});
}

void test_touching() {
    vector<vector<int>> intervals = {{1, 2}, {6, 8}};
    vector<int> added = {2, 6};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 8}});
}

void test_new_one_starts_earlier() {
    vector<vector<int>> intervals = {{3, 5}};
    vector<int> added = {1, 4};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 5}});
}

void test_in_between() {
    vector<vector<int>> intervals = {{1, 2}, {8, 9}, {12, 14}};
    vector<int> added = {4, 5};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 2}, {4, 5}, {8, 9}, {12, 14}});
}

void test_covers_everything() {
    vector<vector<int>> intervals = {{2, 3}, {5, 6}};
    vector<int> added = {1, 9};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 9}});
}

void test_exactly_the_same() {
    vector<vector<int>> intervals = {{1, 5}};
    vector<int> added = {1, 5};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 5}});
}

void test_touches_only_the_one_before() {
    vector<vector<int>> intervals = {{1, 2}, {5, 6}};
    vector<int> added = {2, 3};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 3}, {5, 6}});
}

void test_touches_only_the_one_after() {
    vector<vector<int>> intervals = {{1, 2}, {5, 6}};
    vector<int> added = {4, 5};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 2}, {4, 6}});
}

void test_one_point() {
    vector<vector<int>> intervals = {{1, 2}, {5, 6}};
    vector<int> added = {3, 3};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 2}, {3, 3}, {5, 6}});
}

void test_random_1() {
    vector<vector<int>> intervals = {{14, 21}};
    vector<int> added = {8, 12};
    assert(insert(intervals, added) == vector<vector<int>>{{8, 12}, {14, 21}});
}

void test_random_2() {
    vector<vector<int>> intervals = {{1, 3}, {15, 17}, {33, 40}};
    vector<int> added = {10, 20};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 3}, {10, 20}, {33, 40}});
}

void test_random_3() {
    vector<vector<int>> intervals = {{2, 5}, {9, 13}, {16, 17}, {19, 36}};
    vector<int> added = {15, 22};
    assert(insert(intervals, added) == vector<vector<int>>{{2, 5}, {9, 13}, {15, 36}});
}

void test_random_4() {
    vector<vector<int>> intervals = {};
    vector<int> added = {31, 41};
    assert(insert(intervals, added) == vector<vector<int>>{{31, 41}});
}

void test_random_5() {
    vector<vector<int>> intervals = {{5, 20}, {24, 31}};
    vector<int> added = {27, 30};
    assert(insert(intervals, added) == vector<vector<int>>{{5, 20}, {24, 31}});
}

void test_random_6() {
    vector<vector<int>> intervals = {{1, 12}, {20, 21}, {23, 24}, {27, 28}};
    vector<int> added = {17, 27};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 12}, {17, 28}});
}

void test_random_7() {
    vector<vector<int>> intervals = {{2, 4}, {19, 30}};
    vector<int> added = {11, 23};
    assert(insert(intervals, added) == vector<vector<int>>{{2, 4}, {11, 30}});
}

void test_random_8() {
    vector<vector<int>> intervals = {{1, 4}, {9, 18}, {19, 35}};
    vector<int> added = {36, 47};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 4}, {9, 18}, {19, 35}, {36, 47}});
}

void test_random_9() {
    vector<vector<int>> intervals = {{1, 6}, {15, 16}, {26, 27}, {33, 35}, {36, 38}};
    vector<int> added = {16, 19};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 6}, {15, 19}, {26, 27}, {33, 35}, {36, 38}});
}

void test_random_10() {
    vector<vector<int>> intervals = {{0, 9}, {19, 21}, {23, 35}};
    vector<int> added = {33, 44};
    assert(insert(intervals, added) == vector<vector<int>>{{0, 9}, {19, 21}, {23, 44}});
}

void test_random_11() {
    vector<vector<int>> intervals = {{2, 3}, {5, 8}, {10, 27}};
    vector<int> added = {26, 29};
    assert(insert(intervals, added) == vector<vector<int>>{{2, 3}, {5, 8}, {10, 29}});
}

void test_random_12() {
    vector<vector<int>> intervals = {};
    vector<int> added = {30, 38};
    assert(insert(intervals, added) == vector<vector<int>>{{30, 38}});
}

void test_random_13() {
    vector<vector<int>> intervals = {{12, 18}};
    vector<int> added = {31, 40};
    assert(insert(intervals, added) == vector<vector<int>>{{12, 18}, {31, 40}});
}

void test_random_14() {
    vector<vector<int>> intervals = {{0, 4}, {7, 25}, {34, 39}};
    vector<int> added = {12, 13};
    assert(insert(intervals, added) == vector<vector<int>>{{0, 4}, {7, 25}, {34, 39}});
}

void test_random_15() {
    vector<vector<int>> intervals = {{6, 13}, {17, 30}, {32, 33}};
    vector<int> added = {0, 7};
    assert(insert(intervals, added) == vector<vector<int>>{{0, 13}, {17, 30}, {32, 33}});
}

void test_random_16() {
    vector<vector<int>> intervals = {{28, 30}};
    vector<int> added = {7, 8};
    assert(insert(intervals, added) == vector<vector<int>>{{7, 8}, {28, 30}});
}

void test_random_17() {
    vector<vector<int>> intervals = {};
    vector<int> added = {5, 5};
    assert(insert(intervals, added) == vector<vector<int>>{{5, 5}});
}

void test_random_18() {
    vector<vector<int>> intervals = {{7, 12}, {13, 14}, {24, 30}, {31, 37}, {38, 39}};
    vector<int> added = {24, 32};
    assert(insert(intervals, added) == vector<vector<int>>{{7, 12}, {13, 14}, {24, 37}, {38, 39}});
}

void test_random_19() {
    vector<vector<int>> intervals = {{2, 23}};
    vector<int> added = {37, 45};
    assert(insert(intervals, added) == vector<vector<int>>{{2, 23}, {37, 45}});
}

void test_random_20() {
    vector<vector<int>> intervals = {{2, 6}, {32, 40}};
    vector<int> added = {33, 36};
    assert(insert(intervals, added) == vector<vector<int>>{{2, 6}, {32, 40}});
}

void test_random_21() {
    vector<vector<int>> intervals = {{2, 7}, {9, 12}, {13, 15}, {25, 38}};
    vector<int> added = {32, 32};
    assert(insert(intervals, added) == vector<vector<int>>{{2, 7}, {9, 12}, {13, 15}, {25, 38}});
}

void test_random_22() {
    vector<vector<int>> intervals = {{0, 2}, {5, 6}, {16, 19}, {27, 28}};
    vector<int> added = {4, 12};
    assert(insert(intervals, added) == vector<vector<int>>{{0, 2}, {4, 12}, {16, 19}, {27, 28}});
}

void test_random_23() {
    vector<vector<int>> intervals = {{11, 12}};
    vector<int> added = {29, 36};
    assert(insert(intervals, added) == vector<vector<int>>{{11, 12}, {29, 36}});
}

void test_random_24() {
    vector<vector<int>> intervals = {{7, 8}, {11, 12}, {15, 18}, {30, 33}};
    vector<int> added = {2, 9};
    assert(insert(intervals, added) == vector<vector<int>>{{2, 9}, {11, 12}, {15, 18}, {30, 33}});
}

void test_random_25() {
    vector<vector<int>> intervals = {{1, 20}, {29, 35}};
    vector<int> added = {6, 10};
    assert(insert(intervals, added) == vector<vector<int>>{{1, 20}, {29, 35}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_joins_several, test_first_one, test_fits_inside,
                               test_at_the_start, test_at_the_end, test_touching,
                               test_new_one_starts_earlier, test_in_between, test_covers_everything,
                               test_exactly_the_same, test_touches_only_the_one_before,
                               test_touches_only_the_one_after, test_one_point, test_random_1,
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
