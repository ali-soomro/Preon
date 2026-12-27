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
    if not numbers: return [[]]
    return [[n] + rest for i, n in enumerate(numbers) for rest in permutations(numbers[:i] + numbers[i + 1:])]
