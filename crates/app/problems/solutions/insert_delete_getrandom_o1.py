# Insert Delete GetRandom O(1)
#
# Build a set that can also pick one of its items at random, each with the same
# chance. add and remove return True if they changed anything, and False if the item
# was already there, or wasn't there. All three must be quick, however many items
# there are. pick is only used when there's something to pick.
#
# https://leetcode.com/problems/insert-delete-getrandom-o1
# Press Cmd+B to run the tests.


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


# ---- Tests ----


def test_example():
    items = RandomSet()
    assert items.add(1) == True
    assert items.remove(2) == False
    assert items.add(2) == True
    assert items.pick() in (1, 2)
    assert items.remove(1) == True
    assert items.add(2) == False
    assert items.pick() == 2


def test_removed_ones_stay_away():
    items = RandomSet()
    for x in range(10):
        items.add(x)
    for x in range(0, 10, 2):
        assert items.remove(x) == True
    assert {items.pick() for _ in range(500)} == {1, 3, 5, 7, 9}


def test_removing_one_after_another():
    items = RandomSet()
    for x in (1, 2, 3):
        items.add(x)
    assert items.remove(1) == True
    assert items.remove(3) == True
    assert items.remove(3) == False
    assert items.pick() == 2


def test_back_again():
    items = RandomSet()
    items.add(5)
    assert items.remove(5) == True
    assert items.add(5) == True
    assert items.pick() == 5


def test_equal_chances():
    items = RandomSet()
    for x in range(4):
        items.add(x)
    picked = [items.pick() for _ in range(8_000)]
    assert all(1_600 < picked.count(x) < 2_400 for x in range(4)), "some are picked much more often"


def test_quick():
    items = RandomSet()
    for x in range(60_000):
        assert items.add(x) == True
        assert 0 <= items.pick() <= x
    for x in reversed(range(60_000)):
        assert items.remove(x) == True
