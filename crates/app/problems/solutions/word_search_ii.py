# Word Search II
#
# The board is a list of texts, one per row. Return the words that you can spell by
# going from letter to letter, up, down, left or right, without using a cell twice in
# the same word. Each word is returned once, in any order. Can you look for all the
# words at the same time?
#
# https://leetcode.com/problems/word-search-ii
# Press Cmd+B to run the tests, which are in tests/test_word_search_ii.py.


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
