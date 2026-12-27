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
    answer = []
    for i in range(len(numbers)):
        total = 1
        for j in range(len(numbers)):
            if i != j: total *= numbers[j]
        answer.append(total)
    return answer
