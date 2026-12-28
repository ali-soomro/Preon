// Tests for valid_anagram.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../valid_anagram.cpp"
#include <cassert>

namespace preon_test {

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    assert(is_anagram("anagram", "nagaram") == true);
}

void test_other_letters() {
    assert(is_anagram("rat", "car") == false);
}

void test_different_counts() {
    assert(is_anagram("aacc", "ccac") == false);
}

void test_different_lengths() {
    assert(is_anagram("ab", "a") == false);
}

void test_same_text() {
    assert(is_anagram("x", "x") == true);
}

void test_long_text() {
    string first = preon_test::repeated(string("ab"), 1'000'000);
    string second = string(1'000'000, 'b') + string(1'000'000, 'a');
    assert(is_anagram(first, second) == true);
}

void test_one_letter_more() {
    assert(is_anagram("a", "ab") == false);
}

void test_other_letters_with_the_same_sum() {
    assert(is_anagram("ad", "bc") == false);
}

void test_reversed() {
    assert(is_anagram("abcde", "edcba") == true);
}

void test_one_letter_changed() {
    assert(is_anagram("aab", "abb") == false);
}

void test_second_is_shorter() {
    assert(is_anagram("aab", "ab") == false);
}

void test_random_1() {
    assert(is_anagram("ccbcaac", "cccbcaa") == true);
}

void test_random_2() {
    assert(is_anagram("caabca", "acbcaa") == true);
}

void test_random_3() {
    assert(is_anagram("cabcbb", "bcdbba") == false);
}

void test_random_4() {
    assert(is_anagram("c", "c") == true);
}

void test_random_5() {
    assert(is_anagram("abbab", "babab") == true);
}

void test_random_6() {
    assert(is_anagram("babc", "acba") == false);
}

void test_random_7() {
    assert(is_anagram("aa", "ac") == false);
}

void test_random_8() {
    assert(is_anagram("bcaaa", "cabba") == false);
}

void test_random_9() {
    assert(is_anagram("cbbbccc", "bcbcbcc") == true);
}

void test_random_10() {
    assert(is_anagram("cccaa", "aacac") == false);
}

void test_random_11() {
    assert(is_anagram("ccc", "ccc") == true);
}

void test_random_12() {
    assert(is_anagram("aac", "caa") == true);
}

void test_random_13() {
    assert(is_anagram("bb", "ab") == false);
}

void test_random_14() {
    assert(is_anagram("ba", "ba") == true);
}

void test_random_15() {
    assert(is_anagram("b", "a") == false);
}

void test_random_16() {
    assert(is_anagram("cabba", "aacbb") == true);
}

void test_random_17() {
    assert(is_anagram("cacabb", "ababcc") == true);
}

void test_random_18() {
    assert(is_anagram("bab", "acb") == false);
}

void test_random_19() {
    assert(is_anagram("bacaccb", "bbaccca") == true);
}

void test_random_20() {
    assert(is_anagram("cacbbb", "cbacbb") == true);
}

void test_random_21() {
    assert(is_anagram("aa", "aa") == true);
}

void test_random_22() {
    assert(is_anagram("bb", "bd") == false);
}

void test_random_23() {
    assert(is_anagram("babcbb", "abbabb") == false);
}

void test_random_24() {
    assert(is_anagram("acac", "cacb") == false);
}

void test_random_25() {
    assert(is_anagram("aacbaac", "aaaaccd") == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_other_letters, test_different_counts,
                               test_different_lengths, test_same_text, test_one_letter_more,
                               test_other_letters_with_the_same_sum, test_reversed,
                               test_one_letter_changed, test_second_is_shorter, test_random_1,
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
