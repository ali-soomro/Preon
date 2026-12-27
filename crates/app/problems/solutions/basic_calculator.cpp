// Basic Calculator
//
// Work out a sum written as text. It can contain whole numbers, +, -, brackets and
// spaces. A - can also be in front of a number or a bracket. Don't use eval. It never
// comes right after another + or -.
//
// "(1+(4+5+2)-3)+(6+8)" -> 23
//
// https://leetcode.com/problems/basic-calculator
// Press Cmd+B to run the tests, which are in tests/test_basic_calculator.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int calculate(string text) {
    int total = 0, sign = 1, number = 0;
    vector<pair<int, int>> outside;
    for (char c : text + "+") {
        if (isdigit(c)) {
            number = number * 10 + (c - '0');
        } else if (c == '+' || c == '-') {
            total += sign * number;
            number = 0;
            sign = c == '+' ? 1 : -1;
        } else if (c == '(') {
            outside.push_back({total, sign});
            total = 0;
            sign = 1;
        } else if (c == ')') {
            total += sign * number;
            number = 0;
            auto [before, s] = outside.back();
            outside.pop_back();
            total = before + s * total;
        }
    }
    return total;
}
