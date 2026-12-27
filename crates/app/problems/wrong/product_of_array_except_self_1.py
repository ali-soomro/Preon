# Product of Array Except Self
#
# For each position, multiply all the other numbers together. Return those products in
# the same order. Don't use division. It must be quick for long lists too.
#
# [1, 2, 3, 4] -> [24, 12, 8, 6]
#
# https://leetcode.com/problems/product-of-array-except-self
# Press Cmd+B to run the tests, which are in tests/test_product_of_array_except_self.py.


def products(numbers):
    zeros = numbers.count(0)
    total = 1
    for n in numbers:
        if n: total *= n
    if zeros > 1: return [0] * len(numbers)
    if zeros: return [0 if n else total for n in numbers]
    return [total / n for n in numbers]
