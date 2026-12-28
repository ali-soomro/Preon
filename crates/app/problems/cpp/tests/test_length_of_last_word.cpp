// Tests for length_of_last_word.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../length_of_last_word.cpp"
#include <cassert>

void test_example() {
    assert(last_word_length("Hello World") == 5);
}

void test_spaces_at_the_end() {
    assert(last_word_length("   fly me   to   the moon  ") == 4);
}

void test_several_words() {
    assert(last_word_length("luffy is still joyboy") == 6);
}

void test_one_letter() {
    assert(last_word_length("a") == 1);
}

void test_one_letter_and_a_space() {
    assert(last_word_length("a ") == 1);
}

void test_space_first() {
    assert(last_word_length("  word") == 4);
}

void test_shorter_than_the_first() {
    assert(last_word_length("another day") == 3);
}

void test_many_spaces_at_the_end() {
    assert(last_word_length("one three     ") == 5);
}

void test_space_and_one_letter() {
    assert(last_word_length(" a") == 1);
}

void test_one_long_word() {
    assert(last_word_length("incomprehensibilities") == 21);
}

void test_spaces_on_both_sides() {
    assert(last_word_length("   word   ") == 4);
}

void test_capitals() {
    assert(last_word_length("the END") == 3);
}

void test_one_letter_words() {
    assert(last_word_length("a b c") == 1);
}

void test_random_1() {
    assert(last_word_length("moon  elephant  morning") == 7);
}

void test_random_2() {
    assert(last_word_length(" by  river") == 5);
}

void test_random_3() {
    assert(last_word_length("day sun  elephant") == 8);
}

void test_random_4() {
    assert(last_word_length("at   ") == 2);
}

void test_random_5() {
    assert(last_word_length("morning by red   green   ") == 5);
}

void test_random_6() {
    assert(last_word_length("  day") == 3);
}

void test_random_7() {
    assert(last_word_length(" green river  blue elephant ") == 8);
}

void test_random_8() {
    assert(last_word_length(" red ") == 3);
}

void test_random_9() {
    assert(last_word_length("a by a   ") == 1);
}

void test_random_10() {
    assert(last_word_length("morning   ") == 7);
}

void test_random_11() {
    assert(last_word_length(" an  by   sun winter ") == 6);
}

void test_random_12() {
    assert(last_word_length("  sun") == 3);
}

void test_random_13() {
    assert(last_word_length("  an  river   morning ") == 7);
}

void test_random_14() {
    assert(last_word_length("  tree   yellow   green") == 5);
}

void test_random_15() {
    assert(last_word_length("  winter   sun a   ") == 1);
}

void test_random_16() {
    assert(last_word_length("  at   an ") == 2);
}

void test_random_17() {
    assert(last_word_length("up  apple") == 5);
}

void test_random_18() {
    assert(last_word_length(" apple") == 5);
}

void test_random_19() {
    assert(last_word_length("  morning   ") == 7);
}

void test_random_20() {
    assert(last_word_length("  a tree blue") == 4);
}

void test_random_21() {
    assert(last_word_length(" winter") == 6);
}

void test_random_22() {
    assert(last_word_length("blue river morning  moon") == 4);
}

void test_random_23() {
    assert(last_word_length("  at") == 2);
}

void test_random_24() {
    assert(last_word_length("  yellow   ") == 6);
}

void test_random_25() {
    assert(last_word_length("  day  elephant  moon   elephant") == 8);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_spaces_at_the_end, test_several_words,
                               test_one_letter, test_one_letter_and_a_space, test_space_first,
                               test_shorter_than_the_first, test_many_spaces_at_the_end,
                               test_space_and_one_letter, test_one_long_word, test_spaces_on_both_sides,
                               test_capitals, test_one_letter_words, test_random_1, test_random_2,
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
