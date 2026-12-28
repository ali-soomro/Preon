# Tests for binary_search_tree_iterator.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from binary_search_tree_iterator import TreeNode, InOrder


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def everything(numbers):
    found = []
    while numbers.has_next():
        found.append(numbers.next())
        assert len(found) <= 100, "it never ends"
    return found


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    numbers = InOrder(tree(7, 3, 15, None, None, 9, 20))
    assert numbers.next() == 3
    assert numbers.next() == 7
    assert numbers.has_next() == True
    assert numbers.next() == 9
    assert numbers.has_next() == True
    assert numbers.next() == 15
    assert numbers.has_next() == True
    assert numbers.next() == 20
    assert numbers.has_next() == False


def test_one_node():
    assert plain(everything(InOrder(tree(5)))) == [5]


def test_only_left():
    assert plain(everything(InOrder(tree(3, 2, None, 1)))) == [1, 2, 3]


def test_only_right():
    assert plain(everything(InOrder(tree(1, None, 2, None, 3)))) == [1, 2, 3]


def test_asking_twice_moves_nothing():
    numbers = InOrder(tree(2, 1))
    assert numbers.has_next() == True
    assert numbers.has_next() == True
    assert numbers.next() == 1


def test_turning_back():
    assert plain(everything(InOrder(tree(6, 2, 8, 1, 4, None, None, None, None, 3, 5)))) == [1, 2, 3, 4, 5, 6, 8]


def test_with_a_zero():
    assert plain(everything(InOrder(tree(0, -1, 1)))) == [-1, 0, 1]


def test_completely_full():
    assert plain(everything(InOrder(tree(4, 2, 6, 1, 3, 5, 7)))) == [1, 2, 3, 4, 5, 6, 7]


def test_right_and_then_left():
    assert plain(everything(InOrder(tree(1, None, 5, 3, None, 2, 4)))) == [1, 2, 3, 4, 5]


def test_negative_numbers():
    assert plain(everything(InOrder(tree(-5, -9, -1)))) == [-9, -5, -1]


def test_two_at_the_same_time():
    one = InOrder(tree(2, 1, 3))
    other = InOrder(tree(5, 4, 6))
    assert one.next() == 1
    assert other.next() == 4
    assert one.next() == 2
    assert other.next() == 5


def test_without_asking_first():
    numbers = InOrder(tree(3, 1, 4, None, 2))
    assert [numbers.next(), numbers.next(), numbers.next(), numbers.next()] == [1, 2, 3, 4]
    assert numbers.has_next() == False


def test_random_1():
    numbers = InOrder(tree(36, -4))
    assert numbers.next() == -4
    assert numbers.next() == 36
    assert numbers.has_next() == False


def test_random_2():
    numbers = InOrder(tree(-19))
    assert numbers.next() == -19
    assert numbers.has_next() == False


def test_random_3():
    numbers = InOrder(tree(6, -15, 17, None, -7, None, 26, None, None, 23, 35))
    assert numbers.next() == -15
    assert numbers.next() == -7
    assert numbers.next() == 6
    assert numbers.next() == 17
    assert numbers.next() == 23
    assert numbers.next() == 26
    assert numbers.next() == 35
    assert numbers.has_next() == False


def test_random_4():
    numbers = InOrder(tree(40, 33, None, 15, 38, 2, 27, 34, None, None, None, None, 28))
    assert numbers.next() == 2
    assert numbers.next() == 15
    assert numbers.next() == 27
    assert numbers.next() == 28
    assert numbers.next() == 33
    assert numbers.next() == 34
    assert numbers.next() == 38
    assert numbers.next() == 40
    assert numbers.has_next() == False


def test_random_5():
    numbers = InOrder(tree(-2, -13, 26, None, None, None, 31))
    assert numbers.has_next() == True
    assert numbers.next() == -13
    assert numbers.next() == -2
    assert numbers.has_next() == True
    assert numbers.next() == 26
    assert numbers.has_next() == True
    assert numbers.next() == 31
    assert numbers.has_next() == False


def test_random_6():
    numbers = InOrder(tree(2, None, 25, 4, 35, None, 22, None, None, 15))
    assert numbers.next() == 2
    assert numbers.has_next() == True
    assert numbers.next() == 4
    assert numbers.next() == 15
    assert numbers.next() == 22
    assert numbers.has_next() == True
    assert numbers.next() == 25
    assert numbers.has_next() == True
    assert numbers.next() == 35
    assert numbers.has_next() == False


def test_random_7():
    numbers = InOrder(tree(18))
    assert numbers.next() == 18
    assert numbers.has_next() == False


def test_random_8():
    numbers = InOrder(tree(35, -9, None, None, 27, 25, None, 16, None, 1, 18, None, 6))
    assert numbers.has_next() == True
    assert numbers.next() == -9
    assert numbers.has_next() == True
    assert numbers.next() == 1
    assert numbers.next() == 6
    assert numbers.next() == 16
    assert numbers.next() == 18
    assert numbers.next() == 25
    assert numbers.next() == 27
    assert numbers.next() == 35
    assert numbers.has_next() == False


def test_random_9():
    numbers = InOrder(tree(21, -7, 30, -19, None, None, 34, None, None, None, 40))
    assert numbers.has_next() == True
    assert numbers.next() == -19
    assert numbers.next() == -7
    assert numbers.next() == 21
    assert numbers.next() == 30
    assert numbers.has_next() == True
    assert numbers.next() == 34
    assert numbers.next() == 40
    assert numbers.has_next() == False


def test_random_10():
    numbers = InOrder(tree(20, -11, 28, -15, 18, None, None, None, -12, 2))
    assert numbers.has_next() == True
    assert numbers.next() == -15
    assert numbers.has_next() == True
    assert numbers.next() == -12
    assert numbers.has_next() == True
    assert numbers.next() == -11
    assert numbers.next() == 2
    assert numbers.next() == 18
    assert numbers.next() == 20
    assert numbers.next() == 28
    assert numbers.has_next() == False


def test_random_11():
    numbers = InOrder(tree(17, -12, None, -17, -1, None, None, None, 15))
    assert numbers.next() == -17
    assert numbers.has_next() == True
    assert numbers.next() == -12
    assert numbers.next() == -1
    assert numbers.next() == 15
    assert numbers.has_next() == True
    assert numbers.next() == 17
    assert numbers.has_next() == False


def test_random_12():
    numbers = InOrder(tree(-4))
    assert numbers.next() == -4
    assert numbers.has_next() == False


def test_two_of_them_share_nothing():
    numbers = InOrder(tree(36, -4))
    assert numbers.next() == -4
    other_numbers = InOrder(tree(-19))
    assert other_numbers.next() == -19
    assert other_numbers.has_next() == False
    assert numbers.next() == 36
    assert numbers.has_next() == False
