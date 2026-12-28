// Tests for longest_palindromic_substring.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../longest_palindromic_substring.cpp"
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
    string found = longest_palindrome("babad");
    assert(found == "bab" || found == "aba");
}

void test_even_length() {
    assert(longest_palindrome("cbbd") == "bb");
}

void test_one_letter() {
    assert(longest_palindrome("a") == "a");
}

void test_all_of_it() {
    assert(longest_palindrome("racecar") == "racecar");
}

void test_in_the_middle() {
    assert(longest_palindrome("xyzabccbaq") == "abccba");
}

void test_long_text() {
    assert(longest_palindrome(preon_test::joined(preon_test::joined(preon_test::repeated(string("ab"), 400), string("c")), preon_test::repeated(string("ba"), 400))) == preon_test::joined(preon_test::joined(preon_test::repeated(string("ab"), 400), string("c")), preon_test::repeated(string("ba"), 400)));
}

void test_long_without_one() {
    assert((int)longest_palindrome(preon_test::repeated(string("abc"), 700)).size() == 1);
}

void test_not_just_there_backwards() {
    assert(longest_palindrome("aacabdkacaa") == "aca");
}

void test_at_the_start() {
    assert(longest_palindrome("aab") == "aa");
}

void test_two_equal_letters() {
    assert(longest_palindrome("zz") == "zz");
}

void test_all_equal() {
    assert(longest_palindrome("aaaaa") == "aaaaa");
}

void test_at_the_end() {
    assert(longest_palindrome("xyabba") == "abba");
}

void test_odd_beats_even() {
    assert(longest_palindrome("aabcbd") == "bcb");
}

void test_even_beats_odd() {
    assert(longest_palindrome("abacddc") == "cddc");
}

void test_capitals_differ() {
    assert(longest_palindrome("Abba") == "bb");
}

void test_random_1() {
    assert(longest_palindrome("bcdacaaca") == "acaaca");
}

void test_random_2() {
    assert(longest_palindrome("caabbbbb") == "bbbbb");
}

void test_random_3() {
    assert(longest_palindrome("bdbcaadaacbdad") == "dbcaadaacbd");
}

void test_random_4() {
    assert(longest_palindrome("cadaa") == "ada");
}

void test_random_5() {
    assert(longest_palindrome("adbacadacab") == "bacadacab");
}

void test_random_6() {
    assert(longest_palindrome("daacaaccd") == "aacaa");
}

void test_random_7() {
    assert(longest_palindrome("bcaabdbaacd") == "caabdbaac");
}

void test_random_8() {
    assert(longest_palindrome("bdbabbbbbbaabc") == "abbbbbba");
}

void test_random_9() {
    assert(longest_palindrome("acdcbbbbcdb") == "dcbbbbcd");
}

void test_random_10() {
    assert(longest_palindrome("bdba") == "bdb");
}

void test_random_11() {
    assert(longest_palindrome("bbdcb") == "bb");
}

void test_random_12() {
    assert(longest_palindrome("baaabdbaaac") == "aaabdbaaa");
}

void test_random_13() {
    assert(longest_palindrome("adcccaacccb") == "cccaaccc");
}

void test_random_14() {
    assert(longest_palindrome("abcadacd") == "cadac");
}

void test_random_15() {
    assert(longest_palindrome("bdbbbd") == "dbbbd");
}

void test_random_16() {
    assert(longest_palindrome("baabbaa") == "aabbaa");
}

void test_random_17() {
    assert(longest_palindrome("ddbaabb") == "baab");
}

void test_random_18() {
    assert(longest_palindrome("ddabcbbcbaa") == "abcbbcba");
}

void test_random_19() {
    assert(longest_palindrome("baabdcb") == "baab");
}

void test_random_20() {
    assert(longest_palindrome("dbcaaaaaaccc") == "caaaaaac");
}

void test_random_21() {
    assert(longest_palindrome("acdaccccccab") == "acccccca");
}

void test_random_22() {
    assert(longest_palindrome("bbbbbdbd") == "bbbbb");
}

void test_random_23() {
    assert(longest_palindrome("bbbba") == "bbbb");
}

void test_random_24() {
    assert(longest_palindrome("cccaaaacad") == "caaaac");
}

void test_random_25() {
    assert(longest_palindrome("baaaccdccaaadc") == "aaaccdccaaa");
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_even_length, test_one_letter, test_all_of_it, test_in_the_middle,
                               test_not_just_there_backwards, test_at_the_start, test_two_equal_letters,
                               test_all_equal, test_at_the_end, test_odd_beats_even,
                               test_even_beats_odd, test_capitals_differ, test_random_1, test_random_2,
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
