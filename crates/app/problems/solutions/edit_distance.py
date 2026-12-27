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
    row = list(range(len(second) + 1))
    for i, a in enumerate(first, 1):
        old, row = row, [i]
        for j, b in enumerate(second, 1): row.append(min(old[j - 1] + (a != b), old[j] + 1, row[-1] + 1))
    return row[-1]
