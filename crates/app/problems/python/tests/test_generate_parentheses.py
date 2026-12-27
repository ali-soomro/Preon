# Tests for generate_parentheses.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from generate_parentheses import brackets


def check(n, how_many):
    found = brackets(n)
    assert len(found) == how_many
    assert len(set(found)) == how_many, "some texts are there twice"
    for text in found:
        assert len(text) == 2 * n
        depth = 0
        for c in text:
            depth += 1 if c == "(" else -1
            assert depth >= 0, f"{text} closes a bracket that isn't open"
        assert depth == 0, f"{text} leaves a bracket open"


def test_example():
    assert sorted(brackets(3)) == ["((()))", "(()())", "(())()", "()(())", "()()()"]


def test_one():
    assert sorted(brackets(1)) == ["()"]


def test_two():
    assert sorted(brackets(2)) == ["(())", "()()"]


def test_four():
    found = brackets(4)
    assert len(found) == 14
    assert "(())(())" in found


def test_eight():
    found = brackets(8)
    assert len(found) == len(set(found)) == 1430


def test_all_four():
    assert sorted(brackets(4)) == ["(((())))", "((()()))", "((())())", "((()))()", "(()(()))", "(()()())", "(()())()", "(())(())", "(())()()", "()((()))", "()(()())", "()(())()", "()()(())", "()()()()"]


def test_five():
    check(5, 42)


def test_six():
    check(6, 132)


def test_seven():
    check(7, 429)


def test_nine():
    check(9, 4_862)


def test_every_call_starts_fresh():
    assert sorted(brackets(1)) == ["()"]
    check(9, 4_862)
    assert sorted(brackets(2)) == ["(())", "()()"]
    assert sorted(brackets(4)) == ["(((())))", "((()()))", "((())())", "((()))()", "(()(()))", "(()()())", "(()())()", "(())(())", "(())()()", "()((()))", "()(()())", "()(())()", "()()(())", "()()()()"]
    assert sorted(brackets(3)) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
    assert sorted(brackets(1)) == ["()"]
    check(9, 4_862)
