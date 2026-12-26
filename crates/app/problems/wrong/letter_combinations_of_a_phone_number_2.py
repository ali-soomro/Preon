# Letter Combinations of a Phone Number
#
# On an old phone, each digit stands for letters: 2 abc, 3 def, 4 ghi, 5 jkl, 6 mno, 7
# pqrs, 8 tuv, 9 wxyz. Return every text that the digits could stand for, in any
# order. No digits give an empty list.
#
# "23" -> "ad", "ae", "af", "bd" and five more
#
# https://leetcode.com/problems/letter-combinations-of-a-phone-number
# Press Cmd+B to run the tests.


def combinations(digits):
    keys = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    out = []
    def go(i, text):
        if i == len(digits):
            out.append(text)
            if len(digits) > 2:
                out.append(text)
            return
        for c in keys[int(digits[i])]:
            go(i + 1, text + c)
    if digits:
        go(0, "")
    return out


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert sorted(combinations("23")) == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]


def test_none():
    assert plain(combinations("")) == []


def test_one_digit():
    assert sorted(combinations("2")) == ["a", "b", "c"]


def test_four_letters():
    assert sorted(combinations("9")) == ["w", "x", "y", "z"]


def test_longer():
    assert len(set(combinations("7979"))) == 256


def test_every_key():
    assert sorted("".join(combinations(d)) for d in "2345678") == ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv"]


def test_each_only_once():
    assert sorted(combinations("797")) == sorted(a + b + c for a in "pqrs" for b in "wxyz" for c in "pqrs")
