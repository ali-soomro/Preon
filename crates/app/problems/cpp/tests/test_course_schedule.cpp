// Tests for course_schedule.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../course_schedule.cpp"
#include <cassert>

void test_example() {
    vector<vector<int>> needs = {{1, 0}};
    assert(can_finish(2, needs) == true);
}

void test_each_needs_the_other() {
    vector<vector<int>> needs = {{1, 0}, {0, 1}};
    assert(can_finish(2, needs) == false);
}

void test_no_rules() {
    vector<vector<int>> needs = {};
    assert(can_finish(3, needs) == true);
}

void test_bigger_circle() {
    vector<vector<int>> needs = {{1, 0}, {2, 1}, {3, 2}, {1, 3}};
    assert(can_finish(4, needs) == false);
}

void test_shared_need() {
    vector<vector<int>> needs = {{1, 0}, {2, 0}, {3, 1}, {3, 2}};
    assert(can_finish(4, needs) == true);
}

void test_separate_groups() {
    vector<vector<int>> needs = {{1, 0}, {3, 4}, {4, 3}};
    assert(can_finish(5, needs) == false);
}

void test_needs_a_higher_number() {
    vector<vector<int>> needs = {{0, 1}, {1, 2}};
    assert(can_finish(3, needs) == true);
}

void test_several_needs_each() {
    vector<vector<int>> needs = {{1, 2}, {2, 1}, {1, 0}, {3, 1}};
    assert(can_finish(4, needs) == false);
}

void test_one_course() {
    vector<vector<int>> needs = {};
    assert(can_finish(1, needs) == true);
}

void test_long_chain() {
    vector<vector<int>> needs = {{5, 4}, {4, 3}, {3, 2}, {2, 1}, {1, 0}};
    assert(can_finish(6, needs) == true);
}

void test_circle_at_the_end_of_a_chain() {
    vector<vector<int>> needs = {{1, 0}, {2, 1}, {3, 2}, {4, 3}, {2, 4}};
    assert(can_finish(5, needs) == false);
}

void test_random_1() {
    vector<vector<int>> needs = {{2, 0}, {0, 1}, {0, 2}};
    assert(can_finish(3, needs) == false);
}

void test_random_2() {
    vector<vector<int>> needs = {{1, 4}, {0, 1}, {3, 2}, {4, 3}, {2, 0}};
    assert(can_finish(5, needs) == false);
}

void test_random_3() {
    vector<vector<int>> needs = {{3, 0}, {1, 3}, {4, 1}, {2, 1}, {1, 0}};
    assert(can_finish(5, needs) == true);
}

void test_random_4() {
    vector<vector<int>> needs = {{0, 4}, {4, 1}, {5, 2}, {3, 0}, {2, 5}, {0, 1}, {5, 4}};
    assert(can_finish(6, needs) == false);
}

void test_random_5() {
    vector<vector<int>> needs = {{0, 2}, {2, 1}, {5, 3}};
    assert(can_finish(6, needs) == true);
}

void test_random_6() {
    vector<vector<int>> needs = {{3, 1}, {2, 3}, {3, 0}, {1, 2}, {1, 3}, {0, 3}, {3, 2}};
    assert(can_finish(4, needs) == false);
}

void test_random_7() {
    vector<vector<int>> needs = {{0, 1}};
    assert(can_finish(2, needs) == true);
}

void test_random_8() {
    vector<vector<int>> needs = {{3, 2}, {2, 3}, {4, 3}};
    assert(can_finish(5, needs) == false);
}

void test_random_9() {
    vector<vector<int>> needs = {{3, 1}, {0, 1}, {3, 2}};
    assert(can_finish(4, needs) == true);
}

void test_random_10() {
    vector<vector<int>> needs = {{2, 0}, {1, 2}, {0, 1}, {0, 2}, {3, 0}, {1, 0}};
    assert(can_finish(4, needs) == false);
}

void test_random_11() {
    vector<vector<int>> needs = {{4, 2}, {0, 1}, {4, 0}, {0, 4}, {3, 4}, {1, 2}};
    assert(can_finish(5, needs) == false);
}

void test_random_12() {
    vector<vector<int>> needs = {{2, 0}, {2, 3}, {1, 2}, {3, 1}, {0, 2}};
    assert(can_finish(4, needs) == false);
}

void test_random_13() {
    vector<vector<int>> needs = {{0, 3}, {2, 0}, {5, 2}, {1, 0}};
    assert(can_finish(6, needs) == true);
}

void test_random_14() {
    vector<vector<int>> needs = {{0, 1}, {1, 0}};
    assert(can_finish(2, needs) == false);
}

void test_random_15() {
    vector<vector<int>> needs = {{2, 0}};
    assert(can_finish(6, needs) == true);
}

void test_random_16() {
    vector<vector<int>> needs = {{1, 2}};
    assert(can_finish(5, needs) == true);
}

void test_random_17() {
    vector<vector<int>> needs = {{1, 4}, {4, 3}, {0, 4}, {0, 1}, {5, 4}, {0, 5}};
    assert(can_finish(6, needs) == true);
}

void test_random_18() {
    vector<vector<int>> needs = {{2, 1}, {1, 3}, {2, 4}, {1, 4}, {3, 1}, {0, 5}, {3, 0}};
    assert(can_finish(6, needs) == false);
}

void test_random_19() {
    vector<vector<int>> needs = {{2, 1}};
    assert(can_finish(3, needs) == true);
}

void test_random_20() {
    vector<vector<int>> needs = {{1, 2}};
    assert(can_finish(3, needs) == true);
}

void test_random_21() {
    vector<vector<int>> needs = {{2, 0}, {4, 0}, {1, 4}, {0, 4}, {4, 1}};
    assert(can_finish(5, needs) == false);
}

void test_random_22() {
    vector<vector<int>> needs = {{4, 5}, {3, 0}};
    assert(can_finish(6, needs) == true);
}

void test_random_23() {
    vector<vector<int>> needs = {{1, 2}, {0, 1}, {2, 0}, {1, 0}};
    assert(can_finish(3, needs) == false);
}

void test_random_24() {
    vector<vector<int>> needs = {{1, 5}, {3, 2}, {1, 3}, {2, 4}, {2, 3}, {3, 5}};
    assert(can_finish(6, needs) == false);
}

void test_random_25() {
    vector<vector<int>> needs = {{2, 4}, {2, 1}};
    assert(can_finish(5, needs) == true);
}

void test_every_call_starts_fresh() {
    vector<vector<int>> needs = {{1, 0}, {0, 1}};
    assert(can_finish(2, needs) == false);
    vector<vector<int>> needs2 = {{1, 0}};
    assert(can_finish(2, needs2) == true);
    vector<vector<int>> needs3 = {{1, 0}, {2, 1}, {3, 2}, {1, 3}};
    assert(can_finish(4, needs3) == false);
    vector<vector<int>> needs4 = {};
    assert(can_finish(3, needs4) == true);
    vector<vector<int>> needs5 = {{1, 0}, {3, 4}, {4, 3}};
    assert(can_finish(5, needs5) == false);
    vector<vector<int>> needs6 = {{1, 0}, {0, 1}};
    assert(can_finish(2, needs6) == false);
    vector<vector<int>> needs7 = {{1, 0}};
    assert(can_finish(2, needs7) == true);
}
