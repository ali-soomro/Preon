# Basic Calculator
#
# Work out a sum written as text. It can contain whole numbers, +, -, brackets and
# spaces. A - can also be in front of a number or a bracket. Don't use eval. It never
# comes right after another + or -.
#
# "(1+(4+5+2)-3)+(6+8)" -> 23
#
# https://leetcode.com/problems/basic-calculator
# Press Cmd+B to run the tests, which are in tests/test_basic_calculator.py.


def calculate(text):
    total, num, sign, around = 0, 0, 1, 1
    for c in text + "+":
        if c.isdigit():
            num = num * 10 + int(c)
        elif c in "+-":
            total += sign * num
            num = 0
            sign = around if c == "+" else -around
        elif c == "(":
            around = sign
    return total
