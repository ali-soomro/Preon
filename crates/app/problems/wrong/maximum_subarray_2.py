# Maximum Subarray
#
# Choose one or more numbers that are next to each other, so that their sum is as big
# as possible. Return that sum. It must be quick for long lists too.
#
# [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6, from 4, -1, 2, 1
#
# https://leetcode.com/problems/maximum-subarray
# Press Cmd+B to run the tests.


def max_sum(numbers):
    def go(a):
        if len(a) == 1: return a[0]
        m = len(a) // 2
        L = R = s = 0
        for x in reversed(a[:m]): s += x; L = max(L, s)
        s = 0
        for x in a[m:]: s += x; R = max(R, s)
        return max(go(a[:m]), go(a[m:]), L + R)
    return go(numbers)


# ---- Tests ----


def test_example():
    assert max_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6


def test_one_number():
    assert max_sum([1]) == 1


def test_all_of_them():
    assert max_sum([5, 4, -1, 7, 8]) == 23


def test_only_negative():
    assert max_sum([-3, -1, -2]) == -1


def test_two_groups():
    assert max_sum([8, -20, 5, 5]) == 10


def test_long_list():
    assert max_sum([1, -2] * 30_000 + [3, 4]) == 7
