// Tests for is_subsequence.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../is_subsequence.cpp"
#include <cassert>

void test_example() {
    assert(is_subsequence("abc", "ahbgdc") == true);
}

void test_one_letter_missing() {
    assert(is_subsequence("axc", "ahbgdc") == false);
}

void test_nothing_to_find() {
    assert(is_subsequence("", "abc") == true);
}

void test_wrong_order() {
    assert(is_subsequence("ba", "ab") == false);
}

void test_needs_two() {
    assert(is_subsequence("aa", "ab") == false);
}

void test_all_of_it() {
    assert(is_subsequence("abc", "abc") == true);
}

void test_empty_text() {
    assert(is_subsequence("a", "") == false);
}

void test_needs_a_later_copy() {
    assert(is_subsequence("ba", "aba") == true);
}

void test_both_empty() {
    assert(is_subsequence("", "") == true);
}

void test_longer_than_the_text() {
    assert(is_subsequence("abcd", "abc") == false);
}

void test_only_the_last_letter() {
    assert(is_subsequence("c", "abc") == true);
}

void test_exactly_enough_copies() {
    assert(is_subsequence("aaa", "abaca") == true);
}

void test_one_copy_too_few() {
    assert(is_subsequence("aaaa", "abaca") == false);
}

void test_only_the_last_one_is_missing() {
    assert(is_subsequence("abx", "aabb") == false);
}

void test_capitals_differ() {
    assert(is_subsequence("A", "abc") == false);
}

void test_random_1() {
    assert(is_subsequence("aab", "aab") == true);
}

void test_random_2() {
    assert(is_subsequence("bdcb", "bdcb") == true);
}

void test_random_3() {
    assert(is_subsequence("d", "dcacdcb") == true);
}

void test_random_4() {
    assert(is_subsequence("ddd", "dbdaadbad") == true);
}

void test_random_5() {
    assert(is_subsequence("d", "caccbcbdd") == true);
}

void test_random_6() {
    assert(is_subsequence("aa", "cdbabacb") == true);
}

void test_random_7() {
    assert(is_subsequence("b", "dab") == true);
}

void test_random_8() {
    assert(is_subsequence("bab", "bcbadbcac") == true);
}

void test_random_9() {
    assert(is_subsequence("ad", "cbdabda") == true);
}

void test_random_10() {
    assert(is_subsequence("ba", "bdbbcabba") == true);
}

void test_random_11() {
    assert(is_subsequence("ccadca", "cbcadcabd") == true);
}

void test_random_12() {
    assert(is_subsequence("bab", "ccabdbdcba") == false);
}

void test_random_13() {
    assert(is_subsequence("dd", "ddadbcb") == true);
}

void test_random_14() {
    assert(is_subsequence("aa", "aaa") == true);
}

void test_random_15() {
    assert(is_subsequence("ad", "cccc") == false);
}

void test_random_16() {
    assert(is_subsequence("cccc", "badbdda") == false);
}

void test_random_17() {
    assert(is_subsequence("bddb", "abcddcdcd") == false);
}

void test_random_18() {
    assert(is_subsequence("bb", "daadabad") == false);
}

void test_random_19() {
    assert(is_subsequence("ca", "bbabdcbdb") == false);
}

void test_random_20() {
    assert(is_subsequence("d", "bca") == false);
}

void test_random_21() {
    assert(is_subsequence("adbd", "baadbcac") == false);
}

void test_random_22() {
    assert(is_subsequence("aab", "dab") == false);
}

void test_random_23() {
    assert(is_subsequence("aad", "dbc") == false);
}

void test_random_24() {
    assert(is_subsequence("cbbd", "dccddab") == false);
}

void test_random_25() {
    assert(is_subsequence("da", "cbbab") == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_letter_missing, test_nothing_to_find,
                               test_wrong_order, test_needs_two, test_all_of_it, test_empty_text,
                               test_needs_a_later_copy, test_both_empty, test_longer_than_the_text,
                               test_only_the_last_letter, test_exactly_enough_copies,
                               test_one_copy_too_few, test_only_the_last_one_is_missing,
                               test_capitals_differ, test_random_1, test_random_2, test_random_3,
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
