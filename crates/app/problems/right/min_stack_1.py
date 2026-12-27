# Min Stack
#
# Build a stack that also knows its smallest value. Every method must be quick,
# however much is on the stack, so don't search it for the smallest.
#
# https://leetcode.com/problems/min-stack
# Press Cmd+B to run the tests, which are in tests/test_min_stack.py.


class MinStack:
    def __init__(self): self.a = []
    def push(self, x): self.a.append((x, min(x, self.a[-1][1]) if self.a else x))
    def pop(self): return self.a.pop()[0]
    def top(self): return self.a[-1][0]
    def get_min(self): return self.a[-1][1]
