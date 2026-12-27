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
    void add(string word) {
        Node* node = &root;
        for (char c : word) node = &node->next[c];
        node->is_word = true;
    }
    bool search(string pattern) { return fits(root, pattern, 0); }
private:
    struct Node {
        unordered_map<char, Node> next;
        bool is_word = false;
    } root;
    bool fits(Node& node, const string& pattern, int from) {
        if (from == pattern.size()) return node.is_word;
        if (pattern[from] != '.') {
            auto found = node.next.find(pattern[from]);
            return found != node.next.end() && fits(found->second, pattern, from + 1);
        }
        for (auto& [letter, next] : node.next)
            if (fits(next, pattern, from + 1)) return true;
        return false;
    }
};
