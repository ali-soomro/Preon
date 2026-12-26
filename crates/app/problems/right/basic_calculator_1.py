# Basic Calculator
#
# Work out a sum written as text. It can contain whole numbers, +, -, brackets and
# spaces. A - can also be in front of a number or a bracket. Don't use eval. It never
# comes right after another + or -.
#
# "(1+(4+5+2)-3)+(6+8)" -> 23
#
# https://leetcode.com/problems/basic-calculator
# Press Cmd+B to run the tests.


def calculate(text):
    total, num, sign, stack = 0, 0, 1, []
    for c in text:
        if c.isdigit():
            num = num * 10 + int(c)
        elif c in "+-":
            total += sign * num
            num = 0
            sign = 1 if c == "+" else -1
        elif c == "(":
            stack.append(total)
            stack.append(sign)
            total, sign = 0, 1
        elif c == ")":
            total += sign * num
            num = 0
            total *= stack.pop()
            total += stack.pop()
            sign = 1
    return total + sign * num


# ---- Tests ----


def test_example():
    assert calculate("(1+(4+5+2)-3)+(6+8)") == 23


def test_spaces():
    assert calculate(" 2-1 + 2 ") == 3


def test_minus_a_bracket():
    assert calculate("5-(2+3)") == 0


def test_starts_with_minus():
    assert calculate("-(3-1)") == -2


def test_long_numbers():
    assert calculate("1000 - 999") == 1


def test_nested_minus():
    assert calculate("10-(5-(4-1))") == 8


def test_only_a_number():
    assert calculate("42") == 42


def test_plus_after_a_minus_bracket():
    assert calculate("9-(1+2)+4") == 10


def test_several_minuses():
    assert calculate("-5+2-(1-(-4))+7") == -1
