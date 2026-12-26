# Implement Trie (Prefix Tree)
#
# Build a word store. search says whether that exact word was added. starts_with says
# whether any added word begins with that text. Keep the words as a tree of letters,
# so words with the same beginning share it.
#
# https://leetcode.com/problems/implement-trie-prefix-tree
# Press Cmd+B to run the tests.


class Trie:
    def __init__(self):
        self.root = {}
    def insert(self, word):
        node = self.root
        for c in word:
            node = node.setdefault(c, {})
        node["end"] = True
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
        node = self.walk(prefix)
        return node is not None and any(c != "end" for c in node)


# ---- Tests ----


def test_example():
    trie = Trie()
    trie.insert("apple")
    assert trie.search("apple") == True
    assert trie.search("app") == False
    assert trie.starts_with("app") == True
    trie.insert("app")
    assert trie.search("app") == True


def test_nothing_added():
    trie = Trie()
    assert trie.search("a") == False
    assert trie.starts_with("a") == False


def test_longer_than_the_word():
    trie = Trie()
    trie.insert("car")
    assert trie.search("cart") == False
    assert trie.starts_with("cart") == False


def test_several_words():
    trie = Trie()
    for word in ["tea", "ten", "to"]:
        trie.insert(word)
    assert [trie.search(word) for word in ["tea", "te", "ten", "to", "t"]] == [True, False, True, True, False]


def test_one_inside_another():
    trie = Trie()
    for word in ["apple", "app", "apply"]:
        trie.insert(word)
    assert [trie.search("apple"), trie.search("app"), trie.starts_with("apple")] == [True, True, True]
