// Tests for powx_n.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../powx_n.cpp"
#include <cassert>

void test_example() {
    assert(power(2.0, 10) == 1024.0);
}

void test_negative_power() {
    assert(power(2.0, -2) == 0.25);
}

void test_fraction() {
    double found = power(2.1, 3);
    assert(9.26099 < found && found < 9.26101);
}

void test_to_the_power_of_zero() {
    assert(power(5.0, 0) == 1.0);
}

void test_negative_number() {
    assert(power(-2.0, 3) == -8.0);
}

void test_both_negative() {
    assert(power(-2.0, -3) == -0.125);
}

void test_odd_power() {
    assert(power(3.0, 7) == 2187.0);
}

void test_billions() {
    for (int i = 0; i < 20; i++) {
        assert(power(1, 2'000'000'001 + i) == 1);
        assert(power(-1, 2'000'000'001 + i) == (i % 2 ? 1 : -1));
    }
}

void test_zero() {
    assert(power(0.0, 5) == 0.0);
}

void test_to_the_power_of_one() {
    assert(power(-7.0, 1) == -7.0);
}

void test_to_the_power_of_minus_one() {
    assert(power(4.0, -1) == 0.25);
}

void test_negative_number_even_power() {
    assert(power(-3.0, 4) == 81.0);
}

void test_half() {
    assert(power(0.5, 3) == 0.125);
}

void test_minus_one_to_nothing() {
    assert(power(-1.0, 0) == 1.0);
}

void test_smallest_possible_power() {
    assert(power(1.0, INT_MIN) == 1.0);
    assert(power(-1.0, INT_MIN) == 1.0);
}

void test_random_1() {
    assert(power(7.0, 1) == 7.0);
}

void test_random_2() {
    assert(power(10.0, 5) == 100000.0);
}

void test_random_3() {
    assert(power(-3.0, 6) == 729.0);
}

void test_random_4() {
    assert(power(4.0, -8) == 1.52587890625e-05);
}

void test_random_5() {
    assert(power(4.0, -7) == 6.103515625e-05);
}

void test_random_6() {
    assert(power(3.0, 8) == 6561.0);
}

void test_random_7() {
    assert(power(-0.5, -5) == -32.0);
}

void test_random_8() {
    assert(power(0.5, -6) == 64.0);
}

void test_random_9() {
    assert(power(1.5, 4) == 5.0625);
}

void test_random_10() {
    assert(power(1.5, 6) == 11.390625);
}

void test_random_11() {
    assert(power(0.5, 4) == 0.0625);
}

void test_random_12() {
    assert(power(7.0, 9) == 40353607.0);
}

void test_random_13() {
    assert(power(-0.5, -1) == -2.0);
}

void test_random_14() {
    assert(power(7.0, 4) == 2401.0);
}

void test_random_15() {
    assert(power(1.0, -8) == 1.0);
}

void test_random_16() {
    assert(power(3.0, 1) == 3.0);
}

void test_random_17() {
    assert(power(3.0, 6) == 729.0);
}

void test_random_18() {
    assert(power(5.0, 7) == 78125.0);
}

void test_random_19() {
    assert(power(5.0, 2) == 25.0);
}

void test_random_20() {
    assert(power(2.0, -3) == 0.125);
}

void test_random_21() {
    assert(power(2.0, 1) == 2.0);
}

void test_random_22() {
    assert(power(0.5, -3) == 8.0);
}

void test_random_23() {
    assert(power(-2.0, -6) == 0.015625);
}

void test_random_24() {
    assert(power(2.0, 2) == 4.0);
}

void test_random_25() {
    assert(power(-3.0, 3) == -27.0);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_negative_power, test_to_the_power_of_zero,
                               test_negative_number, test_both_negative, test_odd_power, test_zero,
                               test_to_the_power_of_one, test_to_the_power_of_minus_one,
                               test_negative_number_even_power, test_half, test_minus_one_to_nothing,
                               test_smallest_possible_power, test_random_1, test_random_2,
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
