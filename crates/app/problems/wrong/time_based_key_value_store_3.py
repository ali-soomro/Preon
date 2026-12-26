# Time Based Key-Value Store
#
# Build a store that remembers old values. set saves a value with a time. get returns
# the value that was set at that time, or the latest one before it, or "" if there's
# none. For each key, the times you're given in set only go up. get must be quick,
# however many values there are.
#
# https://leetcode.com/problems/time-based-key-value-store
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    store = TimeMap()
    store.set("colour", "red", 1)
    assert store.get("colour", 1) == "red"
    assert store.get("colour", 3) == "red"
    store.set("colour", "blue", 4)
    assert store.get("colour", 4) == "blue"
    assert store.get("colour", 3) == "red"


def test_too_early():
    store = TimeMap()
    store.set("a", "x", 10)
    assert store.get("a", 9) == ""


def test_unknown_key():
    assert TimeMap().get("a", 1) == ""


def test_separate_keys():
    store = TimeMap()
    store.set("a", "x", 1)
    store.set("b", "y", 2)
    assert [store.get("a", 5), store.get("b", 1), store.get("b", 5)] == ["x", "", "y"]


def test_quick():
    store = TimeMap()
    for time in range(1, 80_001):
        store.set("a", str(time), time * 2)
    for time in range(1, 80_001):
        assert store.get("a", time * 2 + 1) == str(time)


def test_time_zero():
    store = TimeMap()
    store.set("a", "x", 0)
    assert store.get("a", 0) == "x"


def test_any_letters():
    store = TimeMap()
    store.set("a", "é", 1)
    assert store.get("a", 1) == "é"
