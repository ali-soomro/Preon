# Design Add and Search Words Data Structure
#
# Build a book of words. add puts in a word. search returns True if a word in the book
# fits completely, where a dot stands for any one letter. Searching must be quick,
# however many words there are.
#
# After adding "bad" -> "b.d" and "..." fit, but "ba" and "bad." don't
#
# https://leetcode.com/problems/design-add-and-search-words-data-structure
# Press Cmd+B to run the tests, which are in tests/test_design_add_and_search_words_data_structure.py.


class WordBook:
    def __init__(self): self.root = {}
    def add(self, word):
        node = self.root
        for c in word: node = node.setdefault(c, {})
        node["end"] = True
    def search(self, pattern):
        nodes = [self.root]
        for p in pattern: nodes = [n for node in nodes for c, n in node.items() if c != "end" and p in (c, ".")]
        return any("end" in node for node in nodes)
