// Tests for substring_with_concatenation_of_all_words.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../substring_with_concatenation_of_all_words.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<string> words = {"foo", "bar"};
    assert(preon_test::sorted(find_all_words("barfoothefoobarman", words)) == vector<int>{0, 9});
}

void test_one_word_too_few() {
    vector<string> words = {"word", "good", "best", "word"};
    assert(preon_test::sorted(find_all_words("wordgoodgoodgoodbestword", words)) == vector<int>{});
}

void test_overlapping() {
    vector<string> words = {"bar", "foo", "the"};
    assert(preon_test::sorted(find_all_words("barfoofoobarthefoobarman", words)) == vector<int>{6, 9, 12});
}

void test_the_same_word_twice() {
    vector<string> words = {"ab", "ab"};
    assert(preon_test::sorted(find_all_words("ababab", words)) == vector<int>{0, 2});
}

void test_any_position() {
    vector<string> words = {"cd", "ab"};
    assert(preon_test::sorted(find_all_words("xabcd", words)) == vector<int>{1});
}

void test_one_letter_words() {
    vector<string> words = {"a", "a"};
    assert(preon_test::sorted(find_all_words("aaa", words)) == vector<int>{0, 1});
}

void test_text_too_short() {
    vector<string> words = {"ab", "cd"};
    assert(preon_test::sorted(find_all_words("ab", words)) == vector<int>{});
}

void test_long_text() {
    vector<string> words(20'000, "a");
    assert(preon_test::sorted(find_all_words(string(200'000, 'a'), words)) == preon_test::range(0, 180'001));
}

void test_after_a_repeated_word() {
    vector<string> words = {"a", "b", "c"};
    assert(preon_test::sorted(find_all_words("abac", words)) == vector<int>{1});
}

void test_only_one_word() {
    vector<string> words = {"abc"};
    assert(preon_test::sorted(find_all_words("abcabc", words)) == vector<int>{0, 3});
}

void test_all_of_the_text() {
    vector<string> words = {"ab", "cd"};
    assert(preon_test::sorted(find_all_words("cdab", words)) == vector<int>{0});
}

void test_three_equal_words() {
    vector<string> words = {"aa", "aa", "aa"};
    assert(preon_test::sorted(find_all_words("aaaaaaaa", words)) == vector<int>{0, 1, 2});
}

void test_a_letter_in_between() {
    vector<string> words = {"ab", "cd"};
    assert(preon_test::sorted(find_all_words("abxcd", words)) == vector<int>{});
}

void test_once_instead_of_twice() {
    vector<string> words = {"ab", "ab"};
    assert(preon_test::sorted(find_all_words("abcdab", words)) == vector<int>{});
}

void test_in_a_longer_text() {
    vector<string> words = {"fooo", "barr", "wing", "ding", "wing"};
    assert(preon_test::sorted(find_all_words("lingmindraboofooowingdingbarrwingmonkeypoundcake", words)) == vector<int>{13});
}

void test_random_1() {
    vector<string> words = {"ab", "bb", "aa"};
    assert(preon_test::sorted(find_all_words("aaabbbabaabb", words)) == vector<int>{0, 4, 6});
}

void test_random_2() {
    vector<string> words = {"b", "a", "b"};
    assert(preon_test::sorted(find_all_words("abbbacbbabbbaba", words)) == vector<int>{0, 2, 6, 7, 8, 10, 11});
}

void test_random_3() {
    vector<string> words = {"bab", "aba"};
    assert(preon_test::sorted(find_all_words("aaabababbababac", words)) == vector<int>{2, 8});
}

void test_random_4() {
    vector<string> words = {"aaa", "baa"};
    assert(preon_test::sorted(find_all_words("abaaaaaaaabaaccaaabaa", words)) == vector<int>{1, 7, 15});
}

void test_random_5() {
    vector<string> words = {"aba", "bba"};
    assert(preon_test::sorted(find_all_words("cbbaabaababbaabbbaabaa", words)) == vector<int>{1, 7, 15});
}

void test_random_6() {
    vector<string> words = {"a", "b"};
    assert(preon_test::sorted(find_all_words("cbaabaabba", words)) == vector<int>{1, 3, 4, 6, 8});
}

void test_random_7() {
    vector<string> words = {"b", "b", "b"};
    assert(preon_test::sorted(find_all_words("cbbbabbbb", words)) == vector<int>{1, 5, 6});
}

void test_random_8() {
    vector<string> words = {"a", "b"};
    assert(preon_test::sorted(find_all_words("baababaabaa", words)) == vector<int>{0, 2, 3, 4, 5, 7, 8});
}

void test_random_9() {
    vector<string> words = {"bb", "ba", "ba"};
    assert(preon_test::sorted(find_all_words("bbbabbbacbbababbabbbaba", words)) == vector<int>{2, 10, 15, 17});
}

void test_random_10() {
    vector<string> words = {"aa", "bb", "ab"};
    assert(preon_test::sorted(find_all_words("acaaabbb", words)) == vector<int>{2});
}

void test_random_11() {
    vector<string> words = {"abb", "bab", "aaa"};
    assert(preon_test::sorted(find_all_words("aaaabbbababbbabaaa", words)) == vector<int>{0, 9});
}

void test_random_12() {
    vector<string> words = {"ab", "aa"};
    assert(preon_test::sorted(find_all_words("ababaabbaaabaaabac", words)) == vector<int>{2, 8, 10, 12});
}

void test_random_13() {
    vector<string> words = {"abb", "bba"};
    assert(preon_test::sorted(find_all_words("cbabbbbacbbaabbaabbbbaac", words)) == vector<int>{2, 9, 13, 16});
}

void test_random_14() {
    vector<string> words = {"ab", "bb"};
    assert(preon_test::sorted(find_all_words("ccbbabc", words)) == vector<int>{2});
}

void test_random_15() {
    vector<string> words = {"aba", "aab", "bab"};
    assert(preon_test::sorted(find_all_words("bbababaaabab", words)) == vector<int>{1});
}

void test_random_16() {
    vector<string> words = {"b", "b", "b"};
    assert(preon_test::sorted(find_all_words("bbbcb", words)) == vector<int>{0});
}

void test_random_17() {
    vector<string> words = {"ab", "ab", "ab"};
    assert(preon_test::sorted(find_all_words("cabababababababbcabababab", words)) == vector<int>{1, 3, 5, 7, 9, 17, 19});
}

void test_random_18() {
    vector<string> words = {"a", "a"};
    assert(preon_test::sorted(find_all_words("cbaaaabaaba", words)) == vector<int>{2, 3, 4, 7});
}

void test_random_19() {
    vector<string> words = {"bb", "bb"};
    assert(preon_test::sorted(find_all_words("cbbbbbabbbbbbbbbc", words)) == vector<int>{1, 2, 7, 8, 9, 10, 11, 12});
}

void test_random_20() {
    vector<string> words = {"b", "a"};
    assert(preon_test::sorted(find_all_words("cbabbcab", words)) == vector<int>{1, 2, 6});
}

void test_random_21() {
    vector<string> words = {"a", "b"};
    assert(preon_test::sorted(find_all_words("bbbaab", words)) == vector<int>{2, 4});
}

void test_random_22() {
    vector<string> words = {"ba", "aa"};
    assert(preon_test::sorted(find_all_words("baaabaaabaaab", words)) == vector<int>{0, 2, 4, 6, 8});
}

void test_random_23() {
    vector<string> words = {"a", "a"};
    assert(preon_test::sorted(find_all_words("cbaa", words)) == vector<int>{2});
}

void test_random_24() {
    vector<string> words = {"a", "a", "a"};
    assert(preon_test::sorted(find_all_words("baaaaaaaaaaac", words)) == vector<int>{1, 2, 3, 4, 5, 6, 7, 8, 9});
}

void test_random_25() {
    vector<string> words = {"baa", "aab"};
    assert(preon_test::sorted(find_all_words("baaaab", words)) == vector<int>{0});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_word_too_few, test_overlapping,
                               test_the_same_word_twice, test_any_position, test_one_letter_words,
                               test_text_too_short, test_after_a_repeated_word, test_only_one_word,
                               test_all_of_the_text, test_three_equal_words, test_a_letter_in_between,
                               test_once_instead_of_twice, test_in_a_longer_text, test_random_1,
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
