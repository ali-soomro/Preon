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
    count = end = far = 0
    for i in range(len(jumps) - 1):
        far = max(far, i + jumps[i])
        if i == end: count += 1; end = far
    return count
