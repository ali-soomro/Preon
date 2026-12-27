# Tests for minimum_number_of_arrows_to_burst_balloons.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from minimum_number_of_arrows_to_burst_balloons import fewest_arrows


def test_example():
    assert fewest_arrows([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2


def test_all_apart():
    assert fewest_arrows([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4


def test_touching():
    assert fewest_arrows([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2


def test_one_balloon():
    assert fewest_arrows([[1, 2]]) == 1


def test_the_same_place():
    assert fewest_arrows([[1, 5], [1, 5]]) == 1


def test_two_inside_a_big_one():
    assert fewest_arrows([[1, 10], [2, 3], [4, 5]]) == 2


def test_negative_numbers():
    assert fewest_arrows([[-5, -1], [-3, 2], [1, 4]]) == 2


def test_the_most_at_once_isnt_best():
    assert fewest_arrows([[1, 2], [2, 4], [2, 4], [3, 5], [3, 5], [5, 6]]) == 2


def test_two_apart():
    assert fewest_arrows([[1, 2], [3, 4]]) == 2


def test_two_touching_in_one_point():
    assert fewest_arrows([[3, 4], [1, 3]]) == 1


def test_all_share_one_point():
    assert fewest_arrows([[1, 5], [5, 9], [2, 8], [4, 6]]) == 1


def test_a_big_one_over_three():
    assert fewest_arrows([[1, 20], [2, 3], [5, 6], [8, 9]]) == 3


def test_steps_that_overlap():
    assert fewest_arrows([[1, 4], [3, 6], [5, 8], [7, 10]]) == 2


def test_smallest_and_biggest_numbers():
    assert fewest_arrows([[-2_147_483_648, -2_147_483_647], [2_147_483_646, 2_147_483_647]]) == 2


def test_random_1():
    assert fewest_arrows([[8, 14], [2, 5], [19, 23], [18, 19], [9, 11], [7, 12], [4, 6]]) == 3


def test_random_2():
    assert fewest_arrows([[18, 20], [14, 20], [12, 15], [15, 22], [12, 19], [1, 4]]) == 3


def test_random_3():
    assert fewest_arrows([[8, 13], [8, 11], [12, 14]]) == 2


def test_random_4():
    assert fewest_arrows([[17, 18], [6, 11], [0, 7], [19, 24]]) == 3


def test_random_5():
    assert fewest_arrows([[-5, -2], [6, 11], [9, 11], [2, 7]]) == 3


def test_random_6():
    assert fewest_arrows([[13, 20], [18, 19], [9, 13], [7, 13], [4, 10]]) == 2


def test_random_7():
    assert fewest_arrows([[13, 17], [8, 15]]) == 1


def test_random_8():
    assert fewest_arrows([[-4, 1], [0, 4], [0, 7], [16, 22], [-1, 3], [-4, 3], [-3, -2]]) == 3


def test_random_9():
    assert fewest_arrows([[8, 13], [3, 9], [10, 17], [12, 18]]) == 2


def test_random_10():
    assert fewest_arrows([[-5, 0], [16, 20]]) == 2


def test_random_11():
    assert fewest_arrows([[-1, 0], [-3, -2], [13, 15], [14, 15], [7, 13], [6, 7]]) == 4


def test_random_12():
    assert fewest_arrows([[7, 9], [20, 23], [-3, 2], [7, 13], [2, 6], [14, 18]]) == 4


def test_random_13():
    assert fewest_arrows([[-4, 3], [5, 12]]) == 2


def test_random_14():
    assert fewest_arrows([[5, 12], [-5, -1], [11, 15], [17, 20], [13, 20], [0, 1]]) == 4


def test_random_15():
    assert fewest_arrows([[-4, 2], [19, 22], [-3, 3], [11, 12], [5, 10]]) == 4


def test_random_16():
    assert fewest_arrows([[6, 7], [10, 11], [-5, -1], [15, 18], [12, 14], [18, 22]]) == 5


def test_random_17():
    assert fewest_arrows([[5, 7], [-2, 1], [4, 9], [9, 16], [9, 15], [20, 24], [10, 15]]) == 4


def test_random_18():
    assert fewest_arrows([[1, 4], [12, 19], [2, 9], [6, 11], [18, 22], [-5, -4], [13, 14]]) == 5


def test_random_19():
    assert fewest_arrows([[4, 6], [-3, 4]]) == 1


def test_random_20():
    assert fewest_arrows([[11, 14], [19, 26], [0, 4], [-2, -1], [5, 7]]) == 5


def test_random_21():
    assert fewest_arrows([[15, 17], [15, 20]]) == 1


def test_random_22():
    assert fewest_arrows([[17, 24], [14, 21], [20, 24]]) == 1


def test_random_23():
    assert fewest_arrows([[17, 23], [16, 23], [18, 21], [18, 20]]) == 1


def test_random_24():
    assert fewest_arrows([[16, 17], [16, 19], [20, 24], [-2, 1], [13, 14], [3, 6], [6, 8]]) == 5


def test_random_25():
    assert fewest_arrows([[0, 3], [18, 19], [20, 23], [-4, -2], [3, 8], [5, 9]]) == 5


def test_every_call_starts_fresh():
    tests = [test_example, test_all_apart, test_touching, test_one_balloon, test_the_same_place,
             test_two_inside_a_big_one, test_negative_numbers, test_the_most_at_once_isnt_best,
             test_two_apart, test_two_touching_in_one_point, test_all_share_one_point,
             test_a_big_one_over_three, test_steps_that_overlap, test_smallest_and_biggest_numbers,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
