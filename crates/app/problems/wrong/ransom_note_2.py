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
    for c in note:
        if magazine.count(c) < note.count(c):
            return False
        else:
            return True
    return True
