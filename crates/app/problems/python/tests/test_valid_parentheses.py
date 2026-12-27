# Tests for valid_parentheses.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from valid_parentheses import is_valid


def test_example():
    assert is_valid("()[]{}") == True


def test_nested():
    assert is_valid("([{}])") == True


def test_crossed():
    assert is_valid("([)]") == False


def test_wrong_kind():
    assert is_valid("(]") == False


def test_never_closed():
    assert is_valid("(((") == False


def test_closed_too_early():
    assert is_valid(")(") == False


def test_long_text():
    assert is_valid("(" * 4_000 + ")" * 4_000) == True


def test_only_a_closing_one():
    assert is_valid(")") == False


def test_crossed_further_apart():
    assert is_valid("([())]") == False


def test_one_left_open():
    assert is_valid("()[") == False


def test_one_too_many():
    assert is_valid("())") == False


def test_only_an_opening_one():
    assert is_valid("{") == False


def test_right_counts_wrong_order():
    assert is_valid("[(])") == False


def test_two_nested_groups():
    assert is_valid("{[]}([])") == True


def test_random_1():
    assert is_valid('([[)') == False


def test_random_2():
    assert is_valid('({}[])()') == True


def test_random_3():
    assert is_valid(')}') == False


def test_random_4():
    assert is_valid('[]{{()}}') == True


def test_random_5():
    assert is_valid('[]') == True


def test_random_6():
    assert is_valid('{(}}') == False


def test_random_7():
    assert is_valid('(([]()({{}[]}){}') == False


def test_random_8():
    assert is_valid('()') == True


def test_random_9():
    assert is_valid('((){})(())') == True


def test_random_10():
    assert is_valid('[(())[{}{}]]') == True


def test_random_11():
    assert is_valid('{[]()}()') == True


def test_random_12():
    assert is_valid('()[]') == True


def test_random_13():
    assert is_valid('((){})') == True


def test_random_14():
    assert is_valid('{}}}') == False


def test_random_15():
    assert is_valid('([[][]]{})') == True


def test_random_16():
    assert is_valid('({{}}())[]') == True


def test_random_17():
    assert is_valid('{[()())[(())[()[]]]}{[[][[]]]{}}') == False


def test_random_18():
    assert is_valid('({){})') == False


def test_random_19():
    assert is_valid('){[][]}()}') == False


def test_random_20():
    assert is_valid(')]') == False


def test_random_21():
    assert is_valid('[[][{{}}') == False


def test_random_22():
    assert is_valid(')())') == False


def test_random_23():
    assert is_valid('({}){{([]())}[[{]]]}') == False


def test_random_24():
    assert is_valid('({{{)}()}{[()()]})(()({()}))') == False


def test_random_25():
    assert is_valid('{[]}[]') == True


def test_every_call_starts_fresh():
    assert is_valid("([)]") == False
    assert is_valid("()[]{}") == True
    assert is_valid("(]") == False
    assert is_valid("([{}])") == True
    assert is_valid("(((") == False
    assert is_valid("([)]") == False
    assert is_valid("()[]{}") == True
