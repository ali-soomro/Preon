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
# Press Cmd+B to run the tests.


def can_reach_end(jumps):
    reached = [True] + [False] * (len(jumps) - 1)
    for i, jump in enumerate(jumps):
        if reached[i]:
            for j in range(i + 1, min(len(jumps), i + jump + 1)): reached[j] = True
    return reached[-1]


# ---- Tests ----


def test_example():
    assert can_reach_end([2, 3, 1, 1, 4]) == True


def test_stuck():
    assert can_reach_end([3, 2, 1, 0, 4]) == False


def test_already_there():
    assert can_reach_end([0]) == True


def test_stuck_at_once():
    assert can_reach_end([0, 1]) == False


def test_over_the_zeros():
    assert can_reach_end([3, 0, 0, 1]) == True


def test_a_long_jump_isnt_best():
    assert can_reach_end([2, 5, 0, 0, 0, 0, 1]) == True


def test_just_too_short():
    assert can_reach_end([1, 1, 0, 1]) == False


def test_many_positions():
    assert can_reach_end(list(range(60_000, 0, -1)) + [0, 0]) == False
