# Implement Queue using Stacks
#
# Build a queue, where the first thing added is the first to come out. Inside, use
# only two lists as stacks: append and pop at the end.
#
# https://leetcode.com/problems/implement-queue-using-stacks
# Press Cmd+B to run the tests, which are in tests/test_implement_queue_using_stacks.py.


class MyQueue:
    size = 0
    def __init__(self): self.inbox, self.outbox = [], []; MyQueue.size = 0
    def push(self, x): self.inbox.append(x); MyQueue.size += 1
    def peek(self):
        if not self.outbox:
            while self.inbox: self.outbox.append(self.inbox.pop())
        return self.outbox[-1]
    def pop(self): self.peek(); MyQueue.size -= 1; return self.outbox.pop()
    def empty(self): return MyQueue.size == 0
