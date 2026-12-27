// Group Anagrams
//
// Put together the words that have exactly the same letters, each the same number of
// times. Return a list of groups. The groups, and the words in them, can be in any
// order.
//
// ["eat", "tan", "tea"] -> [["eat", "tea"], ["tan"]]
//
// https://leetcode.com/problems/group-anagrams
// Press Cmd+B to run the tests, which are in tests/test_group_anagrams.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<vector<string>> group_anagrams(vector<string>& words) {
    unordered_map<string, vector<string>> found;
    for (string& word : words) {
        string letters = word;
        sort(letters.begin(), letters.end());
        found[letters].push_back(word);
    }
    vector<vector<string>> answer;
    for (auto& [letters, group] : found) answer.push_back(group);
    return answer;
}
