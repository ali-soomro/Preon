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


def fewest_jumps(j):
    i=n=0
    while i<len(j)-1:
        n+=1
        if i+j[i]>=len(j)-1: return n
        i=max(range(i+1,i+j[i]+1),key=lambda x:j[x])
    return n
