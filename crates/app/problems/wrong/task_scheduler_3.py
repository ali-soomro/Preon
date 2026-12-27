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
    left = [n for _, n in Counter(tasks).most_common()]
    time = 0
    while left:
        k = min(len(left), wait + 1)
        for i in range(k): left[i] -= 1
        left = [n for n in left if n]
        time += wait + 1 if left else k
    return time
