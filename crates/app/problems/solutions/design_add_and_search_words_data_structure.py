# Design Add and Search Words Data Structure
#
# Build a book of words. add puts in a word. search returns True if a word in the book
# fits completely, where a dot stands for any one letter. Searching must be quick,
# however many words there are.
#
# After adding "bad" -> "b.d" and "..." fit, but "ba" and "bad." don't
#
# https://leetcode.com/problems/design-add-and-search-words-data-structure
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    book = WordBook()
    for word in ("bad", "dad", "mad"):
        book.add(word)
    assert book.search("pad") == False
    assert book.search("bad") == True
    assert book.search(".ad") == True
    assert book.search("b..") == True


def test_empty_book():
    book = WordBook()
    assert book.search("a") == False
    assert book.search(".") == False


def test_only_whole_words():
    book = WordBook()
    book.add("apple")
    assert book.search("app") == False
    assert book.search("....") == False
    assert book.search("apple.") == False
    assert book.search(".....") == True


def test_dot_in_the_middle():
    book = WordBook()
    book.add("cat")
    book.add("cot")
    assert book.search("c.t") == True
    assert book.search("c.p") == False
    assert book.search(".o.") == True


def test_trying_other_ways():
    book = WordBook()
    book.add("ab")
    book.add("cd")
    assert book.search(".d") == True
    assert book.search("a.") == True
    assert book.search("ad") == False


def test_a_word_inside_another():
    book = WordBook()
    book.add("a")
    book.add("ab")
    assert book.search("a") == True
    assert book.search("..") == True
    assert book.search("...") == False


def test_many_words():
    book = WordBook()
    words = ["".join(chr(97 + int(digit)) for digit in str(number)) for number in range(10_000, 30_000)]
    for word in words[:10_000]:
        book.add(word)
    for word in words[10_000:]:
        assert book.search(word) == False
        assert book.search(word[:4] + ".") == False
