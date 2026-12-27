# Tests for course_schedule_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from course_schedule_ii import course_order


def check(count, needs):
    order = course_order(count, [list(pair) for pair in needs])
    assert sorted(order) == list(range(count)), f"{order} doesn't have every course once"
    for a, b in needs:
        assert order.index(b) < order.index(a), f"{b} has to come before {a} in {order}"


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    check(4, [[1, 0], [2, 0], [3, 1], [3, 2]])


def test_two_courses():
    check(2, [[1, 0]])


def test_no_rules():
    check(3, [])


def test_in_a_row_backwards():
    check(4, [[0, 1], [1, 2], [2, 3]])


def test_mixed():
    check(4, [[0, 3], [3, 1], [3, 2], [1, 2]])


def test_in_a_circle():
    assert plain(course_order(2, [[1, 0], [0, 1]])) == []


def test_partly_in_a_circle():
    assert plain(course_order(3, [[0, 1], [1, 0]])) == []


def test_a_circle_of_three():
    assert plain(course_order(3, [[0, 1], [1, 2], [2, 0]])) == []


def test_one_course():
    check(1, [])


def test_in_a_row_forwards():
    check(4, [[1, 0], [2, 1], [3, 2]])


def test_one_needs_all_the_others():
    check(5, [[0, 1], [0, 2], [0, 3], [0, 4]])


def test_the_long_way_decides():
    check(4, [[3, 0], [1, 0], [2, 1], [3, 2]])


def test_two_separate_groups():
    check(5, [[0, 1], [3, 4], [4, 2]])


def test_circle_at_the_end_of_a_chain():
    assert plain(course_order(5, [[1, 0], [2, 1], [3, 2], [4, 3], [2, 4]])) == []


def test_random_1():
    check(5, [[2, 1], [2, 4], [1, 3]])


def test_random_2():
    check(5, [[1, 2], [3, 0], [2, 0], [4, 2]])


def test_random_3():
    check(6, [[0, 4], [1, 3], [0, 2], [4, 3], [2, 3], [3, 5]])


def test_random_4():
    check(6, [[5, 4], [2, 5], [2, 0], [0, 4], [3, 5]])


def test_random_5():
    assert plain(course_order(6, [[1, 5], [2, 5], [0, 5], [5, 0], [4, 2], [1, 0], [3, 0], [3, 4]])) == []


def test_random_6():
    check(4, [[3, 0], [2, 1], [0, 2], [3, 2]])


def test_random_7():
    check(6, [[0, 3], [3, 2], [0, 4], [3, 5], [0, 2], [1, 2]])


def test_random_8():
    check(7, [[4, 1], [2, 3], [1, 2], [6, 1]])


def test_random_9():
    check(3, [[0, 1]])


def test_random_10():
    check(3, [[1, 0], [2, 0], [1, 2]])


def test_random_11():
    check(7, [[0, 6], [3, 6], [2, 5], [4, 3], [1, 3]])


def test_random_12():
    check(4, [[0, 2], [3, 1], [0, 1]])


def test_random_13():
    check(4, [[3, 0], [0, 1], [2, 0], [3, 1], [2, 3]])


def test_random_14():
    check(3, [[1, 0], [2, 1], [2, 0]])


def test_random_15():
    check(5, [[0, 2], [3, 2], [3, 4], [4, 2], [1, 3], [1, 2]])


def test_random_16():
    check(3, [[2, 1], [0, 1]])


def test_random_17():
    check(5, [[3, 4], [3, 2], [3, 0], [4, 2], [4, 1]])


def test_random_18():
    check(6, [[4, 3], [3, 1], [3, 5]])


def test_random_19():
    assert plain(course_order(3, [[1, 0], [1, 2], [0, 1], [2, 1], [2, 0]])) == []


def test_random_20():
    check(7, [[2, 6], [6, 1], [5, 0], [3, 4]])


def test_random_21():
    check(3, [[1, 0], [0, 2], [1, 2]])


def test_random_22():
    check(5, [[0, 4], [3, 4]])


def test_random_23():
    check(7, [[6, 1], [4, 3], [0, 5]])


def test_random_24():
    check(7, [[1, 0], [4, 0], [5, 2], [5, 6], [6, 1], [4, 1]])


def test_random_25():
    check(6, [[2, 4], [4, 0], [3, 0], [0, 1], [4, 5], [2, 0]])


def test_every_call_starts_fresh():
    tests = [test_example, test_two_courses, test_no_rules, test_in_a_row_backwards, test_mixed,
             test_in_a_circle, test_partly_in_a_circle, test_a_circle_of_three, test_one_course,
             test_in_a_row_forwards, test_one_needs_all_the_others, test_the_long_way_decides,
             test_two_separate_groups, test_circle_at_the_end_of_a_chain, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
