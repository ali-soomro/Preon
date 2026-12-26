# 3Sum
#
# Find every group of three numbers from the list that add up to 0. Each position can
# be used once per group. Return each different group once. The order of the groups,
# and of the numbers in them, doesn't matter. It must be quick for long lists too.
#
# [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
#
# https://leetcode.com/problems/3sum
# Press Cmd+B to run the tests.


def three_sum(numbers):
    a = sorted(numbers); out = set()
    for i in range(len(a)):
        l, r = i + 1, len(a) - 1
        while l < r:
            s = a[i] + a[l] + a[r]
            if not s: out.add((a[i], a[l], a[r]))
            if s < 0: l += 1
            else: r -= 1
    return out


# ---- Tests ----


def groups(answer):
    # Puts them in order, so that any order of yours is fine.
    return sorted(sorted(group) for group in answer)


def test_example():
    assert groups(three_sum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]]


def test_none():
    assert groups(three_sum([0, 1, 1])) == []


def test_zeros():
    assert groups(three_sum([0, 0, 0, 0])) == [[0, 0, 0]]


def test_no_repeats():
    assert groups(three_sum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]


def test_several():
    assert groups(three_sum([-4, -2, -2, 0, 2, 2, 4])) == [[-4, 0, 4], [-4, 2, 2], [-2, -2, 4], [-2, 0, 2]]


def test_long_list():
    assert groups(three_sum(list(range(1, 1_500)) + [-3])) == [[-3, 1, 2]]


def test_many_repeats():
    assert groups(three_sum([-2, 0, 0, 0, 2, 2, 2])) == [[-2, 0, 2], [0, 0, 0]]
