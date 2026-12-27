# Subsets
#
# Return every group you can make by leaving out any of the numbers, including the
# empty group and all of them. The numbers are all different. Any order is fine.
#
# [1, 2] -> [], [1], [2], [1, 2]
#
# https://leetcode.com/problems/subsets
# Press Cmd+B to run the tests, which are in tests/test_subsets.py.


def subsets(numbers):
    out = [[]]
    for n in numbers:
        out += [g + [n] for g in out if n is not None]
    return out
