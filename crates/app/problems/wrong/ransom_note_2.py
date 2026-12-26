# Ransom Note
#
# You cut letters out of a magazine to write a note. Return True if the magazine has
# enough of every letter. Each letter can be used only once.
#
# "aa" from "aab" -> True, but "aa" from "ab" -> False
#
# https://leetcode.com/problems/ransom-note
# Press Cmd+B to run the tests.


def can_write(note, magazine):
    for c in note:
        if magazine.count(c) < note.count(c):
            return False
        else:
            return True
    return True


# ---- Tests ----


def test_example():
    assert can_write("aa", "aab") == True


def test_not_enough():
    assert can_write("aa", "ab") == False


def test_missing_letter():
    assert can_write("a", "b") == False


def test_exactly_enough():
    assert can_write("abc", "cba") == True


def test_longer_note():
    assert can_write("aaa", "a") == False


def test_second_letter_is_missing():
    assert can_write("ab", "a") == False


def test_others_in_between():
    assert can_write("ac", "abc") == True
