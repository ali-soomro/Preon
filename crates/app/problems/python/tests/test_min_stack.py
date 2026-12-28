# Tests for min_stack.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from min_stack import MinStack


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


def test_each_has_its_own_smallest():
    stack = MinStack()
    second = MinStack()
    stack.push(3)
    second.push(1)
    assert [stack.get_min(), stack.top()] == [3, 3]
    second.push(7)
    stack.push(5)
    assert [second.get_min(), second.top()] == [1, 7]
    assert [stack.get_min(), stack.top()] == [3, 5]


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


def test_biggest_and_smallest_numbers():
    stack = MinStack()
    stack.push(2_147_483_647)
    stack.push(-2_147_483_648)
    assert stack.get_min() == -2_147_483_648
    stack.pop()
    assert stack.get_min() == 2_147_483_647


def test_random_1():
    stack = MinStack()
    stack.push(-6)
    assert stack.top() == -6
    stack.push(3)
    assert stack.get_min() == -6
    stack.push(-5)
    assert stack.top() == -5
    stack.pop()
    stack.pop()
    assert stack.get_min() == -6
    stack.push(-8)
    assert stack.top() == -8
    stack.push(1)
    stack.pop()
    assert stack.get_min() == -8


def test_random_2():
    stack = MinStack()
    stack.push(-7)
    assert stack.get_min() == -7
    stack.push(-2)
    assert stack.top() == -2
    assert stack.get_min() == -7
    stack.push(-4)
    stack.push(1)
    assert stack.get_min() == -7
    stack.push(6)
    stack.push(4)
    stack.push(3)
    assert stack.get_min() == -7
    assert stack.top() == 3
    assert stack.get_min() == -7


def test_random_3():
    stack = MinStack()
    stack.push(1)
    stack.pop()
    stack.push(7)
    stack.push(6)
    assert stack.top() == 6
    stack.pop()
    assert stack.top() == 7
    assert stack.get_min() == 7
    assert stack.top() == 7


def test_random_4():
    stack = MinStack()
    stack.push(1)
    assert stack.get_min() == 1
    stack.pop()
    stack.push(9)
    stack.push(3)
    assert stack.top() == 3
    assert stack.get_min() == 3
    stack.pop()
    stack.push(5)
    stack.push(9)
    assert stack.top() == 9
    stack.pop()
    stack.push(6)
    stack.pop()
    stack.push(3)


def test_random_5():
    stack = MinStack()
    stack.push(9)
    assert stack.top() == 9
    assert stack.get_min() == 9
    stack.pop()
    stack.push(3)
    stack.push(3)
    stack.pop()
    assert stack.get_min() == 3
    stack.push(0)
    assert stack.get_min() == 0
    stack.pop()


def test_random_6():
    stack = MinStack()
    stack.push(-5)
    assert stack.get_min() == -5
    stack.push(-9)
    stack.pop()
    assert stack.get_min() == -5
    assert stack.top() == -5
    assert stack.top() == -5
    assert stack.get_min() == -5
    assert stack.get_min() == -5


def test_random_7():
    stack = MinStack()
    stack.push(-2)
    assert stack.get_min() == -2
    stack.push(6)
    assert stack.get_min() == -2
    stack.push(-1)
    assert stack.top() == -1
    stack.push(-4)
    assert stack.get_min() == -4
    assert stack.top() == -4
    assert stack.get_min() == -4
    assert stack.get_min() == -4
    stack.push(-4)
    stack.pop()
    stack.pop()
    stack.push(-8)


def test_random_8():
    stack = MinStack()
    stack.push(-9)
    stack.pop()
    stack.push(0)
    stack.push(-3)
    stack.push(-6)
    assert stack.get_min() == -6
    stack.push(5)
    stack.pop()
    stack.push(3)


def test_random_9():
    stack = MinStack()
    stack.push(2)
    assert stack.get_min() == 2
    assert stack.get_min() == 2
    assert stack.top() == 2
    assert stack.get_min() == 2
    stack.pop()
    stack.push(-2)
    stack.pop()
    stack.push(-7)
    stack.push(-2)


def test_random_10():
    stack = MinStack()
    stack.push(3)
    stack.pop()
    stack.push(6)
    stack.push(0)
    stack.pop()
    assert stack.get_min() == 6
    assert stack.top() == 6
    stack.pop()
    stack.push(-2)
    assert stack.get_min() == -2
    stack.push(6)
    assert stack.get_min() == -2
    assert stack.get_min() == -2
    stack.push(9)


def test_random_11():
    stack = MinStack()
    stack.push(5)
    assert stack.top() == 5
    assert stack.top() == 5
    assert stack.top() == 5
    assert stack.top() == 5
    assert stack.top() == 5
    stack.push(-5)
    assert stack.get_min() == -5
    assert stack.top() == -5
    stack.pop()


def test_random_12():
    stack = MinStack()
    stack.push(2)
    assert stack.get_min() == 2
    assert stack.top() == 2
    assert stack.get_min() == 2
    assert stack.get_min() == 2
    assert stack.top() == 2
    assert stack.top() == 2
    stack.push(-2)
    stack.push(0)


def test_two_of_them_share_nothing():
    stack = MinStack()
    stack.push(-6)
    assert stack.top() == -6
    stack.push(3)
    assert stack.get_min() == -6
    stack.push(-5)
    assert stack.top() == -5
    stack.pop()
    stack.pop()
    other_stack = MinStack()
    other_stack.push(-7)
    assert other_stack.get_min() == -7
    other_stack.push(-2)
    assert other_stack.top() == -2
    assert other_stack.get_min() == -7
    other_stack.push(-4)
    other_stack.push(1)
    assert other_stack.get_min() == -7
    other_stack.push(6)
    other_stack.push(4)
    other_stack.push(3)
    assert other_stack.get_min() == -7
    assert other_stack.top() == 3
    assert other_stack.get_min() == -7
    assert stack.get_min() == -6
    stack.push(-8)
    assert stack.top() == -8
    stack.push(1)
    stack.pop()
    assert stack.get_min() == -8
