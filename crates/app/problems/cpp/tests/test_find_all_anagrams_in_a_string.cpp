// Tests for find_all_anagrams_in_a_string.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../find_all_anagrams_in_a_string.cpp"
#include <cassert>

namespace preon_test {

// range(2, 5) is {2, 3, 4}.
vector<int> range(int start, int end, int step = 1) {
    vector<int> items;
    for (int i = start; step > 0 ? i < end : i > end; i += step) items.push_back(i);
    return items;
}

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    assert(find_anagrams("cbaebabacd", "abc") == vector<int>{0, 6});
}

void test_overlapping() {
    assert(find_anagrams("abab", "ab") == vector<int>{0, 1, 2});
}

void test_none() {
    assert(find_anagrams("hello", "xyz") == vector<int>{});
}

void test_word_is_longer() {
    assert(find_anagrams("a", "ab") == vector<int>{});
}

void test_repeated_letter() {
    assert(find_anagrams("baa", "aa") == vector<int>{1});
}

void test_long_text() {
    string text = preon_test::repeated(string("ab"), 200'000), word = preon_test::repeated(string("ab"), 100'000);
    assert(find_anagrams(text, word) == preon_test::range(0, 200'001));
}

void test_how_often_matters() {
    assert(find_anagrams("accbb", "bbc") == vector<int>{2});
}

void test_same_length() {
    assert(find_anagrams("ba", "ab") == vector<int>{0});
}

void test_one_letter() {
    assert(find_anagrams("abca", "a") == vector<int>{0, 3});
}

void test_all_equal() {
    assert(find_anagrams("aaaa", "aa") == vector<int>{0, 1, 2});
}

void test_only_at_the_end() {
    assert(find_anagrams("xxxabc", "cab") == vector<int>{3});
}

void test_one_letter_too_many() {
    assert(find_anagrams("aabc", "abcc") == vector<int>{});
}

void test_broken_by_another_letter() {
    assert(find_anagrams("abxba", "ab") == vector<int>{0, 3});
}

void test_random_1() {
    assert(find_anagrams("bbbbaaa", "ab") == vector<int>{3});
}

void test_random_2() {
    assert(find_anagrams("cbacaaabbaaaa", "bac") == vector<int>{0, 1});
}

void test_random_3() {
    assert(find_anagrams("ccbcbcbc", "ab") == vector<int>{});
}

void test_random_4() {
    assert(find_anagrams("bcabbbaaaacab", "a") == vector<int>{2, 6, 7, 8, 9, 11});
}

void test_random_5() {
    assert(find_anagrams("bbabab", "ba") == vector<int>{1, 2, 3, 4});
}

void test_random_6() {
    assert(find_anagrams("babbbb", "b") == vector<int>{0, 2, 3, 4, 5});
}

void test_random_7() {
    assert(find_anagrams("aabaaccaca", "aa") == vector<int>{0, 3});
}

void test_random_8() {
    assert(find_anagrams("aabaccbccbbbbb", "aab") == vector<int>{0, 1});
}

void test_random_9() {
    assert(find_anagrams("bbbaaba", "bac") == vector<int>{});
}

void test_random_10() {
    assert(find_anagrams("abbaabbaba", "b") == vector<int>{1, 2, 5, 6, 8});
}

void test_random_11() {
    assert(find_anagrams("acbca", "aca") == vector<int>{});
}

void test_random_12() {
    assert(find_anagrams("cbaa", "ab") == vector<int>{1});
}

void test_random_13() {
    assert(find_anagrams("bbaaacba", "bc") == vector<int>{5});
}

void test_random_14() {
    assert(find_anagrams("ccbaaabaccaaca", "b") == vector<int>{2, 6});
}

void test_random_15() {
    assert(find_anagrams("ccbbababcacaa", "cb") == vector<int>{1, 7});
}

void test_random_16() {
    assert(find_anagrams("aaabbba", "cc") == vector<int>{});
}

void test_random_17() {
    assert(find_anagrams("abcb", "bcb") == vector<int>{1});
}

void test_random_18() {
    assert(find_anagrams("bbaccbbc", "b") == vector<int>{0, 1, 5, 6});
}

void test_random_19() {
    assert(find_anagrams("abbbbb", "ab") == vector<int>{0});
}

void test_random_20() {
    assert(find_anagrams("aabaa", "b") == vector<int>{2});
}

void test_random_21() {
    assert(find_anagrams("bababacb", "a") == vector<int>{1, 3, 5});
}

void test_random_22() {
    assert(find_anagrams("cccbabaabccaa", "bac") == vector<int>{2, 7});
}

void test_random_23() {
    assert(find_anagrams("aaabb", "abc") == vector<int>{});
}

void test_random_24() {
    assert(find_anagrams("aabaccaac", "cac") == vector<int>{3, 4});
}

void test_random_25() {
    assert(find_anagrams("bbbaaba", "ba") == vector<int>{2, 4, 5});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_overlapping, test_none, test_word_is_longer,
                               test_repeated_letter, test_how_often_matters, test_same_length,
                               test_one_letter, test_all_equal, test_only_at_the_end,
                               test_one_letter_too_many, test_broken_by_another_letter, test_random_1,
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
