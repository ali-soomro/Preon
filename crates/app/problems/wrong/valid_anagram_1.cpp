// Valid Anagram
//
// Return true if the second text uses exactly the same letters as the first, the same
// number of times, in any order. It must be quick for long texts too.
//
// "anagram" and "nagaram" -> true
//
// https://leetcode.com/problems/valid-anagram
// Press Cmd+B to run the tests, which are in tests/test_valid_anagram.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int cnt[256];

bool is_anagram(string first, string second) {
    if (first.size() != second.size()) return false;
    for (char c : first) cnt[c]++;
    for (char c : second) if (--cnt[c] < 0) return false;
    return true;
}
