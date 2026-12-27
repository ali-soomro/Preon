// Valid Parentheses
//
// The text contains only the brackets ( ) [ ] { }. Return true if every bracket is
// closed by the same kind, in the right order. It must be quick for long texts too.
//
// "([])" -> true, but "([)]" -> false
//
// https://leetcode.com/problems/valid-parentheses
// Press Cmd+B to run the tests, which are in tests/test_valid_parentheses.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool is_valid(string text) {
    vector<char> open;
    for (char c : text) {
        if (c == '(' || c == '[' || c == '{') {
            open.push_back(c);
            continue;
        }
        char wanted = c == ')' ? '(' : c == ']' ? '[' : '{';
        if (open.empty() || open.back() != wanted) return false;
        open.pop_back();
    }
    return open.empty();
}
