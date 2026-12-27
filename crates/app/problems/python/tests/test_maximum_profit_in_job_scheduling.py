# Tests for maximum_profit_in_job_scheduling.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from maximum_profit_in_job_scheduling import best_profit


def test_example():
    assert best_profit([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]) == 120


def test_several_jobs():
    assert best_profit([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]) == 150


def test_all_overlap():
    assert best_profit([1, 1, 1], [2, 3, 4], [5, 6, 4]) == 6


def test_not_in_order():
    assert best_profit([5, 1], [6, 2], [3, 4]) == 7


def test_one_job():
    assert best_profit([1], [2], [9]) == 9


def test_many_jobs():
    assert best_profit(list(range(400)), [start + 2 for start in range(400)], [1] * 400) == 200


def test_an_early_big_one():
    assert best_profit([1, 1, 5], [2, 4, 6], [9, 1, 5]) == 14


def test_one_after_another():
    assert best_profit([1, 2, 3], [2, 3, 4], [5, 5, 5]) == 15


def test_one_long_job_is_best():
    assert best_profit([1, 1, 3, 5], [7, 3, 5, 7], [20, 6, 6, 6]) == 20


def test_short_ones_are_best():
    assert best_profit([1, 1, 3, 5], [7, 3, 5, 7], [17, 6, 6, 6]) == 18


def test_same_times():
    assert best_profit([2, 2, 2], [4, 4, 4], [3, 9, 5]) == 9


def test_the_middle_one_is_best():
    assert best_profit([1, 3, 5], [4, 6, 8], [3, 10, 4]) == 10


def test_long_breaks():
    assert best_profit([900, 1, 400], [1_000, 5, 500], [1, 2, 3]) == 6


def test_random_1():
    assert best_profit([11, 14, 9], [14, 15, 13], [26, 8, 31]) == 39


def test_random_2():
    assert best_profit([3, 14, 6, 5, 10], [8, 20, 7, 8, 16], [13, 16, 14, 28, 15]) == 44


def test_random_3():
    assert best_profit([9, 2, 4, 8, 4], [10, 4, 6, 13, 7], [2, 4, 34, 8, 25]) == 46


def test_random_4():
    assert best_profit([9, 5, 14, 1, 7, 8], [10, 10, 16, 3, 13, 9], [20, 37, 27, 27, 2, 20]) == 94


def test_random_5():
    assert best_profit([9, 14, 12, 8, 2, 14], [11, 18, 13, 12, 6, 16], [20, 7, 13, 1, 19, 23]) == 75


def test_random_6():
    assert best_profit([14, 10, 3, 2, 3], [17, 12, 8, 5, 9], [31, 25, 26, 3, 33]) == 89


def test_random_7():
    assert best_profit([11, 10], [12, 14], [5, 40]) == 40


def test_random_8():
    assert best_profit([9, 9, 7, 3, 14, 14], [11, 15, 8, 9, 20, 15], [22, 15, 39, 27, 5, 12]) == 73


def test_random_9():
    assert best_profit([4, 11, 8, 3, 6], [7, 12, 11, 4, 10], [8, 26, 26, 20, 24]) == 80


def test_random_10():
    assert best_profit([12, 12, 4, 2], [14, 16, 7, 6], [11, 24, 35, 21]) == 59


def test_random_11():
    assert best_profit([1, 11, 14, 1], [7, 15, 20, 2], [9, 11, 27, 24]) == 51


def test_random_12():
    assert best_profit([8, 1], [13, 6], [5, 10]) == 15


def test_random_13():
    assert best_profit([3, 3, 6, 6], [7, 7, 7, 7], [25, 14, 40, 28]) == 40


def test_random_14():
    assert best_profit([1, 4, 10, 11, 3], [5, 7, 15, 12, 4], [35, 12, 30, 11, 35]) == 77


def test_random_15():
    assert best_profit([15, 14, 9, 10, 5, 15], [21, 19, 13, 14, 7, 17], [38, 22, 13, 39, 31, 11]) == 108


def test_random_16():
    assert best_profit([5, 6, 11], [6, 7, 16], [27, 34, 38]) == 99


def test_random_17():
    assert best_profit([3, 13], [8, 17], [23, 6]) == 29


def test_random_18():
    assert best_profit([13, 3, 11, 3], [19, 7, 15, 6], [1, 8, 20, 30]) == 50


def test_random_19():
    assert best_profit([11, 8, 11], [15, 12, 12], [2, 7, 29]) == 29


def test_random_20():
    assert best_profit([7, 14, 4, 1, 13, 2], [9, 15, 5, 5, 17, 4], [34, 17, 3, 23, 10, 33]) == 87


def test_random_21():
    assert best_profit([4, 13, 1, 14], [7, 19, 2, 16], [5, 18, 4, 10]) == 27


def test_random_22():
    assert best_profit([7, 13, 9, 11, 4, 14, 11], [9, 16, 15, 16, 5, 17, 15], [13, 17, 12, 5, 17, 27, 34]) == 64


def test_random_23():
    assert best_profit([11, 6, 13, 5], [13, 10, 17, 9], [4, 22, 35, 30]) == 69


def test_random_24():
    assert best_profit([10, 7], [14, 12], [4, 2]) == 4


def test_random_25():
    assert best_profit([10, 8, 5, 1], [16, 13, 10, 5], [28, 33, 7, 15]) == 50


def test_every_call_starts_fresh():
    tests = [test_example, test_several_jobs, test_all_overlap, test_not_in_order, test_one_job,
             test_an_early_big_one, test_one_after_another, test_one_long_job_is_best,
             test_short_ones_are_best, test_same_times, test_the_middle_one_is_best, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
