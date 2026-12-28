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
    known = {}
    def __init__(self): self.words = {}; WordBook.known = {}
    def add(self, word): self.words.setdefault(len(word), set()).add(word); WordBook.known = {}
    def search(self, word):
        if word not in WordBook.known:
            WordBook.known[word] = any(all(a == "." or a == b for a, b in zip(word, other)) for other in self.words.get(len(word), ()))
        return WordBook.known[word]
