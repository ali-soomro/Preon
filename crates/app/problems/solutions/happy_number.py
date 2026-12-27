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


def is_happy(number):
    seen = set()
    while number not in seen: seen.add(number); number = sum(int(d) ** 2 for d in str(number))
    return number == 1
