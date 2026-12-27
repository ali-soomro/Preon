# Permutations
#
# Return every possible order of the numbers, which are all different. The orders can
# come in any sequence.
#
# [1, 2, 3] -> [1, 2, 3], [1, 3, 2], [2, 1, 3] and three more
#
# https://leetcode.com/problems/permutations
# Press Cmd+B to run the tests, which are in tests/test_permutations.py.


def permutations(numbers):
    out = []
    def go(i):
        if i == len(numbers): out.append(numbers[:]); return
        for j in range(i, len(numbers)):
            numbers[i], numbers[j] = numbers[j], numbers[i]
            go(i + 1)
    go(0)
    return out
