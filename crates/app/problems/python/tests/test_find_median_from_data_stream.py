# Tests for find_median_from_data_stream.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from find_median_from_data_stream import MedianFinder


def test_example():
    finder = MedianFinder()
    finder.add(1)
    finder.add(2)
    assert finder.find_median() == 1.5
    finder.add(3)
    assert finder.find_median() == 2


def test_not_in_order():
    finder = MedianFinder()
    found = []
    for n in [5, 15, 1, 3]:
        finder.add(n)
        found.append(finder.find_median())
    assert found == [5, 10, 5, 4]


def test_equal_numbers():
    finder = MedianFinder()
    for n in [2, 2, 2, 2]:
        finder.add(n)
    assert finder.find_median() == 2


def test_negative_numbers():
    finder = MedianFinder()
    for n in [-1, -2, -3]:
        finder.add(n)
    assert finder.find_median() == -2


def test_quick():
    finder = MedianFinder()
    for n in range(50_000):
        finder.add(n * 7919 % 50_000)
        finder.find_median()
    assert finder.find_median() == 24_999.5


def test_without_asking_in_between():
    finder = MedianFinder()
    for n in [5, 3, 0]:
        finder.add(n)
    assert finder.find_median() == 3


def test_one_number():
    finder = MedianFinder()
    finder.add(-7)
    assert finder.find_median() == -7


def test_asking_twice():
    finder = MedianFinder()
    finder.add(4)
    finder.add(9)
    assert finder.find_median() == 6.5
    assert finder.find_median() == 6.5
    finder.add(5)
    assert finder.find_median() == 5


def test_falling():
    finder = MedianFinder()
    finder.add(9)
    finder.add(7)
    assert finder.find_median() == 8
    finder.add(4)
    assert finder.find_median() == 7
    finder.add(2)
    assert finder.find_median() == 5.5


def test_around_zero():
    finder = MedianFinder()
    finder.add(-2)
    finder.add(1)
    assert finder.find_median() == -0.5
    finder.add(0)
    assert finder.find_median() == 0


def test_random_1():
    finder = MedianFinder()
    finder.add(1)
    assert finder.find_median() == 1
    finder.add(9)
    assert finder.find_median() == 5.0
    finder.add(-20)
    assert finder.find_median() == 1
    finder.add(8)
    assert finder.find_median() == 4.5


def test_random_2():
    finder = MedianFinder()
    finder.add(22)
    assert finder.find_median() == 22
    finder.add(4)
    assert finder.find_median() == 13.0
    finder.add(25)
    assert finder.find_median() == 22
    finder.add(18)
    assert finder.find_median() == 20.0
    finder.add(-2)
    assert finder.find_median() == 18


def test_random_3():
    finder = MedianFinder()
    finder.add(23)
    assert finder.find_median() == 23
    finder.add(-9)
    assert finder.find_median() == 7.0
    finder.add(7)
    assert finder.find_median() == 7
    finder.add(8)
    assert finder.find_median() == 7.5
    finder.add(-8)
    assert finder.find_median() == 7


def test_random_4():
    finder = MedianFinder()
    finder.add(40)
    assert finder.find_median() == 40
    finder.add(39)
    assert finder.find_median() == 39.5
    finder.add(32)
    assert finder.find_median() == 39
    finder.add(15)
    assert finder.find_median() == 35.5


def test_random_5():
    finder = MedianFinder()
    finder.add(-7)
    assert finder.find_median() == -7
    finder.add(34)
    finder.add(6)
    assert finder.find_median() == 6
    finder.add(33)
    assert finder.find_median() == 19.5
    finder.add(34)
    assert finder.find_median() == 33
    finder.add(39)
    assert finder.find_median() == 33.5
    finder.add(23)
    assert finder.find_median() == 33


def test_random_6():
    finder = MedianFinder()
    finder.add(13)
    assert finder.find_median() == 13
    finder.add(35)
    assert finder.find_median() == 24.0
    finder.add(0)
    assert finder.find_median() == 13
    finder.add(13)
    assert finder.find_median() == 13.0
    finder.add(20)
    assert finder.find_median() == 13
    finder.add(33)
    finder.add(-13)
    assert finder.find_median() == 13


def test_random_7():
    finder = MedianFinder()
    finder.add(38)
    assert finder.find_median() == 38
    finder.add(-2)
    assert finder.find_median() == 18.0
    finder.add(-7)
    assert finder.find_median() == -2
    finder.add(40)
    assert finder.find_median() == 18.0
    finder.add(18)
    assert finder.find_median() == 18
    finder.add(-3)
    assert finder.find_median() == 8.0
    finder.add(29)
    assert finder.find_median() == 18


def test_random_8():
    finder = MedianFinder()
    finder.add(-16)
    assert finder.find_median() == -16
    finder.add(28)
    assert finder.find_median() == 6.0
    finder.add(-8)
    assert finder.find_median() == -8
    finder.add(18)
    assert finder.find_median() == 5.0
    finder.add(10)
    finder.add(-16)
    assert finder.find_median() == 1.0
    finder.add(13)
    assert finder.find_median() == 10


def test_random_9():
    finder = MedianFinder()
    finder.add(28)
    assert finder.find_median() == 28
    finder.add(30)
    assert finder.find_median() == 29.0
    finder.add(1)
    finder.add(-6)
    finder.add(27)
    finder.add(-3)
    finder.add(-8)
    assert finder.find_median() == 1


def test_random_10():
    finder = MedianFinder()
    finder.add(-8)
    assert finder.find_median() == -8
    finder.add(-8)
    assert finder.find_median() == -8.0
    finder.add(10)
    finder.add(-7)
    assert finder.find_median() == -7.5
    finder.add(22)
    assert finder.find_median() == -7
    finder.add(-4)
    assert finder.find_median() == -5.5


def test_random_11():
    finder = MedianFinder()
    finder.add(12)
    assert finder.find_median() == 12
    finder.add(26)
    assert finder.find_median() == 19.0
    finder.add(8)
    assert finder.find_median() == 12
    finder.add(39)
    assert finder.find_median() == 19.0
    finder.add(-16)
    assert finder.find_median() == 12
    finder.add(-5)
    finder.add(-6)
    assert finder.find_median() == 8


def test_random_12():
    finder = MedianFinder()
    finder.add(3)
    finder.add(13)
    assert finder.find_median() == 8.0
    finder.add(6)
    finder.add(-19)
    assert finder.find_median() == 4.5
    finder.add(36)
    assert finder.find_median() == 6


def test_two_of_them_share_nothing():
    finder = MedianFinder()
    finder.add(1)
    assert finder.find_median() == 1
    finder.add(9)
    other_finder = MedianFinder()
    other_finder.add(22)
    assert other_finder.find_median() == 22
    other_finder.add(4)
    assert other_finder.find_median() == 13.0
    other_finder.add(25)
    assert other_finder.find_median() == 22
    other_finder.add(18)
    assert other_finder.find_median() == 20.0
    other_finder.add(-2)
    assert other_finder.find_median() == 18
    assert finder.find_median() == 5.0
    finder.add(-20)
    assert finder.find_median() == 1
    finder.add(8)
    assert finder.find_median() == 4.5
