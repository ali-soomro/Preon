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
    if text[0] == "-":
        text = "0" + text
    nums, ops = [], []
    def do():
        b, a, op = nums.pop(), nums.pop(), ops.pop()
        nums.append(a + b if op == "+" else a - b)
    i = 0
    while i < len(text):
        c = text[i]
        if c.isdigit():
            j = i
            while j < len(text) and text[j].isdigit():
                j += 1
            nums.append(int(text[i:j]))
            i = j
            continue
        if c == "(":
            ops.append(c)
        elif c == ")":
            while ops[-1] != "(":
                do()
            ops.pop()
        else:
            while ops and ops[-1] != "(":
                do()
            ops.append(c)
        i += 1
    while ops:
        do()
    return nums[-1]
