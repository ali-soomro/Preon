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
    def __init__(self, capacity): self.capacity, self.items = capacity, []
    def get(self, key):
        for i, (k, v) in enumerate(self.items):
            if k == key: self.items.append(self.items.pop(i)); return v
        return -1
    def put(self, key, value):
        self.items = [x for x in self.items if x[0] != key] + [(key, value)]
        if len(self.items) > self.capacity: self.items.pop(0)
