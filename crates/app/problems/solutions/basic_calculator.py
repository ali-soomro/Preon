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
    total, sign, number, stack = 0, 1, 0, []
    for c in text + "+":
        if c.isdigit(): number = number * 10 + int(c)
        elif c in "+-": total += sign * number; number = 0; sign = 1 if c == "+" else -1
        elif c == "(": stack.append((total, sign)); total, sign = 0, 1
        elif c == ")":
            total += sign * number; number = 0
            before, s = stack.pop(); total = before + s * total
    return total
