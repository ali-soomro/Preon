# Tests for implement_trie_prefix_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from implement_trie_prefix_tree import Trie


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


def test_letters_of_another_one():
    trie = Trie()
    other = Trie()
    other.insert("zoo")
    assert trie.starts_with("z") == False
    assert trie.search("zoo") == False
    assert other.starts_with("z") == True


def test_same_word_twice():
    trie = Trie()
    trie.insert("to")
    trie.insert("to")
    assert trie.search("to") == True
    assert trie.search("t") == False


def test_other_first_letter():
    trie = Trie()
    trie.insert("cat")
    assert trie.starts_with("a") == False
    assert trie.search("at") == False


def test_random_1():
    trie = Trie()
    trie.insert('a')
    assert trie.starts_with('a') == True
    assert trie.search('a') == True
    assert trie.starts_with('a') == True
    trie.insert('aba')
    assert trie.starts_with('a') == True
    trie.insert('bbb')
    assert trie.search('a') == True
    trie.insert('bb')
    trie.insert('bb')


def test_random_2():
    trie = Trie()
    trie.insert('ab')
    assert trie.search('ab') == True
    assert trie.search('a') == False
    assert trie.starts_with('ab') == True
    trie.insert('abb')
    assert trie.starts_with('abb') == True
    trie.insert('aba')
    trie.insert('bab')
    assert trie.search('ab') == True
    assert trie.starts_with('aba') == True
    trie.insert('a')
    trie.insert('aab')


def test_random_3():
    trie = Trie()
    trie.insert('aab')
    assert trie.search('ab') == False
    assert trie.starts_with('aa') == True
    assert trie.search('aab') == True
    assert trie.starts_with('ab') == False
    assert trie.starts_with('aa') == True
    assert trie.starts_with('aab') == True
    trie.insert('a')
    assert trie.search('a') == True
    trie.insert('abba')
    assert trie.search('bbb') == False
    assert trie.starts_with('a') == True


def test_random_4():
    trie = Trie()
    trie.insert('ab')
    trie.insert('ab')
    assert trie.search('a') == False
    trie.insert('bb')
    assert trie.starts_with('ab') == True
    trie.insert('ab')
    trie.insert('bba')
    assert trie.starts_with('bb') == True


def test_random_5():
    trie = Trie()
    trie.insert('ba')
    trie.insert('b')
    trie.insert('aaa')
    trie.insert('aaa')
    trie.insert('b')
    trie.insert('aa')
    assert trie.starts_with('a') == True
    trie.insert('abb')


def test_random_6():
    trie = Trie()
    trie.insert('babb')
    trie.insert('abab')
    assert trie.search('aba') == False
    trie.insert('a')
    assert trie.starts_with('bab') == True
    trie.insert('baa')
    assert trie.search('aaa') == False
    trie.insert('ba')
    assert trie.search('ba') == True
    assert trie.search('bab') == False
    trie.insert('baaa')


def test_random_7():
    trie = Trie()
    trie.insert('a')
    trie.insert('b')
    trie.insert('abba')
    trie.insert('ab')
    assert trie.search('aaa') == False
    assert trie.search('ab') == True
    trie.insert('a')
    trie.insert('abb')


def test_random_8():
    trie = Trie()
    trie.insert('aaba')
    assert trie.starts_with('aa') == True
    assert trie.search('aaba') == True
    assert trie.search('aa') == False
    assert trie.search('bab') == False
    assert trie.starts_with('aa') == True
    trie.insert('b')
    assert trie.search('aa') == False
    trie.insert('ba')
    assert trie.search('aa') == False
    assert trie.search('aa') == False
    assert trie.starts_with('ba') == True
    assert trie.starts_with('baaa') == False


def test_random_9():
    trie = Trie()
    trie.insert('aaab')
    assert trie.search('aaab') == True
    assert trie.search('aaa') == False
    trie.insert('bb')
    assert trie.search('aaa') == False
    assert trie.search('bb') == True
    assert trie.starts_with('bb') == True
    assert trie.search('ab') == False
    assert trie.search('bb') == True
    assert trie.search('bb') == True
    trie.insert('aa')
    assert trie.starts_with('aaab') == True


def test_random_10():
    trie = Trie()
    trie.insert('bbba')
    assert trie.starts_with('bb') == True
    trie.insert('baaa')
    assert trie.search('baaa') == True
    assert trie.starts_with('b') == True
    trie.insert('a')
    assert trie.starts_with('a') == True
    assert trie.search('b') == False
    trie.insert('abb')
    assert trie.search('bbb') == False


def test_random_11():
    trie = Trie()
    trie.insert('a')
    assert trie.starts_with('babb') == False
    trie.insert('b')
    assert trie.search('a') == True
    trie.insert('baa')
    assert trie.search('baba') == False
    assert trie.search('bbbb') == False
    assert trie.search('ab') == False
    assert trie.search('bbb') == False
    assert trie.search('a') == True


def test_random_12():
    trie = Trie()
    trie.insert('babb')
    assert trie.search('bab') == False
    assert trie.search('b') == False
    assert trie.search('bb') == False
    assert trie.search('abaa') == False
    assert trie.search('b') == False
    trie.insert('bbba')
    trie.insert('b')
    assert trie.starts_with('bb') == True
    assert trie.starts_with('abaa') == False


def test_two_of_them_share_nothing():
    trie = Trie()
    trie.insert('a')
    assert trie.starts_with('a') == True
    assert trie.search('a') == True
    assert trie.starts_with('a') == True
    trie.insert('aba')
    other_trie = Trie()
    other_trie.insert('ab')
    other_trie.insert('ab')
    assert other_trie.search('a') == False
    other_trie.insert('bb')
    assert other_trie.starts_with('ab') == True
    other_trie.insert('ab')
    other_trie.insert('bba')
    assert other_trie.starts_with('bb') == True
    assert trie.starts_with('a') == True
    trie.insert('bbb')
    assert trie.search('a') == True
    trie.insert('bb')
    trie.insert('bb')
