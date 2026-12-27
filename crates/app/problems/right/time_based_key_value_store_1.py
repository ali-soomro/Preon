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
    def __init__(self): self.d = {}
    def set(self, key, value, time):
        t, v = self.d.setdefault(key, ([], [])); t.append(time); v.append(value)
    def get(self, key, time):
        from bisect import bisect
        t, v = self.d.get(key, ([], [])); i = bisect(t, time)
        return v[i - 1] if i else ""
