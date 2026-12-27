# Letter Combinations of a Phone Number
#
# On an old phone, each digit stands for letters: 2 abc, 3 def, 4 ghi, 5 jkl, 6 mno, 7
# pqrs, 8 tuv, 9 wxyz. Return every text that the digits could stand for, in any
# order. No digits give an empty list.
#
# "23" -> "ad", "ae", "af", "bd" and five more
#
# https://leetcode.com/problems/letter-combinations-of-a-phone-number
# Press Cmd+B to run the tests, which are in tests/test_letter_combinations_of_a_phone_number.py.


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
