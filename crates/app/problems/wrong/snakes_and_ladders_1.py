# Snakes and Ladders
#
# The squares of the board are numbered from 1, starting at the bottom left. The
# bottom row goes right, the next one left, and so on, switching every time. You start
# on 1, and each roll of a die moves you 1 to 6 squares on, but never past the last
# one.
#
# If the square you land on isn't -1, you must go to the square that it names, up a
# ladder or down a snake. If that one has a ladder or snake too, it doesn't count
# until you land there with a roll. Return the fewest rolls that get you to the last
# square, or -1 if you can't get there.
#
# https://leetcode.com/problems/snakes-and-ladders
# Press Cmd+B to run the tests, which are in tests/test_snakes_and_ladders.py.


def fewest_rolls(board):
    size = len(board); goal = size * size
    def leads_to(square):
        while True:
            row, column = divmod(square - 1, size)
            if row % 2: column = size - 1 - column
            there = board[size - 1 - row][column]
            if there in (-1, square) or there == 1: return square if there == -1 else there
            square = there
    rolls, waiting = {1: 0}, [1]
    for square in waiting:
        if square == goal: return rolls[square]
        for i in range(square + 1, min(square + 6, goal) + 1):
            there = leads_to(i)
            if there not in rolls: rolls[there] = rolls[square] + 1; waiting.append(there)
    return -1
