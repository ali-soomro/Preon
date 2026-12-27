// Reverse Words in a String
//
// Return the words in the opposite order, with exactly one space between them and none
// at either end. The text can have extra spaces anywhere.
//
// "the sky is blue" -> "blue is sky the"
//
// https://leetcode.com/problems/reverse-words-in-a-string
// Press Cmd+B to run the tests, which are in tests/test_reverse_words_in_a_string.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string reverse_words(string text) {
    string answer;
    int end = text.size();
    while (true) {
        while (end > 0 && text[end - 1] == ' ') end--;
        if (end == 0) return answer;
        int start = end;
        while (start > 0 && text[start - 1] != ' ') start--;
        if (!answer.empty()) answer += ' ';
        answer += text.substr(start, end - start);
        end = start;
    }
}
