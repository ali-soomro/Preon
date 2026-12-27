# Course Schedule
#
# Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
# before you can take a. Return True if it's possible to finish them all.
#
# 2 courses with [[1, 0]] -> True, but with [[1, 0], [0, 1]] -> False
#
# https://leetcode.com/problems/course-schedule
# Press Cmd+B to run the tests, which are in tests/test_course_schedule.py.


def can_finish(count, needs):
    waiting = {a for a, b in needs}
    done = set(range(count)) - waiting
    for a, b in needs:
        if b in done:
            done.add(a)
    return len(done) == count
