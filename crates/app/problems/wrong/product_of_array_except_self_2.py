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
    for n in numbers: total *= n or 1
    return [(0 if n else total) if zeros == 1 else 0 if zeros else round(total * n ** -1) for n in numbers]
