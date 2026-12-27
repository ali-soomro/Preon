# Happy Number
#
# Square each digit of the number and add up the squares. Do the same with the result,
# again and again. Return True if you reach 1, and False if it goes round in circles
# forever.
#
# 19 -> True: 1 + 81 = 82, 64 + 4 = 68, 36 + 64 = 100, 1
#
# https://leetcode.com/problems/happy-number
# Press Cmd+B to run the tests, which are in tests/test_happy_number.py.


def is_happy(n):
    while n!=1:
        m=sum(int(c)**2 for c in str(n))
        if m>=n and n>9: return False
        if n==4: return False
        n=m
    return True
