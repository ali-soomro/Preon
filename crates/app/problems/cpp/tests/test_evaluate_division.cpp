// Tests for evaluate_division.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../evaluate_division.cpp"
#include <cassert>

namespace preon_test {

vector<double> rounded(vector<double> answer) {
    // Tiny differences from rounding are fine.
    for (double& number : answer) number = (long long)(number * 100'000 + (number < 0 ? -0.5 : 0.5)) / 100'000.0;
    return answer;
}

}  // namespace preon_test

void test_example() {
    vector<vector<string>> equations = {{"a", "b"}, {"b", "c"}};
    vector<double> results = {2.0, 3.0};
    vector<vector<string>> questions = {{"a", "c"}, {"b", "a"}, {"a", "e"}, {"a", "a"}, {"x", "x"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{6.0, 0.5, -1.0, 1.0, -1.0});
}

void test_other_way_round() {
    vector<vector<string>> equations = {{"a", "b"}};
    vector<double> results = {4.0};
    vector<vector<string>> questions = {{"b", "a"}, {"a", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{0.25, 4.0});
}

void test_nothing_in_common() {
    vector<vector<string>> equations = {{"a", "b"}, {"c", "d"}};
    vector<double> results = {2.0, 5.0};
    vector<vector<string>> questions = {{"a", "d"}, {"c", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, 5.0});
}

void test_through_a_shared_one() {
    vector<vector<string>> equations = {{"a", "c"}, {"b", "c"}};
    vector<double> results = {6.0, 2.0};
    vector<vector<string>> questions = {{"a", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{3.0});
}

void test_long_way() {
    vector<vector<string>> equations = {{"a", "b"}, {"b", "c"}, {"c", "d"}, {"d", "e"}};
    vector<double> results = {2.0, 2.0, 2.0, 2.0};
    vector<vector<string>> questions = {{"a", "e"}, {"e", "a"}, {"d", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{16.0, 0.0625, 0.25});
}

void test_longer_names() {
    vector<vector<string>> equations = {{"ab", "bc"}};
    vector<double> results = {1.5};
    vector<vector<string>> questions = {{"ab", "bc"}, {"a", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{1.5, -1.0});
}

void test_in_a_circle() {
    vector<vector<string>> equations = {{"a", "b"}, {"b", "c"}, {"a", "c"}, {"d", "e"}};
    vector<double> results = {2.0, 3.0, 6.0, 5.0};
    vector<vector<string>> questions = {{"a", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0});
}

void test_joined_later() {
    vector<vector<string>> equations = {{"a", "b"}, {"c", "d"}, {"a", "c"}};
    vector<double> results = {2.0, 5.0, 3.0};
    vector<vector<string>> questions = {{"b", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{7.5});
}

void test_itself() {
    vector<vector<string>> equations = {{"a", "b"}};
    vector<double> results = {3.0};
    vector<vector<string>> questions = {{"a", "a"}, {"b", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{1.0, 1.0});
}

void test_only_one_is_known() {
    vector<vector<string>> equations = {{"a", "b"}};
    vector<double> results = {3.0};
    vector<vector<string>> questions = {{"a", "z"}, {"z", "a"}, {"z", "z"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0, -1.0});
}

void test_through_a_shared_first() {
    vector<vector<string>> equations = {{"a", "b"}, {"a", "c"}};
    vector<double> results = {2.0, 6.0};
    vector<vector<string>> questions = {{"b", "c"}, {"c", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{3.0, 0.33333});
}

void test_equations_out_of_order() {
    vector<vector<string>> equations = {{"c", "d"}, {"a", "b"}, {"b", "c"}};
    vector<double> results = {5.0, 2.0, 3.0};
    vector<vector<string>> questions = {{"a", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{30.0});
}

void test_same_question_twice() {
    vector<vector<string>> equations = {{"a", "b"}, {"b", "c"}};
    vector<double> results = {0.5, 0.5};
    vector<vector<string>> questions = {{"a", "c"}, {"a", "c"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{0.25, 0.25});
}

void test_random_1() {
    vector<vector<string>> equations = {{"d", "f"}, {"a", "f"}, {"c", "f"}};
    vector<double> results = {1.5, 5.0, 0.5};
    vector<vector<string>> questions = {{"a", "c"}, {"a", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{10.0, 3.33333});
}

void test_random_2() {
    vector<vector<string>> equations = {{"a", "b"}, {"b", "e"}};
    vector<double> results = {2.0, 4.0};
    vector<vector<string>> questions = {{"yz", "b"}, {"b", "a"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, 0.5});
}

void test_random_3() {
    vector<vector<string>> equations = {{"b", "d"}};
    vector<double> results = {3.0};
    vector<vector<string>> questions = {{"f", "b"}, {"d", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, 0.33333});
}

void test_random_4() {
    vector<vector<string>> equations = {{"b", "d"}, {"b", "c"}};
    vector<double> results = {3.0, 0.5};
    vector<vector<string>> questions = {{"e", "c"}, {"c", "xy"}, {"yz", "yz"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0, -1.0});
}

void test_random_5() {
    vector<vector<string>> equations = {{"c", "d"}};
    vector<double> results = {3.0};
    vector<vector<string>> questions = {{"q", "e"}, {"q", "e"}, {"q", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0, -1.0});
}

void test_random_6() {
    vector<vector<string>> equations = {{"a", "xy"}, {"f", "a"}, {"c", "a"}, {"a", "e"}};
    vector<double> results = {1.5, 0.5, 2.5, 4.0};
    vector<vector<string>> questions = {{"c", "xy"}, {"c", "f"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{3.75, 5.0});
}

void test_random_7() {
    vector<vector<string>> equations = {{"e", "f"}, {"yz", "b"}, {"e", "a"}, {"f", "b"}};
    vector<double> results = {2.0, 0.5, 4.0, 2.0};
    vector<vector<string>> questions = {{"q", "f"}, {"yz", "e"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, 0.125});
}

void test_random_8() {
    vector<vector<string>> equations = {{"d", "c"}, {"e", "a"}};
    vector<double> results = {4.0, 0.5};
    vector<vector<string>> questions = {{"q", "xy"}, {"q", "a"}, {"e", "e"}, {"q", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0, 1.0, -1.0});
}

void test_random_9() {
    vector<vector<string>> equations = {{"b", "c"}, {"d", "e"}, {"e", "b"}, {"c", "yz"}};
    vector<double> results = {3.0, 3.0, 3.0, 2.0};
    vector<vector<string>> questions = {{"e", "c"}, {"e", "f"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{9.0, -1.0});
}

void test_random_10() {
    vector<vector<string>> equations = {{"xy", "e"}, {"e", "a"}};
    vector<double> results = {5.0, 2.5};
    vector<vector<string>> questions = {{"q", "a"}, {"q", "xy"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0});
}

void test_random_11() {
    vector<vector<string>> equations = {{"b", "f"}};
    vector<double> results = {3.0};
    vector<vector<string>> questions = {{"q", "f"}, {"b", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, 1.0});
}

void test_random_12() {
    vector<vector<string>> equations = {{"d", "a"}, {"e", "f"}};
    vector<double> results = {3.0, 4.0};
    vector<vector<string>> questions = {{"f", "e"}, {"d", "e"}, {"a", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{0.25, -1.0, 0.33333});
}

void test_random_13() {
    vector<vector<string>> equations = {{"d", "f"}, {"xy", "f"}, {"xy", "yz"}};
    vector<double> results = {0.5, 5.0, 5.0};
    vector<vector<string>> questions = {{"d", "xy"}, {"xy", "xy"}, {"f", "yz"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{0.1, 1.0, 1.0});
}

void test_random_14() {
    vector<vector<string>> equations = {{"xy", "a"}, {"yz", "f"}, {"xy", "c"}};
    vector<double> results = {2.5, 4.0, 2.5};
    vector<vector<string>> questions = {{"q", "f"}, {"d", "xy"}, {"q", "yz"}, {"q", "a"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0, -1.0, -1.0});
}

void test_random_15() {
    vector<vector<string>> equations = {{"c", "e"}, {"xy", "e"}, {"f", "e"}};
    vector<double> results = {3.0, 2.0, 0.5};
    vector<vector<string>> questions = {{"q", "f"}, {"xy", "e"}, {"c", "f"}, {"f", "xy"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, 2.0, 6.0, 0.25});
}

void test_random_16() {
    vector<vector<string>> equations = {{"f", "xy"}, {"yz", "b"}, {"e", "b"}, {"xy", "e"}, {"e", "a"}};
    vector<double> results = {2.5, 3.0, 2.5, 1.5, 3.0};
    vector<vector<string>> questions = {{"b", "a"}, {"a", "yz"}, {"b", "f"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{1.2, 0.27778, 0.10667});
}

void test_random_17() {
    vector<vector<string>> equations = {{"b", "c"}, {"b", "xy"}, {"xy", "e"}};
    vector<double> results = {5.0, 2.0, 2.0};
    vector<vector<string>> questions = {{"b", "c"}, {"q", "xy"}, {"c", "e"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{5.0, -1.0, 0.8});
}

void test_random_18() {
    vector<vector<string>> equations = {{"e", "f"}, {"f", "d"}};
    vector<double> results = {3.0, 2.0};
    vector<vector<string>> questions = {{"d", "d"}, {"xy", "e"}, {"q", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{1.0, -1.0, -1.0});
}

void test_random_19() {
    vector<vector<string>> equations = {{"yz", "xy"}};
    vector<double> results = {0.5};
    vector<vector<string>> questions = {{"xy", "c"}, {"xy", "c"}, {"xy", "c"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0, -1.0});
}

void test_random_20() {
    vector<vector<string>> equations = {{"c", "yz"}, {"c", "a"}};
    vector<double> results = {2.5, 1.5};
    vector<vector<string>> questions = {{"yz", "a"}, {"c", "c"}, {"c", "a"}, {"c", "a"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{0.6, 1.0, 1.5, 1.5});
}

void test_random_21() {
    vector<vector<string>> equations = {{"yz", "f"}, {"f", "b"}, {"e", "f"}};
    vector<double> results = {1.5, 2.5, 4.0};
    vector<vector<string>> questions = {{"q", "e"}, {"f", "f"}, {"q", "f"}, {"b", "f"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, 1.0, -1.0, 0.4});
}

void test_random_22() {
    vector<vector<string>> equations = {{"d", "a"}, {"e", "b"}, {"e", "yz"}, {"xy", "e"}, {"d", "e"}};
    vector<double> results = {2.0, 3.0, 2.0, 3.0, 5.0};
    vector<vector<string>> questions = {{"a", "yz"}, {"e", "e"}, {"e", "xy"}, {"xy", "d"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{5.0, 1.0, 0.33333, 0.6});
}

void test_random_23() {
    vector<vector<string>> equations = {{"d", "b"}, {"e", "d"}};
    vector<double> results = {0.5, 1.5};
    vector<vector<string>> questions = {{"q", "b"}, {"yz", "e"}, {"q", "b"}, {"yz", "e"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{-1.0, -1.0, -1.0, -1.0});
}

void test_random_24() {
    vector<vector<string>> equations = {{"yz", "c"}, {"b", "c"}, {"c", "f"}, {"d", "f"}};
    vector<double> results = {4.0, 4.0, 4.0, 3.0};
    vector<vector<string>> questions = {{"yz", "d"}, {"d", "yz"}, {"f", "c"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{5.33333, 0.1875, 0.25});
}

void test_random_25() {
    vector<vector<string>> equations = {{"c", "e"}, {"c", "b"}};
    vector<double> results = {5.0, 4.0};
    vector<vector<string>> questions = {{"c", "e"}, {"q", "c"}, {"q", "b"}, {"c", "c"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{5.0, -1.0, -1.0, 1.0});
}

void test_every_call_starts_fresh() {
    vector<vector<string>> equations = {{"a", "c"}, {"b", "c"}};
    vector<double> results = {6.0, 2.0};
    vector<vector<string>> questions = {{"a", "b"}};
    assert(preon_test::rounded(divide(equations, results, questions)) == vector<double>{3.0});
    vector<vector<string>> equations2 = {{"a", "b"}, {"b", "c"}};
    vector<double> results2 = {2.0, 3.0};
    vector<vector<string>> questions2 = {{"a", "c"}, {"b", "a"}, {"a", "e"}, {"a", "a"}, {"x", "x"}};
    assert(preon_test::rounded(divide(equations2, results2, questions2)) == vector<double>{6.0, 0.5, -1.0, 1.0, -1.0});
    vector<vector<string>> equations3 = {{"a", "b"}, {"b", "c"}, {"a", "c"}, {"d", "e"}};
    vector<double> results3 = {2.0, 3.0, 6.0, 5.0};
    vector<vector<string>> questions3 = {{"a", "d"}};
    assert(preon_test::rounded(divide(equations3, results3, questions3)) == vector<double>{-1.0});
    vector<vector<string>> equations4 = {{"c", "e"}, {"c", "b"}};
    vector<double> results4 = {5.0, 4.0};
    vector<vector<string>> questions4 = {{"c", "e"}, {"q", "c"}, {"q", "b"}, {"c", "c"}};
    assert(preon_test::rounded(divide(equations4, results4, questions4)) == vector<double>{5.0, -1.0, -1.0, 1.0});
    vector<vector<string>> equations5 = {{"a", "b"}, {"c", "d"}, {"a", "c"}};
    vector<double> results5 = {2.0, 5.0, 3.0};
    vector<vector<string>> questions5 = {{"b", "d"}};
    assert(preon_test::rounded(divide(equations5, results5, questions5)) == vector<double>{7.5});
    vector<vector<string>> equations6 = {{"a", "c"}, {"b", "c"}};
    vector<double> results6 = {6.0, 2.0};
    vector<vector<string>> questions6 = {{"a", "b"}};
    assert(preon_test::rounded(divide(equations6, results6, questions6)) == vector<double>{3.0});
    vector<vector<string>> equations7 = {{"a", "b"}, {"b", "c"}};
    vector<double> results7 = {2.0, 3.0};
    vector<vector<string>> questions7 = {{"a", "c"}, {"b", "a"}, {"a", "e"}, {"a", "a"}, {"x", "x"}};
    assert(preon_test::rounded(divide(equations7, results7, questions7)) == vector<double>{6.0, 0.5, -1.0, 1.0, -1.0});
}
