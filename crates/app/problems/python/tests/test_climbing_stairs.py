# Tests for climbing_stairs.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from climbing_stairs import ways


def test_example():
    assert ways(3) == 3


def test_one_step():
    assert ways(1) == 1


def test_two_steps():
    assert ways(2) == 2


def test_five_steps():
    assert ways(5) == 8


def test_many_steps():
    assert ways(45) == 1_836_311_903


def test_four_steps():
    assert ways(4) == 5


def test_ten_steps():
    assert ways(10) == 89


def test_random_1():
    assert ways(17) == 2584


def test_random_2():
    assert ways(32) == 3524578


def test_random_3():
    assert ways(22) == 28657


def test_random_4():
    assert ways(8) == 34


def test_random_5():
    assert ways(43) == 701408733


def test_random_6():
    assert ways(11) == 144


def test_random_7():
    assert ways(28) == 514229


def test_random_8():
    assert ways(19) == 6765


def test_random_9():
    assert ways(26) == 196418


def test_random_10():
    assert ways(30) == 1346269


def test_random_11():
    assert ways(15) == 987


def test_random_12():
    assert ways(34) == 9227465


def test_random_13():
    assert ways(6) == 13


def test_random_14():
    assert ways(18) == 4181


def test_random_15():
    assert ways(39) == 102334155


def test_every_call_starts_fresh():
    tests = [test_example, test_one_step, test_two_steps, test_five_steps, test_four_steps,
             test_ten_steps, test_random_1, test_random_2, test_random_3, test_random_4, test_random_5,
             test_random_6, test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
