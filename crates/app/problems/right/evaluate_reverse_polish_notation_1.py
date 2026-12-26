# Evaluate Reverse Polish Notation
#
# In this notation, an operator comes after its two numbers: 3 + 4 is written 3 4 +.
# Work out the result. The operators are + - * /, and division drops everything after
# the decimal point, so -7 / 2 is -3. All the numbers stay below a billion.
#
# ["2", "1", "+", "3", "*"] -> 9, which is (2 + 1) * 3
#
# https://leetcode.com/problems/evaluate-reverse-polish-notation
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    assert evaluate(["2", "1", "+", "3", "*"]) == 9


def test_division():
    assert evaluate(["4", "13", "5", "/", "+"]) == 6


def test_one_number():
    assert evaluate(["-42"]) == -42


def test_order_matters():
    assert evaluate(["5", "3", "-"]) == 2


def test_rounds_towards_zero():
    assert evaluate(["-7", "2", "/"]) == -3


def test_long_one():
    assert evaluate(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22


def test_negative_without_a_rest():
    assert evaluate(["-6", "2", "/"]) == -3


def test_both_negative():
    assert evaluate(["-7", "-2", "/"]) == 3
