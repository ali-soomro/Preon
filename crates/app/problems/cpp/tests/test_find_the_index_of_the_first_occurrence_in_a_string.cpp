// Tests for find_the_index_of_the_first_occurrence_in_a_string.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../find_the_index_of_the_first_occurrence_in_a_string.cpp"
#include <cassert>

void test_example() {
    assert(find_text("sadbutsad", "sad") == 0);
}

void test_not_there() {
    assert(find_text("leetcode", "leeto") == -1);
}

void test_at_the_end() {
    assert(find_text("hello", "lo") == 3);
}

void test_nearly_there_before() {
    assert(find_text("mississippi", "issip") == 4);
}

void test_starts_again_inside() {
    assert(find_text("aaab", "aab") == 1);
}

void test_too_long() {
    assert(find_text("a", "aaa") == -1);
}

void test_all_of_it() {
    assert(find_text("abc", "abc") == 0);
}

void test_nearly_there_twice() {
    assert(find_text("aabaab", "aaab") == -1);
}

void test_first_of_several() {
    assert(find_text("xabxab", "ab") == 1);
}

void test_overlapping() {
    assert(find_text("aaaa", "aa") == 0);
}

void test_one_letter_at_the_end() {
    assert(find_text("abc", "c") == 2);
}

void test_one_letter_not_there() {
    assert(find_text("abc", "d") == -1);
}

void test_starts_again_after_four() {
    assert(find_text("abababc", "ababc") == 2);
}

void test_starts_again_after_five() {
    assert(find_text("abcabcabd", "abcabd") == 3);
}

void test_only_the_start_is_there() {
    assert(find_text("hello", "low") == -1);
}

void test_capitals_differ() {
    assert(find_text("Hello", "h") == -1);
}

void test_random_1() {
    assert(find_text("bababababaaa", "ab") == 1);
}

void test_random_2() {
    assert(find_text("bacacaabaab", "bab") == -1);
}

void test_random_3() {
    assert(find_text("bbabab", "baa") == -1);
}

void test_random_4() {
    assert(find_text("aabababbaaa", "baa") == 7);
}

void test_random_5() {
    assert(find_text("ccabbc", "bbaa") == -1);
}

void test_random_6() {
    assert(find_text("caaaca", "a") == 1);
}

void test_random_7() {
    assert(find_text("bbab", "bbaa") == -1);
}

void test_random_8() {
    assert(find_text("aabbb", "aa") == 0);
}

void test_random_9() {
    assert(find_text("bbbaabbaab", "ba") == 2);
}

void test_random_10() {
    assert(find_text("baaabbbbabba", "aaa") == 1);
}

void test_random_11() {
    assert(find_text("bbbbbbabbb", "a") == 6);
}

void test_random_12() {
    assert(find_text("aababbabaa", "abb") == 3);
}

void test_random_13() {
    assert(find_text("cabaab", "bbb") == -1);
}

void test_random_14() {
    assert(find_text("bbaaabbb", "aaa") == 2);
}

void test_random_15() {
    assert(find_text("bccababb", "b") == 0);
}

void test_random_16() {
    assert(find_text("bbaabbba", "b") == 0);
}

void test_random_17() {
    assert(find_text("babbbabab", "ba") == 0);
}

void test_random_18() {
    assert(find_text("aabbcabbab", "abb") == 1);
}

void test_random_19() {
    assert(find_text("bbbbaaababba", "aa") == 4);
}

void test_random_20() {
    assert(find_text("aabbaababbbb", "b") == 2);
}

void test_random_21() {
    assert(find_text("bcabcb", "a") == 2);
}

void test_random_22() {
    assert(find_text("abbaaa", "b") == 1);
}

void test_random_23() {
    assert(find_text("bbaaabba", "abb") == 4);
}

void test_random_24() {
    assert(find_text("aabbabb", "bb") == 2);
}

void test_random_25() {
    assert(find_text("abbbbabb", "ab") == 0);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_there, test_at_the_end, test_nearly_there_before,
                               test_starts_again_inside, test_too_long, test_all_of_it,
                               test_nearly_there_twice, test_first_of_several, test_overlapping,
                               test_one_letter_at_the_end, test_one_letter_not_there,
                               test_starts_again_after_four, test_starts_again_after_five,
                               test_only_the_start_is_there, test_capitals_differ, test_random_1,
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
