// Tests for group_anagrams.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../group_anagrams.cpp"
#include <cassert>

namespace preon_test {

// Puts them in order, so that any order of yours is fine.
template <class T> T groups(T answer) {
    for (auto& group : answer) sort(group.begin(), group.end());
    sort(answer.begin(), answer.end());
    return answer;
}

}  // namespace preon_test

void test_example() {
    vector<string> words = {"eat", "tea", "tan", "ate", "nat", "bat"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ate", "eat", "tea"}, {"bat"}, {"nat", "tan"}});
}

void test_one_word() {
    vector<string> words = {"a"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}});
}

void test_empty_text() {
    vector<string> words = {""};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{""}});
}

void test_how_often_matters() {
    vector<string> words = {"aab", "abb", "baa"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aab", "baa"}, {"abb"}});
}

void test_the_same_word_twice() {
    vector<string> words = {"x", "y", "x"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"x", "x"}, {"y"}});
}

void test_nothing_together() {
    vector<string> words = {"ab", "abc", "c"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ab"}, {"abc"}, {"c"}});
}

void test_many_letters() {
    vector<string> words = {"bbbbbbbbbbbc", "bccccccccccc"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"bbbbbbbbbbbc"}, {"bccccccccccc"}});
}

void test_other_letters_with_the_same_sum() {
    vector<string> words = {"ad", "bc"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ad"}, {"bc"}});
}

void test_all_together() {
    vector<string> words = {"abc", "cab", "bca"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"abc", "bca", "cab"}});
}

void test_two_empty_texts() {
    vector<string> words = {"", "a", ""};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"", ""}, {"a"}});
}

void test_the_same_letters_but_more_of_one() {
    vector<string> words = {"ab", "aab", "ba"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aab"}, {"ab", "ba"}});
}

void test_the_same_length_isnt_enough() {
    vector<string> words = {"abc", "abd", "bad"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"abc"}, {"abd", "bad"}});
}

void test_two_groups_mixed_up() {
    vector<string> words = {"on", "ten", "no", "net"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"net", "ten"}, {"no", "on"}});
}

void test_last_letter_of_the_alphabet() {
    vector<string> words = {"az", "za", "zz"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"az", "za"}, {"zz"}});
}

void test_random_1() {
    vector<string> words = {"aab", "cc", "xz", "b", "z", "bc"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aab"}, {"b"}, {"bc"}, {"cc"}, {"xz"}, {"z"}});
}

void test_random_2() {
    vector<string> words = {"ba", "a", "cba", "zz", "cab", "z", "c", "c"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"ba"}, {"c", "c"}, {"cab", "cba"}, {"z"}, {"zz"}});
}

void test_random_3() {
    vector<string> words = {"bc", "a", "aa", "bcc", "cc", "b", "aac", "cc"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"aa"}, {"aac"}, {"b"}, {"bc"}, {"bcc"}, {"cc", "cc"}});
}

void test_random_4() {
    vector<string> words = {"a", "acc", "bc", "ca", "acc", "bbb", "y", "cac"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"acc", "acc", "cac"}, {"bbb"}, {"bc"}, {"ca"}, {"y"}});
}

void test_random_5() {
    vector<string> words = {"a", "aac", "bcc", "x", "ccb", "cac"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"aac"}, {"bcc", "ccb"}, {"cac"}, {"x"}});
}

void test_random_6() {
    vector<string> words = {"ab", "zz", "c", "baa"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ab"}, {"baa"}, {"c"}, {"zz"}});
}

void test_random_7() {
    vector<string> words = {"yx", "bb", "xx", "ac", "abb"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"abb"}, {"ac"}, {"bb"}, {"xx"}, {"yx"}});
}

void test_random_8() {
    vector<string> words = {"ccb", "c", "c", "xy", "aac", "xx"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aac"}, {"c", "c"}, {"ccb"}, {"xx"}, {"xy"}});
}

void test_random_9() {
    vector<string> words = {"ab", "xyz", "bcb", "abb", "aca", "yy", "b", "cca"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ab"}, {"abb"}, {"aca"}, {"b"}, {"bcb"}, {"cca"}, {"xyz"}, {"yy"}});
}

void test_random_10() {
    vector<string> words = {"bbc", "bb", "ab", "cc"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ab"}, {"bb"}, {"bbc"}, {"cc"}});
}

void test_random_11() {
    vector<string> words = {"a", "a", "y", "ba", "zyy", "cba", "xxx"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a", "a"}, {"ba"}, {"cba"}, {"xxx"}, {"y"}, {"zyy"}});
}

void test_random_12() {
    vector<string> words = {"ba", "y", "yxy"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ba"}, {"y"}, {"yxy"}});
}

void test_random_13() {
    vector<string> words = {"bbc", "cbb", "cac", "a", "yy"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"bbc", "cbb"}, {"cac"}, {"yy"}});
}

void test_random_14() {
    vector<string> words = {"ba", "ca", "bcb", "aaa", "bb", "b", "a", "c"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"aaa"}, {"b"}, {"ba"}, {"bb"}, {"bcb"}, {"c"}, {"ca"}});
}

void test_random_15() {
    vector<string> words = {"aa", "bb", "cb", "y", "ac", "c"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aa"}, {"ac"}, {"bb"}, {"c"}, {"cb"}, {"y"}});
}

void test_random_16() {
    vector<string> words = {"a", "a", "a", "ba", "bbb"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a", "a", "a"}, {"ba"}, {"bbb"}});
}

void test_random_17() {
    vector<string> words = {"bac", "cb", "yx"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"bac"}, {"cb"}, {"yx"}});
}

void test_random_18() {
    vector<string> words = {"bbc", "xz", "c", "aa", "aba", "ab", "y", "cbb"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aa"}, {"ab"}, {"aba"}, {"bbc", "cbb"}, {"c"}, {"xz"}, {"y"}});
}

void test_random_19() {
    vector<string> words = {"aa", "bc", "ba", "yxx", "abc", "yyx"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aa"}, {"abc"}, {"ba"}, {"bc"}, {"yxx"}, {"yyx"}});
}

void test_random_20() {
    vector<string> words = {"bac", "cc", "aca", "aca", "x", "ab", "aba"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"ab"}, {"aba"}, {"aca", "aca"}, {"bac"}, {"cc"}, {"x"}});
}

void test_random_21() {
    vector<string> words = {"acc", "bb", "zxx", "c", "b", "cbb", "a"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"acc"}, {"b"}, {"bb"}, {"c"}, {"cbb"}, {"zxx"}});
}

void test_random_22() {
    vector<string> words = {"aaa", "aa", "zy"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aa"}, {"aaa"}, {"zy"}});
}

void test_random_23() {
    vector<string> words = {"cab", "bb", "bc", "ac", "a"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"a"}, {"ac"}, {"bb"}, {"bc"}, {"cab"}});
}

void test_random_24() {
    vector<string> words = {"bca", "bb", "cbc", "aba", "abc", "bac", "bb"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aba"}, {"abc", "bac", "bca"}, {"bb", "bb"}, {"cbc"}});
}

void test_random_25() {
    vector<string> words = {"c", "b", "aaa", "bc"};
    assert(preon_test::groups(group_anagrams(words)) == vector<vector<string>>{{"aaa"}, {"b"}, {"bc"}, {"c"}});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_word, test_empty_text, test_how_often_matters,
                               test_the_same_word_twice, test_nothing_together, test_many_letters,
                               test_other_letters_with_the_same_sum, test_all_together,
                               test_two_empty_texts, test_the_same_letters_but_more_of_one,
                               test_the_same_length_isnt_enough, test_two_groups_mixed_up,
                               test_last_letter_of_the_alphabet, test_random_1, test_random_2,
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
