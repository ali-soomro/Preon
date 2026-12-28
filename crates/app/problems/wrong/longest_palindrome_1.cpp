// Longest Palindrome
//
// Use as many of the letters as you can to build a text that reads the same in both
// directions. Return its length. Capital and small letters are different.
//
// "abccccdd" -> 7, for example "dccaccd"
//
// https://leetcode.com/problems/longest-palindrome
// Press Cmd+B to run the tests, which are in tests/test_longest_palindrome.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int cnt[256];

int longest(string letters) {
    int odd = 0;
    for (char c : letters) odd += ++cnt[c] % 2 ? 1 : -1;
    return letters.size() - max(0, odd - 1);
}
