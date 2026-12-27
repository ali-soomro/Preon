# Min Stack
#
# Build a stack that also knows its smallest value. Every method must be quick,
# however much is on the stack, so don't search it for the smallest.
#
# https://leetcode.com/problems/min-stack
# Press Cmd+B to run the tests, which are in tests/test_min_stack.py.


class MinStack:
    def __init__(self):
        self.items, self.low = [], float("inf")
    def push(self, x):
        self.low = min(self.low, x)
        self.items.append((x, self.low))
    def pop(self):
        self.items.pop()
        if self.items:
            self.low = self.items[-1][1]
    def top(self):
        return self.items[-1][0]
    def get_min(self):
        return self.low
