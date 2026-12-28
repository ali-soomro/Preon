# Tests for design_add_and_search_words_data_structure.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from design_add_and_search_words_data_structure import WordBook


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


def test_asking_two_books_the_same():
    book = WordBook()
    other = WordBook()
    book.add("zoo")
    assert book.search("z..") == True
    assert other.search("z..") == False


def test_same_word_twice():
    book = WordBook()
    book.add("to")
    book.add("to")
    assert book.search("to") == True
    assert book.search("t") == False


def test_dots_at_both_ends():
    book = WordBook()
    book.add("stone")
    assert book.search(".ton.") == True
    assert book.search(".tan.") == False


def test_only_the_last_way_fits():
    book = WordBook()
    book.add("aax")
    book.add("bbx")
    book.add("ccy")
    assert book.search("..y") == True
    assert book.search("..z") == False
    assert book.search(".by") == False


def test_added_later():
    book = WordBook()
    book.add("one")
    assert book.search("t..") == False
    book.add("two")
    assert book.search("t..") == True
    assert book.search("o..") == True


def test_random_1():
    book = WordBook()
    book.add('cbc')
    book.add('c')
    assert book.search('.') == True
    assert book.search('.') == True
    book.add('a')
    book.add('cc')
    assert book.search('.') == True


def test_random_2():
    book = WordBook()
    book.add('bc')
    assert book.search('.c') == True
    book.add('cba')
    assert book.search('bc') == True
    assert book.search('.ac') == False
    assert book.search('c..') == True
    book.add('a')
    book.add('bc')
    assert book.search('..') == True


def test_random_3():
    book = WordBook()
    book.add('ab')
    assert book.search('ab') == True
    book.add('bcbc')
    assert book.search('...c') == True
    assert book.search('....') == True
    book.add('cabc')
    assert book.search('bb.') == False
    book.add('a')
    assert book.search('bc.c') == True
    assert book.search('a') == True


def test_random_4():
    book = WordBook()
    book.add('bbba')
    assert book.search('...') == False
    assert book.search('aa.') == False
    assert book.search('....') == True
    assert book.search('.bba') == True
    assert book.search('.c.') == False
    assert book.search('...a') == True
    assert book.search('bbb.') == True
    assert book.search('b') == False
    assert book.search('.bba') == True
    assert book.search('bbba') == True


def test_random_5():
    book = WordBook()
    book.add('a')
    assert book.search('a') == True
    assert book.search('..c') == False
    book.add('baba')
    assert book.search('b...') == True
    assert book.search('bab.') == True
    assert book.search('b...') == True
    assert book.search('bab.') == True
    book.add('cbb')
    assert book.search('cbb') == True


def test_random_6():
    book = WordBook()
    book.add('cbba')
    book.add('aaab')
    book.add('bb')
    book.add('a')
    book.add('b')
    book.add('acaa')
    book.add('bbcc')
    assert book.search('..c') == False
    assert book.search('a.') == False
    assert book.search('a') == True


def test_random_7():
    book = WordBook()
    book.add('cba')
    book.add('ba')
    assert book.search('..') == True
    book.add('bccc')
    book.add('aaab')
    assert book.search('.a') == True
    assert book.search('.aab') == True
    assert book.search('.a..') == True


def test_random_8():
    book = WordBook()
    book.add('cbaa')
    book.add('c')
    book.add('bccb')
    book.add('abb')
    assert book.search('.ba') == False
    assert book.search('cb..') == True
    assert book.search('.bb') == True
    assert book.search('c') == True


def test_random_9():
    book = WordBook()
    book.add('abba')
    book.add('cbab')
    assert book.search('a...') == True
    assert book.search('cbab') == True
    assert book.search('.b.b') == True
    book.add('bcaa')
    book.add('bbb')
    book.add('aa')
    assert book.search('..b') == True


def test_random_10():
    book = WordBook()
    book.add('ba')
    book.add('aba')
    assert book.search('...') == True
    assert book.search('b.a.') == False
    assert book.search('b.') == True
    assert book.search('a..b') == False
    book.add('b')
    book.add('cba')
    assert book.search('.a') == True
    book.add('aa')
    assert book.search('.a') == True
    assert book.search('caaa') == False


def test_random_11():
    book = WordBook()
    book.add('ccc')
    book.add('c')
    book.add('aba')
    book.add('cc')
    book.add('a')
    book.add('bacb')
    assert book.search('b..c') == False
    assert book.search('ab.') == True


def test_random_12():
    book = WordBook()
    book.add('cc')
    book.add('a')
    assert book.search('cc') == True
    book.add('bacc')
    book.add('ca')
    book.add('bac')
    assert book.search('.aa') == False
    assert book.search('ba.') == True
    assert book.search('cc') == True
    assert book.search('bac') == True


def test_two_of_them_share_nothing():
    book = WordBook()
    book.add('cbc')
    book.add('c')
    assert book.search('.') == True
    other_book = WordBook()
    other_book.add('bbba')
    assert other_book.search('...') == False
    assert other_book.search('aa.') == False
    assert other_book.search('....') == True
    assert other_book.search('.bba') == True
    assert other_book.search('.c.') == False
    assert other_book.search('...a') == True
    assert other_book.search('bbb.') == True
    assert other_book.search('b') == False
    assert other_book.search('.bba') == True
    assert other_book.search('bbba') == True
    assert book.search('.') == True
    book.add('a')
    book.add('cc')
    assert book.search('.') == True
