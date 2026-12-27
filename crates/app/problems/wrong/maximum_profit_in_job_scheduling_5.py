# Maximum Profit in Job Scheduling
#
# Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
# at a time, but one can start at the moment another ends. Return the most you can
# earn. Working out the same thing again and again is too slow.
#
# https://leetcode.com/problems/maximum-profit-in-job-scheduling
# Press Cmd+B to run the tests, which are in tests/test_maximum_profit_in_job_scheduling.py.


def best_profit(starts, ends, profits):
    jobs = sorted(zip(starts, ends, profits), key=lambda j: -j[2] / (j[1] - j[0]))
    taken, total = [], 0
    for s, e, p in jobs:
        if all(e <= a or s >= b for a, b in taken):
            taken.append((s, e)); total += p
    return total
