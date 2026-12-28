# Tests for jump_game_ii.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from jump_game_ii import fewest_jumps


def test_example():
    assert fewest_jumps([2, 3, 1, 1, 4]) == 2


def test_with_a_zero():
    assert fewest_jumps([2, 3, 0, 1, 4]) == 2


def test_already_there():
    assert fewest_jumps([0]) == 0


def test_two_positions():
    assert fewest_jumps([1, 2]) == 1


def test_one_at_a_time():
    assert fewest_jumps([1, 1, 1, 1]) == 3


def test_the_longest_jump_isnt_best():
    assert fewest_jumps([4, 1, 1, 3, 1, 1, 1]) == 2


def test_many_positions():
    assert fewest_jumps(list(range(50_000, 0, -1)) + [0]) == 1


def test_the_biggest_number_isnt_best():
    assert fewest_jumps([3, 4, 1, 3, 0, 0, 0]) == 2


def test_far_past_the_end():
    assert fewest_jumps([9, 1, 1, 1]) == 1


def test_exactly_far_enough():
    assert fewest_jumps([3, 0, 0, 5]) == 1


def test_short_steps_first():
    assert fewest_jumps([1, 2, 1, 1, 1]) == 3


def test_over_several_zeros():
    assert fewest_jumps([2, 3, 0, 0, 2, 0, 0]) == 3


def test_a_long_one():
    assert fewest_jumps([7, 0, 9, 6, 9, 6, 1, 7, 9, 0, 1, 2, 9, 0, 3]) == 2


def test_random_1():
    assert fewest_jumps([2, 4, 1, 1, 0, 4, 1, 1, 2, 0, 2]) == 4


def test_random_2():
    assert fewest_jumps([1, 4, 4, 2, 1]) == 2


def test_random_3():
    assert fewest_jumps([1, 1, 1, 3, 4, 1, 0, 3, 4, 0, 4]) == 6


def test_random_4():
    assert fewest_jumps([1, 1, 1, 2]) == 3


def test_random_5():
    assert fewest_jumps([1, 3, 2]) == 2


def test_random_6():
    assert fewest_jumps([4, 3, 3, 4, 1, 1, 4]) == 2


def test_random_7():
    assert fewest_jumps([4, 4, 4, 4, 1, 2, 0, 3, 0, 2]) == 3


def test_random_8():
    assert fewest_jumps([3, 4, 4, 3, 3, 2, 2, 1, 2, 3, 0]) == 4


def test_random_9():
    assert fewest_jumps([1, 2, 1, 2, 2, 2]) == 3


def test_random_10():
    assert fewest_jumps([4, 2, 0, 0, 1, 4, 2, 3]) == 3


def test_random_11():
    assert fewest_jumps([3, 4, 4, 2, 4, 2]) == 2


def test_random_12():
    assert fewest_jumps([2, 0, 3, 2, 2, 2, 0, 4, 1, 4, 1]) == 4


def test_random_13():
    assert fewest_jumps([1, 3, 1, 2, 4, 1, 2, 4]) == 3


def test_random_14():
    assert fewest_jumps([3, 4, 1, 1]) == 1


def test_random_15():
    assert fewest_jumps([2, 4, 4, 3, 2, 0, 2, 0, 3, 3, 4]) == 4


def test_random_16():
    assert fewest_jumps([3, 1, 0, 2]) == 1


def test_random_17():
    assert fewest_jumps([4, 2, 0]) == 1


def test_random_18():
    assert fewest_jumps([4, 3, 4, 2, 3]) == 1


def test_random_19():
    assert fewest_jumps([1, 4, 4, 1, 3, 0, 3, 3, 4, 0, 1]) == 4


def test_random_20():
    assert fewest_jumps([3, 3, 2, 1, 2, 2, 2, 3, 0, 3, 1]) == 5


def test_random_21():
    assert fewest_jumps([3, 2, 1]) == 1


def test_random_22():
    assert fewest_jumps([1, 1, 4, 2, 3, 0, 0, 3, 4, 3]) == 5


def test_random_23():
    assert fewest_jumps([1, 3, 1, 1, 1, 1, 2, 4, 1, 3]) == 6


def test_random_24():
    assert fewest_jumps([1, 3, 2, 4, 2, 1, 3, 0, 2, 2, 0]) == 5


def test_random_25():
    assert fewest_jumps([1, 2, 1, 2, 2, 0, 4, 3]) == 5


def test_every_call_starts_fresh():
    tests = [test_example, test_with_a_zero, test_already_there, test_two_positions, test_one_at_a_time,
             test_the_longest_jump_isnt_best, test_the_biggest_number_isnt_best, test_far_past_the_end,
             test_exactly_far_enough, test_short_steps_first, test_over_several_zeros, test_a_long_one,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
