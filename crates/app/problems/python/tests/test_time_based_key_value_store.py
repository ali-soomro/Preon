# Tests for time_based_key_value_store.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from time_based_key_value_store import TimeMap


def test_example():
    store = TimeMap()
    store.set("colour", "red", 1)
    assert store.get("colour", 1) == "red"
    assert store.get("colour", 3) == "red"
    store.set("colour", "blue", 4)
    assert store.get("colour", 4) == "blue"
    assert store.get("colour", 3) == "red"


def test_too_early():
    store = TimeMap()
    store.set("a", "x", 10)
    assert store.get("a", 9) == ""


def test_unknown_key():
    assert TimeMap().get("a", 1) == ""


def test_separate_keys():
    store = TimeMap()
    store.set("a", "x", 1)
    store.set("b", "y", 2)
    assert [store.get("a", 5), store.get("b", 1), store.get("b", 5)] == ["x", "", "y"]


def test_quick():
    store = TimeMap()
    for time in range(1, 80_001):
        store.set("a", str(time), time * 2)
    for time in range(1, 80_001):
        assert store.get("a", time * 2 + 1) == str(time)


def test_time_zero():
    store = TimeMap()
    store.set("a", "x", 0)
    assert store.get("a", 0) == "x"


def test_any_letters():
    store = TimeMap()
    store.set("a", "é", 1)
    assert store.get("a", 1) == "é"


def test_between_many():
    store = TimeMap()
    store.set("a", "one", 10)
    store.set("a", "two", 20)
    store.set("a", "three", 30)
    store.set("a", "four", 40)
    assert store.get("a", 9) == ""
    assert store.get("a", 10) == "one"
    assert store.get("a", 19) == "one"
    assert store.get("a", 29) == "two"
    assert store.get("a", 30) == "three"
    assert store.get("a", 1_000_000) == "four"


def test_back_to_an_old_value():
    store = TimeMap()
    store.set("a", "on", 1)
    store.set("a", "off", 2)
    store.set("a", "on", 3)
    assert store.get("a", 2) == "off"
    assert store.get("a", 3) == "on"
    assert store.get("a", 1) == "on"


def test_same_time_for_two_keys():
    store = TimeMap()
    store.set("a", "x", 5)
    store.set("b", "y", 5)
    assert store.get("a", 5) == "x"
    assert store.get("b", 5) == "y"


def test_longer_keys():
    store = TimeMap()
    store.set("ab", "x", 1)
    assert store.get("a", 1) == ""
    assert store.get("ab", 1) == "x"


def test_random_1():
    store = TimeMap()
    store.set('a', 'blue', 3)
    store.set('b', 'grey', 4)
    store.set('b', 'red', 7)
    assert store.get('b', 9) == 'red'
    assert store.get('a', 3) == 'blue'
    store.set('a', 'pink', 9)
    assert store.get('a', 2) == ''
    store.set('a', 'red', 13)
    assert store.get('a', 0) == ''
    assert store.get('a', 5) == 'blue'
    store.set('a', 'grey', 14)
    store.set('b', 'blue', 16)
    assert store.get('b', 3) == ''


def test_random_2():
    store = TimeMap()
    store.set('b', 'pink', 1)
    store.set('a', 'red', 3)
    store.set('a', 'grey', 5)
    store.set('b', 'red', 8)
    assert store.get('a', 8) == 'grey'
    store.set('a', 'green', 11)
    assert store.get('a', 11) == 'green'
    assert store.get('a', 6) == 'grey'


def test_random_3():
    store = TimeMap()
    store.set('a', 'red', 4)
    assert store.get('b', 1) == ''
    assert store.get('b', 4) == ''
    assert store.get('a', 0) == ''
    assert store.get('b', 6) == ''
    assert store.get('a', 0) == ''
    store.set('a', 'grey', 6)
    assert store.get('a', 1) == ''
    store.set('a', 'pink', 7)
    assert store.get('a', 2) == ''
    store.set('a', 'pink', 8)
    assert store.get('a', 6) == 'grey'
    store.set('a', 'green', 12)


def test_random_4():
    store = TimeMap()
    store.set('a', 'green', 2)
    assert store.get('b', 4) == ''
    assert store.get('a', 2) == 'green'
    assert store.get('a', 0) == ''
    assert store.get('a', 0) == ''
    store.set('b', 'grey', 4)
    store.set('b', 'pink', 8)
    store.set('b', 'pink', 11)
    store.set('a', 'green', 15)
    assert store.get('a', 7) == 'green'
    store.set('b', 'grey', 19)
    assert store.get('a', 15) == 'green'
    store.set('a', 'green', 23)


def test_random_5():
    store = TimeMap()
    store.set('b', 'pink', 3)
    store.set('b', 'green', 6)
    assert store.get('a', 3) == ''
    assert store.get('a', 3) == ''
    assert store.get('a', 1) == ''
    store.set('b', 'red', 10)
    assert store.get('a', 7) == ''
    assert store.get('b', 3) == 'pink'
    assert store.get('b', 8) == 'green'


def test_random_6():
    store = TimeMap()
    store.set('b', 'grey', 1)
    store.set('b', 'green', 4)
    assert store.get('a', 6) == ''
    assert store.get('a', 2) == ''
    assert store.get('a', 5) == ''
    store.set('b', 'pink', 5)
    assert store.get('a', 5) == ''
    assert store.get('a', 3) == ''
    assert store.get('a', 2) == ''


def test_random_7():
    store = TimeMap()
    store.set('b', 'pink', 1)
    store.set('a', 'red', 2)
    assert store.get('a', 3) == 'red'
    assert store.get('a', 0) == ''
    store.set('a', 'grey', 3)
    store.set('a', 'pink', 4)
    assert store.get('a', 5) == 'pink'
    store.set('b', 'blue', 7)
    assert store.get('a', 4) == 'pink'


def test_random_8():
    store = TimeMap()
    store.set('a', 'grey', 4)
    assert store.get('b', 5) == ''
    store.set('a', 'green', 5)
    assert store.get('b', 1) == ''
    store.set('a', 'grey', 8)
    store.set('a', 'red', 9)
    store.set('a', 'grey', 11)
    assert store.get('b', 3) == ''
    store.set('b', 'green', 15)
    assert store.get('b', 10) == ''
    store.set('a', 'green', 16)
    assert store.get('a', 17) == 'green'
    assert store.get('b', 16) == 'green'


def test_random_9():
    store = TimeMap()
    store.set('b', 'grey', 2)
    assert store.get('a', 0) == ''
    store.set('a', 'grey', 5)
    assert store.get('a', 4) == ''
    assert store.get('b', 0) == ''
    store.set('b', 'pink', 8)
    assert store.get('a', 10) == 'grey'
    store.set('b', 'grey', 12)
    assert store.get('a', 5) == 'grey'
    assert store.get('b', 11) == 'pink'
    assert store.get('a', 8) == 'grey'
    store.set('a', 'red', 15)


def test_random_10():
    store = TimeMap()
    store.set('a', 'pink', 1)
    assert store.get('b', 3) == ''
    assert store.get('a', 3) == 'pink'
    assert store.get('a', 0) == ''
    assert store.get('a', 3) == 'pink'
    assert store.get('b', 3) == ''
    store.set('a', 'grey', 5)
    store.set('b', 'blue', 7)
    assert store.get('a', 5) == 'grey'
    assert store.get('a', 1) == 'pink'
    store.set('a', 'green', 11)


def test_random_11():
    store = TimeMap()
    store.set('b', 'pink', 4)
    store.set('b', 'blue', 6)
    assert store.get('a', 0) == ''
    assert store.get('a', 8) == ''
    store.set('b', 'grey', 10)
    store.set('a', 'red', 14)
    store.set('a', 'green', 16)
    assert store.get('a', 0) == ''
    assert store.get('a', 18) == 'green'


def test_random_12():
    store = TimeMap()
    store.set('b', 'red', 4)
    assert store.get('a', 2) == ''
    store.set('a', 'blue', 8)
    assert store.get('a', 8) == 'blue'
    assert store.get('b', 7) == 'red'
    store.set('b', 'green', 9)
    store.set('b', 'green', 12)
    store.set('a', 'blue', 16)
    assert store.get('a', 7) == ''
    assert store.get('b', 3) == ''


def test_two_of_them_share_nothing():
    store = TimeMap()
    store.set('a', 'blue', 3)
    store.set('b', 'grey', 4)
    store.set('b', 'red', 7)
    assert store.get('b', 9) == 'red'
    assert store.get('a', 3) == 'blue'
    store.set('a', 'pink', 9)
    other_store = TimeMap()
    other_store.set('b', 'pink', 1)
    other_store.set('a', 'red', 3)
    other_store.set('a', 'grey', 5)
    other_store.set('b', 'red', 8)
    assert other_store.get('a', 8) == 'grey'
    other_store.set('a', 'green', 11)
    assert other_store.get('a', 11) == 'green'
    assert other_store.get('a', 6) == 'grey'
    assert store.get('a', 2) == ''
    store.set('a', 'red', 13)
    assert store.get('a', 0) == ''
    assert store.get('a', 5) == 'blue'
    store.set('a', 'grey', 14)
    store.set('b', 'blue', 16)
    assert store.get('b', 3) == ''
