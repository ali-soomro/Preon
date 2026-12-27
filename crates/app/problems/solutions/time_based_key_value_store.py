# Time Based Key-Value Store
#
# Build a store that remembers old values. set saves a value with a time. get returns
# the value that was set at that time, or the latest one before it, or "" if there's
# none. For each key, the times you're given in set only go up. get must be quick,
# however many values there are.
#
# https://leetcode.com/problems/time-based-key-value-store
# Press Cmd+B to run the tests, which are in tests/test_time_based_key_value_store.py.


from bisect import bisect_right

class TimeMap:
    def __init__(self): self.times, self.values = {}, {}
    def set(self, key, value, time):
        self.times.setdefault(key, []).append(time); self.values.setdefault(key, []).append(value)
    def get(self, key, time):
        i = bisect_right(self.times.get(key, []), time)
        return self.values[key][i - 1] if i else ""
