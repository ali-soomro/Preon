// Tests for roman_to_integer.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../roman_to_integer.cpp"
#include <cassert>

void test_example() {
    assert(from_roman("MCMXCIV") == 1994);
}

void test_adding_only() {
    assert(from_roman("LVIII") == 58);
}

void test_three() {
    assert(from_roman("III") == 3);
}

void test_four() {
    assert(from_roman("IV") == 4);
}

void test_forty_nine() {
    assert(from_roman("XLIX") == 49);
}

void test_one_letter() {
    assert(from_roman("D") == 500);
}

void test_the_biggest() {
    assert(from_roman("MMMCMXCIX") == 3999);
}

void test_four_hundred() {
    assert(from_roman("CDXLIV") == 444);
}

void test_nine() {
    assert(from_roman("IX") == 9);
}

void test_forty() {
    assert(from_roman("XL") == 40);
}

void test_ninety_nine() {
    assert(from_roman("XCIX") == 99);
}

void test_nine_hundred() {
    assert(from_roman("CM") == 900);
}

void test_every_letter_once() {
    assert(from_roman("MDCLXVI") == 1666);
}

void test_taken_away_at_the_end() {
    assert(from_roman("MMXXIV") == 2024);
}

void test_random_1() {
    assert(from_roman("CMXXXIV") == 934);
}

void test_random_2() {
    assert(from_roman("MDCCXI") == 1711);
}

void test_random_3() {
    assert(from_roman("MMDCXXV") == 2625);
}

void test_random_4() {
    assert(from_roman("MXX") == 1020);
}

void test_random_5() {
    assert(from_roman("MMDLXXX") == 2580);
}

void test_random_6() {
    assert(from_roman("DCCLI") == 751);
}

void test_random_7() {
    assert(from_roman("DCCLXXXVIII") == 788);
}

void test_random_8() {
    assert(from_roman("MMDCXLI") == 2641);
}

void test_random_9() {
    assert(from_roman("MCCCXX") == 1320);
}

void test_random_10() {
    assert(from_roman("DCXXXVIII") == 638);
}

void test_random_11() {
    assert(from_roman("MMMCCLXVI") == 3266);
}

void test_random_12() {
    assert(from_roman("MMDCCCXVIII") == 2818);
}

void test_random_13() {
    assert(from_roman("MMMCLXXX") == 3180);
}

void test_random_14() {
    assert(from_roman("CMLXII") == 962);
}

void test_random_15() {
    assert(from_roman("MMCDXXII") == 2422);
}

void test_random_16() {
    assert(from_roman("MCMXXXVIII") == 1938);
}

void test_random_17() {
    assert(from_roman("MMMCCXCV") == 3295);
}

void test_random_18() {
    assert(from_roman("MMDCCCXXXVII") == 2837);
}

void test_random_19() {
    assert(from_roman("MMMDCCXVI") == 3716);
}

void test_random_20() {
    assert(from_roman("DLXI") == 561);
}

void test_random_21() {
    assert(from_roman("XCVIII") == 98);
}

void test_random_22() {
    assert(from_roman("MMDCCCLXXXV") == 2885);
}

void test_random_23() {
    assert(from_roman("MMMXLIII") == 3043);
}

void test_random_24() {
    assert(from_roman("MMMDXXII") == 3522);
}

void test_random_25() {
    assert(from_roman("DCCXXXIX") == 739);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_adding_only, test_three, test_four, test_forty_nine,
                               test_one_letter, test_the_biggest, test_four_hundred, test_nine,
                               test_forty, test_ninety_nine, test_nine_hundred, test_every_letter_once,
                               test_taken_away_at_the_end, test_random_1, test_random_2, test_random_3,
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
