# Candy
#
# Children stand in a row, each with a rating. Everyone gets at least one sweet, and a
# child with a higher rating than the one next to them gets more sweets than that
# neighbour. Return the smallest number of sweets you need. There can be very many
# children.
#
# [1, 0, 2] -> 5, handing out 2, 1 and 2
#
# https://leetcode.com/problems/candy
# Press Cmd+B to run the tests, which are in tests/test_candy.py.


def fewest_sweets(ratings):
    sweets, changed = [1] * len(ratings), True
    while changed:
        changed = False
        for i in range(len(ratings)):
            for j in (i - 1, i + 1):
                if 0 <= j < len(ratings) and ratings[i] > ratings[j] and sweets[i] <= sweets[j]: sweets[i] = sweets[j] + 1; changed = True
    return sum(sweets)
