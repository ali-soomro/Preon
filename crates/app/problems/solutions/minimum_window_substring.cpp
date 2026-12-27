// Minimum Window Substring
//
// Find the shortest unbroken piece of the text that contains all the letters. If a
// letter is asked for twice, it must be there twice. Return that piece, or "" if there
// isn't one. There's never a tie. It must be quick for long texts too.
//
// "ADOBECODEBANC" and "ABC" -> "BANC"
//
// https://leetcode.com/problems/minimum-window-substring
// Press Cmd+B to run the tests, which are in tests/test_minimum_window_substring.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string smallest_window(string text, string letters) {
    int need[256] = {}, missing = letters.size(), start = 0, best = 0, size = INT_MAX;
    for (unsigned char c : letters) need[c]++;
    for (int end = 0; end < text.size(); end++) {
        if (need[(unsigned char)text[end]]-- > 0) missing--;
        while (!missing) {
            if (end - start + 1 < size) {
                best = start;
                size = end - start + 1;
            }
            if (++need[(unsigned char)text[start++]] > 0) missing++;
        }
    }
    return size == INT_MAX ? "" : text.substr(best, size);
}
