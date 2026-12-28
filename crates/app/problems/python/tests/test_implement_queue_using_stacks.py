# Tests for implement_queue_using_stacks.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from implement_queue_using_stacks import MyQueue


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


def test_empty_next_to_a_full_one():
    queue = MyQueue()
    other = MyQueue()
    other.push(1)
    assert queue.empty() == True
    assert other.empty() == False


def test_random_1():
    queue = MyQueue()
    queue.push(11)
    assert queue.pop() == 11
    assert queue.empty() == True
    assert queue.empty() == True
    queue.push(62)
    queue.push(43)
    assert queue.peek() == 62
    assert queue.pop() == 62
    queue.push(78)
    assert queue.empty() == False
    assert queue.empty() == False
    assert queue.empty() == False
    queue.push(60)
    assert queue.pop() == 43


def test_random_2():
    queue = MyQueue()
    queue.push(66)
    assert queue.peek() == 66
    assert queue.pop() == 66
    queue.push(40)
    queue.push(55)
    assert queue.peek() == 40
    assert queue.empty() == False
    assert queue.peek() == 40
    queue.push(67)


def test_random_3():
    queue = MyQueue()
    queue.push(1)
    queue.push(16)
    assert queue.peek() == 1
    queue.push(57)
    queue.push(67)
    assert queue.peek() == 1
    assert queue.pop() == 1
    queue.push(57)
    assert queue.empty() == False
    queue.push(62)
    queue.push(98)
    queue.push(96)
    assert queue.peek() == 16


def test_random_4():
    queue = MyQueue()
    queue.push(92)
    queue.push(43)
    queue.push(53)
    assert queue.peek() == 92
    assert queue.empty() == False
    assert queue.peek() == 92
    assert queue.pop() == 92
    queue.push(99)
    assert queue.empty() == False
    assert queue.peek() == 43
    assert queue.peek() == 43


def test_random_5():
    queue = MyQueue()
    queue.push(58)
    queue.push(99)
    assert queue.empty() == False
    assert queue.peek() == 58
    assert queue.peek() == 58
    assert queue.empty() == False
    assert queue.empty() == False
    assert queue.peek() == 58
    queue.push(30)
    queue.push(81)
    assert queue.peek() == 58
    queue.push(93)
    assert queue.empty() == False
    queue.push(74)


def test_random_6():
    queue = MyQueue()
    assert queue.empty() == True
    queue.push(48)
    assert queue.peek() == 48
    assert queue.pop() == 48
    queue.push(27)
    queue.push(54)
    queue.push(89)
    queue.push(35)
    assert queue.empty() == False
    queue.push(33)
    queue.push(39)


def test_random_7():
    queue = MyQueue()
    queue.push(18)
    assert queue.empty() == False
    assert queue.peek() == 18
    queue.push(30)
    assert queue.empty() == False
    queue.push(10)
    assert queue.pop() == 18
    queue.push(63)
    queue.push(24)
    assert queue.empty() == False


def test_random_8():
    queue = MyQueue()
    assert queue.empty() == True
    queue.push(97)
    queue.push(75)
    queue.push(69)
    queue.push(31)
    assert queue.empty() == False
    assert queue.empty() == False
    queue.push(75)
    assert queue.peek() == 97
    queue.push(5)
    queue.push(46)
    assert queue.pop() == 97


def test_random_9():
    queue = MyQueue()
    queue.push(74)
    assert queue.peek() == 74
    assert queue.empty() == False
    assert queue.pop() == 74
    queue.push(12)
    queue.push(41)
    queue.push(9)
    assert queue.pop() == 12
    queue.push(50)
    queue.push(95)


def test_random_10():
    queue = MyQueue()
    assert queue.empty() == True
    assert queue.empty() == True
    queue.push(84)
    queue.push(92)
    assert queue.peek() == 84
    queue.push(16)
    queue.push(74)
    assert queue.peek() == 84
    assert queue.peek() == 84
    assert queue.peek() == 84
    queue.push(84)


def test_random_11():
    queue = MyQueue()
    queue.push(9)
    queue.push(95)
    assert queue.pop() == 9
    assert queue.empty() == False
    queue.push(55)
    assert queue.empty() == False
    assert queue.pop() == 95
    assert queue.peek() == 55
    assert queue.empty() == False
    queue.push(86)
    queue.push(8)
    assert queue.empty() == False


def test_random_12():
    queue = MyQueue()
    queue.push(82)
    assert queue.pop() == 82
    queue.push(22)
    queue.push(32)
    queue.push(3)
    queue.push(3)
    queue.push(8)
    queue.push(19)


def test_two_of_them_share_nothing():
    queue = MyQueue()
    queue.push(11)
    assert queue.pop() == 11
    assert queue.empty() == True
    assert queue.empty() == True
    queue.push(62)
    queue.push(43)
    other_queue = MyQueue()
    other_queue.push(66)
    assert other_queue.peek() == 66
    assert other_queue.pop() == 66
    other_queue.push(40)
    other_queue.push(55)
    assert other_queue.peek() == 40
    assert other_queue.empty() == False
    assert other_queue.peek() == 40
    other_queue.push(67)
    assert queue.peek() == 62
    assert queue.pop() == 62
    queue.push(78)
    assert queue.empty() == False
    assert queue.empty() == False
    assert queue.empty() == False
    queue.push(60)
    assert queue.pop() == 43
