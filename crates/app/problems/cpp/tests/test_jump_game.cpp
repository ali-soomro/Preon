// Tests for jump_game.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../jump_game.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

}  // namespace preon_test

void test_example() {
    vector<int> jumps = {2, 3, 1, 1, 4};
    assert(can_reach_end(jumps) == true);
}

void test_stuck() {
    vector<int> jumps = {3, 2, 1, 0, 4};
    assert(can_reach_end(jumps) == false);
}

void test_already_there() {
    vector<int> jumps = {0};
    assert(can_reach_end(jumps) == true);
}

void test_stuck_at_once() {
    vector<int> jumps = {0, 1};
    assert(can_reach_end(jumps) == false);
}

void test_over_the_zeros() {
    vector<int> jumps = {3, 0, 0, 1};
    assert(can_reach_end(jumps) == true);
}

void test_a_long_jump_isnt_best() {
    vector<int> jumps = {2, 5, 0, 0, 0, 0, 1};
    assert(can_reach_end(jumps) == true);
}

void test_just_too_short() {
    vector<int> jumps = {1, 1, 0, 1};
    assert(can_reach_end(jumps) == false);
}

void test_many_positions() {
    vector<int> jumps = preon_test::joined(preon_test::range(400'000, 0, -1), {0, 0});
    assert(can_reach_end(jumps) == false);
}

void test_one_position() {
    vector<int> jumps = {5};
    assert(can_reach_end(jumps) == true);
}

void test_zero_at_the_end() {
    vector<int> jumps = {1, 0};
    assert(can_reach_end(jumps) == true);
}

void test_zero_in_the_middle() {
    vector<int> jumps = {1, 0, 1};
    assert(can_reach_end(jumps) == false);
}

void test_exactly_far_enough() {
    vector<int> jumps = {2, 0, 0};
    assert(can_reach_end(jumps) == true);
}

void test_one_short() {
    vector<int> jumps = {3, 0, 0, 0, 1};
    assert(can_reach_end(jumps) == false);
}

void test_far_past_the_end() {
    vector<int> jumps = {9, 0, 0};
    assert(can_reach_end(jumps) == true);
}

void test_the_second_zero_stops_you() {
    vector<int> jumps = {2, 0, 2, 0, 0, 1};
    assert(can_reach_end(jumps) == false);
}

void test_random_1() {
    vector<int> jumps = {3, 2, 0, 3, 2, 2, 0, 0};
    assert(can_reach_end(jumps) == true);
}

void test_random_2() {
    vector<int> jumps = {0, 1, 1, 1};
    assert(can_reach_end(jumps) == false);
}

void test_random_3() {
    vector<int> jumps = {3, 1, 3, 3};
    assert(can_reach_end(jumps) == true);
}

void test_random_4() {
    vector<int> jumps = {2, 0, 2, 2, 1, 2, 0};
    assert(can_reach_end(jumps) == true);
}

void test_random_5() {
    vector<int> jumps = {0, 1, 1};
    assert(can_reach_end(jumps) == false);
}

void test_random_6() {
    vector<int> jumps = {1, 0, 2, 2, 0, 1, 0, 0, 2, 3};
    assert(can_reach_end(jumps) == false);
}

void test_random_7() {
    vector<int> jumps = {2, 3, 3, 3, 3, 2, 0, 3};
    assert(can_reach_end(jumps) == true);
}

void test_random_8() {
    vector<int> jumps = {0, 1, 3, 3};
    assert(can_reach_end(jumps) == false);
}

void test_random_9() {
    vector<int> jumps = {0, 3, 1, 3, 0, 3, 1, 1};
    assert(can_reach_end(jumps) == false);
}

void test_random_10() {
    vector<int> jumps = {1, 1, 1};
    assert(can_reach_end(jumps) == true);
}

void test_random_11() {
    vector<int> jumps = {3, 1, 0};
    assert(can_reach_end(jumps) == true);
}

void test_random_12() {
    vector<int> jumps = {3, 1, 3, 2, 0, 0, 3};
    assert(can_reach_end(jumps) == false);
}

void test_random_13() {
    vector<int> jumps = {0, 2, 1, 0, 3, 0, 3};
    assert(can_reach_end(jumps) == false);
}

void test_random_14() {
    vector<int> jumps = {1, 1, 3};
    assert(can_reach_end(jumps) == true);
}

void test_random_15() {
    vector<int> jumps = {0, 3, 2, 0, 0, 1, 3, 2, 2, 2};
    assert(can_reach_end(jumps) == false);
}

void test_random_16() {
    vector<int> jumps = {2, 3, 3, 1};
    assert(can_reach_end(jumps) == true);
}

void test_random_17() {
    vector<int> jumps = {2, 1, 3, 2, 3, 3, 2, 0, 3, 0};
    assert(can_reach_end(jumps) == true);
}

void test_random_18() {
    vector<int> jumps = {3, 2, 3, 3};
    assert(can_reach_end(jumps) == true);
}

void test_random_19() {
    vector<int> jumps = {1, 0, 1, 1, 0, 2, 2, 1, 3};
    assert(can_reach_end(jumps) == false);
}

void test_random_20() {
    vector<int> jumps = {1, 1, 1, 3, 2, 1, 1, 0, 2};
    assert(can_reach_end(jumps) == false);
}

void test_random_21() {
    vector<int> jumps = {0, 3, 2, 0, 1};
    assert(can_reach_end(jumps) == false);
}

void test_random_22() {
    vector<int> jumps = {3, 1, 1, 1, 0, 2};
    assert(can_reach_end(jumps) == false);
}

void test_random_23() {
    vector<int> jumps = {2, 3, 1, 0, 1, 0};
    assert(can_reach_end(jumps) == true);
}

void test_random_24() {
    vector<int> jumps = {1, 3, 3, 3, 1};
    assert(can_reach_end(jumps) == true);
}

void test_random_25() {
    vector<int> jumps = {1, 2, 2, 2, 1};
    assert(can_reach_end(jumps) == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_stuck, test_already_there, test_stuck_at_once,
                               test_over_the_zeros, test_a_long_jump_isnt_best, test_just_too_short,
                               test_one_position, test_zero_at_the_end, test_zero_in_the_middle,
                               test_exactly_far_enough, test_one_short, test_far_past_the_end,
                               test_the_second_zero_stops_you, test_random_1, test_random_2,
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
