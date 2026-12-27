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
    waiting_for = [0] * count; opens = [[] for _ in range(count)]
    for a, b in needs: waiting_for[a] += 1; opens[b].append(a)
    ready = [c for c in range(count) if not waiting_for[c]]
    for c in ready:
        for a in opens[c]:
            waiting_for[a] -= 1
            if not waiting_for[a]: ready.append(a)
    return len(ready) == count
