# Tests for n_queens_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from n_queens_ii import count_queens


def test_example():
    assert count_queens(4) == 2


def test_one():
    assert count_queens(1) == 1


def test_no_way():
    assert count_queens(3) == 0


def test_five():
    assert count_queens(5) == 10


def test_six():
    assert count_queens(6) == 4


def test_normal_board():
    assert count_queens(8) == 92


def test_two():
    assert count_queens(2) == 0


def test_seven():
    assert count_queens(7) == 40


def test_nine():
    assert count_queens(9) == 352


def test_one_after_the_other():
    assert [count_queens(n) for n in [4, 1, 5, 2, 4]] == [2, 1, 10, 0, 2]


def test_every_call_starts_fresh():
    tests = [test_example, test_one, test_no_way, test_five, test_six, test_normal_board, test_two,
             test_seven, test_nine, test_one_after_the_other]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
