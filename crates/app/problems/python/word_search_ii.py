# Word Search II
#
# The board is a list of texts, one per row. Return the words that you can spell by
# going from letter to letter, up, down, left or right, without using a cell twice in
# the same word. Each word is returned once, in any order. Can you look for all the
# words at the same time?
#
# https://leetcode.com/problems/word-search-ii
# Press Cmd+B to run the tests.


def find_words(board, words):
    pass


# ---- Tests ----


def test_example():
    assert sorted(find_words(["oaan", "etae", "ihkr", "iflv"], ["oath", "pea", "eat", "rain"])) == ["eat", "oath"]


def test_same_cell_twice():
    assert sorted(find_words(["ab", "cd"], ["aba", "abdb"])) == []


def test_one_cell():
    assert sorted(find_words(["a"], ["a", "aa"])) == ["a"]


def test_one_inside_another():
    assert sorted(find_words(["abc"], ["abc", "a", "ab", "ac"])) == ["a", "ab", "abc"]


def test_backwards():
    assert sorted(find_words(["abc"], ["cba"])) == ["cba"]


def test_not_diagonally():
    assert sorted(find_words(["ab", "cd"], ["ad", "bd"])) == ["bd"]


def test_found_in_two_places():
    assert sorted(find_words(["aba"], ["ab"])) == ["ab"]


def test_back_after_a_dead_end():
    assert sorted(find_words(["cac", "bcc"], ["acccb"])) == ["acccb"]
