// Tests for valid_parentheses.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../valid_parentheses.cpp"
#include <cassert>

namespace preon_test {

// repeated({1, 2}, 3) is {1, 2, 1, 2, 1, 2}.
template <class T> T repeated(const T& items, int times) {
    T all;
    while (times--) all.insert(all.end(), items.begin(), items.end());
    return all;
}

}  // namespace preon_test

void test_example() {
    assert(is_valid("()[]{}") == true);
}

void test_nested() {
    assert(is_valid("([{}])") == true);
}

void test_crossed() {
    assert(is_valid("([)]") == false);
}

void test_wrong_kind() {
    assert(is_valid("(]") == false);
}

void test_never_closed() {
    assert(is_valid("(((") == false);
}

void test_closed_too_early() {
    assert(is_valid(")(") == false);
}

void test_long_text() {
    string text = preon_test::repeated(string("("), 100'000) + preon_test::repeated(string(")"), 100'000);
    assert(is_valid(text) == true);
}

void test_only_a_closing_one() {
    assert(is_valid(")") == false);
}

void test_crossed_further_apart() {
    assert(is_valid("([())]") == false);
}

void test_one_left_open() {
    assert(is_valid("()[") == false);
}

void test_one_too_many() {
    assert(is_valid("())") == false);
}

void test_only_an_opening_one() {
    assert(is_valid("{") == false);
}

void test_right_counts_wrong_order() {
    assert(is_valid("[(])") == false);
}

void test_two_nested_groups() {
    assert(is_valid("{[]}([])") == true);
}

void test_random_1() {
    assert(is_valid("([[)") == false);
}

void test_random_2() {
    assert(is_valid("({}[])()") == true);
}

void test_random_3() {
    assert(is_valid(")}") == false);
}

void test_random_4() {
    assert(is_valid("[]{{()}}") == true);
}

void test_random_5() {
    assert(is_valid("[]") == true);
}

void test_random_6() {
    assert(is_valid("{(}}") == false);
}

void test_random_7() {
    assert(is_valid("(([]()({{}[]}){}") == false);
}

void test_random_8() {
    assert(is_valid("()") == true);
}

void test_random_9() {
    assert(is_valid("((){})(())") == true);
}

void test_random_10() {
    assert(is_valid("[(())[{}{}]]") == true);
}

void test_random_11() {
    assert(is_valid("{[]()}()") == true);
}

void test_random_12() {
    assert(is_valid("()[]") == true);
}

void test_random_13() {
    assert(is_valid("((){})") == true);
}

void test_random_14() {
    assert(is_valid("{}}}") == false);
}

void test_random_15() {
    assert(is_valid("([[][]]{})") == true);
}

void test_random_16() {
    assert(is_valid("({{}}())[]") == true);
}

void test_random_17() {
    assert(is_valid("{[()())[(())[()[]]]}{[[][[]]]{}}") == false);
}

void test_random_18() {
    assert(is_valid("({){})") == false);
}

void test_random_19() {
    assert(is_valid("){[][]}()}") == false);
}

void test_random_20() {
    assert(is_valid(")]") == false);
}

void test_random_21() {
    assert(is_valid("[[][{{}}") == false);
}

void test_random_22() {
    assert(is_valid(")())") == false);
}

void test_random_23() {
    assert(is_valid("({}){{([]())}[[{]]]}") == false);
}

void test_random_24() {
    assert(is_valid("({{{)}()}{[()()]})(()({()}))") == false);
}

void test_random_25() {
    assert(is_valid("{[]}[]") == true);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_nested, test_crossed, test_wrong_kind,
                               test_never_closed, test_closed_too_early, test_only_a_closing_one,
                               test_crossed_further_apart, test_one_left_open, test_one_too_many,
                               test_only_an_opening_one, test_right_counts_wrong_order,
                               test_two_nested_groups, test_random_1, test_random_2, test_random_3,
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
