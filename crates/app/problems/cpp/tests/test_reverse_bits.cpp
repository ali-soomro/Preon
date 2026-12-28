// Tests for reverse_bits.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../reverse_bits.cpp"
#include <cassert>

void test_example() {
    assert(reverse_bits(43261596u) == 964176192u);
}

void test_nearly_all_ones() {
    assert(reverse_bits(4294967293u) == 3221225471u);
}

void test_zero() {
    assert(reverse_bits(0u) == 0u);
}

void test_one() {
    assert(reverse_bits(1u) == 2147483648u);
}

void test_only_the_first() {
    assert(reverse_bits(2147483648u) == 1u);
}

void test_all_ones() {
    assert(reverse_bits(4294967295u) == 4294967295u);
}

void test_two() {
    assert(reverse_bits(2u) == 1073741824u);
}

void test_first_half() {
    assert(reverse_bits(4294901760u) == 65535u);
}

void test_every_other_one() {
    assert(reverse_bits(2863311530u) == 1431655765u);
}

void test_same_in_both_directions() {
    assert(reverse_bits(2147483649u) == 2147483649u);
}

void test_one_byte() {
    assert(reverse_bits(255u) == 4278190080u);
}

void test_random_1() {
    assert(reverse_bits(663951626u) == 1352190436u);
}

void test_random_2() {
    assert(reverse_bits(4093184823u) == 3973095375u);
}

void test_random_3() {
    assert(reverse_bits(2059841597u) == 3154994014u);
}

void test_random_4() {
    assert(reverse_bits(2842785877u) == 2854129301u);
}

void test_random_5() {
    assert(reverse_bits(203676880u) == 188466224u);
}

void test_random_6() {
    assert(reverse_bits(48330u) == 1396506624u);
}

void test_random_7() {
    assert(reverse_bits(549078939u) == 3655490820u);
}

void test_random_8() {
    assert(reverse_bits(4u) == 536870912u);
}

void test_random_9() {
    assert(reverse_bits(931377109u) == 2885009900u);
}

void test_random_10() {
    assert(reverse_bits(863524558u) == 1936334540u);
}

void test_random_11() {
    assert(reverse_bits(1259309818u) == 1599205586u);
}

void test_random_12() {
    assert(reverse_bits(3608905280u) == 39966955u);
}

void test_random_13() {
    assert(reverse_bits(62313u) == 2530148352u);
}

void test_random_14() {
    assert(reverse_bits(50223u) == 4095934464u);
}

void test_random_15() {
    assert(reverse_bits(99u) == 3321888768u);
}

void test_random_16() {
    assert(reverse_bits(1687600338u) == 1262315814u);
}

void test_random_17() {
    assert(reverse_bits(11u) == 3489660928u);
}

void test_random_18() {
    assert(reverse_bits(91u) == 3657433088u);
}

void test_random_19() {
    assert(reverse_bits(1125769760u) == 71801026u);
}

void test_random_20() {
    assert(reverse_bits(216u) == 452984832u);
}

void test_random_21() {
    assert(reverse_bits(3277649619u) == 3413064387u);
}

void test_random_22() {
    assert(reverse_bits(12747u) == 3549167616u);
}

void test_random_23() {
    assert(reverse_bits(470505934u) == 1939525688u);
}

void test_random_24() {
    assert(reverse_bits(1665722234u) == 1592201926u);
}

void test_random_25() {
    assert(reverse_bits(713024488u) == 398982740u);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_nearly_all_ones, test_zero, test_one,
                               test_only_the_first, test_all_ones, test_two, test_first_half,
                               test_every_other_one, test_same_in_both_directions, test_one_byte,
                               test_random_1, test_random_2, test_random_3, test_random_4,
                               test_random_5, test_random_6, test_random_7, test_random_8,
                               test_random_9, test_random_10, test_random_11, test_random_12,
                               test_random_13, test_random_14, test_random_15, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
