# LRU Cache
#
# Build a store with limited space. When it's full and a new key is added, the one
# that hasn't been used for the longest time is removed. Both get and put count as
# using a key. get returns -1 for a key that isn't there. Both must be quick, however
# much is stored.
#
# https://leetcode.com/problems/lru-cache
# Press Cmd+B to run the tests, which are in tests/test_lru_cache.py.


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
