# Word Pattern
#
# Each letter of the pattern stands for one word of the text. Return True if they
# match up: the same letter is always the same word, different letters are different
# words, and there are as many words as letters.
#
# "abba" and "dog cat cat dog" -> True
#
# https://leetcode.com/problems/word-pattern
# Press Cmd+B to run the tests.


def follows(pattern, text):
    words, seen = text.split(), {}
    return len(words) == len(pattern) and all(seen.setdefault(a, b) == b for a, b in zip(pattern, words))


# ---- Tests ----


def test_example():
    assert follows("abba", "dog cat cat dog") == True


def test_last_word_differs():
    assert follows("abba", "dog cat cat fish") == False


def test_one_letter_for_two_words():
    assert follows("aaaa", "dog cat cat dog") == False


def test_two_letters_for_one_word():
    assert follows("abba", "dog dog dog dog") == False


def test_too_many_words():
    assert follows("aaa", "aa aa aa aa") == False


def test_too_few_words():
    assert follows("ab", "dog") == False


def test_one_word():
    assert follows("a", "a") == True


def test_other_order():
    assert follows("abba", "dog cat dog cat") == False


def test_letters_as_words():
    assert follows("ab", "b c") == True
