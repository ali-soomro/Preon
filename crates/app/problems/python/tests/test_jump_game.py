# Tests for jump_game.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from jump_game import can_reach_end


def test_example():
    assert can_reach_end([2, 3, 1, 1, 4]) == True


def test_stuck():
    assert can_reach_end([3, 2, 1, 0, 4]) == False


def test_already_there():
    assert can_reach_end([0]) == True


def test_stuck_at_once():
    assert can_reach_end([0, 1]) == False


def test_over_the_zeros():
    assert can_reach_end([3, 0, 0, 1]) == True


def test_a_long_jump_isnt_best():
    assert can_reach_end([2, 5, 0, 0, 0, 0, 1]) == True


def test_just_too_short():
    assert can_reach_end([1, 1, 0, 1]) == False


def test_many_positions():
    assert can_reach_end(list(range(60_000, 0, -1)) + [0, 0]) == False


def test_one_position():
    assert can_reach_end([5]) == True


def test_zero_at_the_end():
    assert can_reach_end([1, 0]) == True


def test_zero_in_the_middle():
    assert can_reach_end([1, 0, 1]) == False


def test_exactly_far_enough():
    assert can_reach_end([2, 0, 0]) == True


def test_one_short():
    assert can_reach_end([3, 0, 0, 0, 1]) == False


def test_far_past_the_end():
    assert can_reach_end([9, 0, 0]) == True


def test_the_second_zero_stops_you():
    assert can_reach_end([2, 0, 2, 0, 0, 1]) == False


def test_random_1():
    assert can_reach_end([3, 2, 0, 3, 2, 2, 0, 0]) == True


def test_random_2():
    assert can_reach_end([0, 1, 1, 1]) == False


def test_random_3():
    assert can_reach_end([3, 1, 3, 3]) == True


def test_random_4():
    assert can_reach_end([2, 0, 2, 2, 1, 2, 0]) == True


def test_random_5():
    assert can_reach_end([0, 1, 1]) == False


def test_random_6():
    assert can_reach_end([1, 0, 2, 2, 0, 1, 0, 0, 2, 3]) == False


def test_random_7():
    assert can_reach_end([2, 3, 3, 3, 3, 2, 0, 3]) == True


def test_random_8():
    assert can_reach_end([0, 1, 3, 3]) == False


def test_random_9():
    assert can_reach_end([0, 3, 1, 3, 0, 3, 1, 1]) == False


def test_random_10():
    assert can_reach_end([1, 1, 1]) == True


def test_random_11():
    assert can_reach_end([3, 1, 0]) == True


def test_random_12():
    assert can_reach_end([3, 1, 3, 2, 0, 0, 3]) == False


def test_random_13():
    assert can_reach_end([0, 2, 1, 0, 3, 0, 3]) == False


def test_random_14():
    assert can_reach_end([1, 1, 3]) == True


def test_random_15():
    assert can_reach_end([0, 3, 2, 0, 0, 1, 3, 2, 2, 2]) == False


def test_random_16():
    assert can_reach_end([2, 3, 3, 1]) == True


def test_random_17():
    assert can_reach_end([2, 1, 3, 2, 3, 3, 2, 0, 3, 0]) == True


def test_random_18():
    assert can_reach_end([3, 2, 3, 3]) == True


def test_random_19():
    assert can_reach_end([1, 0, 1, 1, 0, 2, 2, 1, 3]) == False


def test_random_20():
    assert can_reach_end([1, 1, 1, 3, 2, 1, 1, 0, 2]) == False


def test_random_21():
    assert can_reach_end([0, 3, 2, 0, 1]) == False


def test_random_22():
    assert can_reach_end([3, 1, 1, 1, 0, 2]) == False


def test_random_23():
    assert can_reach_end([2, 3, 1, 0, 1, 0]) == True


def test_random_24():
    assert can_reach_end([1, 3, 3, 3, 1]) == True


def test_random_25():
    assert can_reach_end([1, 2, 2, 2, 1]) == True


def test_every_call_starts_fresh():
    tests = [test_example, test_stuck, test_already_there, test_stuck_at_once, test_over_the_zeros,
             test_a_long_jump_isnt_best, test_just_too_short, test_one_position, test_zero_at_the_end,
             test_zero_in_the_middle, test_exactly_far_enough, test_one_short, test_far_past_the_end,
             test_the_second_zero_stops_you, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
