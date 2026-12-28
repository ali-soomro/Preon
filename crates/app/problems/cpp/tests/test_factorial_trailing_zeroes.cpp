// Tests for factorial_trailing_zeroes.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../factorial_trailing_zeroes.cpp"
#include <cassert>

void test_example() {
    assert(trailing_zeros(5) == 1);
}

void test_none() {
    assert(trailing_zeros(3) == 0);
}

void test_nothing_to_multiply() {
    assert(trailing_zeros(0) == 0);
}

void test_twenty_five() {
    assert(trailing_zeros(25) == 6);
}

void test_thirty() {
    assert(trailing_zeros(30) == 7);
}

void test_a_hundred() {
    assert(trailing_zeros(100) == 24);
}

void test_very_big() {
    for (int i = 0; i < 40; i++) assert(trailing_zeros(2'000'000'000 + i % 5) == 499'999'997);
}

void test_just_before_the_first() {
    assert(trailing_zeros(4) == 0);
}

void test_one() {
    assert(trailing_zeros(1) == 0);
}

void test_ten() {
    assert(trailing_zeros(10) == 2);
}

void test_just_before_twenty_five() {
    assert(trailing_zeros(24) == 4);
}

void test_three_fives_at_once() {
    assert(trailing_zeros(125) == 31);
}

void test_four_fives_at_once() {
    assert(trailing_zeros(625) == 156);
}

void test_random_1() {
    assert(trailing_zeros(16) == 3);
}

void test_random_2() {
    assert(trailing_zeros(533) == 131);
}

void test_random_3() {
    assert(trailing_zeros(14) == 2);
}

void test_random_4() {
    assert(trailing_zeros(742) == 183);
}

void test_random_5() {
    assert(trailing_zeros(131) == 32);
}

void test_random_6() {
    assert(trailing_zeros(2812) == 700);
}

void test_random_7() {
    assert(trailing_zeros(95) == 22);
}

void test_random_8() {
    assert(trailing_zeros(304) == 74);
}

void test_random_9() {
    assert(trailing_zeros(6) == 1);
}

void test_random_10() {
    assert(trailing_zeros(101) == 24);
}

void test_random_11() {
    assert(trailing_zeros(2403) == 598);
}

void test_random_12() {
    assert(trailing_zeros(496) == 121);
}

void test_random_13() {
    assert(trailing_zeros(11) == 2);
}

void test_random_14() {
    assert(trailing_zeros(60) == 14);
}

void test_random_15() {
    assert(trailing_zeros(49) == 10);
}

void test_random_16() {
    assert(trailing_zeros(328) == 80);
}

void test_random_17() {
    assert(trailing_zeros(2871) == 714);
}

void test_random_18() {
    assert(trailing_zeros(2196) == 546);
}

void test_random_19() {
    assert(trailing_zeros(92) == 21);
}

void test_random_20() {
    assert(trailing_zeros(15) == 3);
}

void test_random_21() {
    assert(trailing_zeros(27) == 6);
}

void test_random_22() {
    assert(trailing_zeros(128) == 31);
}

void test_random_23() {
    assert(trailing_zeros(421) == 103);
}

void test_random_24() {
    assert(trailing_zeros(81) == 19);
}

void test_random_25() {
    assert(trailing_zeros(12) == 2);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_none, test_nothing_to_multiply, test_twenty_five,
                               test_thirty, test_a_hundred, test_just_before_the_first, test_one,
                               test_ten, test_just_before_twenty_five, test_three_fives_at_once,
                               test_four_fives_at_once, test_random_1, test_random_2, test_random_3,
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
