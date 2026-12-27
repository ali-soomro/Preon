// Substring with Concatenation of All Words
//
// All the words have the same length. Find every position in the text where all of
// them follow each other directly, in any order, each used exactly as often as it's in
// the list. Return the positions in any order. There can be 20,000 words, so counting
// them all again at every position is too slow.
//
// "barfoothefoobarman" with ["foo", "bar"] -> [0, 9], for "barfoo" and "foobar"
//
// https://leetcode.com/problems/substring-with-concatenation-of-all-words
// Press Cmd+B to run the tests, which are in tests/test_substring_with_concatenation_of_all_words.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<int> find_all_words(string text, vector<string>& words) {
    
}
