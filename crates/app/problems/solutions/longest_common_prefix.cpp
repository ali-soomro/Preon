// Longest Common Prefix
//
// Return the longest start that all the words share. It's an empty text if they don't
// share any.
//
// ["flower", "flow", "flight"] -> "fl"
//
// https://leetcode.com/problems/longest-common-prefix
// Press Cmd+B to run the tests, which are in tests/test_longest_common_prefix.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string common_prefix(vector<string>& words) {
    string shared = words[0];
    for (string& word : words) {
        int i = 0;
        while (i < shared.size() && i < word.size() && shared[i] == word[i]) i++;
        shared.resize(i);
    }
    return shared;
}
