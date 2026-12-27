// Evaluate Reverse Polish Notation
//
// In this notation, an operator comes after its two numbers: 3 + 4 is written 3 4 +.
// Work out the result. The operators are + - * /, and division drops everything after
// the decimal point, so -7 / 2 is -3. All the numbers stay below a billion.
//
// ["2", "1", "+", "3", "*"] -> 9, which is (2 + 1) * 3
//
// https://leetcode.com/problems/evaluate-reverse-polish-notation
// Press Cmd+B to run the tests, which are in tests/test_evaluate_reverse_polish_notation.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int evaluate(vector<string>& tokens) {
    vector<int> stack;
    for (string& token : tokens) {
        if (token.size() > 1 || isdigit(token[0])) {
            stack.push_back(stoi(token));
            continue;
        }
        int b = stack.back();
        stack.pop_back();
        int& a = stack.back();
        if (token == "+") a += b;
        else if (token == "-") a -= b;
        else if (token == "*") a *= b;
        else a /= b;
    }
    return stack[0];
}
