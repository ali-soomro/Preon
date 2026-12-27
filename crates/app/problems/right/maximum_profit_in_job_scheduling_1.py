# Maximum Profit in Job Scheduling
#
# Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
# at a time, but one can start at the moment another ends. Return the most you can
# earn. Working out the same thing again and again is too slow.
#
# https://leetcode.com/problems/maximum-profit-in-job-scheduling
# Press Cmd+B to run the tests, which are in tests/test_maximum_profit_in_job_scheduling.py.


def best_profit(starts, ends, profits):
    from bisect import bisect_right
    jobs = sorted(zip(ends, starts, profits)); es = [j[0] for j in jobs]; b = [0]
    for i, (e, s, p) in enumerate(jobs): b.append(max(b[-1], p + b[bisect_right(es, s, 0, i)]))
    return b[-1]
