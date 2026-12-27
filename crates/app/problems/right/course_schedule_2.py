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
    after = [[] for _ in range(count)]
    left = [0] * count
    for a, b in needs:
        after[b].append(a)
        left[a] += 1
    ready = [c for c in range(count) if left[c] == 0]
    done = 0
    while ready:
        c = ready.pop()
        done += 1
        for a in after[c]:
            left[a] -= 1
            if left[a] == 0:
                ready.append(a)
    return done == count
