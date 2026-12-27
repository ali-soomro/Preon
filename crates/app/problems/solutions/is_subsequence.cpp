// Is Subsequence
//
// Return true if you can get part by removing some letters from the text, or none,
// without changing the order of the rest.
//
// "ace" is in "abcde" in this way, but "aec" isn't
//
// https://leetcode.com/problems/is-subsequence
// Press Cmd+B to run the tests, which are in tests/test_is_subsequence.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool is_subsequence(string part, string text) {
    int found = 0;
    for (char c : text)
        if (found < part.size() && part[found] == c) found++;
    return found == part.size();
}
