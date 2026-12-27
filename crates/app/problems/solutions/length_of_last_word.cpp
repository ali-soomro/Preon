// Length of Last Word
//
// Return how many letters the last word has. Words are separated by one or more
// spaces, and there can be spaces at either end. There's at least one word.
//
// "Hello World" -> 5
//
// https://leetcode.com/problems/length-of-last-word
// Press Cmd+B to run the tests, which are in tests/test_length_of_last_word.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

int last_word_length(string text) {
    int end = text.size() - 1;
    while (text[end] == ' ') end--;
    int start = end;
    while (start >= 0 && text[start] != ' ') start--;
    return end - start;
}
