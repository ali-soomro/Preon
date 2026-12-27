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

bool can_split(string text, vector<string>& words) {
    vector<bool> fine(text.size() + 1);
    fine[0] = true;
    for (int end = 1; end <= text.size(); end++)
        for (string& word : words) {
            int start = end - (int)word.size();
            if (start >= 0 && fine[start] && text.compare(start, word.size(), word) == 0) fine[end] = true;
        }
    return fine[text.size()];
}
