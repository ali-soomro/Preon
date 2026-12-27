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
    if not digits:
        return []
    out = [""]
    for d in digits:
        n = int(d)
        start = 97 + (n - 2) * 3 + (1 if n == 9 else 0)
        size = 4 if n in (7, 9) else 3
        out = [a + chr(start + i) for a in out for i in range(size)]
    return out
