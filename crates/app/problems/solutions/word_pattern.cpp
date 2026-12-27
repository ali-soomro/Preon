// Word Pattern
//
// Each letter of the pattern stands for one word of the text. Return true if they
// match up: the same letter is always the same word, different letters are different
// words, and there are as many words as letters.
//
// "abba" and "dog cat cat dog" -> true
//
// https://leetcode.com/problems/word-pattern
// Press Cmd+B to run the tests, which are in tests/test_word_pattern.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

bool follows(string pattern, string text) {
    vector<string> words;
    string word;
    for (char c : text + " ") {
        if (c != ' ') word += c;
        else {
            words.push_back(word);
            word = "";
        }
    }
    if (words.size() != pattern.size()) return false;
    unordered_map<char, string> word_of;
    unordered_map<string, char> letter_of;
    for (int i = 0; i < words.size(); i++) {
        auto [a, new_letter] = word_of.insert({pattern[i], words[i]});
        auto [b, new_word] = letter_of.insert({words[i], pattern[i]});
        if (a->second != words[i] || b->second != pattern[i]) return false;
    }
    return true;
}
