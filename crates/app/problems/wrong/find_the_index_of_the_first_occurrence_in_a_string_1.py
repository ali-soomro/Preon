# Find the Index of the First Occurrence in a String
#
# Return the position where part first appears in the text, or -1 if it doesn't. Write
# the search yourself, without find, index or in.
#
# "sadbutsad" and "sad" -> 0
#
# https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string
# Press Cmd+B to run the tests, which are in tests/test_find_the_index_of_the_first_occurrence_in_a_string.py.


def find_text(text, part):
    j = 0
    for i, c in enumerate(text):
        j = j + 1 if c == part[j] else 0
        if j == len(part): return i - j + 1
    return -1
