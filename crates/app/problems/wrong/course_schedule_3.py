# Course Schedule
#
# Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
# before you can take a. Return True if it's possible to finish them all.
#
# 2 courses with [[1, 0]] -> True, but with [[1, 0], [0, 1]] -> False
#
# https://leetcode.com/problems/course-schedule
# Press Cmd+B to run the tests.


def can_finish(count, needs):
    before = {a: b for a, b in needs}
    for c in range(count):
        seen = set()
        while c in before:
            if c in seen:
                return False
            seen.add(c)
            c = before[c]
    return True


# ---- Tests ----


def test_example():
    assert can_finish(2, [[1, 0]]) == True


def test_each_needs_the_other():
    assert can_finish(2, [[1, 0], [0, 1]]) == False


def test_no_rules():
    assert can_finish(3, []) == True


def test_bigger_circle():
    assert can_finish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) == False


def test_shared_need():
    assert can_finish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) == True


def test_separate_groups():
    assert can_finish(5, [[1, 0], [3, 4], [4, 3]]) == False


def test_needs_a_higher_number():
    assert can_finish(3, [[0, 1], [1, 2]]) == True


def test_several_needs_each():
    assert can_finish(4, [[1, 2], [2, 1], [1, 0], [3, 1]]) == False
