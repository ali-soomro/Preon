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
    int best = 0;
    for (int i = 0; i < text.size(); i++)
        for (int j = i; j < text.size(); j++) {
            bool fine = true;
            for (int a = i; a <= j; a++)
                for (int b = a + 1; b <= j; b++) fine &= text[a] != text[b];
            if (fine) best = max(best, j - i + 1);
        }
    return best;
}
