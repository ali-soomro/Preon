// Word Break
//
// Return true if the text can be cut into pieces that are all in the list of words. A
// word can be used more than once. Working out the same thing again and again is too
// slow.
//
// "applepenapple" with ["apple", "pen"] -> true
//
// https://leetcode.com/problems/word-break
// Press Cmd+B to run the tests, which are in tests/test_word_break.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

unordered_map<string, bool> memo;

bool can_split(string text, vector<string>& words) {
    if (text.empty()) return true;
    if (memo.count(text)) return memo[text];
    for (string& word : words)
        if (text.starts_with(word) && can_split(text.substr(word.size()), words)) return memo[text] = true;
    return memo[text] = false;
}
