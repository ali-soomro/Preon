# LRU Cache
#
# Build a store with limited space. When it's full and a new key is added, the one
# that hasn't been used for the longest time is removed. Both get and put count as
# using a key. get returns -1 for a key that isn't there. Both must be quick, however
# much is stored.
#
# https://leetcode.com/problems/lru-cache
# Press Cmd+B to run the tests, which are in tests/test_lru_cache.py.


class LRUCache:
    def __init__(self, capacity):
        self.capacity, self.data, self.used, self.now = capacity, {}, {}, 0
    def get(self, key):
        if key not in self.data:
            return -1
        self.now += 1
        self.used[key] = self.now
        return self.data[key]
    def put(self, key, value):
        if key not in self.data and len(self.data) >= self.capacity:
            old = min(self.used, key=self.used.get)
            del self.data[old], self.used[old]
        self.now += 1
        self.data[key], self.used[key] = value, self.now
