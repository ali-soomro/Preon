// Find All Anagrams in a String
//
// Return every position in the text where a rearrangement of the word starts, from
// first to last. It must be quick for long texts too.
//
// "cbaebabacd" and "abc" -> [0, 6], for "cba" and "bac"
//
// https://leetcode.com/problems/find-all-anagrams-in-a-string
// Press Cmd+B to run the tests, which are in tests/test_find_all_anagrams_in_a_string.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> find_anagrams(string text, string word) {
    vector<int> answer;
    sort(word.begin(), word.end());
    for (int i = 0; i + word.size() <= text.size(); i++) {
        string piece = text.substr(i, word.size());
        sort(piece.begin(), piece.end());
        if (piece == word) answer.push_back(i);
    }
    return answer;
}
