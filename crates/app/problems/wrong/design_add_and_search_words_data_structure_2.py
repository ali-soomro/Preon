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
    def __init__(self): self.w=set()
    def add(self,w): self.w.add(w)
    def search(self,p):
        if '.' not in p: return p in self.w
        return any(len(w)==len(p) and all(a in ('.',b) for a,b in zip(p,w)) for w in self.w)
