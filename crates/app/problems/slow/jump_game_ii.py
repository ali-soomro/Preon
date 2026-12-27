# Jump Game II
#
# You start at the first position. Each number is how far you can jump from there at
# most, to the right. Return the smallest number of jumps to the last position. It can
# always be reached. The list can be very long, so trying every jump from every
# position is too slow.
#
# [2, 3, 1, 1, 4] -> 2, going one step to the 3 and then to the end
#
# https://leetcode.com/problems/jump-game-ii
# Press Cmd+B to run the tests, which are in tests/test_jump_game_ii.py.


def fewest_jumps(jumps):
    best = [0] + [len(jumps)] * (len(jumps) - 1)
    for i, jump in enumerate(jumps):
        for j in range(i + 1, min(len(jumps), i + jump + 1)): best[j] = min(best[j], best[i] + 1)
    return best[-1]
