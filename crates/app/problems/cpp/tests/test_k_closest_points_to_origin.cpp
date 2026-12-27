// Tests for k_closest_points_to_origin.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../k_closest_points_to_origin.cpp"
#include <cassert>

namespace preon_test {

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<vector<int>> points = {{1, 3}, {-2, 2}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{-2, 2}});
}

void test_two_points() {
    vector<vector<int>> points = {{3, 3}, {5, -1}, {-2, 4}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-2, 4}, {3, 3}});
}

void test_all_of_them() {
    vector<vector<int>> points = {{1, 1}, {0, 0}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{0, 0}, {1, 1}});
}

void test_straight_line_distance() {
    vector<vector<int>> points = {{3, 3}, {0, 5}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{3, 3}});
}

void test_both_numbers_count() {
    vector<vector<int>> points = {{4, 4}, {0, 5}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{0, 5}});
}

void test_equally_far() {
    vector<vector<int>> points = {{0, 1}, {5, 5}, {1, 0}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{0, 1}, {1, 0}});
}

void test_the_origin_itself() {
    vector<vector<int>> points = {{1, 0}, {0, 0}, {0, 1}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{0, 0}});
}

void test_same_point_twice() {
    vector<vector<int>> points = {{2, 2}, {9, 9}, {2, 2}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{2, 2}, {2, 2}});
}

void test_negative_is_just_as_far() {
    vector<vector<int>> points = {{-5, 0}, {4, 0}, {0, -3}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{0, -3}, {4, 0}});
}

void test_random_1() {
    vector<vector<int>> points = {{-3, 7}, {0, -2}, {-1, 1}, {-3, -7}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-1, 1}, {0, -2}});
}

void test_random_2() {
    vector<vector<int>> points = {{6, 3}, {3, -9}, {-1, -4}, {4, -6}, {0, -6}, {1, 7}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-1, -4}, {0, -6}});
}

void test_random_3() {
    vector<vector<int>> points = {{-7, -4}, {4, -8}, {3, -8}};
    assert(preon_test::sorted(closest(points, 3)) == vector<vector<int>>{{-7, -4}, {3, -8}, {4, -8}});
}

void test_random_4() {
    vector<vector<int>> points = {{-1, 5}, {-8, -7}, {-9, 9}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{-1, 5}});
}

void test_random_5() {
    vector<vector<int>> points = {{1, -3}, {-1, -8}, {-3, 9}, {5, -6}, {-1, 2}, {-9, -2}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{-1, 2}});
}

void test_random_6() {
    vector<vector<int>> points = {{0, -6}, {9, -6}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{0, -6}, {9, -6}});
}

void test_random_7() {
    vector<vector<int>> points = {{-6, -5}, {-7, 6}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-7, 6}, {-6, -5}});
}

void test_random_8() {
    vector<vector<int>> points = {{-1, -6}, {8, -9}, {8, 5}, {2, 4}, {-1, -3}, {-6, 1}, {-5, -6}};
    assert(preon_test::sorted(closest(points, 7)) == vector<vector<int>>{{-6, 1}, {-5, -6}, {-1, -6}, {-1, -3}, {2, 4}, {8, -9}, {8, 5}});
}

void test_random_9() {
    vector<vector<int>> points = {{-5, 0}, {2, 3}, {4, 5}, {0, -9}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-5, 0}, {2, 3}});
}

void test_random_10() {
    vector<vector<int>> points = {{3, 6}, {6, -9}, {-2, -2}, {-9, 9}, {3, 1}, {-2, 9}, {6, 8}};
    assert(preon_test::sorted(closest(points, 6)) == vector<vector<int>>{{-2, -2}, {-2, 9}, {3, 1}, {3, 6}, {6, -9}, {6, 8}});
}

void test_random_11() {
    vector<vector<int>> points = {{7, 2}, {3, 8}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{7, 2}});
}

void test_random_12() {
    vector<vector<int>> points = {{8, 9}, {2, -5}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{2, -5}, {8, 9}});
}

void test_random_13() {
    vector<vector<int>> points = {{-8, 5}, {2, -6}, {-4, 6}};
    assert(preon_test::sorted(closest(points, 3)) == vector<vector<int>>{{-8, 5}, {-4, 6}, {2, -6}});
}

void test_random_14() {
    vector<vector<int>> points = {{2, -2}, {8, 0}, {0, 0}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{0, 0}});
}

void test_random_15() {
    vector<vector<int>> points = {{5, -8}, {5, -7}, {9, 9}, {0, 1}, {-1, -8}};
    assert(preon_test::sorted(closest(points, 4)) == vector<vector<int>>{{-1, -8}, {0, 1}, {5, -8}, {5, -7}});
}

void test_random_16() {
    vector<vector<int>> points = {{-1, -8}, {-5, 5}, {2, -7}, {8, 6}};
    assert(preon_test::sorted(closest(points, 3)) == vector<vector<int>>{{-5, 5}, {-1, -8}, {2, -7}});
}

void test_random_17() {
    vector<vector<int>> points = {{4, -8}, {1, 6}, {9, -2}, {0, 7}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{0, 7}, {1, 6}});
}

void test_random_18() {
    vector<vector<int>> points = {{-5, -8}, {0, -9}, {8, 8}, {9, -7}, {-7, -1}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-7, -1}, {0, -9}});
}

void test_random_19() {
    vector<vector<int>> points = {{-1, -5}, {-7, 0}, {-8, 3}, {-9, 2}, {-6, 2}, {-1, -6}, {-6, 6}};
    assert(preon_test::sorted(closest(points, 5)) == vector<vector<int>>{{-7, 0}, {-6, 2}, {-6, 6}, {-1, -6}, {-1, -5}});
}

void test_random_20() {
    vector<vector<int>> points = {{8, 3}, {-7, 1}, {5, 1}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-7, 1}, {5, 1}});
}

void test_random_21() {
    vector<vector<int>> points = {{3, -5}, {3, 6}, {2, -9}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{3, -5}, {3, 6}});
}

void test_random_22() {
    vector<vector<int>> points = {{2, 5}, {-1, -3}, {6, -9}, {-8, -6}, {-4, 1}};
    assert(preon_test::sorted(closest(points, 4)) == vector<vector<int>>{{-8, -6}, {-4, 1}, {-1, -3}, {2, 5}});
}

void test_random_23() {
    vector<vector<int>> points = {{7, -8}, {-3, -7}, {4, -6}, {-2, -4}, {-7, -5}};
    assert(preon_test::sorted(closest(points, 2)) == vector<vector<int>>{{-2, -4}, {4, -6}});
}

void test_random_24() {
    vector<vector<int>> points = {{2, -8}, {1, -9}, {5, 4}, {2, -1}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{2, -1}});
}

void test_random_25() {
    vector<vector<int>> points = {{-6, 0}, {7, 6}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{-6, 0}});
}

void test_every_call_starts_fresh() {
    vector<vector<int>> points = {{1, 3}, {-2, 2}};
    assert(preon_test::sorted(closest(points, 1)) == vector<vector<int>>{{-2, 2}});
    vector<vector<int>> points2 = {{-1, -6}, {8, -9}, {8, 5}, {2, 4}, {-1, -3}, {-6, 1}, {-5, -6}};
    assert(preon_test::sorted(closest(points2, 7)) == vector<vector<int>>{{-6, 1}, {-5, -6}, {-1, -6}, {-1, -3}, {2, 4}, {8, -9}, {8, 5}});
    vector<vector<int>> points3 = {{3, 3}, {0, 5}};
    assert(preon_test::sorted(closest(points3, 1)) == vector<vector<int>>{{3, 3}});
    vector<vector<int>> points4 = {{3, 6}, {6, -9}, {-2, -2}, {-9, 9}, {3, 1}, {-2, 9}, {6, 8}};
    assert(preon_test::sorted(closest(points4, 6)) == vector<vector<int>>{{-2, -2}, {-2, 9}, {3, 1}, {3, 6}, {6, -9}, {6, 8}});
    vector<vector<int>> points5 = {{4, 4}, {0, 5}};
    assert(preon_test::sorted(closest(points5, 1)) == vector<vector<int>>{{0, 5}});
    vector<vector<int>> points6 = {{1, 3}, {-2, 2}};
    assert(preon_test::sorted(closest(points6, 1)) == vector<vector<int>>{{-2, 2}});
    vector<vector<int>> points7 = {{-1, -6}, {8, -9}, {8, 5}, {2, 4}, {-1, -3}, {-6, 1}, {-5, -6}};
    assert(preon_test::sorted(closest(points7, 7)) == vector<vector<int>>{{-6, 1}, {-5, -6}, {-1, -6}, {-1, -3}, {2, 4}, {8, -9}, {8, 5}});
}
