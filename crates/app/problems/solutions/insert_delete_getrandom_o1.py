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
    def __init__(self): self.items, self.at = [], {}
    def add(self, x):
        if x in self.at: return False
        self.at[x] = len(self.items); self.items.append(x)
        return True
    def remove(self, x):
        if x not in self.at: return False
        i, last = self.at[x], self.items.pop()
        if last != x: self.items[i] = last; self.at[last] = i
        del self.at[x]
        return True
    def pick(self):
        import random
        return random.choice(self.items)
