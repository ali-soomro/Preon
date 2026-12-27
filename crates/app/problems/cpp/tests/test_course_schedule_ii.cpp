// Tests for course_schedule_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../course_schedule_ii.cpp"
#include <cassert>

namespace test {

void check(int count, const vector<vector<int>>& needs) {
    // A copy, because the answer may change it.
    vector<vector<int>> given = needs;
    vector<int> order = course_order(count, given), place(count, -1);
    assert(order.size() == count);
    for (int i = 0; i < count; i++) {
        assert(order[i] >= 0 && order[i] < count && "there's no such course");
        assert(place[order[i]] < 0 && "a course is there twice");
        place[order[i]] = i;
    }
    for (auto& need : needs) assert(place[need[1]] < place[need[0]] && "a course comes too early");
}

}  // namespace test

void test_example() {
    test::check(4, {{1, 0}, {2, 0}, {3, 1}, {3, 2}});
}

void test_two_courses() {
    test::check(2, {{1, 0}});
}

void test_no_rules() {
    test::check(3, {});
}

void test_in_a_row_backwards() {
    test::check(4, {{0, 1}, {1, 2}, {2, 3}});
}

void test_mixed() {
    test::check(4, {{0, 3}, {3, 1}, {3, 2}, {1, 2}});
}

void test_in_a_circle() {
    vector<vector<int>> needs = {{1, 0}, {0, 1}};
    assert(course_order(2, needs) == vector<int>{});
}

void test_partly_in_a_circle() {
    vector<vector<int>> needs = {{0, 1}, {1, 0}};
    assert(course_order(3, needs) == vector<int>{});
}

void test_a_circle_of_three() {
    vector<vector<int>> needs = {{0, 1}, {1, 2}, {2, 0}};
    assert(course_order(3, needs) == vector<int>{});
}

void test_one_course() {
    test::check(1, {});
}

void test_in_a_row_forwards() {
    test::check(4, {{1, 0}, {2, 1}, {3, 2}});
}

void test_one_needs_all_the_others() {
    test::check(5, {{0, 1}, {0, 2}, {0, 3}, {0, 4}});
}

void test_the_long_way_decides() {
    test::check(4, {{3, 0}, {1, 0}, {2, 1}, {3, 2}});
}

void test_two_separate_groups() {
    test::check(5, {{0, 1}, {3, 4}, {4, 2}});
}

void test_circle_at_the_end_of_a_chain() {
    vector<vector<int>> needs = {{1, 0}, {2, 1}, {3, 2}, {4, 3}, {2, 4}};
    assert(course_order(5, needs) == vector<int>{});
}

void test_random_1() {
    test::check(5, {{2, 1}, {2, 4}, {1, 3}});
}

void test_random_2() {
    test::check(5, {{1, 2}, {3, 0}, {2, 0}, {4, 2}});
}

void test_random_3() {
    test::check(6, {{0, 4}, {1, 3}, {0, 2}, {4, 3}, {2, 3}, {3, 5}});
}

void test_random_4() {
    test::check(6, {{5, 4}, {2, 5}, {2, 0}, {0, 4}, {3, 5}});
}

void test_random_5() {
    vector<vector<int>> needs = {{1, 5}, {2, 5}, {0, 5}, {5, 0}, {4, 2}, {1, 0}, {3, 0}, {3, 4}};
    assert(course_order(6, needs) == vector<int>{});
}

void test_random_6() {
    test::check(4, {{3, 0}, {2, 1}, {0, 2}, {3, 2}});
}

void test_random_7() {
    test::check(6, {{0, 3}, {3, 2}, {0, 4}, {3, 5}, {0, 2}, {1, 2}});
}

void test_random_8() {
    test::check(7, {{4, 1}, {2, 3}, {1, 2}, {6, 1}});
}

void test_random_9() {
    test::check(3, {{0, 1}});
}

void test_random_10() {
    test::check(3, {{1, 0}, {2, 0}, {1, 2}});
}

void test_random_11() {
    test::check(7, {{0, 6}, {3, 6}, {2, 5}, {4, 3}, {1, 3}});
}

void test_random_12() {
    test::check(4, {{0, 2}, {3, 1}, {0, 1}});
}

void test_random_13() {
    test::check(4, {{3, 0}, {0, 1}, {2, 0}, {3, 1}, {2, 3}});
}

void test_random_14() {
    test::check(3, {{1, 0}, {2, 1}, {2, 0}});
}

void test_random_15() {
    test::check(5, {{0, 2}, {3, 2}, {3, 4}, {4, 2}, {1, 3}, {1, 2}});
}

void test_random_16() {
    test::check(3, {{2, 1}, {0, 1}});
}

void test_random_17() {
    test::check(5, {{3, 4}, {3, 2}, {3, 0}, {4, 2}, {4, 1}});
}

void test_random_18() {
    test::check(6, {{4, 3}, {3, 1}, {3, 5}});
}

void test_random_19() {
    vector<vector<int>> needs = {{1, 0}, {1, 2}, {0, 1}, {2, 1}, {2, 0}};
    assert(course_order(3, needs) == vector<int>{});
}

void test_random_20() {
    test::check(7, {{2, 6}, {6, 1}, {5, 0}, {3, 4}});
}

void test_random_21() {
    test::check(3, {{1, 0}, {0, 2}, {1, 2}});
}

void test_random_22() {
    test::check(5, {{0, 4}, {3, 4}});
}

void test_random_23() {
    test::check(7, {{6, 1}, {4, 3}, {0, 5}});
}

void test_random_24() {
    test::check(7, {{1, 0}, {4, 0}, {5, 2}, {5, 6}, {6, 1}, {4, 1}});
}

void test_random_25() {
    test::check(6, {{2, 4}, {4, 0}, {3, 0}, {0, 1}, {4, 5}, {2, 0}});
}

void test_every_call_starts_fresh() {
    vector<vector<int>> needs = {{1, 0}, {0, 1}};
    assert(course_order(2, needs) == vector<int>{});
    test::check(6, {{2, 4}, {4, 0}, {3, 0}, {0, 1}, {4, 5}, {2, 0}});
    test::check(3, {});
    test::check(7, {{1, 0}, {4, 0}, {5, 2}, {5, 6}, {6, 1}, {4, 1}});
    test::check(1, {});
    vector<vector<int>> needs2 = {{1, 0}, {0, 1}};
    assert(course_order(2, needs2) == vector<int>{});
    test::check(6, {{2, 4}, {4, 0}, {3, 0}, {0, 1}, {4, 5}, {2, 0}});
}
