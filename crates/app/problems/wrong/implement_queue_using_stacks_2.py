# Implement Queue using Stacks
#
# Build a queue, where the first thing added is the first to come out. Inside, use
# only two lists as stacks: append and pop at the end.
#
# https://leetcode.com/problems/implement-queue-using-stacks
# Press Cmd+B to run the tests, which are in tests/test_implement_queue_using_stacks.py.


class MyQueue:
    def __init__(self):
        self.new, self.old = [], []
    def push(self, x):
        self.new.append(x)
    def pop(self):
        if not self.old:
            while self.new:
                self.old.append(self.new.pop())
        return self.old.pop()
    def peek(self):
        while self.new:
            self.old.append(self.new.pop())
        return self.old[-1]
    def empty(self):
        return not self.new and not self.old
