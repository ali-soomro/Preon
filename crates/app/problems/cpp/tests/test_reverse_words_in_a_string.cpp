// Tests for reverse_words_in_a_string.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../reverse_words_in_a_string.cpp"
#include <cassert>

void test_example() {
    assert(reverse_words("the sky is blue") == "blue is sky the");
}

void test_spaces_around() {
    assert(reverse_words("  hello world  ") == "world hello");
}

void test_spaces_between() {
    assert(reverse_words("a good   example") == "example good a");
}

void test_one_word() {
    assert(reverse_words("word") == "word");
}

void test_one_word_with_spaces() {
    assert(reverse_words("  word ") == "word");
}

void test_capitals_and_digits() {
    assert(reverse_words("Room 42 B") == "B 42 Room");
}

void test_many_spaces() {
    assert(reverse_words("a         b") == "b a");
}

void test_two_words() {
    assert(reverse_words("first second") == "second first");
}

void test_the_same_word_twice() {
    assert(reverse_words("no yes no no") == "no no yes no");
}

void test_commas_stay_with_their_word() {
    assert(reverse_words("yes, no") == "no yes,");
}

void test_one_letter_words() {
    assert(reverse_words("a b c") == "c b a");
}

void test_spaces_only_at_the_end() {
    assert(reverse_words("up down   ") == "down up");
}

void test_spaces_only_at_the_start() {
    assert(reverse_words("   up down") == "down up");
}

void test_random_1() {
    assert(reverse_words(" by   at   ") == "at by");
}

void test_random_2() {
    assert(reverse_words("  green sun   red   a   ") == "a red sun green");
}

void test_random_3() {
    assert(reverse_words(" green elephant   a winter river") == "river winter a elephant green");
}

void test_random_4() {
    assert(reverse_words("winter blue elephant a river") == "river a elephant blue winter");
}

void test_random_5() {
    assert(reverse_words(" an   moon ") == "moon an");
}

void test_random_6() {
    assert(reverse_words("  red apple  at a") == "a at apple red");
}

void test_random_7() {
    assert(reverse_words("an  winter   sun") == "sun winter an");
}

void test_random_8() {
    assert(reverse_words(" an moon  red   a  by ") == "by a red moon an");
}

void test_random_9() {
    assert(reverse_words("  apple at a yellow   ") == "yellow a at apple");
}

void test_random_10() {
    assert(reverse_words("  elephant   red ") == "red elephant");
}

void test_random_11() {
    assert(reverse_words("an apple") == "apple an");
}

void test_random_12() {
    assert(reverse_words("by  up moon green  an ") == "an green moon up by");
}

void test_random_13() {
    assert(reverse_words("  at day ") == "day at");
}

void test_random_14() {
    assert(reverse_words(" river yellow at  green ") == "green at yellow river");
}

void test_random_15() {
    assert(reverse_words("  winter blue   morning up ") == "up morning blue winter");
}

void test_random_16() {
    assert(reverse_words(" up  tree red red yellow   ") == "yellow red red tree up");
}

void test_random_17() {
    assert(reverse_words(" river   river an   at  a   ") == "a at an river river");
}

void test_random_18() {
    assert(reverse_words("  green   at tree") == "tree at green");
}

void test_random_19() {
    assert(reverse_words(" river  winter  by red   by   ") == "by red by winter river");
}

void test_random_20() {
    assert(reverse_words("  winter  tree an") == "an tree winter");
}

void test_random_21() {
    assert(reverse_words("  red  green elephant") == "elephant green red");
}

void test_random_22() {
    assert(reverse_words("winter winter ") == "winter winter");
}

void test_random_23() {
    assert(reverse_words("river day up ") == "up day river");
}

void test_random_24() {
    assert(reverse_words("morning blue") == "blue morning");
}

void test_random_25() {
    assert(reverse_words(" tree an  red") == "red an tree");
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_spaces_around, test_spaces_between, test_one_word,
                               test_one_word_with_spaces, test_capitals_and_digits, test_many_spaces,
                               test_two_words, test_the_same_word_twice,
                               test_commas_stay_with_their_word, test_one_letter_words,
                               test_spaces_only_at_the_end, test_spaces_only_at_the_start,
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
