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
    // How many of each letter are still needed, and for how many letters that isn't 0.
    int need[256] = {}, wrong = 0;
    auto change = [&](unsigned char c, int by) {
        wrong -= need[c] != 0;
        need[c] += by;
        wrong += need[c] != 0;
    };
    for (char c : word) change(c, 1);
    vector<int> answer;
    int size = word.size();
    for (int i = 0; i < text.size(); i++) {
        change(text[i], -1);
        if (i >= size) change(text[i - size], 1);
        if (i >= size - 1 && !wrong) answer.push_back(i - size + 1);
    }
    return answer;
}
