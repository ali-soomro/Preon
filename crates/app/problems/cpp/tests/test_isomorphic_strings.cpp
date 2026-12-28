// Tests for isomorphic_strings.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../isomorphic_strings.cpp"
#include <cassert>

void test_example() {
    assert(same_shape("egg", "add") == true);
}

void test_one_becomes_two() {
    assert(same_shape("foo", "bar") == false);
}

void test_longer() {
    assert(same_shape("paper", "title") == true);
}

void test_two_become_one() {
    assert(same_shape("badc", "baba") == false);
}

void test_two_become_one_short() {
    assert(same_shape("ab", "aa") == false);
}

void test_unchanged() {
    assert(same_shape("a", "a") == true);
}

void test_swapped() {
    assert(same_shape("ab", "ba") == true);
}

void test_other_places() {
    assert(same_shape("aab", "abb") == false);
}

void test_one_letter_changes() {
    assert(same_shape("a", "b") == true);
}

void test_all_equal() {
    assert(same_shape("aaa", "zzz") == true);
}

void test_in_a_circle() {
    assert(same_shape("abc", "bca") == true);
}

void test_one_becomes_two_at_the_end() {
    assert(same_shape("abca", "xyzz") == false);
}

void test_two_become_one_at_the_end() {
    assert(same_shape("abcd", "xyzx") == false);
}

void test_digits_and_letters() {
    assert(same_shape("a1a2", "2b2a") == true);
}

void test_the_same_letters_in_other_places() {
    assert(same_shape("abab", "abba") == false);
}

void test_random_1() {
    assert(same_shape("dccdb", "dxxdc") == true);
}

void test_random_2() {
    assert(same_shape("bbda", "bbxa") == true);
}

void test_random_3() {
    assert(same_shape("cbaabcb", "ydccddd") == false);
}

void test_random_4() {
    assert(same_shape("baa", "dxx") == true);
}

void test_random_5() {
    assert(same_shape("aaa", "xxx") == true);
}

void test_random_6() {
    assert(same_shape("cdaabdc", "xyaadyx") == true);
}

void test_random_7() {
    assert(same_shape("cacc", "zaza") == false);
}

void test_random_8() {
    assert(same_shape("bddc", "xccy") == true);
}

void test_random_9() {
    assert(same_shape("bbdabb", "bbbabb") == false);
}

void test_random_10() {
    assert(same_shape("dacb", "xdcd") == false);
}

void test_random_11() {
    assert(same_shape("bcbd", "ybyx") == true);
}

void test_random_12() {
    assert(same_shape("bdbd", "dxdx") == true);
}

void test_random_13() {
    assert(same_shape("caadcd", "ayyaba") == false);
}

void test_random_14() {
    assert(same_shape("adddaab", "ydddyyd") == false);
}

void test_random_15() {
    assert(same_shape("adbcdc", "dyxaya") == true);
}

void test_random_16() {
    assert(same_shape("bad", "cbd") == true);
}

void test_random_17() {
    assert(same_shape("acb", "acc") == false);
}

void test_random_18() {
    assert(same_shape("bbbacdb", "dddbzdd") == false);
}

void test_random_19() {
    assert(same_shape("ddad", "cddc") == false);
}

void test_random_20() {
    assert(same_shape("bbddd", "xxddd") == true);
}

void test_random_21() {
    assert(same_shape("dbddab", "bzbbxz") == true);
}

void test_random_22() {
    assert(same_shape("abbdc", "dxxca") == true);
}

void test_random_23() {
    assert(same_shape("adaab", "xxxxa") == false);
}

void test_random_24() {
    assert(same_shape("ddad", "cxxc") == false);
}

void test_random_25() {
    assert(same_shape("dcdca", "azyzy") == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_becomes_two, test_longer, test_two_become_one,
                               test_two_become_one_short, test_unchanged, test_swapped,
                               test_other_places, test_one_letter_changes, test_all_equal,
                               test_in_a_circle, test_one_becomes_two_at_the_end,
                               test_two_become_one_at_the_end, test_digits_and_letters,
                               test_the_same_letters_in_other_places, test_random_1, test_random_2,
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
