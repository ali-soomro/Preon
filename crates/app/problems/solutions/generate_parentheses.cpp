// Generate Parentheses
//
// Return every text with n opening and n closing round brackets in which each one is
// closed properly. Any order is fine, but each text only once.
//
// 2 -> "(())" and "()()"
//
// https://leetcode.com/problems/generate-parentheses
// Press Cmd+B to run the tests, which are in tests/test_generate_parentheses.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

void grow(int n, string text, int opened, int closed, vector<string>& found) {
    if (closed == n) found.push_back(text);
    if (opened < n) grow(n, text + "(", opened + 1, closed, found);
    if (closed < opened) grow(n, text + ")", opened, closed + 1, found);
}

vector<string> brackets(int n) {
    vector<string> found;
    grow(n, "", 0, 0, found);
    return found;
}
