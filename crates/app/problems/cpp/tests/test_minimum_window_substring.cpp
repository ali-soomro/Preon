// Tests for minimum_window_substring.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../minimum_window_substring.cpp"
#include <cassert>

void test_example() {
    assert(smallest_window("ADOBECODEBANC", "ABC") == "BANC");
}

void test_all_of_it() {
    assert(smallest_window("a", "a") == "a");
}

void test_not_enough() {
    assert(smallest_window("a", "aa") == "");
}

void test_twice() {
    assert(smallest_window("abcdba", "aab") == "abcdba");
}

void test_at_the_start() {
    assert(smallest_window("cabxxxxabyyc", "abc") == "cab");
}

void test_long_text() {
    string text = string(200'000, 'a') + "b" + string(200'000, 'c');
    assert(smallest_window(text, "abc") == "abc");
}

void test_at_the_end() {
    assert(smallest_window("aaaxxbaac", "abc") == "baac");
}

void test_one_letter_missing() {
    assert(smallest_window("abab", "abc") == "");
}

void test_capitals_differ() {
    assert(smallest_window("aAbB", "AB") == "AbB");
}

void test_order_doesnt_matter() {
    assert(smallest_window("xxcbaxx", "abc") == "cba");
}

void test_three_times() {
    assert(smallest_window("abaabaaab", "aaa") == "aaa");
}

void test_extra_letters_inside() {
    assert(smallest_window("axxbxa", "ba") == "bxa");
}

void test_random_1() {
    assert(smallest_window("BBBABAB", "BC") == "");
}

void test_random_2() {
    assert(smallest_window("ABBAB", "ABC") == "");
}

void test_random_3() {
    assert(smallest_window("CDABADCABDBCDA", "DCAA") == "ADCA");
}

void test_random_4() {
    assert(smallest_window("ACABACCBBAABAC", "DA") == "");
}

void test_random_5() {
    assert(smallest_window("DBCDAAABCD", "AB") == "AB");
}

void test_random_6() {
    assert(smallest_window("BCCCCAABBB", "ABAA") == "");
}

void test_random_7() {
    assert(smallest_window("BAAAAAABBBBAAA", "C") == "");
}

void test_random_8() {
    assert(smallest_window("BACDBACCABDAB", "AD") == "DA");
}

void test_random_9() {
    assert(smallest_window("CBDDAAC", "CB") == "CB");
}

void test_random_10() {
    assert(smallest_window("ABBBBB", "A") == "A");
}

void test_random_11() {
    assert(smallest_window("ACACDCDBDBDDC", "ADC") == "ACD");
}

void test_random_12() {
    assert(smallest_window("ABBADCCCB", "DAC") == "ADC");
}

void test_random_13() {
    assert(smallest_window("BBABACBACAB", "ABCB") == "BACB");
}

void test_random_14() {
    assert(smallest_window("CADBADDC", "AC") == "CA");
}

void test_random_15() {
    assert(smallest_window("DAACDDBDDCDC", "DCCC") == "CDDBDDCDC");
}

void test_random_16() {
    assert(smallest_window("BCDACADABCA", "CD") == "CD");
}

void test_random_17() {
    assert(smallest_window("CBCABC", "CBB") == "BCAB");
}

void test_random_18() {
    assert(smallest_window("DCBDBADBBB", "DBCA") == "CBDBA");
}

void test_random_19() {
    assert(smallest_window("BDBDCCA", "CDCD") == "DBDCC");
}

void test_random_20() {
    assert(smallest_window("DDDCBAC", "DBA") == "DCBA");
}

void test_random_21() {
    assert(smallest_window("BBBCAAABA", "AACA") == "CAAA");
}

void test_random_22() {
    assert(smallest_window("DBCA", "DC") == "DBC");
}

void test_random_23() {
    assert(smallest_window("AAADBADBCBB", "DDAA") == "ADBAD");
}

void test_random_24() {
    assert(smallest_window("BDBBA", "D") == "D");
}

void test_random_25() {
    assert(smallest_window("ACAAAACBBA", "CCAB") == "CAAAACB");
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_all_of_it, test_not_enough, test_twice,
                               test_at_the_start, test_at_the_end, test_one_letter_missing,
                               test_capitals_differ, test_order_doesnt_matter, test_three_times,
                               test_extra_letters_inside, test_random_1, test_random_2, test_random_3,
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
