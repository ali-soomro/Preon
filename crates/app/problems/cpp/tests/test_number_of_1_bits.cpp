// Tests for number_of_1_bits.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../number_of_1_bits.cpp"
#include <cassert>

void test_example() {
    assert(count_ones(11) == 3);
}

void test_only_one() {
    assert(count_ones(128) == 1);
}

void test_many() {
    assert(count_ones(2147483645) == 30);
}

void test_zero() {
    assert(count_ones(0) == 0);
}

void test_all_ones() {
    assert(count_ones(1099511627775LL) == 40);
}

void test_two() {
    assert(count_ones(2) == 1);
}

void test_one() {
    assert(count_ones(1) == 1);
}

void test_three() {
    assert(count_ones(3) == 2);
}

void test_every_other_one() {
    assert(count_ones(1431655765) == 16);
}

void test_just_after_a_power_of_two() {
    assert(count_ones(1025) == 2);
}

void test_far_up() {
    assert(count_ones(1125899906842624LL) == 1);
}

void test_random_1() {
    assert(count_ones(1217939274) == 12);
}

void test_random_2() {
    assert(count_ones(38459) == 9);
}

void test_random_3() {
    assert(count_ones(299820604453LL) == 20);
}

void test_random_4() {
    assert(count_ones(14780) == 9);
}

void test_random_5() {
    assert(count_ones(559886766625019432LL) == 26);
}

void test_random_6() {
    assert(count_ones(5) == 2);
}

void test_random_7() {
    assert(count_ones(1892133372) == 18);
}

void test_random_8() {
    assert(count_ones(133) == 3);
}

void test_random_9() {
    assert(count_ones(9) == 2);
}

void test_random_10() {
    assert(count_ones(27568) == 8);
}

void test_random_11() {
    assert(count_ones(468186237791LL) == 18);
}

void test_random_12() {
    assert(count_ones(983814309422LL) == 21);
}

void test_random_13() {
    assert(count_ones(148) == 3);
}

void test_random_14() {
    assert(count_ones(118496796068287579LL) == 28);
}

void test_random_15() {
    assert(count_ones(943352111596448334LL) == 34);
}

void test_random_16() {
    assert(count_ones(1054953516629LL) == 18);
}

void test_random_17() {
    assert(count_ones(452263419751LL) == 18);
}

void test_random_18() {
    assert(count_ones(191191334624LL) == 18);
}

void test_random_19() {
    assert(count_ones(622482433003LL) == 21);
}

void test_random_20() {
    assert(count_ones(7) == 3);
}

void test_random_21() {
    assert(count_ones(177) == 4);
}

void test_random_22() {
    assert(count_ones(8) == 1);
}

void test_random_23() {
    assert(count_ones(6357002395217945LL) == 26);
}

void test_random_24() {
    assert(count_ones(237) == 6);
}

void test_random_25() {
    assert(count_ones(52622) == 9);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_only_one, test_many, test_zero, test_all_ones,
                               test_two, test_one, test_three, test_every_other_one,
                               test_just_after_a_power_of_two, test_far_up, test_random_1,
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
