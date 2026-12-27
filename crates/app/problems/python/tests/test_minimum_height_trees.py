# Tests for minimum_height_trees.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from minimum_height_trees import best_roots


def test_example():
    assert sorted(best_roots(4, [[1, 0], [1, 2], [1, 3]])) == [1]


def test_two_roots():
    assert sorted(best_roots(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]])) == [3, 4]


def test_one_node():
    assert sorted(best_roots(1, [])) == [0]


def test_two_nodes():
    assert sorted(best_roots(2, [[0, 1]])) == [0, 1]


def test_in_a_row():
    assert sorted(best_roots(5, [[i, i + 1] for i in range(4)])) == [2]


def test_many_nodes():
    assert sorted(best_roots(16_383, [[i, (i - 1) // 2] for i in range(1, 16_383)])) == [0]


def test_a_short_side_branch():
    assert sorted(best_roots(6, [[0, 3], [1, 2], [2, 3], [3, 4], [4, 5]])) == [3]


def test_three_in_a_row():
    assert sorted(best_roots(3, [[2, 0], [0, 1]])) == [0]


def test_four_in_a_row():
    assert sorted(best_roots(4, [[0, 1], [1, 2], [2, 3]])) == [1, 2]


def test_most_links_isnt_best():
    assert sorted(best_roots(8, [[0, 1], [0, 2], [0, 3], [0, 4], [4, 5], [5, 6], [6, 7]])) == [4, 5]


def test_a_big_star():
    assert sorted(best_roots(7, [[6, i] for i in range(6)])) == [6]


def test_two_stars():
    assert sorted(best_roots(6, [[0, 1], [0, 2], [0, 3], [3, 4], [3, 5]])) == [0, 3]


def test_random_1():
    assert sorted(best_roots(4, [[3, 2], [1, 3], [0, 1]])) == [1, 3]


def test_random_2():
    assert sorted(best_roots(4, [[2, 0], [1, 3], [1, 0]])) == [0, 1]


def test_random_3():
    assert sorted(best_roots(6, [[4, 2], [2, 5], [2, 1], [1, 0], [4, 3]])) == [2]


def test_random_4():
    assert sorted(best_roots(3, [[1, 0], [2, 0]])) == [0]


def test_random_5():
    assert sorted(best_roots(8, [[6, 3], [0, 6], [1, 2], [1, 5], [6, 4], [0, 7], [2, 0]])) == [0, 2]


def test_random_6():
    assert sorted(best_roots(3, [[2, 1], [2, 0]])) == [2]


def test_random_7():
    assert sorted(best_roots(9, [[3, 2], [6, 7], [4, 8], [2, 4], [7, 8], [6, 5], [2, 0], [6, 1]])) == [8]


def test_random_8():
    assert sorted(best_roots(10, [[4, 3], [6, 9], [0, 6], [0, 7], [8, 5], [6, 2], [1, 0], [9, 8], [2, 3]])) == [6]


def test_random_9():
    assert sorted(best_roots(4, [[2, 1], [3, 0], [0, 2]])) == [0, 2]


def test_random_10():
    assert sorted(best_roots(8, [[4, 6], [5, 2], [1, 2], [0, 1], [3, 7], [7, 6], [0, 4]])) == [0, 4]


def test_random_11():
    assert sorted(best_roots(10, [[4, 3], [9, 7], [8, 3], [8, 1], [5, 9], [5, 1], [6, 2], [4, 0], [1, 6]])) == [1, 8]


def test_random_12():
    assert sorted(best_roots(7, [[3, 0], [2, 3], [1, 0], [4, 6], [4, 5], [0, 4]])) == [0]


def test_random_13():
    assert sorted(best_roots(5, [[1, 3], [0, 4], [3, 4], [1, 2]])) == [3]


def test_random_14():
    assert sorted(best_roots(9, [[3, 5], [1, 7], [2, 7], [1, 4], [8, 0], [8, 3], [2, 0], [8, 6]])) == [0, 2]


def test_random_15():
    assert sorted(best_roots(5, [[2, 4], [3, 4], [1, 0], [1, 2]])) == [2]


def test_random_16():
    assert sorted(best_roots(6, [[5, 2], [2, 3], [4, 0], [4, 3], [5, 1]])) == [2, 3]


def test_random_17():
    assert sorted(best_roots(5, [[2, 0], [2, 1], [3, 1], [4, 2]])) == [1, 2]


def test_random_18():
    assert sorted(best_roots(6, [[2, 1], [1, 0], [3, 4], [0, 5], [0, 4]])) == [0]


def test_random_19():
    assert sorted(best_roots(3, [[0, 2], [0, 1]])) == [0]


def test_random_20():
    assert sorted(best_roots(3, [[1, 0], [0, 2]])) == [0]


def test_random_21():
    assert sorted(best_roots(6, [[2, 0], [4, 2], [3, 5], [3, 0], [1, 5]])) == [0, 3]


def test_random_22():
    assert sorted(best_roots(9, [[5, 8], [6, 0], [1, 8], [7, 4], [7, 3], [5, 2], [3, 2], [8, 6]])) == [2, 5]


def test_random_23():
    assert sorted(best_roots(3, [[1, 0], [2, 1]])) == [1]


def test_random_24():
    assert sorted(best_roots(5, [[4, 0], [3, 2], [3, 1], [4, 2]])) == [2]


def test_random_25():
    assert sorted(best_roots(7, [[1, 6], [3, 1], [3, 5], [0, 2], [5, 4], [0, 3]])) == [3]


def test_every_call_starts_fresh():
    tests = [test_example, test_two_roots, test_one_node, test_two_nodes, test_in_a_row,
             test_a_short_side_branch, test_three_in_a_row, test_four_in_a_row,
             test_most_links_isnt_best, test_a_big_star, test_two_stars, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
