# Min Stack
#
# Build a stack that also knows its smallest value. Every method must be quick,
# however much is on the stack, so don't search it for the smallest.
#
# https://leetcode.com/problems/min-stack
# Press Cmd+B to run the tests, which are in tests/test_min_stack.py.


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
