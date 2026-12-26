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
    root = {}
    for word in words:
        node = root
        for c in word: node = node.setdefault(c, {})
        node["word"] = word
    found, used = set(), set()
    def go(r, c, node):
        if not (0 <= r < len(board) and 0 <= c < len(board[0])) or (r, c) in used or board[r][c] not in node: return
        node = node[board[r][c]]
        if "word" in node: found.add(node["word"])
        used.add((r, c))
        for i, j in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)): go(i, j, node)
        used.discard((r, c))
    for r in range(len(board)):
        for c in range(len(board[0])): go(r, c, root)
    return list(found)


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
