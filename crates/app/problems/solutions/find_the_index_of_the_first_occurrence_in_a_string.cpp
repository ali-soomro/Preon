// Find the Index of the First Occurrence in a String
//
// Return the position where part first appears in the text, or -1 if it doesn't. Write
// the search yourself, without find, index or in.
//
// "sadbutsad" and "sad" -> 0
//
// https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string
// Press Cmd+B to run the tests, which are in tests/test_find_the_index_of_the_first_occurrence_in_a_string.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int find_text(string text, string part) {
    int last = (int)text.size() - (int)part.size();
    for (int i = 0; i <= last; i++) {
        int same = 0;
        while (same < part.size() && text[i + same] == part[same]) same++;
        if (same == part.size()) return i;
    }
    return -1;
}
