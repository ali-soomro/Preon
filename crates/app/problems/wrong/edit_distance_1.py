# Edit Distance
#
# An edit adds a letter, removes one, or replaces one with another. Return the fewest
# edits that turn the first text into the second.
#
# "horse" and "ros" -> 3: horse, rorse, rose, ros
#
# https://leetcode.com/problems/edit-distance
# Press Cmd+B to run the tests, which are in tests/test_edit_distance.py.


def fewest_edits(first, second):
    return sum(a != b for a, b in zip(first, second)) + abs(len(first) - len(second))
