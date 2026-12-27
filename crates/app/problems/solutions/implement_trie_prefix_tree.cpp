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

class Trie {
public:
    void insert(string word) {
        Node* node = &root;
        for (char c : word) node = &node->next[c];
        node->is_word = true;
    }
    bool search(string word) {
        Node* node = walk(word);
        return node && node->is_word;
    }
    bool starts_with(string prefix) { return walk(prefix); }
private:
    struct Node {
        unordered_map<char, Node> next;
        bool is_word = false;
    } root;
    Node* walk(const string& text) {
        Node* node = &root;
        for (char c : text) {
            auto found = node->next.find(c);
            if (found == node->next.end()) return nullptr;
            node = &found->second;
        }
        return node;
    }
};
