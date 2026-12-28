// Tests for task_scheduler.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../task_scheduler.cpp"
#include <cassert>

void test_example() {
    assert(shortest_time("AAABBB", 2) == 8);
}

void test_no_waiting() {
    assert(shortest_time("AAABBB", 0) == 6);
}

void test_no_gaps_needed() {
    assert(shortest_time("AAABBBCCDD", 2) == 10);
}

void test_only_one_kind() {
    assert(shortest_time("AAA", 3) == 9);
}

void test_one_task() {
    assert(shortest_time("A", 5) == 1);
}

void test_one_most_common() {
    assert(shortest_time("AAAAAABCDEFG", 2) == 16);
}

void test_the_order_given_isnt_best() {
    assert(shortest_time("ADBBAD", 1) == 6);
}

void test_all_different() {
    assert(shortest_time("ABCD", 3) == 4);
}

void test_waiting_only_between() {
    assert(shortest_time("AA", 4) == 6);
}

void test_just_enough_others() {
    assert(shortest_time("AABC", 2) == 4);
}

void test_one_gap_too_many() {
    assert(shortest_time("AAB", 2) == 4);
}

void test_three_most_common() {
    assert(shortest_time("AABBCC", 3) == 7);
}

void test_many_kinds() {
    assert(shortest_time("AAABBCCDDEEFF", 1) == 13);
}

void test_long_wait() {
    assert(shortest_time("ABABAB", 100) == 204);
}

void test_random_1() {
    assert(shortest_time("AAA", 3) == 9);
}

void test_random_2() {
    assert(shortest_time("BBBA", 2) == 7);
}

void test_random_3() {
    assert(shortest_time("FCBDFDAEBBFDEE", 0) == 14);
}

void test_random_4() {
    assert(shortest_time("ADDBDECFCEBDCEF", 2) == 15);
}

void test_random_5() {
    assert(shortest_time("ABBAACB", 3) == 10);
}

void test_random_6() {
    assert(shortest_time("AABBA", 3) == 9);
}

void test_random_7() {
    assert(shortest_time("CBCABBACAC", 3) == 13);
}

void test_random_8() {
    assert(shortest_time("A", 0) == 1);
}

void test_random_9() {
    assert(shortest_time("AABBCC", 2) == 6);
}

void test_random_10() {
    assert(shortest_time("ABAAABB", 3) == 13);
}

void test_random_11() {
    assert(shortest_time("ACABBDBADDDCC", 1) == 13);
}

void test_random_12() {
    assert(shortest_time("ACBCABA", 1) == 7);
}

void test_random_13() {
    assert(shortest_time("BDECBCAD", 2) == 8);
}

void test_random_14() {
    assert(shortest_time("DBBBBDACAED", 1) == 11);
}

void test_random_15() {
    assert(shortest_time("BABBAAB", 0) == 7);
}

void test_random_16() {
    assert(shortest_time("AA", 2) == 4);
}

void test_random_17() {
    assert(shortest_time("BDDEBCCDDAE", 1) == 11);
}

void test_random_18() {
    assert(shortest_time("BDDAACC", 0) == 7);
}

void test_random_19() {
    assert(shortest_time("AAB", 3) == 5);
}

void test_random_20() {
    assert(shortest_time("ABACBCCCA", 2) == 10);
}

void test_random_21() {
    assert(shortest_time("BABABCCCAB", 4) == 16);
}

void test_random_22() {
    assert(shortest_time("BAACBEBEDC", 3) == 10);
}

void test_random_23() {
    assert(shortest_time("EFFEBFAAECDCCA", 1) == 14);
}

void test_random_24() {
    assert(shortest_time("ABDEBBACEAEAECDC", 1) == 16);
}

void test_random_25() {
    assert(shortest_time("CAACCCAAB", 3) == 14);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_no_waiting, test_no_gaps_needed, test_only_one_kind,
                               test_one_task, test_one_most_common, test_the_order_given_isnt_best,
                               test_all_different, test_waiting_only_between, test_just_enough_others,
                               test_one_gap_too_many, test_three_most_common, test_many_kinds,
                               test_long_wait, test_random_1, test_random_2, test_random_3,
                               test_random_4, test_random_5, test_random_6, test_random_7,
                               test_random_8, test_random_9, test_random_10, test_random_11,
                               test_random_12, test_random_13, test_random_14, test_random_15,
                               test_random_16, test_random_17, test_random_18, test_random_19,
                               test_random_20, test_random_21, test_random_22, test_random_23,
                               test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
