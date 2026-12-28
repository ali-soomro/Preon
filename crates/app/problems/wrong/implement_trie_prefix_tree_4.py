# Implement Trie (Prefix Tree)
#
# Build a word store. search says whether that exact word was added. starts_with says
# whether any added word begins with that text. Keep the words as a tree of letters,
# so words with the same beginning share it.
#
# https://leetcode.com/problems/implement-trie-prefix-tree
# Press Cmd+B to run the tests, which are in tests/test_implement_trie_prefix_tree.py.


class Trie:
    starts = set()
    def __init__(self): self.words = set(); Trie.starts = set()
    def insert(self, word): self.words.add(word); Trie.starts.update(word[:i] for i in range(len(word) + 1))
    def search(self, word): return word in self.words
    def starts_with(self, prefix): return prefix in Trie.starts
