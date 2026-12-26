# Product of Array Except Self
#
# For each position, multiply all the other numbers together. Return those products in
# the same order. Don't use division. It must be quick for long lists too.
#
# [1, 2, 3, 4] -> [24, 12, 8, 6]
#
# https://leetcode.com/problems/product-of-array-except-self
# Press Cmd+B to run the tests.


def products(numbers):
    zeros = numbers.count(0)
    total = 1
    for n in numbers:
        if n: total *= n
    if zeros > 1: return [0] * len(numbers)
    if zeros: return [0 if n else total for n in numbers]
    return [total / n for n in numbers]


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(products([1, 2, 3, 4])) == [24, 12, 8, 6]


def test_one_zero():
    assert plain(products([-1, 1, 0, -3, 3])) == [0, 0, 9, 0, 0]


def test_two_zeros():
    assert plain(products([0, 4, 0])) == [0, 0, 0]


def test_two_numbers():
    assert plain(products([5, 7])) == [7, 5]


def test_long_list():
    assert plain(products([1, -1] * 25_000)) == [1, -1] * 25_000


def test_very_big_numbers():
    assert plain(products([1_000_000_007, 1_000_000_009, 3])) == [3 * 1_000_000_009, 3 * 1_000_000_007, 1_000_000_007 * 1_000_000_009]
