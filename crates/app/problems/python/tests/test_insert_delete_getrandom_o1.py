# Tests for insert_delete_getrandom_o1.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from insert_delete_getrandom_o1 import RandomSet


def test_example():
    items = RandomSet()
    assert items.add(1) == True
    assert items.remove(2) == False
    assert items.add(2) == True
    assert items.pick() in (1, 2)
    assert items.remove(1) == True
    assert items.add(2) == False
    assert items.pick() == 2


def test_removed_ones_stay_away():
    items = RandomSet()
    for x in range(10):
        items.add(x)
    for x in range(0, 10, 2):
        assert items.remove(x) == True
    assert {items.pick() for _ in range(500)} == {1, 3, 5, 7, 9}


def test_removing_one_after_another():
    items = RandomSet()
    for x in (1, 2, 3):
        items.add(x)
    assert items.remove(1) == True
    assert items.remove(3) == True
    assert items.remove(3) == False
    assert items.pick() == 2


def test_back_again():
    items = RandomSet()
    items.add(5)
    assert items.remove(5) == True
    assert items.add(5) == True
    assert items.pick() == 5


def test_equal_chances():
    items = RandomSet()
    for x in range(4):
        items.add(x)
    picked = [items.pick() for _ in range(8_000)]
    assert all(1_600 < picked.count(x) < 2_400 for x in range(4)), "some are picked much more often"


def test_quick():
    items = RandomSet()
    for x in range(100_000):
        assert items.add(x) == True
        assert 0 <= items.pick() <= x
    for x in reversed(range(100_000)):
        assert items.remove(x) == True


def test_only_one_to_pick():
    items = RandomSet()
    assert items.add(-7) == True
    assert items.pick() == -7
    assert items.pick() == -7


def test_remove_from_an_empty_one():
    items = RandomSet()
    assert items.remove(0) == False
    assert items.add(0) == True
    assert items.remove(0) == True
    assert items.remove(0) == False


def test_adding_twice_keeps_one():
    items = RandomSet()
    assert items.add(3) == True
    assert items.add(3) == False
    assert items.remove(3) == True
    assert items.remove(3) == False


def test_the_moved_one_can_be_removed():
    items = RandomSet()
    for x in (1, 2, 3, 4):
        items.add(x)
    assert items.remove(2) == True
    assert items.remove(4) == True
    assert items.remove(1) == True
    assert items.pick() == 3


def test_two_separate_sets():
    one = RandomSet()
    other = RandomSet()
    assert one.add(1) == True
    assert other.add(1) == True
    assert one.remove(1) == True
    assert other.pick() == 1


def test_random_1():
    items = RandomSet()
    assert items.add(4) == True
    assert items.pick() == 4
    assert items.pick() == 4
    assert items.add(3) == True
    assert items.remove(4) == True
    assert items.pick() == 3
    assert items.add(1) == True
    assert items.remove(3) == True
    assert items.remove(1) == True
    assert items.add(5) == True
    assert items.pick() == 5


def test_random_2():
    items = RandomSet()
    assert items.add(4) == True
    assert items.add(5) == True
    assert items.remove(3) == False
    assert items.remove(5) == True
    assert items.pick() == 4
    assert items.pick() == 4
    assert items.add(5) == True
    assert items.remove(3) == False
    assert items.remove(4) == True
    assert items.remove(1) == False
    assert items.pick() == 5
    assert items.remove(4) == False
    assert items.pick() == 5
    assert items.remove(3) == False


def test_random_3():
    items = RandomSet()
    assert items.add(5) == True
    assert items.remove(1) == False
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.remove(2) == False
    assert items.add(1) == True
    assert items.add(3) == True
    assert items.add(2) == True
    assert items.add(1) == False
    assert items.remove(2) == True


def test_random_4():
    items = RandomSet()
    assert items.add(4) == True
    assert items.pick() == 4
    assert items.pick() == 4
    assert items.pick() == 4
    assert items.remove(1) == False
    assert items.pick() == 4
    assert items.pick() == 4
    assert items.add(5) == True
    assert items.add(1) == True
    assert items.add(5) == False
    assert items.remove(5) == True
    assert items.add(2) == True
    assert items.add(1) == False


def test_random_5():
    items = RandomSet()
    assert items.add(2) == True
    assert items.remove(2) == True
    assert items.add(3) == True
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.add(3) == False


def test_random_6():
    items = RandomSet()
    assert items.add(3) == True
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.remove(4) == False
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.add(5) == True
    assert items.add(5) == False
    assert items.remove(3) == True
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.pick() == 5


def test_random_7():
    items = RandomSet()
    assert items.add(4) == True
    assert items.remove(4) == True
    assert items.add(2) == True
    assert items.pick() == 2
    assert items.remove(3) == False
    assert items.remove(3) == False
    assert items.add(1) == True
    assert items.remove(2) == True
    assert items.pick() == 1
    assert items.pick() == 1


def test_random_8():
    items = RandomSet()
    assert items.add(5) == True
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.remove(5) == True
    assert items.add(3) == True
    assert items.remove(3) == True
    assert items.add(1) == True
    assert items.pick() == 1
    assert items.pick() == 1


def test_random_9():
    items = RandomSet()
    assert items.add(2) == True
    assert items.remove(1) == False
    assert items.pick() == 2
    assert items.pick() == 2
    assert items.pick() == 2
    assert items.remove(2) == True
    assert items.add(3) == True
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.add(3) == False
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.pick() == 3
    assert items.remove(5) == False


def test_random_10():
    items = RandomSet()
    assert items.add(2) == True
    assert items.remove(5) == False
    assert items.add(3) == True
    assert items.remove(3) == True
    assert items.pick() == 2
    assert items.pick() == 2
    assert items.add(5) == True
    assert items.add(4) == True
    assert items.add(4) == False
    assert items.remove(5) == True
    assert items.add(2) == False


def test_random_11():
    items = RandomSet()
    assert items.add(5) == True
    assert items.pick() == 5
    assert items.add(4) == True
    assert items.remove(4) == True
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.remove(5) == True
    assert items.add(1) == True
    assert items.pick() == 1
    assert items.add(3) == True
    assert items.add(2) == True
    assert items.remove(3) == True
    assert items.remove(1) == True


def test_random_12():
    items = RandomSet()
    assert items.add(1) == True
    assert items.remove(4) == False
    assert items.remove(2) == False
    assert items.pick() == 1
    assert items.pick() == 1
    assert items.remove(1) == True
    assert items.add(5) == True
    assert items.add(5) == False
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.pick() == 5
    assert items.pick() == 5


def test_two_of_them_share_nothing():
    items = RandomSet()
    assert items.add(4) == True
    assert items.pick() == 4
    assert items.pick() == 4
    assert items.add(3) == True
    assert items.remove(4) == True
    other_items = RandomSet()
    assert other_items.add(4) == True
    assert other_items.add(5) == True
    assert other_items.remove(3) == False
    assert other_items.remove(5) == True
    assert other_items.pick() == 4
    assert other_items.pick() == 4
    assert other_items.add(5) == True
    assert other_items.remove(3) == False
    assert other_items.remove(4) == True
    assert other_items.remove(1) == False
    assert other_items.pick() == 5
    assert other_items.remove(4) == False
    assert other_items.pick() == 5
    assert other_items.remove(3) == False
    assert items.pick() == 3
    assert items.add(1) == True
    assert items.remove(3) == True
    assert items.remove(1) == True
    assert items.add(5) == True
    assert items.pick() == 5
