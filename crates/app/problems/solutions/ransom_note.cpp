// Ransom Note
//
// You cut letters out of a magazine to write a note. Return true if the magazine has
// enough of every letter. Each letter can be used only once.
//
// "aa" from "aab" -> true, but "aa" from "ab" -> false
//
// https://leetcode.com/problems/ransom-note
// Press Cmd+B to run the tests, which are in tests/test_ransom_note.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool can_write(string note, string magazine) {
    int left[256] = {};
    for (char c : magazine) left[c]++;
    for (char c : note)
        if (left[c]-- == 0) return false;
    return true;
}
