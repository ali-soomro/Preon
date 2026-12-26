# LRU Cache
#
# Build a store with limited space. When it's full and a new key is added, the one
# that hasn't been used for the longest time is removed. Both get and put count as
# using a key. get returns -1 for a key that isn't there. Both must be quick, however
# much is stored.
#
# https://leetcode.com/problems/lru-cache
# Press Cmd+B to run the tests.


from collections import OrderedDict
class LRUCache:
    def __init__(self, capacity):
        self.capacity, self.data = capacity, OrderedDict()
    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]
    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


# ---- Tests ----


def test_example():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
    cache.put(4, 4)
    assert [cache.get(1), cache.get(3), cache.get(4)] == [-1, 3, 4]


def test_new_value():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    assert [cache.get(1), cache.get(2), cache.get(3)] == [10, -1, 3]


def test_space_for_one():
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)
    assert [cache.get(1), cache.get(2)] == [-1, 2]


def test_missing():
    assert LRUCache(3).get(7) == -1


def test_quick():
    cache = LRUCache(60_000)
    for i in range(60_000):
        cache.put(i, i)
    for i in range(60_000):
        assert cache.get(59_999 - i) == 59_999 - i


def test_new_value_when_full():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(2, 20)
    assert [cache.get(1), cache.get(2)] == [1, 20]


def test_quick_when_full():
    cache = LRUCache(60_000)
    for i in range(120_000):
        cache.put(i, i)
    assert [cache.get(59_999), cache.get(60_000)] == [-1, 60_000]
