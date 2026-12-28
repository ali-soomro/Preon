// Tests for valid_palindrome.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../valid_palindrome.cpp"
#include <cassert>

void test_example() {
    assert(is_palindrome("A man, a plan, a canal: Panama") == true);
}

void test_not_one() {
    assert(is_palindrome("race a car") == false);
}

void test_nothing_counts() {
    assert(is_palindrome(" ,.") == true);
}

void test_digits_count() {
    assert(is_palindrome("0P") == false);
}

void test_one_letter() {
    assert(is_palindrome("a") == true);
}

void test_even_length() {
    assert(is_palindrome("No on!") == true);
}

void test_underscore_doesnt_count() {
    assert(is_palindrome("ab_a") == true);
}

void test_only_the_middle_differs() {
    assert(is_palindrome("abcxba") == false);
}

void test_one_symbol() {
    assert(is_palindrome("!") == true);
}

void test_two_letters() {
    assert(is_palindrome("ab") == false);
}

void test_symbols_on_one_side() {
    assert(is_palindrome("aba...") == true);
}

void test_digits() {
    assert(is_palindrome("12:21") == true);
}

void test_random_1() {
    assert(is_palindrome("11a ,c, A11") == true);
}

void test_random_2() {
    assert(is_palindrome("aacAA") == true);
}

void test_random_3() {
    assert(is_palindrome("1b ,x, B1") == true);
}

void test_random_4() {
    assert(is_palindrome("y   ,,   A") == false);
}

void test_random_5() {
    assert(is_palindrome("AbA,11,aBa") == true);
}

void test_random_6() {
    assert(is_palindrome("B1AaBcbAa1b") == true);
}

void test_random_7() {
    assert(is_palindrome(" , B c b , ") == true);
}

void test_random_8() {
    assert(is_palindrome(" baBcxAB ") == false);
}

void test_random_9() {
    assert(is_palindrome(",2A,b11B,aA,") == false);
}

void test_random_10() {
    assert(is_palindrome("  Aca  ") == true);
}

void test_random_11() {
    assert(is_palindrome(" aA ") == true);
}

void test_random_12() {
    assert(is_palindrome("BbBcbBb") == true);
}

void test_random_13() {
    assert(is_palindrome(",11y") == false);
}

void test_random_14() {
    assert(is_palindrome(",,b abBy B,,") == false);
}

void test_random_15() {
    assert(is_palindrome("AacAa") == true);
}

void test_random_16() {
    assert(is_palindrome(",aacAA,") == true);
}

void test_random_17() {
    assert(is_palindrome(" B bbcBB b ") == true);
}

void test_random_18() {
    assert(is_palindrome("a1,1BBcbb1,1A") == true);
}

void test_random_19() {
    assert(is_palindrome("yca") == false);
}

void test_random_20() {
    assert(is_palindrome("1BBcby1") == false);
}

void test_random_21() {
    assert(is_palindrome("Bx  Bb") == false);
}

void test_random_22() {
    assert(is_palindrome("Ab11c112a") == false);
}

void test_random_23() {
    assert(is_palindrome("2111") == false);
}

void test_random_24() {
    assert(is_palindrome("1,y c A,1") == false);
}

void test_random_25() {
    assert(is_palindrome(",b ay B,") == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_not_one, test_nothing_counts, test_digits_count,
                               test_one_letter, test_even_length, test_underscore_doesnt_count,
                               test_only_the_middle_differs, test_one_symbol, test_two_letters,
                               test_symbols_on_one_side, test_digits, test_random_1, test_random_2,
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
