# Tests for summary_ranges.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from summary_ranges import describe


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(describe([0, 1, 2, 4, 5, 7])) == ["0->2", "4->5", "7"]


def test_singles_in_between():
    assert plain(describe([0, 2, 3, 4, 6, 8, 9])) == ["0", "2->4", "6", "8->9"]


def test_empty_list():
    assert plain(describe([])) == []


def test_one_number():
    assert plain(describe([5])) == ["5"]


def test_one_range():
    assert plain(describe([1, 2, 3])) == ["1->3"]


def test_negative_numbers():
    assert plain(describe([-3, -2, 0])) == ["-3->-2", "0"]


def test_two_that_follow():
    assert plain(describe([4, 5])) == ["4->5"]


def test_two_that_dont():
    assert plain(describe([4, 6])) == ["4", "6"]


def test_one_on_its_own_at_the_start():
    assert plain(describe([1, 3, 4])) == ["1", "3->4"]


def test_one_on_its_own_at_the_end():
    assert plain(describe([1, 2, 4])) == ["1->2", "4"]


def test_through_zero():
    assert plain(describe([-1, 0, 1])) == ["-1->1"]


def test_none_follow():
    assert plain(describe([1, 3, 5, 7])) == ["1", "3", "5", "7"]


def test_smallest_and_biggest_numbers():
    assert plain(describe([-2_147_483_648, -2_147_483_647, 2_147_483_647])) == ["-2147483648->-2147483647", "2147483647"]


def test_random_1():
    assert plain(describe([-7, -5, -3, 0, 1, 3, 4, 5, 6, 9, 10, 15])) == ['-7', '-5', '-3', '0->1', '3->6', '9->10', '15']


def test_random_2():
    assert plain(describe([-6, -5, 4, 6, 8, 9, 12, 14])) == ['-6->-5', '4', '6', '8->9', '12', '14']


def test_random_3():
    assert plain(describe([-3, -1, 5])) == ['-3', '-1', '5']


def test_random_4():
    assert plain(describe([0, 2, 3, 7, 15])) == ['0', '2->3', '7', '15']


def test_random_5():
    assert plain(describe([-5, -4, -1, 1, 2, 3, 4, 5, 10, 13, 15])) == ['-5->-4', '-1', '1->5', '10', '13', '15']


def test_random_6():
    assert plain(describe([-5, 0, 1, 3, 6, 7, 8, 9, 12, 15])) == ['-5', '0->1', '3', '6->9', '12', '15']


def test_random_7():
    assert plain(describe([3, 7, 12])) == ['3', '7', '12']


def test_random_8():
    assert plain(describe([-8, -4, 2, 3, 11, 15])) == ['-8', '-4', '2->3', '11', '15']


def test_random_9():
    assert plain(describe([-5, -3, -2, 1, 6, 9, 10, 11, 13])) == ['-5', '-3->-2', '1', '6', '9->11', '13']


def test_random_10():
    assert plain(describe([-1, 1, 3, 5, 7, 13, 15])) == ['-1', '1', '3', '5', '7', '13', '15']


def test_random_11():
    assert plain(describe([-7, -6, -1, 2, 3, 6, 8, 9, 10, 11, 13, 15])) == ['-7->-6', '-1', '2->3', '6', '8->11', '13', '15']


def test_random_12():
    assert plain(describe([-8, -7, -4, -3, 0, 2, 7, 9, 10, 11, 12, 13])) == ['-8->-7', '-4->-3', '0', '2', '7', '9->13']


def test_random_13():
    assert plain(describe([-2, 5])) == ['-2', '5']


def test_random_14():
    assert plain(describe([-8, -7, -4, 1, 2, 4, 5, 11, 13, 14])) == ['-8->-7', '-4', '1->2', '4->5', '11', '13->14']


def test_random_15():
    assert plain(describe([-6, 0, 2, 3, 9])) == ['-6', '0', '2->3', '9']


def test_random_16():
    assert plain(describe([-7, -4, -3, -2, 1, 2, 4, 6, 15])) == ['-7', '-4->-2', '1->2', '4', '6', '15']


def test_random_17():
    assert plain(describe([-7, 12])) == ['-7', '12']


def test_random_18():
    assert plain(describe([-8, -6, -4, -3, 2, 8])) == ['-8', '-6', '-4->-3', '2', '8']


def test_random_19():
    assert plain(describe([-5, -4, -2, -1, 0, 1, 3, 6, 12, 14])) == ['-5->-4', '-2->1', '3', '6', '12', '14']


def test_random_20():
    assert plain(describe([-7, -2, -1, 0, 1, 2, 3, 4, 5, 7, 11, 13])) == ['-7', '-2->5', '7', '11', '13']


def test_random_21():
    assert plain(describe([-5, 4, 10])) == ['-5', '4', '10']


def test_random_22():
    assert plain(describe([-8, -6, -5, -4, -2, 0, 1, 2, 3, 12, 13, 15])) == ['-8', '-6->-4', '-2', '0->3', '12->13', '15']


def test_random_23():
    assert plain(describe([-7, -2, 3, 6, 8, 11, 12, 15])) == ['-7', '-2', '3', '6', '8', '11->12', '15']


def test_random_24():
    assert plain(describe([-6, -5, -4, -1, 0, 6, 7, 9, 11, 14])) == ['-6->-4', '-1->0', '6->7', '9', '11', '14']


def test_random_25():
    assert plain(describe([-5, 6])) == ['-5', '6']


def test_every_call_starts_fresh():
    tests = [test_example, test_singles_in_between, test_empty_list, test_one_number, test_one_range,
             test_negative_numbers, test_two_that_follow, test_two_that_dont,
             test_one_on_its_own_at_the_start, test_one_on_its_own_at_the_end, test_through_zero,
             test_none_follow, test_smallest_and_biggest_numbers, test_random_1, test_random_2,
             test_random_3, test_random_4, test_random_5, test_random_6, test_random_7, test_random_8,
             test_random_9, test_random_10, test_random_11, test_random_12, test_random_13,
             test_random_14, test_random_15, test_random_16, test_random_17, test_random_18,
             test_random_19, test_random_20, test_random_21, test_random_22, test_random_23,
             test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
