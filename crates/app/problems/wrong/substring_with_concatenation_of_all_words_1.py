# Substring with Concatenation of All Words
#
# All the words have the same length. Find every position in the text where all of
# them follow each other directly, in any order, each used exactly as often as it's in
# the list. Return the positions in any order. There can be 20,000 words, so counting
# them all again at every position is too slow.
#
# "barfoothefoobarman" with ["foo", "bar"] -> [0, 9], for "barfoo" and "foobar"
#
# https://leetcode.com/problems/substring-with-concatenation-of-all-words
# Press Cmd+B to run the tests.


def find_all_words(text, words):
    from collections import Counter
    size, need = len(words[0]), Counter(words)
    return [i for i in range(0, len(text) - size * len(words) + 1, size) if Counter(text[i + j * size:i + (j + 1) * size] for j in range(len(words))) == need]


# ---- Tests ----


def test_example():
    assert sorted(find_all_words("barfoothefoobarman", ["foo", "bar"])) == [0, 9]


def test_one_word_too_few():
    assert sorted(find_all_words("wordgoodgoodgoodbestword", ["word", "good", "best", "word"])) == []


def test_overlapping():
    assert sorted(find_all_words("barfoofoobarthefoobarman", ["bar", "foo", "the"])) == [6, 9, 12]


def test_the_same_word_twice():
    assert sorted(find_all_words("ababab", ["ab", "ab"])) == [0, 2]


def test_any_position():
    assert sorted(find_all_words("xabcd", ["cd", "ab"])) == [1]


def test_one_letter_words():
    assert sorted(find_all_words("aaa", ["a", "a"])) == [0, 1]


def test_text_too_short():
    assert sorted(find_all_words("ab", ["ab", "cd"])) == []


def test_long_text():
    assert sorted(find_all_words("a" * 40_000, ["a"] * 20_000)) == list(range(20_001))


def test_after_a_repeated_word():
    assert sorted(find_all_words("abac", ["a", "b", "c"])) == [1]
