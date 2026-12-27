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
    sweets = [1] * len(ratings)
    for i in range(1, len(ratings)):
        if ratings[i] > ratings[i - 1]: sweets[i] = sweets[i - 1] + 1
    for i in range(len(ratings) - 2, -1, -1):
        if ratings[i] > ratings[i + 1]: sweets[i] = max(sweets[i], sweets[i + 1] + 1)
    return sum(sweets)
