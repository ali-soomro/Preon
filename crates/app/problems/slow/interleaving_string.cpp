// Interleaving String
//
// Return true if the text can be made by weaving the other two together: it uses all
// the letters of both, and the letters of each stay in their own order.
//
// "ab" and "cd" can make "acbd", but not "adbc"
//
// https://leetcode.com/problems/interleaving-string
// Press Cmd+B to run the tests, which are in tests/test_interleaving_string.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool woven_from(const string& first, const string& second, const string& text, int i, int j) {
    if (i + j == text.size()) return true;
    return (i < first.size() && first[i] == text[i + j] && woven_from(first, second, text, i + 1, j))
        || (j < second.size() && second[j] == text[i + j] && woven_from(first, second, text, i, j + 1));
}

bool is_woven(string first, string second, string text) {
    return first.size() + second.size() == text.size() && woven_from(first, second, text, 0, 0);
}
