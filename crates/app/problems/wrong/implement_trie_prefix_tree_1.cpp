// Implement Trie (Prefix Tree)
//
// Build a word store. search says whether that exact word was added. starts_with says
// whether any added word begins with that text. Keep the words as a tree of letters,
// so words with the same beginning share it.
//
// https://leetcode.com/problems/implement-trie-prefix-tree
// Press Cmd+B to run the tests, which are in tests/test_implement_trie_prefix_tree.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

#include <set>
set<string> words;

class Trie {
public:
    Trie() { words.clear(); }
    void insert(string word) { words.insert(word); }
    bool search(string word) { return words.count(word); }
    bool starts_with(string prefix) {
        auto next = words.lower_bound(prefix);
        return next != words.end() && next->substr(0, prefix.size()) == prefix;
    }
};
