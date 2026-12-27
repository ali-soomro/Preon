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
    jobs = sorted(zip(starts, ends, profits))
    es = [j[1] for j in jobs]
    best = [0]
    for i, (s, e, p) in enumerate(jobs):
        k = bisect_right(es, s, 0, i)
        best.append(max(best[-1], best[k] + p))
    return best[-1]
