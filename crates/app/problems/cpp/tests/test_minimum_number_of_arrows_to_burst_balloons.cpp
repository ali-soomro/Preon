// Tests for minimum_number_of_arrows_to_burst_balloons.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../minimum_number_of_arrows_to_burst_balloons.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> balloons = {{10, 16}, {2, 8}, {1, 6}, {7, 12}};
    assert(fewest_arrows(balloons) == 2);
}

void test_all_apart() {
    vector<vector<int>> balloons = {{1, 2}, {3, 4}, {5, 6}, {7, 8}};
    assert(fewest_arrows(balloons) == 4);
}

void test_touching() {
    vector<vector<int>> balloons = {{1, 2}, {2, 3}, {3, 4}, {4, 5}};
    assert(fewest_arrows(balloons) == 2);
}

void test_one_balloon() {
    vector<vector<int>> balloons = {{1, 2}};
    assert(fewest_arrows(balloons) == 1);
}

void test_the_same_place() {
    vector<vector<int>> balloons = {{1, 5}, {1, 5}};
    assert(fewest_arrows(balloons) == 1);
}

void test_two_inside_a_big_one() {
    vector<vector<int>> balloons = {{1, 10}, {2, 3}, {4, 5}};
    assert(fewest_arrows(balloons) == 2);
}

void test_negative_numbers() {
    vector<vector<int>> balloons = {{-5, -1}, {-3, 2}, {1, 4}};
    assert(fewest_arrows(balloons) == 2);
}

void test_the_most_at_once_isnt_best() {
    vector<vector<int>> balloons = {{1, 2}, {2, 4}, {2, 4}, {3, 5}, {3, 5}, {5, 6}};
    assert(fewest_arrows(balloons) == 2);
}

void test_two_apart() {
    vector<vector<int>> balloons = {{1, 2}, {3, 4}};
    assert(fewest_arrows(balloons) == 2);
}

void test_two_touching_in_one_point() {
    vector<vector<int>> balloons = {{3, 4}, {1, 3}};
    assert(fewest_arrows(balloons) == 1);
}

void test_all_share_one_point() {
    vector<vector<int>> balloons = {{1, 5}, {5, 9}, {2, 8}, {4, 6}};
    assert(fewest_arrows(balloons) == 1);
}

void test_a_big_one_over_three() {
    vector<vector<int>> balloons = {{1, 20}, {2, 3}, {5, 6}, {8, 9}};
    assert(fewest_arrows(balloons) == 3);
}

void test_steps_that_overlap() {
    vector<vector<int>> balloons = {{1, 4}, {3, 6}, {5, 8}, {7, 10}};
    assert(fewest_arrows(balloons) == 2);
}

void test_smallest_and_biggest_numbers() {
    vector<vector<int>> balloons = {{INT_MIN, -2147483647}, {2147483646, 2147483647}};
    assert(fewest_arrows(balloons) == 2);
}

void test_random_1() {
    vector<vector<int>> balloons = {{8, 14}, {2, 5}, {19, 23}, {18, 19}, {9, 11}, {7, 12}, {4, 6}};
    assert(fewest_arrows(balloons) == 3);
}

void test_random_2() {
    vector<vector<int>> balloons = {{18, 20}, {14, 20}, {12, 15}, {15, 22}, {12, 19}, {1, 4}};
    assert(fewest_arrows(balloons) == 3);
}

void test_random_3() {
    vector<vector<int>> balloons = {{8, 13}, {8, 11}, {12, 14}};
    assert(fewest_arrows(balloons) == 2);
}

void test_random_4() {
    vector<vector<int>> balloons = {{17, 18}, {6, 11}, {0, 7}, {19, 24}};
    assert(fewest_arrows(balloons) == 3);
}

void test_random_5() {
    vector<vector<int>> balloons = {{-5, -2}, {6, 11}, {9, 11}, {2, 7}};
    assert(fewest_arrows(balloons) == 3);
}

void test_random_6() {
    vector<vector<int>> balloons = {{13, 20}, {18, 19}, {9, 13}, {7, 13}, {4, 10}};
    assert(fewest_arrows(balloons) == 2);
}

void test_random_7() {
    vector<vector<int>> balloons = {{13, 17}, {8, 15}};
    assert(fewest_arrows(balloons) == 1);
}

void test_random_8() {
    vector<vector<int>> balloons = {{-4, 1}, {0, 4}, {0, 7}, {16, 22}, {-1, 3}, {-4, 3}, {-3, -2}};
    assert(fewest_arrows(balloons) == 3);
}

void test_random_9() {
    vector<vector<int>> balloons = {{8, 13}, {3, 9}, {10, 17}, {12, 18}};
    assert(fewest_arrows(balloons) == 2);
}

void test_random_10() {
    vector<vector<int>> balloons = {{-5, 0}, {16, 20}};
    assert(fewest_arrows(balloons) == 2);
}

void test_random_11() {
    vector<vector<int>> balloons = {{-1, 0}, {-3, -2}, {13, 15}, {14, 15}, {7, 13}, {6, 7}};
    assert(fewest_arrows(balloons) == 4);
}

void test_random_12() {
    vector<vector<int>> balloons = {{7, 9}, {20, 23}, {-3, 2}, {7, 13}, {2, 6}, {14, 18}};
    assert(fewest_arrows(balloons) == 4);
}

void test_random_13() {
    vector<vector<int>> balloons = {{-4, 3}, {5, 12}};
    assert(fewest_arrows(balloons) == 2);
}

void test_random_14() {
    vector<vector<int>> balloons = {{5, 12}, {-5, -1}, {11, 15}, {17, 20}, {13, 20}, {0, 1}};
    assert(fewest_arrows(balloons) == 4);
}

void test_random_15() {
    vector<vector<int>> balloons = {{-4, 2}, {19, 22}, {-3, 3}, {11, 12}, {5, 10}};
    assert(fewest_arrows(balloons) == 4);
}

void test_random_16() {
    vector<vector<int>> balloons = {{6, 7}, {10, 11}, {-5, -1}, {15, 18}, {12, 14}, {18, 22}};
    assert(fewest_arrows(balloons) == 5);
}

void test_random_17() {
    vector<vector<int>> balloons = {{5, 7}, {-2, 1}, {4, 9}, {9, 16}, {9, 15}, {20, 24}, {10, 15}};
    assert(fewest_arrows(balloons) == 4);
}

void test_random_18() {
    vector<vector<int>> balloons = {{1, 4}, {12, 19}, {2, 9}, {6, 11}, {18, 22}, {-5, -4}, {13, 14}};
    assert(fewest_arrows(balloons) == 5);
}

void test_random_19() {
    vector<vector<int>> balloons = {{4, 6}, {-3, 4}};
    assert(fewest_arrows(balloons) == 1);
}

void test_random_20() {
    vector<vector<int>> balloons = {{11, 14}, {19, 26}, {0, 4}, {-2, -1}, {5, 7}};
    assert(fewest_arrows(balloons) == 5);
}

void test_random_21() {
    vector<vector<int>> balloons = {{15, 17}, {15, 20}};
    assert(fewest_arrows(balloons) == 1);
}

void test_random_22() {
    vector<vector<int>> balloons = {{17, 24}, {14, 21}, {20, 24}};
    assert(fewest_arrows(balloons) == 1);
}

void test_random_23() {
    vector<vector<int>> balloons = {{17, 23}, {16, 23}, {18, 21}, {18, 20}};
    assert(fewest_arrows(balloons) == 1);
}

void test_random_24() {
    vector<vector<int>> balloons = {{16, 17}, {16, 19}, {20, 24}, {-2, 1}, {13, 14}, {3, 6}, {6, 8}};
    assert(fewest_arrows(balloons) == 5);
}

void test_random_25() {
    vector<vector<int>> balloons = {{0, 3}, {18, 19}, {20, 23}, {-4, -2}, {3, 8}, {5, 9}};
    assert(fewest_arrows(balloons) == 5);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_all_apart, test_touching, test_one_balloon,
                               test_the_same_place, test_two_inside_a_big_one, test_negative_numbers,
                               test_the_most_at_once_isnt_best, test_two_apart,
                               test_two_touching_in_one_point, test_all_share_one_point,
                               test_a_big_one_over_three, test_steps_that_overlap,
                               test_smallest_and_biggest_numbers, test_random_1, test_random_2,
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
