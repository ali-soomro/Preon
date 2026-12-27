# Tests for evaluate_division.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from evaluate_division import divide


def rounded(answer):
    # Tiny differences from rounding are fine.
    return [round(number, 5) for number in answer]


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(rounded(divide([["a", "b"], ["b", "c"]], [2.0, 3.0], [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]]))) == [6, 0.5, -1, 1, -1]


def test_other_way_round():
    assert plain(rounded(divide([["a", "b"]], [4.0], [["b", "a"], ["a", "b"]]))) == [0.25, 4]


def test_nothing_in_common():
    assert plain(rounded(divide([["a", "b"], ["c", "d"]], [2.0, 5.0], [["a", "d"], ["c", "d"]]))) == [-1, 5]


def test_through_a_shared_one():
    assert plain(rounded(divide([["a", "c"], ["b", "c"]], [6.0, 2.0], [["a", "b"]]))) == [3]


def test_long_way():
    assert plain(rounded(divide([["a", "b"], ["b", "c"], ["c", "d"], ["d", "e"]], [2.0, 2.0, 2.0, 2.0], [["a", "e"], ["e", "a"], ["d", "b"]]))) == [16, 0.0625, 0.25]


def test_longer_names():
    assert plain(rounded(divide([["ab", "bc"]], [1.5], [["ab", "bc"], ["a", "b"]]))) == [1.5, -1]


def test_in_a_circle():
    assert plain(rounded(divide([["a", "b"], ["b", "c"], ["a", "c"], ["d", "e"]], [2.0, 3.0, 6.0, 5.0], [["a", "d"]]))) == [-1]


def test_joined_later():
    assert plain(rounded(divide([["a", "b"], ["c", "d"], ["a", "c"]], [2.0, 5.0, 3.0], [["b", "d"]]))) == [7.5]


def test_itself():
    assert plain(rounded(divide([["a", "b"]], [3.0], [["a", "a"], ["b", "b"]]))) == [1, 1]


def test_only_one_is_known():
    assert plain(rounded(divide([["a", "b"]], [3.0], [["a", "z"], ["z", "a"], ["z", "z"]]))) == [-1, -1, -1]


def test_through_a_shared_first():
    assert plain(rounded(divide([["a", "b"], ["a", "c"]], [2.0, 6.0], [["b", "c"], ["c", "b"]]))) == [3, 0.33333]


def test_equations_out_of_order():
    assert plain(rounded(divide([["c", "d"], ["a", "b"], ["b", "c"]], [5.0, 2.0, 3.0], [["a", "d"]]))) == [30]


def test_same_question_twice():
    assert plain(rounded(divide([["a", "b"], ["b", "c"]], [0.5, 0.5], [["a", "c"], ["a", "c"]]))) == [0.25, 0.25]


def test_random_1():
    assert plain(rounded(divide([['d', 'f'], ['a', 'f'], ['c', 'f']], [1.5, 5.0, 0.5], [['a', 'c'], ['a', 'd']]))) == [10.0, 3.33333]


def test_random_2():
    assert plain(rounded(divide([['a', 'b'], ['b', 'e']], [2.0, 4.0], [['yz', 'b'], ['b', 'a']]))) == [-1.0, 0.5]


def test_random_3():
    assert plain(rounded(divide([['b', 'd']], [3.0], [['f', 'b'], ['d', 'b']]))) == [-1.0, 0.33333]


def test_random_4():
    assert plain(rounded(divide([['b', 'd'], ['b', 'c']], [3.0, 0.5], [['e', 'c'], ['c', 'xy'], ['yz', 'yz']]))) == [-1.0, -1.0, -1.0]


def test_random_5():
    assert plain(rounded(divide([['c', 'd']], [3.0], [['q', 'e'], ['q', 'e'], ['q', 'd']]))) == [-1.0, -1.0, -1.0]


def test_random_6():
    assert plain(rounded(divide([['a', 'xy'], ['f', 'a'], ['c', 'a'], ['a', 'e']], [1.5, 0.5, 2.5, 4.0], [['c', 'xy'], ['c', 'f']]))) == [3.75, 5.0]


def test_random_7():
    assert plain(rounded(divide([['e', 'f'], ['yz', 'b'], ['e', 'a'], ['f', 'b']], [2.0, 0.5, 4.0, 2.0], [['q', 'f'], ['yz', 'e']]))) == [-1.0, 0.125]


def test_random_8():
    assert plain(rounded(divide([['d', 'c'], ['e', 'a']], [4.0, 0.5], [['q', 'xy'], ['q', 'a'], ['e', 'e'], ['q', 'd']]))) == [-1.0, -1.0, 1.0, -1.0]


def test_random_9():
    assert plain(rounded(divide([['b', 'c'], ['d', 'e'], ['e', 'b'], ['c', 'yz']], [3.0, 3.0, 3.0, 2.0], [['e', 'c'], ['e', 'f']]))) == [9.0, -1.0]


def test_random_10():
    assert plain(rounded(divide([['xy', 'e'], ['e', 'a']], [5.0, 2.5], [['q', 'a'], ['q', 'xy']]))) == [-1.0, -1.0]


def test_random_11():
    assert plain(rounded(divide([['b', 'f']], [3.0], [['q', 'f'], ['b', 'b']]))) == [-1.0, 1.0]


def test_random_12():
    assert plain(rounded(divide([['d', 'a'], ['e', 'f']], [3.0, 4.0], [['f', 'e'], ['d', 'e'], ['a', 'd']]))) == [0.25, -1.0, 0.33333]


def test_random_13():
    assert plain(rounded(divide([['d', 'f'], ['xy', 'f'], ['xy', 'yz']], [0.5, 5.0, 5.0], [['d', 'xy'], ['xy', 'xy'], ['f', 'yz']]))) == [0.1, 1.0, 1.0]


def test_random_14():
    assert plain(rounded(divide([['xy', 'a'], ['yz', 'f'], ['xy', 'c']], [2.5, 4.0, 2.5], [['q', 'f'], ['d', 'xy'], ['q', 'yz'], ['q', 'a']]))) == [-1.0, -1.0, -1.0, -1.0]


def test_random_15():
    assert plain(rounded(divide([['c', 'e'], ['xy', 'e'], ['f', 'e']], [3.0, 2.0, 0.5], [['q', 'f'], ['xy', 'e'], ['c', 'f'], ['f', 'xy']]))) == [-1.0, 2.0, 6.0, 0.25]


def test_random_16():
    assert plain(rounded(divide([['f', 'xy'], ['yz', 'b'], ['e', 'b'], ['xy', 'e'], ['e', 'a']], [2.5, 3.0, 2.5, 1.5, 3.0], [['b', 'a'], ['a', 'yz'], ['b', 'f']]))) == [1.2, 0.27778, 0.10667]


def test_random_17():
    assert plain(rounded(divide([['b', 'c'], ['b', 'xy'], ['xy', 'e']], [5.0, 2.0, 2.0], [['b', 'c'], ['q', 'xy'], ['c', 'e']]))) == [5.0, -1.0, 0.8]


def test_random_18():
    assert plain(rounded(divide([['e', 'f'], ['f', 'd']], [3.0, 2.0], [['d', 'd'], ['xy', 'e'], ['q', 'd']]))) == [1.0, -1.0, -1.0]


def test_random_19():
    assert plain(rounded(divide([['yz', 'xy']], [0.5], [['xy', 'c'], ['xy', 'c'], ['xy', 'c']]))) == [-1.0, -1.0, -1.0]


def test_random_20():
    assert plain(rounded(divide([['c', 'yz'], ['c', 'a']], [2.5, 1.5], [['yz', 'a'], ['c', 'c'], ['c', 'a'], ['c', 'a']]))) == [0.6, 1.0, 1.5, 1.5]


def test_random_21():
    assert plain(rounded(divide([['yz', 'f'], ['f', 'b'], ['e', 'f']], [1.5, 2.5, 4.0], [['q', 'e'], ['f', 'f'], ['q', 'f'], ['b', 'f']]))) == [-1.0, 1.0, -1.0, 0.4]


def test_random_22():
    assert plain(rounded(divide([['d', 'a'], ['e', 'b'], ['e', 'yz'], ['xy', 'e'], ['d', 'e']], [2.0, 3.0, 2.0, 3.0, 5.0], [['a', 'yz'], ['e', 'e'], ['e', 'xy'], ['xy', 'd']]))) == [5.0, 1.0, 0.33333, 0.6]


def test_random_23():
    assert plain(rounded(divide([['d', 'b'], ['e', 'd']], [0.5, 1.5], [['q', 'b'], ['yz', 'e'], ['q', 'b'], ['yz', 'e']]))) == [-1.0, -1.0, -1.0, -1.0]


def test_random_24():
    assert plain(rounded(divide([['yz', 'c'], ['b', 'c'], ['c', 'f'], ['d', 'f']], [4.0, 4.0, 4.0, 3.0], [['yz', 'd'], ['d', 'yz'], ['f', 'c']]))) == [5.33333, 0.1875, 0.25]


def test_random_25():
    assert plain(rounded(divide([['c', 'e'], ['c', 'b']], [5.0, 4.0], [['c', 'e'], ['q', 'c'], ['q', 'b'], ['c', 'c']]))) == [5.0, -1.0, -1.0, 1.0]


def test_every_call_starts_fresh():
    tests = [test_example, test_other_way_round, test_nothing_in_common, test_through_a_shared_one,
             test_long_way, test_longer_names, test_in_a_circle, test_joined_later, test_itself,
             test_only_one_is_known, test_through_a_shared_first, test_equations_out_of_order,
             test_same_question_twice, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
