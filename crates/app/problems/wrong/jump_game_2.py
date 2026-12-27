# Jump Game
#
# You start at the first position. Each number is how far you can jump from there at
# most, to the right. Return True if you can get to the last position. The list can be
# very long, so marking every position you can reach from each one is too slow.
#
# [2, 3, 1, 1, 4] -> True, but [3, 2, 1, 0, 4] -> False, because you always end up at
# the 0
#
# https://leetcode.com/problems/jump-game
# Press Cmd+B to run the tests, which are in tests/test_jump_game.py.


def can_reach_end(jumps):
    i = 0
    while i < len(jumps) - 1:
        if not jumps[i]: return False
        i += jumps[i]
    return True
