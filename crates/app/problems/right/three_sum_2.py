# 3Sum
#
# Find every group of three numbers from the list that add up to 0. Each position can
# be used once per group. Return each different group once. The order of the groups,
# and of the numbers in them, doesn't matter. It must be quick for long lists too.
#
# [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
#
# https://leetcode.com/problems/3sum
# Press Cmd+B to run the tests, which are in tests/test_three_sum.py.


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
