// Tests for max_points_on_a_line.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../max_points_on_a_line.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> points = {{1, 1}, {3, 2}, {5, 3}, {4, 1}, {2, 3}, {1, 4}};
    assert(most_on_a_line(points) == 4);
}

void test_all_on_one() {
    vector<vector<int>> points = {{1, 1}, {2, 2}, {3, 3}};
    assert(most_on_a_line(points) == 3);
}

void test_one_point() {
    vector<vector<int>> points = {{0, 0}};
    assert(most_on_a_line(points) == 1);
}

void test_two_points() {
    vector<vector<int>> points = {{0, 0}, {5, 7}};
    assert(most_on_a_line(points) == 2);
}

void test_straight_up() {
    vector<vector<int>> points = {{1, 0}, {1, 5}, {1, 9}, {2, 2}};
    assert(most_on_a_line(points) == 3);
}

void test_flat() {
    vector<vector<int>> points = {{0, 4}, {3, 4}, {9, 4}, {1, 1}};
    assert(most_on_a_line(points) == 3);
}

void test_side_by_side_lines() {
    vector<vector<int>> points = {{0, 0}, {1, 1}, {0, 1}, {1, 2}};
    assert(most_on_a_line(points) == 2);
}

void test_nearly_on_a_line() {
    vector<vector<int>> points = {{0, 0}, {94911151, 94911150}, {94911152, 94911151}};
    assert(most_on_a_line(points) == 2);
}

void test_above_and_below() {
    vector<vector<int>> points = {{1, 5}, {1, 0}, {1, 9}};
    assert(most_on_a_line(points) == 3);
}

void test_three_points_no_line() {
    vector<vector<int>> points = {{0, 0}, {1, 0}, {0, 1}};
    assert(most_on_a_line(points) == 2);
}

void test_downhill() {
    vector<vector<int>> points = {{0, 3}, {1, 2}, {2, 1}, {5, 5}, {3, 0}};
    assert(most_on_a_line(points) == 4);
}

void test_different_steps_on_one_line() {
    vector<vector<int>> points = {{0, 0}, {1, 2}, {3, 6}, {10, 20}, {1, 1}};
    assert(most_on_a_line(points) == 4);
}

void test_negative_places() {
    vector<vector<int>> points = {{-2, -4}, {-1, -2}, {1, 2}, {0, 1}};
    assert(most_on_a_line(points) == 3);
}

void test_without_the_first_point() {
    vector<vector<int>> points = {{9, 0}, {0, 0}, {1, 1}, {2, 2}, {3, 3}};
    assert(most_on_a_line(points) == 4);
}

void test_same_direction_backwards() {
    vector<vector<int>> points = {{2, 2}, {0, 0}, {4, 4}, {3, 9}};
    assert(most_on_a_line(points) == 3);
}

void test_random_1() {
    vector<vector<int>> points = {{1, 0}, {2, 0}, {2, 2}, {0, 3}, {0, 1}, {3, 3}, {0, 2}, {1, 3}};
    assert(most_on_a_line(points) == 3);
}

void test_random_2() {
    vector<vector<int>> points = {{3, 3}, {0, 3}, {0, 0}, {3, 4}, {2, 4}, {1, 0}};
    assert(most_on_a_line(points) == 2);
}

void test_random_3() {
    vector<vector<int>> points = {{2, 2}, {2, 1}, {4, 0}, {3, 3}, {1, 3}, {3, 0}, {1, 1}};
    assert(most_on_a_line(points) == 3);
}

void test_random_4() {
    vector<vector<int>> points = {{3, 4}, {4, 1}, {4, 4}, {3, 0}, {4, 3}, {2, 1}, {4, 5}, {1, 4}};
    assert(most_on_a_line(points) == 4);
}

void test_random_5() {
    vector<vector<int>> points = {{0, 2}, {1, 5}, {2, 1}, {4, 2}, {0, 0}, {2, 0}, {0, 3}, {1, 3}};
    assert(most_on_a_line(points) == 3);
}

void test_random_6() {
    vector<vector<int>> points = {{3, 3}, {2, 2}, {3, 0}, {0, 3}, {1, 3}, {1, 0}};
    assert(most_on_a_line(points) == 3);
}

void test_random_7() {
    vector<vector<int>> points = {{1, 2}, {1, 1}, {1, 0}, {0, 1}, {0, 0}, {2, 2}, {0, 2}};
    assert(most_on_a_line(points) == 3);
}

void test_random_8() {
    vector<vector<int>> points = {{1, 2}, {1, 3}, {0, 0}, {2, 1}};
    assert(most_on_a_line(points) == 2);
}

void test_random_9() {
    vector<vector<int>> points = {{0, 1}, {1, 3}, {3, 0}, {4, 1}, {2, 0}, {4, 4}, {0, 2}};
    assert(most_on_a_line(points) == 2);
}

void test_random_10() {
    vector<vector<int>> points = {{2, 3}, {3, 0}, {4, 3}, {0, 2}, {4, 1}};
    assert(most_on_a_line(points) == 2);
}

void test_random_11() {
    vector<vector<int>> points = {{0, 3}, {2, 3}, {2, 1}};
    assert(most_on_a_line(points) == 2);
}

void test_random_12() {
    vector<vector<int>> points = {{0, 0}, {3, 0}, {2, 0}, {0, 2}, {0, 1}, {2, 3}, {1, 0}, {3, 1}, {1, 3}};
    assert(most_on_a_line(points) == 4);
}

void test_random_13() {
    vector<vector<int>> points = {{0, 3}, {2, 4}, {0, 1}, {1, 1}, {1, 4}, {0, 4}, {3, 4}};
    assert(most_on_a_line(points) == 4);
}

void test_random_14() {
    vector<vector<int>> points = {{3, 1}, {4, 1}, {2, 2}, {2, 3}, {4, 2}, {2, 1}, {4, 0}, {3, 2}, {2, 4}};
    assert(most_on_a_line(points) == 4);
}

void test_random_15() {
    vector<vector<int>> points = {{4, 3}, {4, 4}, {0, 3}, {4, 2}, {4, 0}, {1, 1}, {0, 1}};
    assert(most_on_a_line(points) == 4);
}

void test_random_16() {
    vector<vector<int>> points = {{1, 3}, {1, 2}, {1, 0}, {1, 1}, {4, 4}, {1, 4}};
    assert(most_on_a_line(points) == 5);
}

void test_random_17() {
    vector<vector<int>> points = {{1, 2}, {5, 0}, {0, 1}, {2, 3}, {3, 1}, {1, 1}, {4, 1}, {1, 4}, {5, 1}};
    assert(most_on_a_line(points) == 5);
}

void test_random_18() {
    vector<vector<int>> points = {{1, 2}, {5, 0}, {1, 0}, {4, 0}, {0, 0}, {3, 2}, {2, 5}, {3, 0}, {3, 3}};
    assert(most_on_a_line(points) == 5);
}

void test_random_19() {
    vector<vector<int>> points = {{1, 1}, {1, 0}, {5, 0}, {2, 1}, {4, 1}, {1, 5}, {1, 4}, {1, 3}, {0, 3}};
    assert(most_on_a_line(points) == 5);
}

void test_random_20() {
    vector<vector<int>> points = {{1, 2}, {0, 2}, {0, 1}, {0, 3}, {2, 1}, {1, 1}, {3, 1}, {4, 1}, {4, 3}};
    assert(most_on_a_line(points) == 5);
}

void test_random_21() {
    vector<vector<int>> points = {{0, 3}, {3, 3}, {0, 2}, {1, 0}, {1, 1}, {2, 3}, {0, 0}, {3, 2}, {2, 0}};
    assert(most_on_a_line(points) == 3);
}

void test_random_22() {
    vector<vector<int>> points = {{0, 0}, {0, 2}, {2, 0}};
    assert(most_on_a_line(points) == 2);
}

void test_random_23() {
    vector<vector<int>> points = {{1, 2}, {2, 2}, {1, 0}, {2, 0}};
    assert(most_on_a_line(points) == 2);
}

void test_random_24() {
    vector<vector<int>> points = {{1, 4}, {3, 2}, {2, 0}};
    assert(most_on_a_line(points) == 2);
}

void test_random_25() {
    vector<vector<int>> points = {{1, 1}, {3, 2}, {0, 2}, {3, 3}, {1, 2}, {2, 0}, {3, 0}, {0, 1}, {0, 3}};
    assert(most_on_a_line(points) == 3);
}

void test_every_call_starts_fresh() {
    vector<vector<int>> points = {{0, 0}};
    assert(most_on_a_line(points) == 1);
    vector<vector<int>> points2 = {{1, 3}, {1, 2}, {1, 0}, {1, 1}, {4, 4}, {1, 4}};
    assert(most_on_a_line(points2) == 5);
    vector<vector<int>> points3 = {{0, 0}, {5, 7}};
    assert(most_on_a_line(points3) == 2);
    vector<vector<int>> points4 = {{1, 1}, {3, 2}, {5, 3}, {4, 1}, {2, 3}, {1, 4}};
    assert(most_on_a_line(points4) == 4);
    vector<vector<int>> points5 = {{1, 1}, {2, 2}, {3, 3}};
    assert(most_on_a_line(points5) == 3);
    vector<vector<int>> points6 = {{0, 0}};
    assert(most_on_a_line(points6) == 1);
    vector<vector<int>> points7 = {{1, 3}, {1, 2}, {1, 0}, {1, 1}, {4, 4}, {1, 4}};
    assert(most_on_a_line(points7) == 5);
}
