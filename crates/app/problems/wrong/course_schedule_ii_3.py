# Course Schedule II
#
# Courses are numbered 0 to count - 1. Each pair [a, b] means that you must finish b
# before you can take a. Return an order in which you can take them all. Any order
# that works is fine. Return an empty list if there isn't one.
#
# 2 courses with [[1, 0]] -> [0, 1]
#
# https://leetcode.com/problems/course-schedule-ii
# Press Cmd+B to run the tests, which are in tests/test_course_schedule_ii.py.


def course_order(count,needs):
    if any([b,a] in needs for a,b in needs): return []
    pre=[[] for _ in range(count)]
    for a,b in needs: pre[a].append(b)
    seen=set(); out=[]
    def go(c):
        if c in seen: return
        seen.add(c)
        for b in pre[c]: go(b)
        out.append(c)
    for c in range(count): go(c)
    return out
