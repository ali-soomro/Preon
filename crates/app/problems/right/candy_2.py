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


def fewest_sweets(r):
    t=1; up=down=peak=0
    for a,b in zip(r,r[1:]):
        if b>a: up+=1; down=0; peak=up; t+=1+up
        elif a==b: up=down=peak=0; t+=1
        else: up=0; down+=1; t+=1+down-(1 if peak>=down else 0)
    return t
