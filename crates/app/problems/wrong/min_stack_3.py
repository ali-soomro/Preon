# Min Stack
#
# Build a stack that also knows its smallest value. Every method must be quick,
# however much is on the stack, so don't search it for the smallest.
#
# https://leetcode.com/problems/min-stack
# Press Cmd+B to run the tests.


class MinStack:
    def __init__(self):
        self.items, self.low = [], None
    def push(self, x):
        self.items.append(x)
        self.low = x if self.low is None else min(self.low, x)
    def pop(self):
        x = self.items.pop()
        if x == self.low:
            self.low = min(self.items) if self.items else None
    def top(self):
        return self.items[-1]
    def get_min(self):
        return self.low


# ---- Tests ----


def test_example():
    stack = MinStack()
    for x in [-2, 0, -3]:
        stack.push(x)
    assert stack.get_min() == -3
    stack.pop()
    assert stack.top() == 0
    assert stack.get_min() == -2


def test_smallest_twice():
    stack = MinStack()
    for x in [1, 0, 0]:
        stack.push(x)
    stack.pop()
    assert stack.get_min() == 0


def test_growing():
    stack = MinStack()
    for x in [1, 2, 3]:
        stack.push(x)
    assert (stack.top(), stack.get_min()) == (3, 1)


def test_quick():
    stack = MinStack()
    for x in range(60_000):
        stack.push(x)
        assert stack.get_min() == 0


def test_smallest_stays():
    stack = MinStack()
    stack.push(1)
    stack.push(2)
    stack.pop()
    assert stack.get_min() == 1


def test_emptied_and_used_again():
    stack = MinStack()
    stack.push(1)
    stack.pop()
    stack.push(5)
    assert stack.get_min() == 5


def test_quick_when_removing():
    stack = MinStack()
    for x in range(60_000, 0, -1):
        stack.push(x)
    for x in range(1, 60_000):
        assert stack.get_min() == x
        stack.pop()
