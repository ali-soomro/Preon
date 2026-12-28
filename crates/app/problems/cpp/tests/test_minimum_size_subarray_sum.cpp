// Tests for minimum_size_subarray_sum.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../minimum_size_subarray_sum.cpp"
#include <cassert>

void test_example() {
    vector<int> numbers = {2, 3, 1, 2, 4, 3};
    assert(shortest_run(7, numbers) == 2);
}

void test_one_is_enough() {
    vector<int> numbers = {1, 4, 4};
    assert(shortest_run(4, numbers) == 1);
}

void test_never_enough() {
    vector<int> numbers = {1, 1, 1, 1, 1, 1, 1, 1};
    assert(shortest_run(11, numbers) == 0);
}

void test_all_of_them() {
    vector<int> numbers = {1, 2, 3, 4, 5};
    assert(shortest_run(15, numbers) == 5);
}

void test_more_than_the_target() {
    vector<int> numbers = {9};
    assert(shortest_run(5, numbers) == 1);
}

void test_at_the_start() {
    vector<int> numbers = {8, 5, 1, 1, 1};
    assert(shortest_run(10, numbers) == 2);
}

void test_only_neighbours_count() {
    vector<int> numbers = {5, 1, 1, 5};
    assert(shortest_run(9, numbers) == 4);
}

void test_long_list() {
    vector<int> numbers(400'000, 1);
    assert(shortest_run(400'000, numbers) == 400'000);
}

void test_in_the_middle() {
    vector<int> numbers = {4, 5, 1, 6, 4, 3};
    assert(shortest_run(8, numbers) == 2);
}

void test_one_number_too_small() {
    vector<int> numbers = {3};
    assert(shortest_run(4, numbers) == 0);
}

void test_exactly_one_number() {
    vector<int> numbers = {3};
    assert(shortest_run(3, numbers) == 1);
}

void test_one_less_than_the_target() {
    vector<int> numbers = {1, 2, 3};
    assert(shortest_run(7, numbers) == 0);
}

void test_the_last_number_alone() {
    vector<int> numbers = {1, 1, 1, 7};
    assert(shortest_run(7, numbers) == 1);
}

void test_a_big_one_ends_a_long_run() {
    vector<int> numbers = {1, 1, 1, 1, 1, 9};
    assert(shortest_run(10, numbers) == 2);
}

void test_more_than_the_target_is_fine() {
    vector<int> numbers = {5, 1, 3, 5, 10, 7, 4, 9, 2, 8};
    assert(shortest_run(15, numbers) == 2);
}

void test_random_1() {
    vector<int> numbers = {3, 7, 2};
    assert(shortest_run(21, numbers) == 0);
}

void test_random_2() {
    vector<int> numbers = {2, 1, 9, 2, 1, 7, 1, 1};
    assert(shortest_run(14, numbers) == 4);
}

void test_random_3() {
    vector<int> numbers = {1, 7, 6, 9, 4, 1, 7, 1, 2};
    assert(shortest_run(12, numbers) == 2);
}

void test_random_4() {
    vector<int> numbers = {5, 8, 7, 6, 7, 1, 8, 7, 9, 4};
    assert(shortest_run(20, numbers) == 3);
}

void test_random_5() {
    vector<int> numbers = {8, 9, 9, 3};
    assert(shortest_run(10, numbers) == 2);
}

void test_random_6() {
    vector<int> numbers = {4, 1, 1, 8, 5};
    assert(shortest_run(24, numbers) == 0);
}

void test_random_7() {
    vector<int> numbers = {4, 2, 5, 2, 3, 2, 4, 3, 2, 7};
    assert(shortest_run(12, numbers) == 3);
}

void test_random_8() {
    vector<int> numbers = {9, 6, 6, 4, 9};
    assert(shortest_run(24, numbers) == 4);
}

void test_random_9() {
    vector<int> numbers = {3, 7, 2};
    assert(shortest_run(19, numbers) == 0);
}

void test_random_10() {
    vector<int> numbers = {6, 6, 9, 2, 5, 2, 4};
    assert(shortest_run(26, numbers) == 5);
}

void test_random_11() {
    vector<int> numbers = {6, 7, 9, 6};
    assert(shortest_run(24, numbers) == 4);
}

void test_random_12() {
    vector<int> numbers = {4, 5, 5, 3, 7, 2, 9};
    assert(shortest_run(12, numbers) == 3);
}

void test_random_13() {
    vector<int> numbers = {9, 9, 3};
    assert(shortest_run(19, numbers) == 3);
}

void test_random_14() {
    vector<int> numbers = {3, 4, 7, 9, 5, 6, 3, 4, 3};
    assert(shortest_run(19, numbers) == 3);
}

void test_random_15() {
    vector<int> numbers = {2, 1, 3, 2, 5, 9, 5, 2, 1};
    assert(shortest_run(32, numbers) == 0);
}

void test_random_16() {
    vector<int> numbers = {7, 9, 6, 4, 4, 4, 1, 9, 8};
    assert(shortest_run(15, numbers) == 2);
}

void test_random_17() {
    vector<int> numbers = {5, 7, 1, 4};
    assert(shortest_run(12, numbers) == 2);
}

void test_random_18() {
    vector<int> numbers = {4, 2, 7, 8, 3, 7, 8};
    assert(shortest_run(19, numbers) == 4);
}

void test_random_19() {
    vector<int> numbers = {7, 8, 4, 7, 5, 4, 4, 9, 4};
    assert(shortest_run(24, numbers) == 4);
}

void test_random_20() {
    vector<int> numbers = {3, 6, 8, 7, 2, 1, 7, 3, 3, 7, 2};
    assert(shortest_run(9, numbers) == 2);
}

void test_random_21() {
    vector<int> numbers = {5, 5};
    assert(shortest_run(32, numbers) == 0);
}

void test_random_22() {
    vector<int> numbers = {9, 5, 2};
    assert(shortest_run(5, numbers) == 1);
}

void test_random_23() {
    vector<int> numbers = {2, 4, 7};
    assert(shortest_run(6, numbers) == 1);
}

void test_random_24() {
    vector<int> numbers = {2, 3, 9, 9, 4, 1, 1, 9, 4};
    assert(shortest_run(5, numbers) == 1);
}

void test_random_25() {
    vector<int> numbers = {6, 6, 3, 4, 8, 8, 3, 4, 6, 7};
    assert(shortest_run(31, numbers) == 6);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_is_enough, test_never_enough, test_all_of_them,
                               test_more_than_the_target, test_at_the_start, test_only_neighbours_count,
                               test_in_the_middle, test_one_number_too_small, test_exactly_one_number,
                               test_one_less_than_the_target, test_the_last_number_alone,
                               test_a_big_one_ends_a_long_run, test_more_than_the_target_is_fine,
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
