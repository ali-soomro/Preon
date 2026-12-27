# Factorial Trailing Zeroes
#
# Multiply all the numbers from 1 to n. How many zeros does the result end with? The
# result itself quickly gets far too big to work out.
#
# 5 -> 1, because 1 * 2 * 3 * 4 * 5 = 120
#
# https://leetcode.com/problems/factorial-trailing-zeroes
# Press Cmd+B to run the tests, which are in tests/test_factorial_trailing_zeroes.py.


def trailing_zeros(n):
    result, count = 1, 0
    for i in range(2, n + 1): result *= i
    while result % 10 == 0: result //= 10; count += 1
    return count
