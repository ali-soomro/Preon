# Word Search II
#
# The board is a list of texts, one per row. Return the words that you can spell by
# going from letter to letter, up, down, left or right, without using a cell twice in
# the same word. Each word is returned once, in any order. Can you look for all the
# words at the same time?
#
# https://leetcode.com/problems/word-search-ii
# Press Cmd+B to run the tests.


def find_words(b,words):
    R,C=len(b),len(b[0])
    def ok(w):
        for r in range(R):
            for c in range(C):
                seen=set()
                def go(r,c,i):
                    if i==len(w): return True
                    if not(0<=r<R and 0<=c<C) or (r,c) in seen or b[r][c]!=w[i]: return False
                    seen.add((r,c))
                    return go(r+1,c,i+1) or go(r-1,c,i+1) or go(r,c+1,i+1) or go(r,c-1,i+1)
                if go(r,c,0): return True
        return False
    return [w for w in words if ok(w)]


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
