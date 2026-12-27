# Tests for surrounded_regions.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from surrounded_regions import capture


def after(*lines):
    board = [list(line) for line in lines]
    capture(board)
    return ["".join(row) for row in board]


def test_example():
    assert after("XXXX", "XOOX", "XXOX", "XOXX") == ["XXXX", "XXXX", "XXXX", "XOXX"]


def test_one_in_the_middle():
    assert after("XXX", "XOX", "XXX") == ["XXX", "XXX", "XXX"]


def test_several_areas():
    assert after("XXXXX", "XOXOX", "XXXOX", "XOXXX") == ["XXXXX", "XXXXX", "XXXXX", "XOXXX"]


def test_corners_dont_connect():
    assert after("OXX", "XOX", "XXX") == ["OXX", "XXX", "XXX"]


def test_connected_to_the_edge():
    assert after("XOXXX", "XOOXX", "XXXOX", "XXXXX") == ["XOXXX", "XOOXX", "XXXXX", "XXXXX"]


def test_winding_way_out():
    assert after("XXXXX", "XOOOX", "XXXOX", "XOXOX") == ["XXXXX", "XOOOX", "XXXOX", "XOXOX"]
    assert after("XXXXX", "XOOOX", "XXXOX", "XXXXX") == ["XXXXX"] * 4


def test_open_at_the_side():
    assert after("XXXXX", "OOXOO", "XXXXX") == ["XXXXX", "OOXOO", "XXXXX"]
    assert after("XXXXX", "OOXOX", "XXXXX") == ["XXXXX", "OOXXX", "XXXXX"]


def test_two_in_a_row():
    assert after("XXXX", "XOOX", "XXXX") == ["XXXX", "XXXX", "XXXX"]


def test_around_an_x():
    assert after("XXXXX", "XOOOX", "XOXOX", "XOOOX", "XXXXX") == ["XXXXX"] * 5


def test_diagonal_to_the_edge():
    assert after("XXXO", "XXOX", "XXXX") == ["XXXO", "XXXX", "XXXX"]


def test_one_caught_and_one_free():
    assert after("XXXX", "XOXO", "XXXX") == ["XXXX", "XXXO", "XXXX"]


def test_upwards_to_the_edge():
    assert after("XXXXX", "XOXOX", "XOXOX", "XOXXX") == ["XXXXX", "XOXXX", "XOXXX", "XOXXX"]


def test_small_or_not():
    assert after("O") == ["O"]
    assert after("OO", "OO") == ["OO", "OO"]
    assert after("OOO", "OOO", "OOO") == ["OOO", "OOO", "OOO"]
    assert after("XXX", "XOX", "XXX") == ["XXX", "XXX", "XXX"]


def test_random_1():
    assert after("OXXX", "XOOX", "XXXX") == ['OXXX', 'XXXX', 'XXXX']


def test_random_2():
    assert after("XXOOX", "XOOXO", "XOXOX", "XXXXX") == ['XXOOX', 'XOOXO', 'XOXXX', 'XXXXX']


def test_random_3():
    assert after("OXXXX", "XOOOX", "XOXOO", "XOXOX", "XXOXO", "XXXXX") == ['OXXXX', 'XOOOX', 'XOXOO', 'XOXOX', 'XXXXO', 'XXXXX']


def test_random_4():
    assert after("XXXXX", "XOOOX", "XXOXO", "XXXOO", "XXXOO", "OOXOX") == ['XXXXX', 'XXXXX', 'XXXXO', 'XXXOO', 'XXXOO', 'OOXOX']


def test_random_5():
    assert after("OXXX", "XOXX", "XXXO") == ['OXXX', 'XXXX', 'XXXO']


def test_random_6():
    assert after("XXXOXO", "XXOXOO", "OXOXXO", "OXOXOX", "OXOXOX", "OXXOXX") == ['XXXOXO', 'XXXXOO', 'OXXXXO', 'OXXXXX', 'OXXXXX', 'OXXOXX']


def test_random_7():
    assert after("XXO", "XOX", "XOX", "OXX", "XXO", "OXX") == ['XXO', 'XXX', 'XXX', 'OXX', 'XXO', 'OXX']


def test_random_8():
    assert after("OOOOO", "XOOXO", "OXXXX", "XOOOX", "XOOXX", "OXXOX") == ['OOOOO', 'XOOXO', 'OXXXX', 'XXXXX', 'XXXXX', 'OXXOX']


def test_random_9():
    assert after("XXXO", "XOXX", "XXXX", "XOOX", "XXXX") == ['XXXO', 'XXXX', 'XXXX', 'XXXX', 'XXXX']


def test_random_10():
    assert after("XXOX", "XOXX", "XOOX", "XXXO", "OOXX") == ['XXOX', 'XXXX', 'XXXX', 'XXXO', 'OOXX']


def test_random_11():
    assert after("XXXX", "OXOX", "XOXX", "OOOX", "OXOO") == ['XXXX', 'OXXX', 'XOXX', 'OOOX', 'OXOO']


def test_random_12():
    assert after("XOOXOO", "XOXOXX", "OOXXXO") == ['XOOXOO', 'XOXXXX', 'OOXXXO']


def test_random_13():
    assert after("OOXXO", "OOXOX", "OXOOX", "XOXOX", "XXOOO", "XXXXX") == ['OOXXO', 'OOXOX', 'OXOOX', 'XXXOX', 'XXOOO', 'XXXXX']


def test_random_14():
    assert after("XXOOXX", "XOOOOX", "OOXOOO", "XXOOOO", "XOXXOX", "XXXXXX") == ['XXOOXX', 'XOOOOX', 'OOXOOO', 'XXOOOO', 'XXXXOX', 'XXXXXX']


def test_random_15():
    assert after("XOXXXX", "OOXOOX", "XOXOOX", "XOXXXX") == ['XOXXXX', 'OOXXXX', 'XOXXXX', 'XOXXXX']


def test_random_16():
    assert after("OXXXX", "OOXOX", "XOXOX", "XXOXO") == ['OXXXX', 'OOXXX', 'XOXXX', 'XXOXO']


def test_random_17():
    assert after("OXX", "XOX", "XXO", "XOX", "OXO", "XXX") == ['OXX', 'XXX', 'XXO', 'XXX', 'OXO', 'XXX']


def test_random_18():
    assert after("OXXXO", "XOXXO", "OXXXX") == ['OXXXO', 'XXXXO', 'OXXXX']


def test_random_19():
    assert after("OXXXOO", "XXOXOX", "OXXXXO") == ['OXXXOO', 'XXXXOX', 'OXXXXO']


def test_random_20():
    assert after("XOO", "OOX", "OXO", "XOX", "XOX", "XXX") == ['XOO', 'OOX', 'OXO', 'XXX', 'XXX', 'XXX']


def test_random_21():
    assert after("XXXX", "XXOX", "XXXX", "XXOX") == ['XXXX', 'XXXX', 'XXXX', 'XXOX']


def test_random_22():
    assert after("XOXOX", "XOOOX", "XOXXO", "XXOXX", "XOXOO", "XXOXX") == ['XOXOX', 'XOOOX', 'XOXXO', 'XXXXX', 'XXXOO', 'XXOXX']


def test_random_23():
    assert after("OOOX", "XOOX", "XXXX", "XOXX", "XXXX") == ['OOOX', 'XOOX', 'XXXX', 'XXXX', 'XXXX']


def test_random_24():
    assert after("XXXXX", "XXOXX", "OOOXO", "XOXOX", "XXOXX") == ['XXXXX', 'XXOXX', 'OOOXO', 'XOXXX', 'XXOXX']


def test_random_25():
    assert after("XXXOX", "XXOXX", "XXXXO") == ['XXXOX', 'XXXXX', 'XXXXO']


def test_every_call_starts_fresh():
    tests = [test_example, test_one_in_the_middle, test_several_areas, test_corners_dont_connect,
             test_connected_to_the_edge, test_winding_way_out, test_open_at_the_side, test_two_in_a_row,
             test_around_an_x, test_diagonal_to_the_edge, test_one_caught_and_one_free,
             test_upwards_to_the_edge, test_small_or_not, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
