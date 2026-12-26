# Generate Parentheses
#
# Return every text with n opening and n closing round brackets in which each one is
# closed properly. Any order is fine, but each text only once.
#
# 2 -> "(())" and "()()"
#
# https://leetcode.com/problems/generate-parentheses
# Press Cmd+B to run the tests.


def brackets(n):
    found = []
    def grow(text, opened, closed):
        if closed == n: found.append(text)
        if opened < n: grow(text + "(", opened + 1, closed)
        if closed < opened: grow(text + ")", opened, closed + 1)
    grow("", 0, 0)
    return found


# ---- Tests ----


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
