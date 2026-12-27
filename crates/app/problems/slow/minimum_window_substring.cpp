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
    string best;
    for (int i = 0; i < text.size(); i++) {
        int need[256] = {}, missing = letters.size();
        for (unsigned char c : letters) need[c]++;
        for (int j = i; j < text.size(); j++) {
            if (need[(unsigned char)text[j]]-- > 0) missing--;
            if (missing) continue;
            if (best.empty() || j - i + 1 < best.size()) best = text.substr(i, j - i + 1);
            break;
        }
    }
    return best;
}
