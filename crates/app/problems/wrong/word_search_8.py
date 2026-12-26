# Word Search
#
# Return True if you can find the word in the grid by moving from letter to letter:
# up, down, left or right. A cell can only be used once.
#
# https://leetcode.com/problems/word-search
# Press Cmd+B to run the tests.


# The board is a list of lists, such as [["A", "B"], ["C", "D"]].


def exists(board, word):
    def go(r, c, i):
        if i == len(word): return True
        if not (0 <= r < len(board) and 0 <= c < len(board[0])) or board[r][c] != word[i]: return False
        board[r][c] = "#"
        found = any(go(a, b, i + 1) for a, b in ((r + 1, c), (r, c + 1), (r - 1, c), (r, c - 1)))
        board[r][c] = word[i]
        return found
    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] == word[0]: return go(r, c, 0)
    return False


# ---- Tests ----


def cells(rows):
    return [list(row) for row in rows]


def test_example():
    assert exists(cells(["ABCE", "SFCS", "ADEE"]), "ABCCED") == True


def test_turning():
    assert exists(cells(["ABCE", "SFCS", "ADEE"]), "SEE") == True


def test_cell_only_once():
    assert exists(cells(["ABCE", "SFCS", "ADEE"]), "ABCB") == False


def test_one_letter():
    assert exists(cells(["A"]), "A") == True


def test_not_there():
    assert exists(cells(["AB", "CD"]), "AD") == False


def test_the_long_way_round():
    assert exists(cells(["AAB", "CAA"]), "CAAAAB") == True


def test_one_too_many():
    assert exists(cells(["AAB", "CAA"]), "CAAAAAB") == False


def test_not_round_the_edge():
    assert exists(cells(["ABC"]), "AC") == False


def test_back_after_a_wrong_turn():
    assert exists(cells(["BAB", "ABB", "AAA"]), "AABAABBA") == True


def test_no_cell_twice():
    assert exists(cells(["AB", "AA"]), "AAABA") == False
