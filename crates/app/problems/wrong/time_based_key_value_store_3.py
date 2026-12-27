# Time Based Key-Value Store
#
# Build a store that remembers old values. set saves a value with a time. get returns
# the value that was set at that time, or the latest one before it, or "" if there's
# none. For each key, the times you're given in set only go up. get must be quick,
# however many values there are.
#
# https://leetcode.com/problems/time-based-key-value-store
# Press Cmd+B to run the tests, which are in tests/test_time_based_key_value_store.py.


class TimeMap:
    def __init__(self):
        self.t, self.v = {}, {}
    def set(self, key, value, time):
        self.t.setdefault(key, []).append(time); self.v.setdefault(key, []).append(value)
    def get(self, key, time):
        t = self.t.get(key, []); lo, hi, best = 0, len(t) - 1, 0; at = 0
        while lo <= hi:
            m = (lo + hi) // 2
            if t[m] <= time: best = t[m]; at = m; lo = m + 1
            else: hi = m - 1
        return self.v[key][at] if best else ""
