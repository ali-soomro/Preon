// Tests for flood_fill.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../flood_fill.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> image = {{1, 1, 1}, {1, 1, 0}, {1, 0, 1}};
    assert(flood_fill(image, 1, 1, 2) == vector<vector<int>>{{2, 2, 2}, {2, 2, 0}, {2, 0, 1}});
}

void test_already_that_color() {
    vector<vector<int>> image = {{0, 0, 0}, {0, 0, 0}};
    assert(flood_fill(image, 0, 0, 0) == vector<vector<int>>{{0, 0, 0}, {0, 0, 0}});
}

void test_corners_dont_connect() {
    vector<vector<int>> image = {{1, 0}, {0, 1}};
    assert(flood_fill(image, 0, 0, 5) == vector<vector<int>>{{5, 0}, {0, 1}});
}

void test_one_pixel() {
    vector<vector<int>> image = {{3}};
    assert(flood_fill(image, 0, 0, 4) == vector<vector<int>>{{4}});
}

void test_around_a_wall() {
    vector<vector<int>> image = {{1, 0, 1}, {1, 0, 1}, {1, 1, 1}};
    assert(flood_fill(image, 0, 0, 7) == vector<vector<int>>{{7, 0, 7}, {7, 0, 7}, {7, 7, 7}});
}

void test_wide_picture() {
    vector<vector<int>> image = {{1, 1, 1, 1}, {0, 0, 0, 1}};
    assert(flood_fill(image, 1, 3, 2) == vector<vector<int>>{{2, 2, 2, 2}, {0, 0, 0, 2}});
}

void test_everything() {
    vector<vector<int>> image = {{1, 1}, {1, 1}};
    assert(flood_fill(image, 0, 1, 3) == vector<vector<int>>{{3, 3}, {3, 3}});
}

void test_new_color_is_already_nearby() {
    vector<vector<int>> image = {{1, 2, 1}};
    assert(flood_fill(image, 0, 0, 2) == vector<vector<int>>{{2, 2, 1}});
}

void test_one_column() {
    vector<vector<int>> image = {{1}, {1}, {0}, {1}};
    assert(flood_fill(image, 1, 0, 9) == vector<vector<int>>{{9}, {9}, {0}, {1}});
}

void test_random_1() {
    vector<vector<int>> image = {{1, 1, 1, 1}, {0, 1, 1, 1}, {1, 1, 1, 0}, {0, 1, 0, 1}};
    assert(flood_fill(image, 2, 1, 1) == vector<vector<int>>{{1, 1, 1, 1}, {0, 1, 1, 1}, {1, 1, 1, 0}, {0, 1, 0, 1}});
}

void test_random_2() {
    vector<vector<int>> image = {{0, 1, 1, 1}, {1, 1, 1, 0}, {0, 1, 0, 1}};
    assert(flood_fill(image, 2, 3, 3) == vector<vector<int>>{{0, 1, 1, 1}, {1, 1, 1, 0}, {0, 1, 0, 3}});
}

void test_random_3() {
    vector<vector<int>> image = {{1, 1, 0}, {0, 1, 0}, {1, 0, 1}, {1, 1, 0}};
    assert(flood_fill(image, 3, 1, 0) == vector<vector<int>>{{1, 1, 0}, {0, 1, 0}, {0, 0, 1}, {0, 0, 0}});
}

void test_random_4() {
    vector<vector<int>> image = {{1, 0, 1, 0}, {1, 0, 0, 1}, {1, 1, 0, 1}, {1, 1, 0, 1}};
    assert(flood_fill(image, 1, 0, 3) == vector<vector<int>>{{3, 0, 1, 0}, {3, 0, 0, 1}, {3, 3, 0, 1}, {3, 3, 0, 1}});
}

void test_random_5() {
    vector<vector<int>> image = {{1}, {0}, {1}, {1}};
    assert(flood_fill(image, 2, 0, 2) == vector<vector<int>>{{1}, {0}, {2}, {2}});
}

void test_random_6() {
    vector<vector<int>> image = {{1, 1}, {1, 1}, {0, 1}};
    assert(flood_fill(image, 0, 1, 2) == vector<vector<int>>{{2, 2}, {2, 2}, {0, 2}});
}

void test_random_7() {
    vector<vector<int>> image = {{1}, {1}};
    assert(flood_fill(image, 0, 0, 0) == vector<vector<int>>{{0}, {0}});
}

void test_random_8() {
    vector<vector<int>> image = {{1, 1, 1}};
    assert(flood_fill(image, 0, 1, 2) == vector<vector<int>>{{2, 2, 2}});
}

void test_random_9() {
    vector<vector<int>> image = {{1, 1, 1}, {0, 1, 1}, {0, 0, 1}, {1, 1, 1}};
    assert(flood_fill(image, 1, 2, 3) == vector<vector<int>>{{3, 3, 3}, {0, 3, 3}, {0, 0, 3}, {3, 3, 3}});
}

void test_random_10() {
    vector<vector<int>> image = {{1, 1}, {0, 1}, {1, 1}};
    assert(flood_fill(image, 0, 1, 2) == vector<vector<int>>{{2, 2}, {0, 2}, {2, 2}});
}

void test_random_11() {
    vector<vector<int>> image = {{1, 1, 1}};
    assert(flood_fill(image, 0, 0, 2) == vector<vector<int>>{{2, 2, 2}});
}

void test_random_12() {
    vector<vector<int>> image = {{1, 0, 0, 1}, {0, 1, 0, 1}, {1, 1, 0, 1}, {1, 1, 0, 0}};
    assert(flood_fill(image, 0, 2, 3) == vector<vector<int>>{{1, 3, 3, 1}, {0, 1, 3, 1}, {1, 1, 3, 1}, {1, 1, 3, 3}});
}

void test_random_13() {
    vector<vector<int>> image = {{0, 1, 1, 1}, {0, 0, 0, 1}, {1, 1, 0, 0}};
    assert(flood_fill(image, 1, 0, 3) == vector<vector<int>>{{3, 1, 1, 1}, {3, 3, 3, 1}, {1, 1, 3, 3}});
}

void test_random_14() {
    vector<vector<int>> image = {{1}, {1}, {1}, {1}};
    assert(flood_fill(image, 2, 0, 0) == vector<vector<int>>{{0}, {0}, {0}, {0}});
}

void test_random_15() {
    vector<vector<int>> image = {{1, 1, 0, 0}, {1, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}};
    assert(flood_fill(image, 3, 0, 2) == vector<vector<int>>{{1, 1, 0, 0}, {1, 1, 1, 1}, {1, 1, 1, 1}, {2, 1, 1, 1}});
}

void test_random_16() {
    vector<vector<int>> image = {{1, 1, 1, 1}};
    assert(flood_fill(image, 0, 2, 2) == vector<vector<int>>{{2, 2, 2, 2}});
}

void test_random_17() {
    vector<vector<int>> image = {{1, 1}, {1, 1}};
    assert(flood_fill(image, 1, 1, 3) == vector<vector<int>>{{3, 3}, {3, 3}});
}

void test_random_18() {
    vector<vector<int>> image = {{1, 1}, {1, 1}, {1, 1}, {0, 1}};
    assert(flood_fill(image, 2, 0, 2) == vector<vector<int>>{{2, 2}, {2, 2}, {2, 2}, {0, 2}});
}

void test_random_19() {
    vector<vector<int>> image = {{1}};
    assert(flood_fill(image, 0, 0, 3) == vector<vector<int>>{{3}});
}

void test_random_20() {
    vector<vector<int>> image = {{1, 1}, {1, 1}, {1, 0}};
    assert(flood_fill(image, 2, 1, 3) == vector<vector<int>>{{1, 1}, {1, 1}, {1, 3}});
}

void test_random_21() {
    vector<vector<int>> image = {{1, 1, 0}, {1, 1, 1}};
    assert(flood_fill(image, 0, 0, 2) == vector<vector<int>>{{2, 2, 0}, {2, 2, 2}});
}

void test_random_22() {
    vector<vector<int>> image = {{1, 0}, {0, 1}, {0, 1}, {1, 1}};
    assert(flood_fill(image, 1, 0, 1) == vector<vector<int>>{{1, 0}, {1, 1}, {1, 1}, {1, 1}});
}

void test_random_23() {
    vector<vector<int>> image = {{1}, {1}, {1}, {1}};
    assert(flood_fill(image, 1, 0, 3) == vector<vector<int>>{{3}, {3}, {3}, {3}});
}

void test_random_24() {
    vector<vector<int>> image = {{1, 0, 0, 1}};
    assert(flood_fill(image, 0, 2, 2) == vector<vector<int>>{{1, 2, 2, 1}});
}

void test_random_25() {
    vector<vector<int>> image = {{1, 1, 0, 1}, {0, 1, 0, 1}, {1, 1, 1, 0}, {1, 1, 0, 1}};
    assert(flood_fill(image, 3, 0, 0) == vector<vector<int>>{{0, 0, 0, 1}, {0, 0, 0, 1}, {0, 0, 0, 0}, {0, 0, 0, 1}});
}

void test_every_call_starts_fresh() {
    vector<vector<int>> image = {{3}};
    assert(flood_fill(image, 0, 0, 4) == vector<vector<int>>{{4}});
    vector<vector<int>> image2 = {{1, 1, 0, 1}, {0, 1, 0, 1}, {1, 1, 1, 0}, {1, 1, 0, 1}};
    assert(flood_fill(image2, 3, 0, 0) == vector<vector<int>>{{0, 0, 0, 1}, {0, 0, 0, 1}, {0, 0, 0, 0}, {0, 0, 0, 1}});
    vector<vector<int>> image3 = {{1, 2, 1}};
    assert(flood_fill(image3, 0, 0, 2) == vector<vector<int>>{{2, 2, 1}});
    vector<vector<int>> image4 = {{1}, {1}, {1}, {1}};
    assert(flood_fill(image4, 1, 0, 3) == vector<vector<int>>{{3}, {3}, {3}, {3}});
    vector<vector<int>> image5 = {{1, 1, 1}};
    assert(flood_fill(image5, 0, 1, 2) == vector<vector<int>>{{2, 2, 2}});
    vector<vector<int>> image6 = {{3}};
    assert(flood_fill(image6, 0, 0, 4) == vector<vector<int>>{{4}});
    vector<vector<int>> image7 = {{1, 1, 0, 1}, {0, 1, 0, 1}, {1, 1, 1, 0}, {1, 1, 0, 1}};
    assert(flood_fill(image7, 3, 0, 0) == vector<vector<int>>{{0, 0, 0, 1}, {0, 0, 0, 1}, {0, 0, 0, 0}, {0, 0, 0, 1}});
}
