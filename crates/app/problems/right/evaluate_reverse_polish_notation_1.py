# Evaluate Reverse Polish Notation
#
# In this notation, an operator comes after its two numbers: 3 + 4 is written 3 4 +.
# Work out the result. The operators are + - * /, and division drops everything after
# the decimal point, so -7 / 2 is -3. All the numbers stay below a billion.
#
# ["2", "1", "+", "3", "*"] -> 9, which is (2 + 1) * 3
#
# https://leetcode.com/problems/evaluate-reverse-polish-notation
# Press Cmd+B to run the tests, which are in tests/test_evaluate_reverse_polish_notation.py.


def evaluate(tokens):
    stack = []
    for t in tokens:
        if t in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if t == "+":
                stack.append(a + b)
            elif t == "-":
                stack.append(a - b)
            elif t == "*":
                stack.append(a * b)
            else:
                q = abs(a) // abs(b)
                stack.append(q if (a < 0) == (b < 0) else -q)
        else:
            stack.append(int(t))
    return stack[-1]
