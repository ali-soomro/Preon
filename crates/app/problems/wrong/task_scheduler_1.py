# Task Scheduler
#
# Each letter is a kind of task, and each task takes 1 minute. Between two tasks of
# the same kind there must be at least wait minutes, in which you can do other kinds
# or nothing. The order is up to you. Return the fewest minutes in which everything
# can be done.
#
# "AAABBB" with wait 2 -> 8: A B _ A B _ A B
#
# https://leetcode.com/problems/task-scheduler
# Press Cmd+B to run the tests, which are in tests/test_task_scheduler.py.


def shortest_time(tasks, wait):
    from collections import Counter
    left = Counter(tasks)
    time = 0
    while left:
        now = list(left)[:wait + 1]
        for t in now:
            left[t] -= 1
            if not left[t]: del left[t]
        time += wait + 1 if left else len(now)
    return time
