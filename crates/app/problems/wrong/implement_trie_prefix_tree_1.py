# Implement Trie (Prefix Tree)
#
# Build a word store. search says whether that exact word was added. starts_with says
# whether any added word begins with that text. Keep the words as a tree of letters,
# so words with the same beginning share it.
#
# https://leetcode.com/problems/implement-trie-prefix-tree
# Press Cmd+B to run the tests, which are in tests/test_implement_trie_prefix_tree.py.


class Trie:
    def __init__(self):
        self.root = {}
    def insert(self, word):
        node = self.root
        for c in word[:-1]:
            node = node.setdefault(c, {})
        node[word[-1]] = {"end": True}
    def walk(self, text):
        node = self.root
        for c in text:
            if c not in node:
                return None
            node = node[c]
        return node
    def search(self, word):
        node = self.walk(word)
        return node is not None and "end" in node
    def starts_with(self, prefix):
        return self.walk(prefix) is not None
