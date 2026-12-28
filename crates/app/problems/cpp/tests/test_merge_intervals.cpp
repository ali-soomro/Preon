// Tests for merge_intervals.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../merge_intervals.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> intervals = {{1, 3}, {2, 6}, {8, 10}, {15, 18}};
    assert(merge(intervals) == vector<vector<int>>{{1, 6}, {8, 10}, {15, 18}});
}

void test_touching() {
    vector<vector<int>> intervals = {{1, 4}, {4, 5}};
    assert(merge(intervals) == vector<vector<int>>{{1, 5}});
}

void test_one_inside_another() {
    vector<vector<int>> intervals = {{1, 9}, {2, 3}};
    assert(merge(intervals) == vector<vector<int>>{{1, 9}});
}

void test_not_in_order() {
    vector<vector<int>> intervals = {{6, 8}, {1, 2}, {7, 9}};
    assert(merge(intervals) == vector<vector<int>>{{1, 2}, {6, 9}});
}

void test_one_interval() {
    vector<vector<int>> intervals = {{3, 3}};
    assert(merge(intervals) == vector<vector<int>>{{3, 3}});
}

void test_chain() {
    vector<vector<int>> intervals = {{1, 3}, {5, 7}, {2, 5}};
    assert(merge(intervals) == vector<vector<int>>{{1, 7}});
}

void test_two_inside_a_big_one() {
    vector<vector<int>> intervals = {{1, 9}, {2, 3}, {4, 5}};
    assert(merge(intervals) == vector<vector<int>>{{1, 9}});
}

void test_big_one_comes_last() {
    vector<vector<int>> intervals = {{2, 3}, {4, 5}, {1, 9}};
    assert(merge(intervals) == vector<vector<int>>{{1, 9}});
}

void test_next_to_each_other() {
    vector<vector<int>> intervals = {{1, 2}, {3, 4}};
    assert(merge(intervals) == vector<vector<int>>{{1, 2}, {3, 4}});
}

void test_exactly_the_same() {
    vector<vector<int>> intervals = {{2, 5}, {2, 5}};
    assert(merge(intervals) == vector<vector<int>>{{2, 5}});
}

void test_same_start() {
    vector<vector<int>> intervals = {{1, 2}, {1, 7}, {1, 4}};
    assert(merge(intervals) == vector<vector<int>>{{1, 7}});
}

void test_last_one_joins_all() {
    vector<vector<int>> intervals = {{1, 2}, {5, 6}, {9, 10}, {2, 9}};
    assert(merge(intervals) == vector<vector<int>>{{1, 10}});
}

void test_points() {
    vector<vector<int>> intervals = {{4, 4}, {2, 2}, {4, 4}, {3, 3}};
    assert(merge(intervals) == vector<vector<int>>{{2, 2}, {3, 3}, {4, 4}});
}

void test_negative_numbers() {
    vector<vector<int>> intervals = {{-1, 3}, {-10, -5}, {-6, -2}};
    assert(merge(intervals) == vector<vector<int>>{{-10, -2}, {-1, 3}});
}

void test_random_1() {
    vector<vector<int>> intervals = {{10, 15}, {1, 2}, {10, 12}, {0, 8}, {8, 11}, {8, 13}, {26, 30}};
    assert(merge(intervals) == vector<vector<int>>{{0, 15}, {26, 30}});
}

void test_random_2() {
    vector<vector<int>> intervals = {{6, 7}, {25, 25}, {3, 6}, {18, 18}, {17, 19}, {5, 9}, {1, 4}};
    assert(merge(intervals) == vector<vector<int>>{{1, 9}, {17, 19}, {25, 25}});
}

void test_random_3() {
    vector<vector<int>> intervals = {{28, 32}, {13, 16}};
    assert(merge(intervals) == vector<vector<int>>{{13, 16}, {28, 32}});
}

void test_random_4() {
    vector<vector<int>> intervals = {{20, 26}, {5, 8}, {6, 12}, {30, 35}, {19, 25}, {15, 20}, {19, 24}};
    assert(merge(intervals) == vector<vector<int>>{{5, 12}, {15, 26}, {30, 35}});
}

void test_random_5() {
    vector<vector<int>> intervals = {{21, 22}, {26, 26}, {27, 32}, {9, 13}, {21, 24}};
    assert(merge(intervals) == vector<vector<int>>{{9, 13}, {21, 24}, {26, 26}, {27, 32}});
}

void test_random_6() {
    vector<vector<int>> intervals = {{22, 25}, {27, 27}, {15, 22}, {30, 36}, {4, 12}, {20, 25}, {5, 13}};
    assert(merge(intervals) == vector<vector<int>>{{4, 13}, {15, 25}, {27, 27}, {30, 36}});
}

void test_random_7() {
    vector<vector<int>> intervals = {{5, 12}, {17, 18}};
    assert(merge(intervals) == vector<vector<int>>{{5, 12}, {17, 18}});
}

void test_random_8() {
    vector<vector<int>> intervals = {{5, 13}, {21, 22}, {6, 6}, {28, 33}, {20, 22}};
    assert(merge(intervals) == vector<vector<int>>{{5, 13}, {20, 22}, {28, 33}});
}

void test_random_9() {
    vector<vector<int>> intervals = {{13, 21}, {28, 29}};
    assert(merge(intervals) == vector<vector<int>>{{13, 21}, {28, 29}});
}

void test_random_10() {
    vector<vector<int>> intervals = {{18, 18}, {9, 13}, {18, 20}, {11, 12}};
    assert(merge(intervals) == vector<vector<int>>{{9, 13}, {18, 20}});
}

void test_random_11() {
    vector<vector<int>> intervals = {{30, 30}, {30, 33}, {7, 13}, {4, 12}, {18, 22}, {0, 8}, {21, 29}};
    assert(merge(intervals) == vector<vector<int>>{{0, 13}, {18, 29}, {30, 33}});
}

void test_random_12() {
    vector<vector<int>> intervals = {{4, 10}, {9, 13}, {11, 17}, {9, 15}, {0, 6}, {22, 25}};
    assert(merge(intervals) == vector<vector<int>>{{0, 17}, {22, 25}});
}

void test_random_13() {
    vector<vector<int>> intervals = {{29, 31}, {11, 11}, {4, 4}, {9, 15}, {28, 28}, {8, 13}};
    assert(merge(intervals) == vector<vector<int>>{{4, 4}, {8, 15}, {28, 28}, {29, 31}});
}

void test_random_14() {
    vector<vector<int>> intervals = {{0, 1}, {10, 15}, {16, 16}, {15, 23}, {16, 18}, {15, 18}, {25, 27}};
    assert(merge(intervals) == vector<vector<int>>{{0, 1}, {10, 23}, {25, 27}});
}

void test_random_15() {
    vector<vector<int>> intervals = {{13, 21}, {0, 4}, {30, 35}, {6, 11}};
    assert(merge(intervals) == vector<vector<int>>{{0, 4}, {6, 11}, {13, 21}, {30, 35}});
}

void test_random_16() {
    vector<vector<int>> intervals = {{6, 9}, {29, 29}, {16, 21}};
    assert(merge(intervals) == vector<vector<int>>{{6, 9}, {16, 21}, {29, 29}});
}

void test_random_17() {
    vector<vector<int>> intervals = {{14, 20}, {15, 17}, {29, 36}, {3, 8}, {9, 9}, {1, 5}, {1, 3}};
    assert(merge(intervals) == vector<vector<int>>{{1, 8}, {9, 9}, {14, 20}, {29, 36}});
}

void test_random_18() {
    vector<vector<int>> intervals = {{30, 30}, {14, 21}, {24, 29}, {3, 10}, {28, 31}, {22, 24}, {1, 9}};
    assert(merge(intervals) == vector<vector<int>>{{1, 10}, {14, 21}, {22, 31}});
}

void test_random_19() {
    vector<vector<int>> intervals = {{4, 9}, {20, 20}, {13, 14}};
    assert(merge(intervals) == vector<vector<int>>{{4, 9}, {13, 14}, {20, 20}});
}

void test_random_20() {
    vector<vector<int>> intervals = {{6, 7}, {20, 25}, {18, 21}, {28, 34}, {17, 24}, {12, 12}};
    assert(merge(intervals) == vector<vector<int>>{{6, 7}, {12, 12}, {17, 25}, {28, 34}});
}

void test_random_21() {
    vector<vector<int>> intervals = {{23, 31}, {22, 26}, {0, 8}, {17, 21}, {7, 10}, {12, 18}};
    assert(merge(intervals) == vector<vector<int>>{{0, 10}, {12, 21}, {22, 31}});
}

void test_random_22() {
    vector<vector<int>> intervals = {{23, 25}, {2, 6}, {25, 32}};
    assert(merge(intervals) == vector<vector<int>>{{2, 6}, {23, 32}});
}

void test_random_23() {
    vector<vector<int>> intervals = {{11, 15}, {16, 23}, {18, 23}};
    assert(merge(intervals) == vector<vector<int>>{{11, 15}, {16, 23}});
}

void test_random_24() {
    vector<vector<int>> intervals = {{15, 17}, {2, 7}, {21, 27}, {5, 5}, {5, 13}, {12, 19}, {1, 7}};
    assert(merge(intervals) == vector<vector<int>>{{1, 19}, {21, 27}});
}

void test_random_25() {
    vector<vector<int>> intervals = {{13, 18}, {29, 33}, {9, 10}, {14, 14}, {23, 28}, {3, 11}};
    assert(merge(intervals) == vector<vector<int>>{{3, 11}, {13, 18}, {23, 28}, {29, 33}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_touching, test_one_inside_another, test_not_in_order,
                               test_one_interval, test_chain, test_two_inside_a_big_one,
                               test_big_one_comes_last, test_next_to_each_other, test_exactly_the_same,
                               test_same_start, test_last_one_joins_all, test_points,
                               test_negative_numbers, test_random_1, test_random_2, test_random_3,
                               test_random_4, test_random_5, test_random_6, test_random_7,
                               test_random_8, test_random_9, test_random_10, test_random_11,
                               test_random_12, test_random_13, test_random_14, test_random_15,
                               test_random_16, test_random_17, test_random_18, test_random_19,
                               test_random_20, test_random_21, test_random_22, test_random_23,
                               test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
