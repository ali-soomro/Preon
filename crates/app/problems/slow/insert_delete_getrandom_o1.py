# Insert Delete GetRandom O(1)
#
# Build a set that can also pick one of its items at random, each with the same
# chance. add and remove return True if they changed anything, and False if the item
# was already there, or wasn't there. All three must be quick, however many items
# there are. pick is only used when there's something to pick.
#
# https://leetcode.com/problems/insert-delete-getrandom-o1
# Press Cmd+B to run the tests, which are in tests/test_insert_delete_getrandom_o1.py.


class RandomSet:
    def __init__(self): self.items = set()
    def add(self, x):
        new = x not in self.items; self.items.add(x); return new
    def remove(self, x):
        old = x in self.items; self.items.discard(x); return old
    def pick(self):
        import random
        return random.choice(sorted(self.items))
