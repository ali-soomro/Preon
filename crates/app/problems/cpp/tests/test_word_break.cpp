// Tests for word_break.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../word_break.cpp"
#include <cassert>

namespace preon_test {

template <class T> T joined(T first, const T& second) {
    first.insert(first.end(), second.begin(), second.end());
    return first;
}

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    vector<string> words = {"apple", "pen"};
    assert(can_split("applepenapple", words) == true);
}

void test_two_words() {
    vector<string> words = {"leet", "code"};
    assert(can_split("leetcode", words) == true);
}

void test_something_left_over() {
    vector<string> words = {"cats", "dog", "sand", "and", "cat"};
    assert(can_split("catsandog", words) == false);
}

void test_longest_first_is_wrong() {
    vector<string> words = {"aaaa", "aaa"};
    assert(can_split("aaaaaa", words) == true);
}

void test_first_choice_is_wrong() {
    vector<string> words = {"a", "abc", "b", "cd"};
    assert(can_split("abcd", words) == true);
}

void test_not_quite() {
    vector<string> words = {"a"};
    assert(can_split("ab", words) == false);
}

void test_long_text() {
    vector<string> words = {"a", "aa", "aaa", "aaaa"};
    assert(can_split(preon_test::joined(preon_test::repeated(string("a"), 150), string("b")), words) == false);
}

void test_the_shortest_isnt_best() {
    vector<string> words = {"a", "abc", "d"};
    assert(can_split("abcd", words) == true);
}

void test_rest_doesnt_join_up() {
    vector<string> words = {"ab"};
    assert(can_split("aabb", words) == false);
}

void test_one_word() {
    vector<string> words = {"a"};
    assert(can_split("a", words) == true);
}

void test_word_is_longer_than_the_text() {
    vector<string> words = {"abc"};
    assert(can_split("ab", words) == false);
}

void test_only_the_start_fits() {
    vector<string> words = {"cat", "cats", "s"};
    assert(can_split("catsx", words) == false);
}

void test_only_the_end_fits() {
    vector<string> words = {"cat"};
    assert(can_split("xcat", words) == false);
}

void test_pieces_overlap() {
    vector<string> words = {"ab", "bc"};
    assert(can_split("abc", words) == false);
}

void test_the_first_text_with_a_shorter_word() {
    vector<string> words = {"leet", "cod"};
    assert(can_split("leetcode", words) == false);
}

void test_same_word_again_and_again() {
    vector<string> words = {"ab"};
    assert(can_split("abababab", words) == true);
}

void test_random_1() {
    vector<string> words = {"ba", "b"};
    assert(can_split("baba", words) == true);
}

void test_random_2() {
    vector<string> words = {"cb", "cbc"};
    assert(can_split("cbccbccbccbccb", words) == true);
}

void test_random_3() {
    vector<string> words = {"ab", "c", "bcb"};
    assert(can_split("ccabbcb", words) == true);
}

void test_random_4() {
    vector<string> words = {"bca", "ac"};
    assert(can_split("bcabcaac", words) == true);
}

void test_random_5() {
    vector<string> words = {"ca", "ac", "bbc", "c", "b"};
    assert(can_split("acacbca", words) == true);
}

void test_random_6() {
    vector<string> words = {"acc", "c"};
    assert(can_split("cccc", words) == true);
}

void test_random_7() {
    vector<string> words = {"aaa", "cb", "bb", "b", "cc"};
    assert(can_split("ccccaaa", words) == true);
}

void test_random_8() {
    vector<string> words = {"cca", "a", "cba", "aba", "abc"};
    assert(can_split("abcbbacbacca", words) == false);
}

void test_random_9() {
    vector<string> words = {"cbc", "ab", "b"};
    assert(can_split("bcbcbb", words) == true);
}

void test_random_10() {
    vector<string> words = {"abc", "c", "bab", "acc", "cc"};
    assert(can_split("babaccabccc", words) == true);
}

void test_random_11() {
    vector<string> words = {"c", "baa", "a", "cb"};
    assert(can_split("acc", words) == true);
}

void test_random_12() {
    vector<string> words = {"ba", "b", "abc", "a", "aac"};
    assert(can_split("aacaabcaacabc", words) == true);
}

void test_random_13() {
    vector<string> words = {"caa", "bc", "c", "aaa", "ba"};
    assert(can_split("bcbcbaa", words) == false);
}

void test_random_14() {
    vector<string> words = {"bba", "c", "bcb"};
    assert(can_split("bcbcbbabba", words) == true);
}

void test_random_15() {
    vector<string> words = {"aab", "b", "ca"};
    assert(can_split("aabaab", words) == true);
}

void test_random_16() {
    vector<string> words = {"bbb", "b", "bca"};
    assert(can_split("bbcbbcabca", words) == false);
}

void test_random_17() {
    vector<string> words = {"bbb", "a", "ccc", "aa"};
    assert(can_split("aacbbb", words) == false);
}

void test_random_18() {
    vector<string> words = {"aaa", "ab"};
    assert(can_split("aaacb", words) == false);
}

void test_random_19() {
    vector<string> words = {"bbb", "b"};
    assert(can_split("bbbcbbbb", words) == false);
}

void test_random_20() {
    vector<string> words = {"c", "bca"};
    assert(can_split("cacbcac", words) == false);
}

void test_random_21() {
    vector<string> words = {"cb", "bab", "b", "bba", "ac"};
    assert(can_split("bcbcbaab", words) == false);
}

void test_random_22() {
    vector<string> words = {"bac", "b"};
    assert(can_split("bbacbbbbc", words) == false);
}

void test_random_23() {
    vector<string> words = {"ca", "bbc", "c"};
    assert(can_split("bbccab", words) == false);
}

void test_random_24() {
    vector<string> words = {"ba", "a", "baa", "b", "cc"};
    assert(can_split("baaac", words) == false);
}

void test_random_25() {
    vector<string> words = {"ccc", "c", "bca"};
    assert(can_split("bc", words) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_two_words, test_something_left_over,
                               test_longest_first_is_wrong, test_first_choice_is_wrong, test_not_quite,
                               test_the_shortest_isnt_best, test_rest_doesnt_join_up, test_one_word,
                               test_word_is_longer_than_the_text, test_only_the_start_fits,
                               test_only_the_end_fits, test_pieces_overlap,
                               test_the_first_text_with_a_shorter_word, test_same_word_again_and_again,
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
