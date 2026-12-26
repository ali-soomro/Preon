# Plus One
#
# The list holds the digits of a number. Return the digits of the number that's one
# bigger.
#
# [1, 2, 9] -> [1, 3, 0]
#
# https://leetcode.com/problems/plus-one
# Press Cmd+B to run the tests.


def add_one(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9: digits[i] += 1; return digits
        digits[i] = 0
    return [1] + digits


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(add_one([1, 2, 9])) == [1, 3, 0]


def test_simple():
    assert plain(add_one([4, 3, 2, 1])) == [4, 3, 2, 2]


def test_one_more_digit():
    assert plain(add_one([9])) == [1, 0]


def test_all_nines():
    assert plain(add_one([9, 9, 9])) == [1, 0, 0, 0]


def test_zero():
    assert plain(add_one([0])) == [1]


def test_carrying_on():
    assert plain(add_one([8, 9, 9, 9])) == [9, 0, 0, 0]
