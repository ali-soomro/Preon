// Tests for longest_common_prefix.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../longest_common_prefix.cpp"
#include <cassert>

void test_example() {
    vector<string> words = {"flower", "flow", "flight"};
    assert(common_prefix(words) == "fl");
}

void test_nothing_shared() {
    vector<string> words = {"dog", "racecar", "car"};
    assert(common_prefix(words) == "");
}

void test_one_word() {
    vector<string> words = {"alone"};
    assert(common_prefix(words) == "alone");
}

void test_first_is_shortest() {
    vector<string> words = {"a", "ab"};
    assert(common_prefix(words) == "a");
}

void test_second_is_shortest() {
    vector<string> words = {"interview", "inter", "internet"};
    assert(common_prefix(words) == "inter");
}

void test_an_empty_word() {
    vector<string> words = {"", "b"};
    assert(common_prefix(words) == "");
}

void test_only_the_start_counts() {
    vector<string> words = {"cir", "car"};
    assert(common_prefix(words) == "c");
}

void test_last_one_differs() {
    vector<string> words = {"same", "same", "some"};
    assert(common_prefix(words) == "s");
}

void test_the_middle_one_differs() {
    vector<string> words = {"ab", "x", "abc"};
    assert(common_prefix(words) == "");
}

void test_the_middle_length_differs() {
    vector<string> words = {"abc", "a", "bb"};
    assert(common_prefix(words) == "");
}

void test_all_equal() {
    vector<string> words = {"same", "same", "same"};
    assert(common_prefix(words) == "same");
}

void test_growing() {
    vector<string> words = {"ab", "abc", "abcd"};
    assert(common_prefix(words) == "ab");
}

void test_shrinking() {
    vector<string> words = {"abcd", "abc", "ab"};
    assert(common_prefix(words) == "ab");
}

void test_an_empty_word_at_the_end() {
    vector<string> words = {"abc", "abd", ""};
    assert(common_prefix(words) == "");
}

void test_capitals_differ() {
    vector<string> words = {"Hello", "hello"};
    assert(common_prefix(words) == "");
}

void test_only_the_end_is_shared() {
    vector<string> words = {"xab", "yab"};
    assert(common_prefix(words) == "");
}

void test_random_1() {
    vector<string> words = {"baaaab", "baabb", "baac", "baa"};
    assert(common_prefix(words) == "baa");
}

void test_random_2() {
    vector<string> words = {"accaaa", "acccb", "accc"};
    assert(common_prefix(words) == "acc");
}

void test_random_3() {
    vector<string> words = {"ca", "cbb", "ca", "c"};
    assert(common_prefix(words) == "c");
}

void test_random_4() {
    vector<string> words = {"cc", "cbb", "cac"};
    assert(common_prefix(words) == "c");
}

void test_random_5() {
    vector<string> words = {"acaaca", "acaac"};
    assert(common_prefix(words) == "acaac");
}

void test_random_6() {
    vector<string> words = {"b", "c", "bab", "b"};
    assert(common_prefix(words) == "");
}

void test_random_7() {
    vector<string> words = {"caabbca", "caabca", "caabcbb"};
    assert(common_prefix(words) == "caab");
}

void test_random_8() {
    vector<string> words = {"abca", "a", "aa"};
    assert(common_prefix(words) == "a");
}

void test_random_9() {
    vector<string> words = {"cbc", "cbbbc", "cbcbc", "cbab", "cbbc"};
    assert(common_prefix(words) == "cb");
}

void test_random_10() {
    vector<string> words = {"bbcabc", "bbcac"};
    assert(common_prefix(words) == "bbca");
}

void test_random_11() {
    vector<string> words = {"caac", "caaaa", "caabbc", "caaaba", "caa"};
    assert(common_prefix(words) == "caa");
}

void test_random_12() {
    vector<string> words = {"a", "aabc", "accc", "a", "aa"};
    assert(common_prefix(words) == "a");
}

void test_random_13() {
    vector<string> words = {"aacaaa", "aacaccb"};
    assert(common_prefix(words) == "aaca");
}

void test_random_14() {
    vector<string> words = {"aa", "aca", "a", "aac", "aaaa"};
    assert(common_prefix(words) == "a");
}

void test_random_15() {
    vector<string> words = {"cbbb", "cb", "cca"};
    assert(common_prefix(words) == "c");
}

void test_random_16() {
    vector<string> words = {"bbab", "bbab", "bbabab"};
    assert(common_prefix(words) == "bbab");
}

void test_random_17() {
    vector<string> words = {"abaabab", "abaaccc", "abaabb", "abaacca"};
    assert(common_prefix(words) == "abaa");
}

void test_random_18() {
    vector<string> words = {"a", "ab"};
    assert(common_prefix(words) == "a");
}

void test_random_19() {
    vector<string> words = {"bcac", "b"};
    assert(common_prefix(words) == "b");
}

void test_random_20() {
    vector<string> words = {"a", "abca", "a"};
    assert(common_prefix(words) == "a");
}

void test_random_21() {
    vector<string> words = {"ccbbbba", "ccbbb", "ccbb", "ccbbbc"};
    assert(common_prefix(words) == "ccbb");
}

void test_random_22() {
    vector<string> words = {"bcb", "bcab", "bccaa"};
    assert(common_prefix(words) == "bc");
}

void test_random_23() {
    vector<string> words = {"cb", "cbbb", "cbabc", "cbca"};
    assert(common_prefix(words) == "cb");
}

void test_random_24() {
    vector<string> words = {"babac", "baba", "babac"};
    assert(common_prefix(words) == "baba");
}

void test_random_25() {
    vector<string> words = {"ba", "acb", "", "a", "c"};
    assert(common_prefix(words) == "");
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_nothing_shared, test_one_word, test_first_is_shortest,
                               test_second_is_shortest, test_an_empty_word, test_only_the_start_counts,
                               test_last_one_differs, test_the_middle_one_differs,
                               test_the_middle_length_differs, test_all_equal, test_growing,
                               test_shrinking, test_an_empty_word_at_the_end, test_capitals_differ,
                               test_only_the_end_is_shared, test_random_1, test_random_2, test_random_3,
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
