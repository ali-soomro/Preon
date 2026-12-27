// Longest Substring Without Repeating Characters
//
// Return the length of the longest piece of the text in which no character appears
// twice. The piece must be unbroken. It must be quick for long texts too.
//
// "abcabcbb" -> 3, from "abc"
//
// https://leetcode.com/problems/longest-substring-without-repeating-characters
// Press Cmd+B to run the tests, which are in tests/test_longest_substring_without_repeating_characters.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int longest(string text) {
    vector<int> last(256, -1);
    int start = 0, best = 0;
    for (int i = 0; i < text.size(); i++) {
        unsigned char c = text[i];
        start = max(start, last[c] + 1);
        last[c] = i;
        best = max(best, i - start + 1);
    }
    return best;
}
