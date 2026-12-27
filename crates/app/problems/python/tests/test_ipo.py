# Tests for ipo.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from ipo import best_capital


def test_example():
    assert best_capital(2, 0, [1, 2, 3], [0, 1, 1]) == 4


def test_one_leads_to_the_next():
    assert best_capital(3, 0, [1, 2, 3], [0, 1, 2]) == 6


def test_cant_start():
    assert best_capital(2, 0, [5], [1]) == 0


def test_fewer_projects_than_k():
    assert best_capital(10, 1, [1], [0]) == 2


def test_the_best_of_those_you_can_do():
    assert best_capital(1, 0, [1, 5, 9], [0, 0, 3]) == 5


def test_none_allowed():
    assert best_capital(0, 7, [1], [0]) == 7


def test_an_old_one_later():
    assert best_capital(3, 0, [2, 3, 1], [0, 0, 4]) == 6


def test_many_projects():
    assert best_capital(40_000, 0, [1] * 40_000, list(range(40_000))) == 40_000


def test_each_only_once():
    assert best_capital(3, 0, [5, 1], [0, 0]) == 6


def test_exactly_enough():
    assert best_capital(1, 3, [4], [3]) == 7


def test_one_too_little():
    assert best_capital(1, 2, [4], [3]) == 2


def test_the_capital_isnt_used_up():
    assert best_capital(2, 5, [1, 1], [5, 5]) == 7


def test_stuck_halfway():
    assert best_capital(3, 0, [1, 1, 9], [0, 1, 5]) == 2


def test_needs_arent_in_order():
    assert best_capital(2, 0, [9, 1, 4], [4, 0, 0]) == 13


def test_random_1():
    assert best_capital(2, 4, [8, 9, 2, 6, 6, 6], [9, 8, 14, 1, 12, 14]) == 19


def test_random_2():
    assert best_capital(5, 1, [5, 1], [3, 7]) == 1


def test_random_3():
    assert best_capital(4, 0, [9, 9, 7, 8], [9, 8, 1, 9]) == 0


def test_random_4():
    assert best_capital(5, 1, [6, 5, 8, 9, 1], [11, 5, 0, 11, 1]) == 30


def test_random_5():
    assert best_capital(2, 1, [7, 8, 3], [3, 0, 7]) == 16


def test_random_6():
    assert best_capital(1, 2, [5, 1], [14, 4]) == 2


def test_random_7():
    assert best_capital(2, 1, [1, 5, 9, 4], [14, 1, 1, 4]) == 15


def test_random_8():
    assert best_capital(2, 4, [9, 3, 2, 2], [2, 2, 12, 3]) == 16


def test_random_9():
    assert best_capital(3, 3, [6, 6, 4], [11, 9, 0]) == 7


def test_random_10():
    assert best_capital(2, 2, [9, 5, 5, 5], [4, 7, 7, 13]) == 2


def test_random_11():
    assert best_capital(3, 0, [2], [2]) == 0


def test_random_12():
    assert best_capital(2, 3, [8, 6, 3, 2, 4], [2, 0, 10, 7, 4]) == 17


def test_random_13():
    assert best_capital(1, 3, [3, 3], [1, 10]) == 6


def test_random_14():
    assert best_capital(2, 4, [6, 1], [12, 8]) == 4


def test_random_15():
    assert best_capital(3, 2, [5, 1, 6], [6, 4, 8]) == 2


def test_random_16():
    assert best_capital(5, 4, [3], [13]) == 4


def test_random_17():
    assert best_capital(4, 4, [8, 5, 1, 4, 1], [8, 0, 13, 1, 8]) == 22


def test_random_18():
    assert best_capital(5, 4, [8, 2, 9], [6, 14, 1]) == 23


def test_random_19():
    assert best_capital(2, 1, [1, 6], [14, 8]) == 1


def test_random_20():
    assert best_capital(1, 4, [7], [12]) == 4


def test_random_21():
    assert best_capital(4, 3, [5, 3, 9], [12, 5, 0]) == 20


def test_random_22():
    assert best_capital(5, 0, [3, 4], [5, 13]) == 0


def test_random_23():
    assert best_capital(4, 1, [1, 4, 8, 8, 2, 5], [12, 9, 14, 10, 13, 4]) == 1


def test_random_24():
    assert best_capital(1, 4, [7, 6, 6, 1], [7, 11, 0, 11]) == 10


def test_random_25():
    assert best_capital(5, 1, [9], [2]) == 1


def test_every_call_starts_fresh():
    tests = [test_example, test_one_leads_to_the_next, test_cant_start, test_fewer_projects_than_k,
             test_the_best_of_those_you_can_do, test_none_allowed, test_an_old_one_later,
             test_each_only_once, test_exactly_enough, test_one_too_little,
             test_the_capital_isnt_used_up, test_stuck_halfway, test_needs_arent_in_order,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
