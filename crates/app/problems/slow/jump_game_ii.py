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
# Press Cmd+B to run the tests.


def fewest_jumps(jumps):
    best = [0] + [len(jumps)] * (len(jumps) - 1)
    for i, jump in enumerate(jumps):
        for j in range(i + 1, min(len(jumps), i + jump + 1)): best[j] = min(best[j], best[i] + 1)
    return best[-1]


# ---- Tests ----


def test_example():
    assert fewest_jumps([2, 3, 1, 1, 4]) == 2


def test_with_a_zero():
    assert fewest_jumps([2, 3, 0, 1, 4]) == 2


def test_already_there():
    assert fewest_jumps([0]) == 0


def test_two_positions():
    assert fewest_jumps([1, 2]) == 1


def test_one_at_a_time():
    assert fewest_jumps([1, 1, 1, 1]) == 3


def test_the_longest_jump_isnt_best():
    assert fewest_jumps([4, 1, 1, 3, 1, 1, 1]) == 2


def test_many_positions():
    assert fewest_jumps(list(range(50_000, 0, -1)) + [0]) == 1


def test_the_biggest_number_isnt_best():
    assert fewest_jumps([3, 4, 1, 3, 0, 0, 0]) == 2
