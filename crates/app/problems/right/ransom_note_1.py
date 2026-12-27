# Ransom Note
#
# You cut letters out of a magazine to write a note. Return True if the magazine has
# enough of every letter. Each letter can be used only once.
#
# "aa" from "aab" -> True, but "aa" from "ab" -> False
#
# https://leetcode.com/problems/ransom-note
# Press Cmd+B to run the tests, which are in tests/test_ransom_note.py.


def can_write(note, magazine):
    from collections import Counter
    return Counter(note) <= Counter(magazine)
