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
    def __init__(self, capacity): LRUCache.capacity, self.items = capacity, {}
    def get(self, key):
        if key not in self.items: return -1
        value = self.items.pop(key); self.items[key] = value
        return value
    def put(self, key, value):
        self.items.pop(key, None); self.items[key] = value
        if len(self.items) > self.capacity: del self.items[next(iter(self.items))]
