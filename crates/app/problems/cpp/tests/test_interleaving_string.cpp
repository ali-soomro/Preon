// Tests for interleaving_string.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../interleaving_string.cpp"
#include <cassert>

void test_example() {
    assert(is_woven("aabcc", "dbbca", "aadbbcbcac") == true);
}

void test_not_possible() {
    assert(is_woven("aabcc", "dbbca", "aadbbbaccc") == false);
}

void test_all_empty() {
    assert(is_woven("", "", "") == true);
}

void test_letters_missing() {
    assert(is_woven("a", "b", "a") == false);
}

void test_one_is_empty() {
    assert(is_woven("", "abc", "abc") == true);
}

void test_wrong_order() {
    assert(is_woven("ab", "cd", "bacd") == false);
}

void test_the_first_that_fits_isnt_best() {
    assert(is_woven("aab", "aac", "aacaab") == true);
}

void test_long_texts() {
    assert(is_woven("aaaaaaaaaaaaaaaaaaaaaaaaab", "aaaaaaaaaaaaaaaaaaaaaaaaac", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabd") == false);
}

void test_no_letter_counts_twice() {
    assert(is_woven("ab", "ab", "abba") == false);
}

void test_text_is_too_long() {
    assert(is_woven("a", "b", "abc") == false);
}

void test_one_after_the_other() {
    assert(is_woven("ab", "cd", "cdab") == true);
}

void test_taking_turns() {
    assert(is_woven("ace", "bdf", "abcdef") == true);
}

void test_second_is_empty() {
    assert(is_woven("abc", "", "acb") == false);
}

void test_other_letters() {
    assert(is_woven("ab", "cd", "abce") == false);
}

void test_nothing_from_something() {
    assert(is_woven("a", "", "") == false);
}

void test_random_1() {
    assert(is_woven("ba", "cccb", "ccbacb") == true);
}

void test_random_2() {
    assert(is_woven("ababa", "bbaba", "bababababa") == true);
}

void test_random_3() {
    assert(is_woven("abab", "bbba", "ababbbba") == true);
}

void test_random_4() {
    assert(is_woven("cabbc", "bbca", "bcabbbcca") == true);
}

void test_random_5() {
    assert(is_woven("bbbaa", "baaab", "bbbaabaaab") == true);
}

void test_random_6() {
    assert(is_woven("cab", "bbbab", "cbbababb") == true);
}

void test_random_7() {
    assert(is_woven("bb", "abaa", "aabbab") == false);
}

void test_random_8() {
    assert(is_woven("aa", "bbab", "bbabaa") == true);
}

void test_random_9() {
    assert(is_woven("a", "b", "ab") == true);
}

void test_random_10() {
    assert(is_woven("cc", "aca", "accac") == true);
}

void test_random_11() {
    assert(is_woven("aaa", "aca", "aaaaca") == true);
}

void test_random_12() {
    assert(is_woven("baca", "ccc", "baccacc") == true);
}

void test_random_13() {
    assert(is_woven("bbb", "a", "abbb") == true);
}

void test_random_14() {
    assert(is_woven("accba", "bcbc", "cbbcaccba") == false);
}

void test_random_15() {
    assert(is_woven("a", "b", "ba") == true);
}

void test_random_16() {
    assert(is_woven("abab", "bb", "abbbba") == false);
}

void test_random_17() {
    assert(is_woven("aac", "b", "baca") == false);
}

void test_random_18() {
    assert(is_woven("cbbba", "aa", "abcbaba") == false);
}

void test_random_19() {
    assert(is_woven("acbcb", "abbb", "bcabbcbab") == false);
}

void test_random_20() {
    assert(is_woven("abbbb", "b", "bbbabb") == false);
}

void test_random_21() {
    assert(is_woven("bac", "abb", "babcab") == false);
}

void test_random_22() {
    assert(is_woven("aca", "cabb", "aaccabb") == false);
}

void test_random_23() {
    assert(is_woven("bbabb", "aaab", "bbaabbbaa") == false);
}

void test_random_24() {
    assert(is_woven("aa", "bbab", "abbbaa") == false);
}

void test_random_25() {
    assert(is_woven("b", "cabab", "cbbbaa") == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_possible, test_all_empty, test_letters_missing,
                               test_one_is_empty, test_wrong_order, test_the_first_that_fits_isnt_best,
                               test_long_texts, test_no_letter_counts_twice, test_text_is_too_long,
                               test_one_after_the_other, test_taking_turns, test_second_is_empty,
                               test_other_letters, test_nothing_from_something, test_random_1,
                               test_random_2, test_random_3, test_random_4, test_random_5,
                               test_random_6, test_random_7, test_random_8, test_random_9,
                               test_random_10, test_random_11, test_random_12, test_random_13,
                               test_random_14, test_random_15, test_random_16, test_random_17,
                               test_random_18, test_random_19, test_random_20, test_random_21,
                               test_random_22, test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
