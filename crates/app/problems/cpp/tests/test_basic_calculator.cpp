// Tests for basic_calculator.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../basic_calculator.cpp"
#include <cassert>

void test_example() {
    assert(calculate("(1+(4+5+2)-3)+(6+8)") == 23);
}

void test_spaces() {
    assert(calculate(" 2-1 + 2 ") == 3);
}

void test_minus_a_bracket() {
    assert(calculate("5-(2+3)") == 0);
}

void test_starts_with_minus() {
    assert(calculate("-(3-1)") == -2);
}

void test_long_numbers() {
    assert(calculate("1000 - 999") == 1);
}

void test_nested_minus() {
    assert(calculate("10-(5-(4-1))") == 8);
}

void test_only_a_number() {
    assert(calculate("42") == 42);
}

void test_plus_after_a_minus_bracket() {
    assert(calculate("9-(1+2)+4") == 10);
}

void test_several_minuses() {
    assert(calculate("-5+2-(1-(-4))+7") == -1);
}

void test_number_in_brackets() {
    assert(calculate("((7))") == 7);
}

void test_minus_inside_a_bracket() {
    assert(calculate("4+(-3)") == 1);
}

void test_two_brackets_after_a_minus() {
    assert(calculate("1-(2-3)-(4-5)") == 3);
}

void test_minus_a_minus_bracket() {
    assert(calculate("-(-(5))") == 5);
}

void test_spaces_around_everything() {
    assert(calculate(" ( 12 - 2 ) - 3 ") == 7);
}

void test_order_matters() {
    assert(calculate("10-4-3") == 3);
}

void test_zero() {
    assert(calculate("0") == 0);
}

void test_random_1() {
    assert(calculate("-0+ (-(30 ) -(15-15))") == -30);
}

void test_random_2() {
    assert(calculate("-(6 +(5+9-3 + 30))+ 26") == -21);
}

void test_random_3() {
    assert(calculate("24 - 20 - 10 + 10 ") == 4);
}

void test_random_4() {
    assert(calculate("- ( 14 ) + 3 + 27 - 20 ") == -4);
}

void test_random_5() {
    assert(calculate("1+9+6") == 16);
}

void test_random_6() {
    assert(calculate("4-(10)") == -6);
}

void test_random_7() {
    assert(calculate("-(-6 - 21+16+ 8)") == 3);
}

void test_random_8() {
    assert(calculate("-(- 7)") == 7);
}

void test_random_9() {
    assert(calculate("- 21 + 22 + 11 - 23 ") == -11);
}

void test_random_10() {
    assert(calculate("(3)-23") == -20);
}

void test_random_11() {
    assert(calculate("13+ (22)-((18- 4 - 5)-14+ 10 ) ") == 30);
}

void test_random_12() {
    assert(calculate("((23-30+18)-23-(-7+26-1)-5)") == -35);
}

void test_random_13() {
    assert(calculate("( 16 - 17 - ( 18 + 30 ) ) - ( - ( 0 ) - 13 + 25 ) ") == -61);
}

void test_random_14() {
    assert(calculate("((-3)+(1+23-13)+(24+15))") == 47);
}

void test_random_15() {
    assert(calculate("16 + ( 2 ) + 16 ") == 34);
}

void test_random_16() {
    assert(calculate("( - 10 - 19 + ( 23 + 2 ) + 2 ) ") == -2);
}

void test_random_17() {
    assert(calculate("11 - 13 - ( 27 ) - ( 1 + 29 - 26 ) ") == -33);
}

void test_random_18() {
    assert(calculate("(-21+15 -1 ) -28 -(( 12- 9-14)+7 )") == -31);
}

void test_random_19() {
    assert(calculate("((-8)-(27))") == -35);
}

void test_random_20() {
    assert(calculate("14-30-10+((2+5+18+0)+8)") == 7);
}

void test_random_21() {
    assert(calculate("28 +(21+20 -(19 +1 )-14 )-26-17 ") == -8);
}

void test_random_22() {
    assert(calculate("- ( - 18-7 - 24 -1 )+6- 6+24") == 74);
}

void test_random_23() {
    assert(calculate("- 14 + ( - 4 ) + 22 - ( ( 19 ) - ( 18 + 18 ) - 3 ) ") == 24);
}

void test_random_24() {
    assert(calculate("5 - ( - ( 11 - 3 + 1 ) + 11 + 5 ) - 11 - ( 23 - 4 ) ") == -32);
}

void test_random_25() {
    assert(calculate("8+( (10))- 24 ") == -6);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_spaces, test_minus_a_bracket, test_starts_with_minus,
                               test_long_numbers, test_nested_minus, test_only_a_number,
                               test_plus_after_a_minus_bracket, test_several_minuses,
                               test_number_in_brackets, test_minus_inside_a_bracket,
                               test_two_brackets_after_a_minus, test_minus_a_minus_bracket,
                               test_spaces_around_everything, test_order_matters, test_zero,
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
