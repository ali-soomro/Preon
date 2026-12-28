// Tests for word_pattern.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../word_pattern.cpp"
#include <cassert>

void test_example() {
    assert(follows("abba", "dog cat cat dog") == true);
}

void test_last_word_differs() {
    assert(follows("abba", "dog cat cat fish") == false);
}

void test_one_letter_for_two_words() {
    assert(follows("aaaa", "dog cat cat dog") == false);
}

void test_two_letters_for_one_word() {
    assert(follows("abba", "dog dog dog dog") == false);
}

void test_too_many_words() {
    assert(follows("aaa", "aa aa aa aa") == false);
}

void test_too_few_words() {
    assert(follows("ab", "dog") == false);
}

void test_one_word() {
    assert(follows("a", "a") == true);
}

void test_other_order() {
    assert(follows("abba", "dog cat dog cat") == false);
}

void test_letters_as_words() {
    assert(follows("ab", "b c") == true);
}

void test_all_different() {
    assert(follows("abc", "one two three") == true);
}

void test_all_equal() {
    assert(follows("aaa", "go go go") == true);
}

void test_the_letters_themselves_swapped() {
    assert(follows("abc", "b c a") == true);
}

void test_one_word_starts_like_the_other() {
    assert(follows("aba", "to too to") == true);
}

void test_one_word_missing_at_the_end() {
    assert(follows("abba", "dog cat cat") == false);
}

void test_one_word_too_many_at_the_end() {
    assert(follows("ab", "dog cat dog") == false);
}

void test_the_last_letter_is_new() {
    assert(follows("aab", "dog dog dog") == false);
}

void test_random_1() {
    assert(follows("babcb", "green yellow green moon green") == true);
}

void test_random_2() {
    assert(follows("bacba", "elephant moon a elephant moon") == true);
}

void test_random_3() {
    assert(follows("bcb", "morning blue blue") == false);
}

void test_random_4() {
    assert(follows("acccc", "an sun sun sun sun") == true);
}

void test_random_5() {
    assert(follows("aa", "day day") == true);
}

void test_random_6() {
    assert(follows("accab", "morning winter winter morning winter") == false);
}

void test_random_7() {
    assert(follows("ba", "a blue") == true);
}

void test_random_8() {
    assert(follows("cba", "tree a a") == false);
}

void test_random_9() {
    assert(follows("bbac", "day day a up") == true);
}

void test_random_10() {
    assert(follows("bcb", "yellow yellow yellow") == false);
}

void test_random_11() {
    assert(follows("aab", "tree tree an") == true);
}

void test_random_12() {
    assert(follows("bbbb", "a a a a") == true);
}

void test_random_13() {
    assert(follows("acacc", "an elephant elephant elephant elephant") == false);
}

void test_random_14() {
    assert(follows("bbbac", "up up up at at at") == false);
}

void test_random_15() {
    assert(follows("aaca", "yellow yellow apple yellow") == true);
}

void test_random_16() {
    assert(follows("caca", "tree at tree at") == true);
}

void test_random_17() {
    assert(follows("ab", "moon day") == true);
}

void test_random_18() {
    assert(follows("abbb", "elephant red red red") == true);
}

void test_random_19() {
    assert(follows("ab", "an tree") == true);
}

void test_random_20() {
    assert(follows("bcbbb", "apple winter at apple apple") == false);
}

void test_random_21() {
    assert(follows("abbcb", "sun up up up up") == false);
}

void test_random_22() {
    assert(follows("aaab", "by by by by") == false);
}

void test_random_23() {
    assert(follows("accca", "winter winter at at winter at") == false);
}

void test_random_24() {
    assert(follows("cbaab", "by an green a an") == false);
}

void test_random_25() {
    assert(follows("caccb", "green moon green at at") == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_last_word_differs, test_one_letter_for_two_words,
                               test_two_letters_for_one_word, test_too_many_words, test_too_few_words,
                               test_one_word, test_other_order, test_letters_as_words,
                               test_all_different, test_all_equal, test_the_letters_themselves_swapped,
                               test_one_word_starts_like_the_other, test_one_word_missing_at_the_end,
                               test_one_word_too_many_at_the_end, test_the_last_letter_is_new,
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
