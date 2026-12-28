# Tests for h_index.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from h_index import h_index


def test_example():
    assert h_index([3, 0, 6, 1, 5]) == 3


def test_mostly_ones():
    assert h_index([1, 3, 1]) == 1


def test_never_cited():
    assert h_index([0, 0]) == 0


def test_one_famous_paper():
    assert h_index([100]) == 1


def test_exactly_enough():
    assert h_index([4, 4, 4, 4]) == 4


def test_more_papers_than_citations():
    assert h_index([2, 2, 2, 2, 2]) == 2


def test_two_papers():
    assert h_index([11, 15]) == 2


def test_one_paper_never_cited():
    assert h_index([0]) == 0


def test_all_very_famous():
    assert h_index([90, 80, 70]) == 3


def test_cited_once_each():
    assert h_index([1, 1]) == 1


def test_half_never_cited():
    assert h_index([5, 0, 5, 0, 5]) == 3


def test_falling():
    assert h_index([10, 8, 5, 4, 3]) == 4


def test_the_fourth_isnt_enough():
    assert h_index([25, 8, 5, 3, 3]) == 3


def test_already_in_order():
    assert h_index([0, 1, 3, 5, 6]) == 3


def test_random_1():
    assert h_index([4, 0, 1, 4, 3, 1, 4, 3, 0, 2]) == 3


def test_random_2():
    assert h_index([5, 4, 2, 0, 2, 7, 0, 0, 4, 4]) == 4


def test_random_3():
    assert h_index([9, 5, 8]) == 3


def test_random_4():
    assert h_index([2, 9, 4, 3, 7, 6, 1, 1, 3, 3]) == 4


def test_random_5():
    assert h_index([7, 6, 6]) == 3


def test_random_6():
    assert h_index([4, 1, 3]) == 2


def test_random_7():
    assert h_index([4, 4, 2, 2]) == 2


def test_random_8():
    assert h_index([7, 3, 3, 2]) == 3


def test_random_9():
    assert h_index([7, 1, 1, 10, 0, 5, 1, 4, 5, 1]) == 4


def test_random_10():
    assert h_index([0, 10, 1, 4, 2, 10]) == 3


def test_random_11():
    assert h_index([3, 2]) == 2


def test_random_12():
    assert h_index([3, 1, 0, 3, 0, 0]) == 2


def test_random_13():
    assert h_index([1, 1, 1]) == 1


def test_random_14():
    assert h_index([5]) == 1


def test_random_15():
    assert h_index([2, 5, 3, 2, 0, 0, 1, 1]) == 2


def test_random_16():
    assert h_index([1, 3, 7, 3, 7, 7, 5, 5, 1]) == 5


def test_random_17():
    assert h_index([4, 4, 7, 3, 6, 1, 3, 5, 4, 1]) == 4


def test_random_18():
    assert h_index([8, 8, 4, 7, 0, 4, 6, 2, 8, 5]) == 5


def test_random_19():
    assert h_index([2, 2, 3, 7, 6, 7, 6, 6, 2, 5]) == 5


def test_random_20():
    assert h_index([0, 1]) == 1


def test_random_21():
    assert h_index([8, 5, 1, 1, 4, 8]) == 4


def test_random_22():
    assert h_index([1, 3, 6, 0, 6, 7, 6, 6, 6]) == 6


def test_random_23():
    assert h_index([0, 5]) == 1


def test_random_24():
    assert h_index([2, 5, 1, 5, 6, 0, 5, 0, 2, 6]) == 5


def test_random_25():
    assert h_index([1, 1, 5, 6, 6, 7, 7]) == 5


def test_every_call_starts_fresh():
    tests = [test_example, test_mostly_ones, test_never_cited, test_one_famous_paper,
             test_exactly_enough, test_more_papers_than_citations, test_two_papers,
             test_one_paper_never_cited, test_all_very_famous, test_cited_once_each,
             test_half_never_cited, test_falling, test_the_fourth_isnt_enough, test_already_in_order,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
