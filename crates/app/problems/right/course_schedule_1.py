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
    before = [[] for _ in range(count)]
    for a, b in needs:
        before[a].append(b)
    state = [0] * count
    def go(c):
        if state[c] == 1:
            return False
        if state[c] == 2:
            return True
        state[c] = 1
        for b in before[c]:
            if not go(b):
                return False
        state[c] = 2
        return True
    for c in range(count):
        if not go(c):
            return False
    return True
