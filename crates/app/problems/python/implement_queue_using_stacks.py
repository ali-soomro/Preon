# Implement Queue using Stacks
#
# Build a queue, where the first thing added is the first to come out. Inside, use
# only two lists as stacks: append and pop at the end.
#
# https://leetcode.com/problems/implement-queue-using-stacks
# Press Cmd+B to run the tests.


class MyQueue:
    def __init__(self):
        pass

    def push(self, x):
        pass

    def pop(self):
        # Remove the first one and return it.
        pass

    def peek(self):
        # Return the first one, but leave it there.
        pass

    def empty(self):
        pass


# ---- Tests ----


def test_example():
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    assert queue.peek() == 1
    assert queue.pop() == 1
    assert queue.empty() == False


def test_in_order():
    queue = MyQueue()
    for i in range(5):
        queue.push(i)
    assert [queue.pop() for _ in range(5)] == [0, 1, 2, 3, 4]


def test_mixed():
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    assert queue.pop() == 1
    queue.push(3)
    assert [queue.pop(), queue.pop()] == [2, 3]
    assert queue.empty() == True


def test_starts_empty():
    assert MyQueue().empty() == True


def test_not_empty_after_adding():
    queue = MyQueue()
    queue.push(1)
    assert queue.empty() == False


def test_looking_in_between():
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    assert queue.pop() == 1
    queue.push(3)
    assert queue.peek() == 2
    assert [queue.pop(), queue.pop()] == [2, 3]
