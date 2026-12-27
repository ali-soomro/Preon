# Tests for course_schedule.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from course_schedule import can_finish


def test_example():
    assert can_finish(2, [[1, 0]]) == True


def test_each_needs_the_other():
    assert can_finish(2, [[1, 0], [0, 1]]) == False


def test_no_rules():
    assert can_finish(3, []) == True


def test_bigger_circle():
    assert can_finish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) == False


def test_shared_need():
    assert can_finish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) == True


def test_separate_groups():
    assert can_finish(5, [[1, 0], [3, 4], [4, 3]]) == False


def test_needs_a_higher_number():
    assert can_finish(3, [[0, 1], [1, 2]]) == True


def test_several_needs_each():
    assert can_finish(4, [[1, 2], [2, 1], [1, 0], [3, 1]]) == False


def test_one_course():
    assert can_finish(1, []) == True


def test_long_chain():
    assert can_finish(6, [[5, 4], [4, 3], [3, 2], [2, 1], [1, 0]]) == True


def test_circle_at_the_end_of_a_chain():
    assert can_finish(5, [[1, 0], [2, 1], [3, 2], [4, 3], [2, 4]]) == False


def test_random_1():
    assert can_finish(3, [[2, 0], [0, 1], [0, 2]]) == False


def test_random_2():
    assert can_finish(5, [[1, 4], [0, 1], [3, 2], [4, 3], [2, 0]]) == False


def test_random_3():
    assert can_finish(5, [[3, 0], [1, 3], [4, 1], [2, 1], [1, 0]]) == True


def test_random_4():
    assert can_finish(6, [[0, 4], [4, 1], [5, 2], [3, 0], [2, 5], [0, 1], [5, 4]]) == False


def test_random_5():
    assert can_finish(6, [[0, 2], [2, 1], [5, 3]]) == True


def test_random_6():
    assert can_finish(4, [[3, 1], [2, 3], [3, 0], [1, 2], [1, 3], [0, 3], [3, 2]]) == False


def test_random_7():
    assert can_finish(2, [[0, 1]]) == True


def test_random_8():
    assert can_finish(5, [[3, 2], [2, 3], [4, 3]]) == False


def test_random_9():
    assert can_finish(4, [[3, 1], [0, 1], [3, 2]]) == True


def test_random_10():
    assert can_finish(4, [[2, 0], [1, 2], [0, 1], [0, 2], [3, 0], [1, 0]]) == False


def test_random_11():
    assert can_finish(5, [[4, 2], [0, 1], [4, 0], [0, 4], [3, 4], [1, 2]]) == False


def test_random_12():
    assert can_finish(4, [[2, 0], [2, 3], [1, 2], [3, 1], [0, 2]]) == False


def test_random_13():
    assert can_finish(6, [[0, 3], [2, 0], [5, 2], [1, 0]]) == True


def test_random_14():
    assert can_finish(2, [[0, 1], [1, 0]]) == False


def test_random_15():
    assert can_finish(6, [[2, 0]]) == True


def test_random_16():
    assert can_finish(5, [[1, 2]]) == True


def test_random_17():
    assert can_finish(6, [[1, 4], [4, 3], [0, 4], [0, 1], [5, 4], [0, 5]]) == True


def test_random_18():
    assert can_finish(6, [[2, 1], [1, 3], [2, 4], [1, 4], [3, 1], [0, 5], [3, 0]]) == False


def test_random_19():
    assert can_finish(3, [[2, 1]]) == True


def test_random_20():
    assert can_finish(3, [[1, 2]]) == True


def test_random_21():
    assert can_finish(5, [[2, 0], [4, 0], [1, 4], [0, 4], [4, 1]]) == False


def test_random_22():
    assert can_finish(6, [[4, 5], [3, 0]]) == True


def test_random_23():
    assert can_finish(3, [[1, 2], [0, 1], [2, 0], [1, 0]]) == False


def test_random_24():
    assert can_finish(6, [[1, 5], [3, 2], [1, 3], [2, 4], [2, 3], [3, 5]]) == False


def test_random_25():
    assert can_finish(5, [[2, 4], [2, 1]]) == True


def test_every_call_starts_fresh():
    tests = [test_example, test_each_needs_the_other, test_no_rules, test_bigger_circle,
             test_shared_need, test_separate_groups, test_needs_a_higher_number,
             test_several_needs_each, test_one_course, test_long_chain,
             test_circle_at_the_end_of_a_chain, test_random_1, test_random_2, test_random_3,
             test_random_4, test_random_5, test_random_6, test_random_7, test_random_8, test_random_9,
             test_random_10, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_17, test_random_18, test_random_19,
             test_random_20, test_random_21, test_random_22, test_random_23, test_random_24,
             test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
