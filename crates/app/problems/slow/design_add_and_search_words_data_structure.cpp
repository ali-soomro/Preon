// Design Add and Search Words Data Structure
//
// Build a book of words. add puts in a word. search returns true if a word in the book
// fits completely, where a dot stands for any one letter. Searching must be quick,
// however many words there are.
//
// After adding "bad" -> "b.d" and "..." fit, but "ba" and "bad." don't
//
// https://leetcode.com/problems/design-add-and-search-words-data-structure
// Press Cmd+B to run the tests, which are in tests/test_design_add_and_search_words_data_structure.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class WordBook {
public:
    void add(string word) { words.push_back(word); }
    bool search(string pattern) {
        for (string& word : words) {
            if (word.size() != pattern.size()) continue;
            int i = 0;
            while (i < word.size() && (pattern[i] == '.' || pattern[i] == word[i])) i++;
            if (i == word.size()) return true;
        }
        return false;
    }
private:
    vector<string> words;
};
