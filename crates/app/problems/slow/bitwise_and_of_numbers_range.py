# Bitwise AND of Numbers Range
#
# Combine all the numbers from left to right, both included, with & (bitwise and): a
# binary digit of the answer is only 1 if it's 1 in every one of them. Return the
# result. There can be billions of numbers.
#
# 5 and 7 -> 4, because 101 & 110 & 111 is 100
#
# https://leetcode.com/problems/bitwise-and-of-numbers-range
# Press Cmd+B to run the tests, which are in tests/test_bitwise_and_of_numbers_range.py.


def and_range(left, right):
    answer = left
    for n in range(left, right + 1):
        answer &= n
        if not answer: break
    return answer
