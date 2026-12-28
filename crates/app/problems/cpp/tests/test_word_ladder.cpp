// Tests for word_ladder.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../word_ladder.cpp"
#include <cassert>

void test_example() {
    vector<string> words = {"hot", "dot", "dog", "lot", "log", "cog"};
    assert(ladder("hit", "cog", words) == 5);
}

void test_end_not_in_the_list() {
    vector<string> words = {"hot", "dot", "dog", "lot", "log"};
    assert(ladder("hit", "cog", words) == 0);
}

void test_one_change() {
    vector<string> words = {"a", "b", "c"};
    assert(ladder("a", "c", words) == 2);
}

void test_no_route() {
    vector<string> words = {"abd", "xyz"};
    assert(ladder("abc", "xyz", words) == 0);
}

void test_shortest_not_first() {
    vector<string> words = {"ac", "cc", "cb", "ab", "bb"};
    assert(ladder("aa", "bb", words) == 3);
}

void test_places_matter() {
    vector<string> words = {"ca"};
    assert(ladder("ab", "ca", words) == 0);
}

void test_a_step_away_first() {
    vector<string> words = {"aca", "acb", "bcb", "acc", "abc", "bbc"};
    assert(ladder("bca", "bbc", words) == 5);
}

void test_begin_is_in_the_list_too() {
    vector<string> words = {"ab", "cb", "cd"};
    assert(ladder("ab", "cd", words) == 3);
}

void test_only_the_end_in_the_list() {
    vector<string> words = {"cot"};
    assert(ladder("cat", "cot", words) == 2);
}

void test_two_letters_at_once() {
    vector<string> words = {"bb"};
    assert(ladder("aa", "bb", words) == 0);
}

void test_goes_round_in_circles() {
    vector<string> words = {"ab", "bb", "ba", "zz"};
    assert(ladder("aa", "zz", words) == 0);
}

void test_one_away_but_not_in_the_list() {
    vector<string> words = {"cab", "cob"};
    assert(ladder("cat", "cot", words) == 0);
}

void test_a_detour_is_needed() {
    vector<string> words = {"ac", "cc", "bc", "bb"};
    assert(ladder("aa", "bb", words) == 4);
}

void test_two_routes_of_different_lengths() {
    vector<string> words = {"caa", "cba", "cbb", "baa", "bba", "bbb"};
    assert(ladder("aaa", "bbb", words) == 4);
}

void test_random_1() {
    vector<string> words = {"bcc", "ccc", "cbc", "caa", "cac", "aca", "ccb", "bbc", "aba", "bca"};
    assert(ladder("bcb", "ccc", words) == 3);
}

void test_random_2() {
    vector<string> words = {"aaa", "bab", "bcc", "cac", "cab", "bac"};
    assert(ladder("ccc", "bac", words) == 3);
}

void test_random_3() {
    vector<string> words = {"baa", "aba", "bcb", "aac", "cab", "cbc"};
    assert(ladder("cca", "aba", words) == 0);
}

void test_random_4() {
    vector<string> words = {"cbb", "aaa", "cca", "ccc", "bcc", "aab", "acb", "baa"};
    assert(ladder("abb", "aaa", words) == 3);
}

void test_random_5() {
    vector<string> words = {"acb", "caa", "bac", "ccb", "acc", "cab", "abc", "aab", "cba"};
    assert(ladder("ccc", "bac", words) == 0);
}

void test_random_6() {
    vector<string> words = {"bcb", "bcc", "aac", "bba", "caa", "bab", "acc", "aaa"};
    assert(ladder("cba", "bcc", words) == 6);
}

void test_random_7() {
    vector<string> words = {"aba", "bba", "aaa", "bac", "abb", "bcb"};
    assert(ladder("baa", "bac", words) == 2);
}

void test_random_8() {
    vector<string> words = {"abb", "acc", "cbb", "bcc", "bac"};
    assert(ladder("baa", "acc", words) == 4);
}

void test_random_9() {
    vector<string> words = {"abb", "bca", "cbb", "bbc", "cac", "baa"};
    assert(ladder("cbc", "abb", words) == 3);
}

void test_random_10() {
    vector<string> words = {"bcb", "bab", "ccc", "bac", "bcc"};
    assert(ladder("aba", "abc", words) == 0);
}

void test_random_11() {
    vector<string> words = {"aaa", "cba", "abc", "abb", "bbb", "bbc", "cab", "baa"};
    assert(ladder("bbb", "abc", words) == 3);
}

void test_random_12() {
    vector<string> words = {"cac", "acc", "bcc", "cab", "aac", "bca"};
    assert(ladder("aba", "cac", words) == 0);
}

void test_random_13() {
    vector<string> words = {"aca", "bcb", "abb", "cab", "aac", "caa"};
    assert(ladder("acc", "aac", words) == 2);
}

void test_random_14() {
    vector<string> words = {"aba", "bbb", "bab", "cbc", "cab"};
    assert(ladder("cbb", "cab", words) == 2);
}

void test_random_15() {
    vector<string> words = {"caa", "cca", "bcb", "bac", "acc"};
    assert(ladder("cab", "caa", words) == 2);
}

void test_random_16() {
    vector<string> words = {"bba", "aca", "bbb", "cca", "aac", "aaa", "bcb"};
    assert(ladder("ccb", "aac", words) == 5);
}

void test_random_17() {
    vector<string> words = {"aba", "cab", "baa", "bcb", "aac"};
    assert(ladder("cbb", "baa", words) == 0);
}

void test_random_18() {
    vector<string> words = {"cac", "ccc", "abb", "bac", "bcc", "aaa", "cca", "cbb", "acb", "aba"};
    assert(ladder("ccb", "aba", words) == 4);
}

void test_random_19() {
    vector<string> words = {"aba", "cab", "aca", "acc", "bba"};
    assert(ladder("bcc", "acc", words) == 2);
}

void test_random_20() {
    vector<string> words = {"caa", "bac", "aac", "aaa", "acb", "cab", "cac", "bcc"};
    assert(ladder("bcc", "cab", words) == 4);
}

void test_random_21() {
    vector<string> words = {"cbb", "aab", "bcc", "acb", "aba", "ccc", "baa", "bab", "cab", "cba"};
    assert(ladder("cca", "baa", words) == 6);
}

void test_random_22() {
    vector<string> words = {"bcb", "acc", "ccb", "acb", "baa"};
    assert(ladder("cbb", "acc", words) == 4);
}

void test_random_23() {
    vector<string> words = {"aaa", "aca", "acb", "abb", "bbb", "bcc", "bbc"};
    assert(ladder("bab", "aca", words) == 5);
}

void test_random_24() {
    vector<string> words = {"aaa", "ccb", "ccc", "bcb", "bab"};
    assert(ladder("bac", "ccb", words) == 4);
}

void test_random_25() {
    vector<string> words = {"ccb", "cbb", "aac", "aab", "bab", "abb", "bcb"};
    assert(ladder("baa", "cbb", words) == 5);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_end_not_in_the_list, test_one_change, test_no_route,
                               test_shortest_not_first, test_places_matter, test_a_step_away_first,
                               test_begin_is_in_the_list_too, test_only_the_end_in_the_list,
                               test_two_letters_at_once, test_goes_round_in_circles,
                               test_one_away_but_not_in_the_list, test_a_detour_is_needed,
                               test_two_routes_of_different_lengths, test_random_1, test_random_2,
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
