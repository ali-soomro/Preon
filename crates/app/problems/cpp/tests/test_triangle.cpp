// Tests for triangle.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../triangle.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> triangle = {{2}, {3, 4}, {6, 5, 7}, {4, 1, 8, 3}};
    assert(smallest_path(triangle) == 11);
}

void test_one_row() {
    vector<vector<int>> triangle = {{-10}};
    assert(smallest_path(triangle) == -10);
}

void test_the_smaller_step_isnt_best() {
    vector<vector<int>> triangle = {{1}, {2, 3}, {9, 9, 1}};
    assert(smallest_path(triangle) == 5);
}

void test_negative_numbers() {
    vector<vector<int>> triangle = {{-1}, {2, 3}, {1, -1, -3}};
    assert(smallest_path(triangle) == -1);
}

void test_two_rows() {
    vector<vector<int>> triangle = {{1}, {5, 2}};
    assert(smallest_path(triangle) == 3);
}

void test_not_the_smallest_of_each_row() {
    vector<vector<int>> triangle = {{1}, {1, 5}, {5, 5, 0}};
    assert(smallest_path(triangle) == 6);
}

void test_tall() {
    vector<vector<int>> triangle;
    for (int row = 0; row < 60; row++) triangle.push_back(vector<int>(row + 1, 1));
    assert(smallest_path(triangle) == 60);
}

void test_never_back_to_the_left() {
    vector<vector<int>> triangle = {{1}, {9, 1}, {1, 9, 9}};
    assert(smallest_path(triangle) == 11);
}

void test_always_left() {
    vector<vector<int>> triangle = {{1}, {1, 9}, {1, 9, 9}};
    assert(smallest_path(triangle) == 3);
}

void test_always_right() {
    vector<vector<int>> triangle = {{1}, {9, 1}, {9, 9, 1}};
    assert(smallest_path(triangle) == 3);
}

void test_no_jumps() {
    vector<vector<int>> triangle = {{1}, {1, 9}, {9, 9, 1}};
    assert(smallest_path(triangle) == 11);
}

void test_only_negative_numbers() {
    vector<vector<int>> triangle = {{-1}, {-2, -3}, {-9, -4, -5}};
    assert(smallest_path(triangle) == -12);
}

void test_a_big_number_first() {
    vector<vector<int>> triangle = {{5}, {9, 1}, {-20, 7, 7}};
    assert(smallest_path(triangle) == -6);
}

void test_random_1() {
    vector<vector<int>> triangle = {{2}, {9, 6}, {-4, -5, -4}, {4, -1, 3, 5}, {8, 0, 7, -5, 9}};
    assert(smallest_path(triangle) == 1);
}

void test_random_2() {
    vector<vector<int>> triangle = {{5}, {-2, -2}, {-3, 9, 2}, {6, -4, -4, -1}, {-4, 4, 5, 0, 7}};
    assert(smallest_path(triangle) == 0);
}

void test_random_3() {
    vector<vector<int>> triangle = {{-5}, {7, 4}, {5, 5, 2}, {3, -1, 1, -2}, {-1, 0, 7, 5, -3}};
    assert(smallest_path(triangle) == -4);
}

void test_random_4() {
    vector<vector<int>> triangle = {{-5}, {7, 3}, {7, 9, -1}, {1, -5, -5, 5}, {-4, 6, -4, -5, 2}};
    assert(smallest_path(triangle) == -13);
}

void test_random_5() {
    vector<vector<int>> triangle = {{6}, {-5, -2}, {0, -5, 6}};
    assert(smallest_path(triangle) == -4);
}

void test_random_6() {
    vector<vector<int>> triangle = {{4}, {-1, -5}, {-4, -1, -3}, {-3, 0, 3, 2}};
    assert(smallest_path(triangle) == -4);
}

void test_random_7() {
    vector<vector<int>> triangle = {{9}, {0, 9}, {3, 7, -3}};
    assert(smallest_path(triangle) == 12);
}

void test_random_8() {
    vector<vector<int>> triangle = {{6}, {3, -2}, {1, 1, 2}, {2, -3, 7, 6}};
    assert(smallest_path(triangle) == 2);
}

void test_random_9() {
    vector<vector<int>> triangle = {{3}, {0, 3}, {-3, 5, 3}};
    assert(smallest_path(triangle) == 0);
}

void test_random_10() {
    vector<vector<int>> triangle = {{8}, {-1, 4}, {7, 8, -1}, {-3, -2, 8, 5}, {7, 5, 6, 6, 6}};
    assert(smallest_path(triangle) == 16);
}

void test_random_11() {
    vector<vector<int>> triangle = {{2}, {-1, 4}, {8, -3, 9}, {5, 5, -4, 3}};
    assert(smallest_path(triangle) == -6);
}

void test_random_12() {
    vector<vector<int>> triangle = {{-1}, {5, 7}, {5, 2, 8}, {4, -1, 9, 7}};
    assert(smallest_path(triangle) == 5);
}

void test_random_13() {
    vector<vector<int>> triangle = {{2}, {6, 4}, {4, 7, 5}, {9, -4, 6, -1}, {3, 8, -3, 1, 8}};
    assert(smallest_path(triangle) == 5);
}

void test_random_14() {
    vector<vector<int>> triangle = {{-4}, {7, 0}, {9, 2, -2}};
    assert(smallest_path(triangle) == -6);
}

void test_random_15() {
    vector<vector<int>> triangle = {{-5}, {2, 9}, {9, -4, 8}, {-5, -1, 7, 8}};
    assert(smallest_path(triangle) == -8);
}

void test_random_16() {
    vector<vector<int>> triangle = {{1}, {3, -1}, {6, -4, 9}, {1, -4, 4, 6}};
    assert(smallest_path(triangle) == -8);
}

void test_random_17() {
    vector<vector<int>> triangle = {{7}, {-5, -5}, {-5, -5, 5}};
    assert(smallest_path(triangle) == -3);
}

void test_random_18() {
    vector<vector<int>> triangle = {{8}, {-4, -4}, {-1, 3, -2}};
    assert(smallest_path(triangle) == 2);
}

void test_random_19() {
    vector<vector<int>> triangle = {{5}, {-1, 6}};
    assert(smallest_path(triangle) == 4);
}

void test_random_20() {
    vector<vector<int>> triangle = {{-1}, {-5, 2}};
    assert(smallest_path(triangle) == -6);
}

void test_random_21() {
    vector<vector<int>> triangle = {{-2}, {-4, -5}, {9, -5, -5}, {-4, 3, 7, 8}, {5, 5, -1, -5, -1}};
    assert(smallest_path(triangle) == -10);
}

void test_random_22() {
    vector<vector<int>> triangle = {{6}, {1, -5}, {1, 4, -5}, {3, -3, 3, 4}, {-1, 5, 3, 0, 0}};
    assert(smallest_path(triangle) == -1);
}

void test_random_23() {
    vector<vector<int>> triangle = {{1}, {2, 9}, {4, 6, 0}, {-4, 0, 7, -1}};
    assert(smallest_path(triangle) == 3);
}

void test_random_24() {
    vector<vector<int>> triangle = {{6}, {1, -4}};
    assert(smallest_path(triangle) == 2);
}

void test_random_25() {
    vector<vector<int>> triangle = {{-1}, {6, 1}};
    assert(smallest_path(triangle) == 0);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_row, test_the_smaller_step_isnt_best,
                               test_negative_numbers, test_two_rows, test_not_the_smallest_of_each_row,
                               test_never_back_to_the_left, test_always_left, test_always_right,
                               test_no_jumps, test_only_negative_numbers, test_a_big_number_first,
                               test_random_1, test_random_2, test_random_3, test_random_4,
                               test_random_5, test_random_6, test_random_7, test_random_8,
                               test_random_9, test_random_10, test_random_11, test_random_12,
                               test_random_13, test_random_14, test_random_15, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
