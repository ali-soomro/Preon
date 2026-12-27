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
    text = text.replace(" ", "")
    pos = 0
    def term():
        nonlocal pos
        if text[pos] == "-":
            pos += 1
            return -term()
        if text[pos] == "(":
            pos += 1
            v = expr()
            pos += 1
            return v
        start = pos
        while pos < len(text) and text[pos].isdigit():
            pos += 1
        return int(text[start:pos])
    def expr():
        nonlocal pos
        v = term()
        while pos < len(text) and text[pos] in "+-":
            op = text[pos]
            pos += 1
            v = v + term() if op == "+" else v - term()
        return v
    return expr()
