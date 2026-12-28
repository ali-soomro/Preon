// Tests for course_schedule_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../course_schedule_ii.cpp"
#include <cassert>

namespace preon_test {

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

}  // namespace preon_test

void test_example() {
    preon_test::check(4, {{1, 0}, {2, 0}, {3, 1}, {3, 2}});
}

void test_two_courses() {
    preon_test::check(2, {{1, 0}});
}

void test_no_rules() {
    preon_test::check(3, {});
}

void test_in_a_row_backwards() {
    preon_test::check(4, {{0, 1}, {1, 2}, {2, 3}});
}

void test_mixed() {
    preon_test::check(4, {{0, 3}, {3, 1}, {3, 2}, {1, 2}});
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
    preon_test::check(1, {});
}

void test_in_a_row_forwards() {
    preon_test::check(4, {{1, 0}, {2, 1}, {3, 2}});
}

void test_one_needs_all_the_others() {
    preon_test::check(5, {{0, 1}, {0, 2}, {0, 3}, {0, 4}});
}

void test_the_long_way_decides() {
    preon_test::check(4, {{3, 0}, {1, 0}, {2, 1}, {3, 2}});
}

void test_two_separate_groups() {
    preon_test::check(5, {{0, 1}, {3, 4}, {4, 2}});
}

void test_circle_at_the_end_of_a_chain() {
    vector<vector<int>> needs = {{1, 0}, {2, 1}, {3, 2}, {4, 3}, {2, 4}};
    assert(course_order(5, needs) == vector<int>{});
}

void test_random_1() {
    preon_test::check(5, {{2, 1}, {2, 4}, {1, 3}});
}

void test_random_2() {
    preon_test::check(5, {{1, 2}, {3, 0}, {2, 0}, {4, 2}});
}

void test_random_3() {
    preon_test::check(6, {{0, 4}, {1, 3}, {0, 2}, {4, 3}, {2, 3}, {3, 5}});
}

void test_random_4() {
    preon_test::check(6, {{5, 4}, {2, 5}, {2, 0}, {0, 4}, {3, 5}});
}

void test_random_5() {
    vector<vector<int>> needs = {{1, 5}, {2, 5}, {0, 5}, {5, 0}, {4, 2}, {1, 0}, {3, 0}, {3, 4}};
    assert(course_order(6, needs) == vector<int>{});
}

void test_random_6() {
    preon_test::check(4, {{3, 0}, {2, 1}, {0, 2}, {3, 2}});
}

void test_random_7() {
    preon_test::check(6, {{0, 3}, {3, 2}, {0, 4}, {3, 5}, {0, 2}, {1, 2}});
}

void test_random_8() {
    preon_test::check(7, {{4, 1}, {2, 3}, {1, 2}, {6, 1}});
}

void test_random_9() {
    preon_test::check(3, {{0, 1}});
}

void test_random_10() {
    preon_test::check(3, {{1, 0}, {2, 0}, {1, 2}});
}

void test_random_11() {
    preon_test::check(7, {{0, 6}, {3, 6}, {2, 5}, {4, 3}, {1, 3}});
}

void test_random_12() {
    preon_test::check(4, {{0, 2}, {3, 1}, {0, 1}});
}

void test_random_13() {
    preon_test::check(4, {{3, 0}, {0, 1}, {2, 0}, {3, 1}, {2, 3}});
}

void test_random_14() {
    preon_test::check(3, {{1, 0}, {2, 1}, {2, 0}});
}

void test_random_15() {
    preon_test::check(5, {{0, 2}, {3, 2}, {3, 4}, {4, 2}, {1, 3}, {1, 2}});
}

void test_random_16() {
    preon_test::check(3, {{2, 1}, {0, 1}});
}

void test_random_17() {
    preon_test::check(5, {{3, 4}, {3, 2}, {3, 0}, {4, 2}, {4, 1}});
}

void test_random_18() {
    preon_test::check(6, {{4, 3}, {3, 1}, {3, 5}});
}

void test_random_19() {
    vector<vector<int>> needs = {{1, 0}, {1, 2}, {0, 1}, {2, 1}, {2, 0}};
    assert(course_order(3, needs) == vector<int>{});
}

void test_random_20() {
    preon_test::check(7, {{2, 6}, {6, 1}, {5, 0}, {3, 4}});
}

void test_random_21() {
    preon_test::check(3, {{1, 0}, {0, 2}, {1, 2}});
}

void test_random_22() {
    preon_test::check(5, {{0, 4}, {3, 4}});
}

void test_random_23() {
    preon_test::check(7, {{6, 1}, {4, 3}, {0, 5}});
}

void test_random_24() {
    preon_test::check(7, {{1, 0}, {4, 0}, {5, 2}, {5, 6}, {6, 1}, {4, 1}});
}

void test_random_25() {
    preon_test::check(6, {{2, 4}, {4, 0}, {3, 0}, {0, 1}, {4, 5}, {2, 0}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_courses, test_no_rules, test_in_a_row_backwards,
                               test_mixed, test_in_a_circle, test_partly_in_a_circle,
                               test_a_circle_of_three, test_one_course, test_in_a_row_forwards,
                               test_one_needs_all_the_others, test_the_long_way_decides,
                               test_two_separate_groups, test_circle_at_the_end_of_a_chain,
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
