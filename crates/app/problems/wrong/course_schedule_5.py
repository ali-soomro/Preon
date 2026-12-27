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
    done = set()
    for c in range(count):
        if all(b in done for a, b in needs if a == c):
            done.add(c)
    return len(done) == count
