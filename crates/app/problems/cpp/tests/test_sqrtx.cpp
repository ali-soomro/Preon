// Tests for sqrtx.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../sqrtx.cpp"
#include <cassert>

void test_example() {
    assert(whole_root(8) == 2);
}

void test_exact() {
    assert(whole_root(4) == 2);
}

void test_zero() {
    assert(whole_root(0) == 0);
}

void test_one() {
    assert(whole_root(1) == 1);
}

void test_just_below() {
    assert(whole_root(2147395599) == 46339);
}

void test_just_there() {
    assert(whole_root(2147395600) == 46340);
}

void test_very_big() {
    for (int i = 0; i < 50; i++) assert(whole_root(999'999'999'999'999'999 - i) == 999'999'999);
}

void test_two() {
    assert(whole_root(2) == 1);
}

void test_three() {
    assert(whole_root(3) == 1);
}

void test_nine() {
    assert(whole_root(9) == 3);
}

void test_just_below_sixteen() {
    assert(whole_root(15) == 3);
}

void test_just_above_nine() {
    assert(whole_root(10) == 3);
}

void test_root_is_just_too_big_for_an_int() {
    assert(whole_root(4611686018427387904LL) == 2147483648LL);
}

void test_just_below_that() {
    assert(whole_root(4611686018427387903LL) == 2147483647);
}

void test_biggest_int() {
    assert(whole_root(2147483647) == 46340);
}

void test_random_1() {
    assert(whole_root(25) == 5);
}

void test_random_2() {
    assert(whole_root(50) == 7);
}

void test_random_3() {
    assert(whole_root(9316689529LL) == 96523);
}

void test_random_4() {
    assert(whole_root(212916891755583LL) == 14591671);
}

void test_random_5() {
    assert(whole_root(288) == 16);
}

void test_random_6() {
    assert(whole_root(410423) == 640);
}

void test_random_7() {
    assert(whole_root(712597238570943505LL) == 844154748);
}

void test_random_8() {
    assert(whole_root(737774244) == 27162);
}

void test_random_9() {
    assert(whole_root(83) == 9);
}

void test_random_10() {
    assert(whole_root(65) == 8);
}

void test_random_11() {
    assert(whole_root(913674386380364568LL) == 955863162);
}

void test_random_12() {
    assert(whole_root(6617009024LL) == 81344);
}

void test_random_13() {
    assert(whole_root(198866405) == 14102);
}

void test_random_14() {
    assert(whole_root(1848) == 42);
}

void test_random_15() {
    assert(whole_root(576) == 24);
}

void test_random_16() {
    assert(whole_root(483) == 21);
}

void test_random_17() {
    assert(whole_root(228052083) == 15101);
}

void test_random_18() {
    assert(whole_root(1465358400) == 38280);
}

void test_random_19() {
    assert(whole_root(7397) == 86);
}

void test_random_20() {
    assert(whole_root(864900) == 930);
}

void test_random_21() {
    assert(whole_root(305606083777883001LL) == 552816501);
}

void test_random_22() {
    assert(whole_root(6586458649LL) == 81157);
}

void test_random_23() {
    assert(whole_root(19888096035075921LL) == 141025161);
}

void test_random_24() {
    assert(whole_root(786959670426660676LL) == 887107474);
}

void test_random_25() {
    assert(whole_root(1614352041) == 40179);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_exact, test_zero, test_one, test_just_below,
                               test_just_there, test_two, test_three, test_nine,
                               test_just_below_sixteen, test_just_above_nine,
                               test_root_is_just_too_big_for_an_int, test_just_below_that,
                               test_biggest_int, test_random_1, test_random_2, test_random_3,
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
