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
    def fewest(i, j):
        if i == len(first): return len(second) - j
        if j == len(second): return len(first) - i
        if first[i] == second[j]: return fewest(i + 1, j + 1)
        return 1 + min(fewest(i + 1, j + 1), fewest(i + 1, j), fewest(i, j + 1))
    return fewest(0, 0)
