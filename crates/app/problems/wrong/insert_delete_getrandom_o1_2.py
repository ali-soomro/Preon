# Insert Delete GetRandom O(1)
#
# Build a set that can also pick one of its items at random, each with the same
# chance. add and remove return True if they changed anything, and False if the item
# was already there, or wasn't there. All three must be quick, however many items
# there are. pick is only used when there's something to pick.
#
# https://leetcode.com/problems/insert-delete-getrandom-o1
# Press Cmd+B to run the tests, which are in tests/test_insert_delete_getrandom_o1.py.


import random
class RandomSet:
    def __init__(self): self.l=[]; self.s=set()
    def add(self,x):
        if x in self.s: return False
        self.s.add(x); self.l.append(x); return True
    def remove(self,x):
        if x not in self.s: return False
        self.s.remove(x); self.l.remove(x); return True
    def pick(self): return random.choice(self.l)
