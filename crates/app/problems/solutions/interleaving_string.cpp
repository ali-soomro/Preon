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

bool is_woven(string first, string second, string text) {
    int a = first.size(), b = second.size();
    if (a + b != text.size()) return false;
    // ok[j] is whether i letters of the first and j of the second can make the start of the text.
    vector<bool> ok(b + 1);
    for (int i = 0; i <= a; i++)
        for (int j = 0; j <= b; j++) {
            if (i == 0 && j == 0) ok[j] = true;
            else ok[j] = (i && ok[j] && first[i - 1] == text[i + j - 1]) || (j && ok[j - 1] && second[j - 1] == text[i + j - 1]);
        }
    return ok[b];
}
