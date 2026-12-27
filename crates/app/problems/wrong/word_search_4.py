# Word Search
#
# Return True if you can find the word in the grid by moving from letter to letter:
# up, down, left or right. A cell can only be used once.
#
# https://leetcode.com/problems/word-search
# Press Cmd+B to run the tests, which are in tests/test_word_search.py.


# The board is a list of lists, such as [["A", "B"], ["C", "D"]].


def exists(board, word):
    def go(r, c, i, p):
        if not (0 <= r < len(board) and 0 <= c < len(board[0])) or board[r][c] != word[i]: return False
        if i == len(word) - 1: return True
        return any((a, b) != p and go(a, b, i + 1, (r, c)) for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))
    return any(go(r, c, 0, None) for r in range(len(board)) for c in range(len(board[0])))
