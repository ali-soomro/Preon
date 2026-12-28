// Tests for ransom_note.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../ransom_note.cpp"
#include <cassert>

void test_example() {
    assert(can_write("aa", "aab") == true);
}

void test_not_enough() {
    assert(can_write("aa", "ab") == false);
}

void test_missing_letter() {
    assert(can_write("a", "b") == false);
}

void test_exactly_enough() {
    assert(can_write("abc", "cba") == true);
}

void test_longer_note() {
    assert(can_write("aaa", "a") == false);
}

void test_second_letter_is_missing() {
    assert(can_write("ab", "a") == false);
}

void test_others_in_between() {
    assert(can_write("ac", "abc") == true);
}

void test_one_letter() {
    assert(can_write("a", "a") == true);
}

void test_magazine_is_shorter() {
    assert(can_write("abcd", "abc") == false);
}

void test_last_letter_runs_out() {
    assert(can_write("abca", "abcb") == false);
}

void test_order_doesnt_matter() {
    assert(can_write("cab", "xbyazc") == true);
}

void test_random_1() {
    assert(can_write("aaa", "acda") == false);
}

void test_random_2() {
    assert(can_write("abb", "dbbcbdaca") == true);
}

void test_random_3() {
    assert(can_write("cca", "babdadc") == false);
}

void test_random_4() {
    assert(can_write("caba", "bacbcdcb") == false);
}

void test_random_5() {
    assert(can_write("ccc", "bbd") == false);
}

void test_random_6() {
    assert(can_write("bc", "cbcddadc") == true);
}

void test_random_7() {
    assert(can_write("cbccb", "bbbacabc") == false);
}

void test_random_8() {
    assert(can_write("bbaa", "bcdc") == false);
}

void test_random_9() {
    assert(can_write("ccaac", "cacbacaac") == true);
}

void test_random_10() {
    assert(can_write("ccc", "aca") == false);
}

void test_random_11() {
    assert(can_write("babb", "adabdc") == false);
}

void test_random_12() {
    assert(can_write("baab", "cbacd") == false);
}

void test_random_13() {
    assert(can_write("b", "bbcbb") == true);
}

void test_random_14() {
    assert(can_write("cbc", "baaaabbc") == false);
}

void test_random_15() {
    assert(can_write("c", "addacdda") == true);
}

void test_random_16() {
    assert(can_write("babcc", "dadd") == false);
}

void test_random_17() {
    assert(can_write("bcaaa", "cddbdac") == false);
}

void test_random_18() {
    assert(can_write("ccccc", "dbaad") == false);
}

void test_random_19() {
    assert(can_write("bc", "dbabcccd") == true);
}

void test_random_20() {
    assert(can_write("aac", "bacbadac") == true);
}

void test_random_21() {
    assert(can_write("ac", "aaadbcdbb") == true);
}

void test_random_22() {
    assert(can_write("ca", "abcbc") == true);
}

void test_random_23() {
    assert(can_write("acbc", "ccdcdab") == true);
}

void test_random_24() {
    assert(can_write("bcac", "abbbaacca") == true);
}

void test_random_25() {
    assert(can_write("b", "aaaba") == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_enough, test_missing_letter, test_exactly_enough,
                               test_longer_note, test_second_letter_is_missing, test_others_in_between,
                               test_one_letter, test_magazine_is_shorter, test_last_letter_runs_out,
                               test_order_doesnt_matter, test_random_1, test_random_2, test_random_3,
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
