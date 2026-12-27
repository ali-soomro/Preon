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
    while (true) {
        int at = -1;
        for (int i = 0; i + 1 < text.size(); i++) {
            string pair = text.substr(i, 2);
            if (pair == "()" || pair == "[]" || pair == "{}") at = i;
        }
        if (at < 0) return text.empty();
        text.erase(at, 2);
    }
}
