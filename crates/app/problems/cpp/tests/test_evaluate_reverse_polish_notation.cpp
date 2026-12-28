// Tests for evaluate_reverse_polish_notation.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../evaluate_reverse_polish_notation.cpp"
#include <cassert>

void test_example() {
    vector<string> tokens = {"2", "1", "+", "3", "*"};
    assert(evaluate(tokens) == 9);
}

void test_division() {
    vector<string> tokens = {"4", "13", "5", "/", "+"};
    assert(evaluate(tokens) == 6);
}

void test_one_number() {
    vector<string> tokens = {"-42"};
    assert(evaluate(tokens) == -42);
}

void test_order_matters() {
    vector<string> tokens = {"5", "3", "-"};
    assert(evaluate(tokens) == 2);
}

void test_rounds_towards_zero() {
    vector<string> tokens = {"-7", "2", "/"};
    assert(evaluate(tokens) == -3);
}

void test_long_one() {
    vector<string> tokens = {"10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"};
    assert(evaluate(tokens) == 22);
}

void test_negative_without_a_rest() {
    vector<string> tokens = {"-6", "2", "/"};
    assert(evaluate(tokens) == -3);
}

void test_both_negative() {
    vector<string> tokens = {"-7", "-2", "/"};
    assert(evaluate(tokens) == 3);
}

void test_order_matters_when_dividing() {
    vector<string> tokens = {"2", "8", "/"};
    assert(evaluate(tokens) == 0);
}

void test_two_operators_at_the_end() {
    vector<string> tokens = {"1", "2", "3", "+", "-"};
    assert(evaluate(tokens) == -4);
}

void test_times_zero() {
    vector<string> tokens = {"7", "0", "*"};
    assert(evaluate(tokens) == 0);
}

void test_negative_result() {
    vector<string> tokens = {"3", "-5", "*"};
    assert(evaluate(tokens) == -15);
}

void test_random_1() {
    vector<string> tokens = {"9", "-8", "+", "-11", "8", "*", "*", "-12", "-19", "-14", "+", "*", "/"};
    assert(evaluate(tokens) == 0);
}

void test_random_2() {
    vector<string> tokens = {"4", "14", "/", "-16", "-", "12", "-13", "*", "17", "11", "*", "*", "-"};
    assert(evaluate(tokens) == 29188);
}

void test_random_3() {
    vector<string> tokens = {"16", "-12", "8", "*", "-14", "-1", "/", "+", "-"};
    assert(evaluate(tokens) == 98);
}

void test_random_4() {
    vector<string> tokens = {"-19", "8", "*", "12", "-11", "-", "-", "9", "/"};
    assert(evaluate(tokens) == -19);
}

void test_random_5() {
    vector<string> tokens = {"14", "13", "/", "-16", "*", "-20", "2", "+", "7", "5", "+", "/", "-"};
    assert(evaluate(tokens) == -15);
}

void test_random_6() {
    vector<string> tokens = {"15", "-14", "+", "18", "16", "/", "-", "-5", "7", "+", "-15", "2", "+", "+", "+"};
    assert(evaluate(tokens) == -11);
}

void test_random_7() {
    vector<string> tokens = {"-1", "14", "9", "*", "*"};
    assert(evaluate(tokens) == -126);
}

void test_random_8() {
    vector<string> tokens = {"9", "-4", "+", "6", "-11", "/", "-", "-6", "-7", "-4", "/", "+", "+"};
    assert(evaluate(tokens) == 0);
}

void test_random_9() {
    vector<string> tokens = {"-14", "-9", "-4", "12", "+", "*", "/"};
    assert(evaluate(tokens) == 0);
}

void test_random_10() {
    vector<string> tokens = {"-3", "0", "-16", "-", "/", "11", "-5", "/", "-20", "+", "*"};
    assert(evaluate(tokens) == 0);
}

void test_random_11() {
    vector<string> tokens = {"-19", "18", "-", "-17", "-5", "*", "-", "-9", "/"};
    assert(evaluate(tokens) == 13);
}

void test_random_12() {
    vector<string> tokens = {"20", "12", "*", "-11", "17", "+", "18", "17", "/", "*", "+"};
    assert(evaluate(tokens) == 246);
}

void test_random_13() {
    vector<string> tokens = {"-16", "-9", "-11", "+", "5", "+", "-"};
    assert(evaluate(tokens) == -1);
}

void test_random_14() {
    vector<string> tokens = {"18", "20", "*", "10", "7", "+", "-", "-4", "11", "*", "10", "-", "/"};
    assert(evaluate(tokens) == -6);
}

void test_random_15() {
    vector<string> tokens = {"5", "3", "+", "20", "-", "3", "-15", "6", "-", "-", "*"};
    assert(evaluate(tokens) == -288);
}

void test_random_16() {
    vector<string> tokens = {"20", "12", "+"};
    assert(evaluate(tokens) == 32);
}

void test_random_17() {
    vector<string> tokens = {"-4", "9", "-", "7", "/", "-18", "/"};
    assert(evaluate(tokens) == 0);
}

void test_random_18() {
    vector<string> tokens = {"20", "12", "-", "8", "-7", "+", "*", "9", "-7", "-19", "+", "-", "-"};
    assert(evaluate(tokens) == -27);
}

void test_random_19() {
    vector<string> tokens = {"-2", "-15", "*", "-12", "3", "/", "*", "-5", "13", "-14", "/", "-", "/"};
    assert(evaluate(tokens) == 24);
}

void test_random_20() {
    vector<string> tokens = {"12", "-7", "-7", "-", "-", "11", "-16", "*", "20", "/", "*"};
    assert(evaluate(tokens) == -96);
}

void test_random_21() {
    vector<string> tokens = {"13", "-18", "/", "-15", "13", "+", "-", "-18", "15", "-", "-1", "-12", "/", "*", "-"};
    assert(evaluate(tokens) == 2);
}

void test_random_22() {
    vector<string> tokens = {"7", "-13", "-", "20", "/", "20", "10", "-10", "-", "/", "/"};
    assert(evaluate(tokens) == 1);
}

void test_random_23() {
    vector<string> tokens = {"1", "-11", "+", "-13", "-16", "-", "+", "20", "14", "-", "-1", "10", "+", "/", "-"};
    assert(evaluate(tokens) == -7);
}

void test_random_24() {
    vector<string> tokens = {"16", "0", "*", "7", "-17", "/", "*", "-9", "-14", "+", "-15", "9", "*", "+", "+"};
    assert(evaluate(tokens) == -158);
}

void test_random_25() {
    vector<string> tokens = {"20", "5", "0", "-", "14", "5", "-", "*", "+"};
    assert(evaluate(tokens) == 65);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_division, test_one_number, test_order_matters,
                               test_rounds_towards_zero, test_long_one, test_negative_without_a_rest,
                               test_both_negative, test_order_matters_when_dividing,
                               test_two_operators_at_the_end, test_times_zero, test_negative_result,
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
