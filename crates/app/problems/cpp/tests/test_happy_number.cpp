// Tests for happy_number.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../happy_number.cpp"
#include <cassert>

void test_example() {
    assert(is_happy(19) == true);
}

void test_in_circles() {
    assert(is_happy(2) == false);
}

void test_already_one() {
    assert(is_happy(1) == true);
}

void test_seven() {
    assert(is_happy(7) == true);
}

void test_four() {
    assert(is_happy(4) == false);
}

void test_with_zeros() {
    assert(is_happy(100) == true);
}

void test_longer() {
    assert(is_happy(1111111) == true);
}

void test_three() {
    assert(is_happy(3) == false);
}

void test_ten() {
    assert(is_happy(10) == true);
}

void test_eleven() {
    assert(is_happy(11) == false);
}

void test_in_the_circle() {
    assert(is_happy(89) == false);
}

void test_eighty_six() {
    assert(is_happy(86) == true);
}

void test_a_thousand() {
    assert(is_happy(1000) == true);
}

void test_only_nines() {
    assert(is_happy(999) == false);
}

void test_the_biggest_number() {
    assert(is_happy(2147483647) == false);
}

void test_random_1() {
    assert(is_happy(9856) == false);
}

void test_random_2() {
    assert(is_happy(998872) == false);
}

void test_random_3() {
    assert(is_happy(72173) == false);
}

void test_random_4() {
    assert(is_happy(7198) == false);
}

void test_random_5() {
    assert(is_happy(5200) == false);
}

void test_random_6() {
    assert(is_happy(49) == true);
}

void test_random_7() {
    assert(is_happy(18) == false);
}

void test_random_8() {
    assert(is_happy(4778) == false);
}

void test_random_9() {
    assert(is_happy(957) == false);
}

void test_random_10() {
    assert(is_happy(9543) == false);
}

void test_random_11() {
    assert(is_happy(8558) == false);
}

void test_random_12() {
    assert(is_happy(104) == false);
}

void test_random_13() {
    assert(is_happy(71) == false);
}

void test_random_14() {
    assert(is_happy(608) == true);
}

void test_random_15() {
    assert(is_happy(212) == false);
}

void test_random_16() {
    assert(is_happy(26292) == true);
}

void test_random_17() {
    assert(is_happy(649) == true);
}

void test_random_18() {
    assert(is_happy(257604) == true);
}

void test_random_19() {
    assert(is_happy(24529) == true);
}

void test_random_20() {
    assert(is_happy(13) == true);
}

void test_random_21() {
    assert(is_happy(82) == true);
}

void test_random_22() {
    assert(is_happy(181816) == true);
}

void test_random_23() {
    assert(is_happy(888) == true);
}

void test_random_24() {
    assert(is_happy(6) == false);
}

void test_random_25() {
    assert(is_happy(9296) == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_in_circles, test_already_one, test_seven, test_four,
                               test_with_zeros, test_longer, test_three, test_ten, test_eleven,
                               test_in_the_circle, test_eighty_six, test_only_nines,
                               test_the_biggest_number, test_random_1, test_random_2, test_random_3,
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
