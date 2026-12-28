# Tests for serialize_and_deserialize_binary_tree.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from serialize_and_deserialize_binary_tree import TreeNode, serialize, deserialize


def tree(*items):
    """Builds a tree level by level, from left to right. None leaves a gap."""
    nodes = [None if item is None else TreeNode(item) for item in items]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0] if nodes else None


def level_order(root):
    """The opposite of tree(...)."""
    found, waiting = [], [root]
    for node in waiting:
        found.append(node.val if node else None)
        if node:
            waiting += [node.left, node.right]
    while found and found[-1] is None:
        found.pop()
    return found


def round_trip(*items):
    text, other = serialize(tree(*items)), serialize(tree(3, None, 5))
    assert isinstance(text, str), "serialize should return text"
    assert level_order(deserialize(text)) == list(items)
    assert level_order(deserialize(other)) == [3, None, 5]
    # The same text again gives the same tree.
    assert level_order(deserialize(text)) == list(items)


def test_example():
    round_trip(1, 2, 3, None, None, 4, 5)


def test_empty():
    round_trip()


def test_one_node():
    round_trip(7)


def test_negative_and_long():
    round_trip(-10, 200, -3000)


def test_one_side():
    round_trip(1, 2, None, 3, None, 4)


def test_equal_values():
    round_trip(1, 1, 1, None, 1)


def test_zero_and_minus_one():
    round_trip(0, -1, 0)


def test_text_is_enough():
    # One program makes the text and another one reads it, so nothing else that you keep is there.
    import ast, subprocess, sys
    def alone(code):
        code = f"import sys; sys.path[:0] = {sys.path!r}; import serialize_and_deserialize_binary_tree as yours; {code}"
        ran = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8", errors="replace")
        assert ran.returncode == 0, ran.stderr
        return ast.literal_eval(ran.stdout.splitlines()[-1])
    text = alone("Node = yours.TreeNode; print(ascii(yours.serialize(Node(123_456, Node(-234_567, Node(345_678))))))")
    found = alone(f"root = yours.deserialize({text!a}); left = root.left; print([root.val, left.val, left.left.val, root.right, left.right])")
    assert found == [123_456, -234_567, 345_678, None, None]


def test_biggest_and_smallest_numbers():
    round_trip(0, 2_147_483_647, -2_147_483_648)


def test_only_right():
    round_trip(1, None, 2, None, 3, None, 4)


def test_zigzag():
    round_trip(1, 2, None, None, 3, 4, None, None, 5)


def test_gap_in_the_middle():
    round_trip(1, 2, 3, 4, None, None, 5)


def test_digits_that_could_run_together():
    round_trip(1, 11, 111, 1111, 11, 1)


def test_many_nodes():
    round_trip(*range(1_000))


def test_random_1():
    round_trip(0, 106, 24, 85, None, None, -92, None, -51, 119, -69, None, None, -46)


def test_random_2():
    round_trip(-25, -81, -108, None, -55, None, -116, -94, None, None, None, None, 23)


def test_random_3():
    round_trip(-29, -96, None, 21, 41, 46, 0, None, 115, None, None, None, -5)


def test_random_4():
    round_trip(-109, 105, 24, -91, 15)


def test_random_5():
    round_trip(117, 44, 110, 3, 118, 53, None, None, -82, 11, 7, None, None, None, None, None, 41)


def test_random_6():
    round_trip(118, None, -14, 41, 102, 81, None, None, None, None, -23)


def test_random_7():
    round_trip(-41, 41, None, 49)


def test_random_8():
    round_trip(52, -80, 32, None, 15, 49, 22, None, None, None, 35, -65, -45, None, -19)


def test_random_9():
    round_trip(-118, 3, -52, 57, None, -45, -82, None, None, None, None, -3, -23)


def test_random_10():
    round_trip(71, 105, -40, 62)


def test_random_11():
    round_trip(-101, -7, 8)


def test_random_12():
    round_trip(-37, 7)


def test_random_13():
    round_trip(12, None, 72, None, 42)


def test_random_14():
    round_trip(-85, -11, -118, None, -6, -102, -90, None, 43, None, 118, 34)


def test_random_15():
    round_trip(-103, 76, -34, 63, None, None, 53)


def test_random_16():
    round_trip(38, -96, None, -67, None, None, 79, -91)


def test_random_17():
    round_trip(26, 92, -42, 75, -119, 85, None, 31, -13, None, 39)


def test_random_18():
    round_trip(-107, 88, None, -29)


def test_random_19():
    round_trip(-85, 53, None, 84, None, None, -100)


def test_random_20():
    round_trip(-61, 113)


def test_random_21():
    round_trip(-37, 45, 49, None, None, -31, 87, None, -29, 53, -92, None, None, None, -73, 64)


def test_random_22():
    round_trip(-1, None, -65, None, -14, 31, None, 37)


def test_random_23():
    round_trip(-91, 4, 0, None, -56, 5, None, None, 10, None, None, -29)


def test_random_24():
    round_trip(107, 89, -72, None, -11, None, None, -95, None, 70)


def test_random_25():
    round_trip(12, -112, -51, -94, -90, -82, None, None, None, -84, 29, None, None, None, None, 93, None, None, -118)


def test_every_call_starts_fresh():
    tests = [test_example, test_empty, test_one_node, test_negative_and_long, test_one_side,
             test_equal_values, test_zero_and_minus_one, test_biggest_and_smallest_numbers,
             test_only_right, test_zigzag, test_gap_in_the_middle, test_digits_that_could_run_together,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
