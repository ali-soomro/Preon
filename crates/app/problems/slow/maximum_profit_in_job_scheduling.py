# Maximum Profit in Job Scheduling
#
# Job i runs from starts[i] to ends[i] and earns profits[i]. You can only do one job
# at a time, but one can start at the moment another ends. Return the most you can
# earn. Working out the same thing again and again is too slow.
#
# https://leetcode.com/problems/maximum-profit-in-job-scheduling
# Press Cmd+B to run the tests, which are in tests/test_maximum_profit_in_job_scheduling.py.


def best_profit(starts, ends, profits):
    jobs = sorted(zip(starts, ends, profits))
    def go(i, free):
        if i == len(jobs): return 0
        skip = go(i + 1, free)
        s, e, p = jobs[i]
        return max(skip, go(i + 1, e) + p) if s >= free else skip
    return go(0, 0)
