# Tests for accounts_merge.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from accounts_merge import merge_accounts


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    accounts = [["John", "john1@x", "john2@x"], ["John", "john1@x", "john3@x"], ["Mary", "mary@x"], ["John", "other@x"]]
    assert plain(sorted(merge_accounts(accounts))) == [["John", "john1@x", "john2@x", "john3@x"], ["John", "other@x"], ["Mary", "mary@x"]]


def test_nothing_shared():
    assert plain(sorted(merge_accounts([["A", "a@x"], ["B", "b@x"]]))) == [["A", "a@x"], ["B", "b@x"]]


def test_by_way_of_another():
    assert plain(sorted(merge_accounts([["A", "1@x", "2@x"], ["A", "3@x", "4@x"], ["A", "2@x", "3@x"]]))) == [["A", "1@x", "2@x", "3@x", "4@x"]]


def test_same_address_twice():
    assert plain(sorted(merge_accounts([["A", "b@x", "a@x", "b@x"]]))) == [["A", "a@x", "b@x"]]


def test_one_joins_several():
    assert plain(merge_accounts([["A", "1@x", "5@x"], ["A", "2@x"], ["A", "3@x"], ["A", "1@x", "2@x", "3@x"], ["A", "4@x", "5@x"]])) == [["A", "1@x", "2@x", "3@x", "4@x", "5@x"]]


def test_one_account():
    assert plain(merge_accounts([["A", "z@x", "b@x"]])) == [["A", "b@x", "z@x"]]


def test_exactly_the_same():
    assert plain(merge_accounts([["A", "a@x", "b@x"], ["A", "b@x", "a@x"]])) == [["A", "a@x", "b@x"]]


def test_same_name_two_people():
    assert plain(sorted(merge_accounts([["A", "2@x"], ["A", "1@x"]]))) == [["A", "1@x"], ["A", "2@x"]]


def test_a_chain():
    assert plain(merge_accounts([["A", "1@x", "2@x"], ["A", "2@x", "3@x"], ["A", "3@x", "4@x"], ["A", "4@x", "5@x"]])) == [["A", "1@x", "2@x", "3@x", "4@x", "5@x"]]


def test_name_looks_like_an_address():
    assert plain(sorted(merge_accounts([["a@x", "b@x"], ["c", "a@x"]]))) == [["a@x", "b@x"], ["c", "a@x"]]


def test_random_1():
    assert plain(sorted(merge_accounts([['Bob', 'b5@x', 'b7@x', 'b2@x'], ['Bob', 'b4@x'], ['Ann', 'a2@x', 'a6@x', 'a7@x'], ['Bob', 'b3@x', 'b4@x'], ['Ann', 'a2@x', 'a5@x'], ['Ann', 'a4@x', 'a6@x']]))) == [['Ann', 'a2@x', 'a4@x', 'a5@x', 'a6@x', 'a7@x'], ['Bob', 'b2@x', 'b5@x', 'b7@x'], ['Bob', 'b3@x', 'b4@x']]


def test_random_2():
    assert plain(sorted(merge_accounts([['Bob', 'b2@x'], ['Ann', 'a7@x', 'a6@x'], ['Ann', 'a5@x', 'a7@x', 'a4@x'], ['Bob', 'b2@x', 'b6@x', 'b5@x']]))) == [['Ann', 'a4@x', 'a5@x', 'a6@x', 'a7@x'], ['Bob', 'b2@x', 'b5@x', 'b6@x']]


def test_random_3():
    assert plain(sorted(merge_accounts([['Ann', 'a1@x'], ['Ann', 'a6@x', 'a3@x'], ['Ann', 'a3@x', 'a4@x'], ['Bob', 'b6@x', 'b6@x']]))) == [['Ann', 'a1@x'], ['Ann', 'a3@x', 'a4@x', 'a6@x'], ['Bob', 'b6@x']]


def test_random_4():
    assert plain(sorted(merge_accounts([['Ann', 'a3@x', 'a4@x'], ['Ann', 'a6@x']]))) == [['Ann', 'a3@x', 'a4@x'], ['Ann', 'a6@x']]


def test_random_5():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x', 'a3@x', 'a1@x'], ['Ann', 'a3@x'], ['Ann', 'a6@x', 'a5@x', 'a3@x'], ['Ann', 'a1@x', 'a1@x'], ['Ann', 'a3@x', 'a5@x', 'a3@x'], ['Bob', 'b6@x', 'b2@x']]))) == [['Ann', 'a1@x', 'a2@x', 'a3@x', 'a5@x', 'a6@x'], ['Bob', 'b2@x', 'b6@x']]


def test_random_6():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x', 'a7@x'], ['Ann', 'a2@x', 'a4@x', 'a7@x'], ['Ann', 'a1@x', 'a7@x']]))) == [['Ann', 'a1@x', 'a2@x', 'a4@x', 'a7@x']]


def test_random_7():
    assert plain(sorted(merge_accounts([['Ann', 'a3@x'], ['Bob', 'b5@x'], ['Ann', 'a5@x']]))) == [['Ann', 'a3@x'], ['Ann', 'a5@x'], ['Bob', 'b5@x']]


def test_random_8():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x'], ['Ann', 'a2@x']]))) == [['Ann', 'a2@x']]


def test_random_9():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x'], ['Ann', 'a2@x', 'a7@x', 'a3@x'], ['Bob', 'b5@x']]))) == [['Ann', 'a2@x', 'a3@x', 'a7@x'], ['Bob', 'b5@x']]


def test_random_10():
    assert plain(sorted(merge_accounts([['Ann', 'a1@x', 'a1@x'], ['Ann', 'a6@x', 'a6@x'], ['Ann', 'a4@x'], ['Bob', 'b5@x', 'b7@x', 'b4@x']]))) == [['Ann', 'a1@x'], ['Ann', 'a4@x'], ['Ann', 'a6@x'], ['Bob', 'b4@x', 'b5@x', 'b7@x']]


def test_random_11():
    assert plain(sorted(merge_accounts([['Ann', 'a4@x', 'a5@x'], ['Ann', 'a5@x'], ['Ann', 'a7@x', 'a2@x', 'a7@x'], ['Ann', 'a1@x'], ['Ann', 'a3@x', 'a7@x'], ['Bob', 'b1@x', 'b5@x']]))) == [['Ann', 'a1@x'], ['Ann', 'a2@x', 'a3@x', 'a7@x'], ['Ann', 'a4@x', 'a5@x'], ['Bob', 'b1@x', 'b5@x']]


def test_random_12():
    assert plain(sorted(merge_accounts([['Bob', 'b6@x', 'b5@x'], ['Bob', 'b2@x', 'b6@x'], ['Ann', 'a2@x'], ['Bob', 'b6@x', 'b1@x', 'b5@x']]))) == [['Ann', 'a2@x'], ['Bob', 'b1@x', 'b2@x', 'b5@x', 'b6@x']]


def test_random_13():
    assert plain(sorted(merge_accounts([['Ann', 'a1@x', 'a1@x'], ['Ann', 'a2@x', 'a4@x'], ['Bob', 'b7@x', 'b2@x'], ['Ann', 'a4@x'], ['Ann', 'a7@x', 'a7@x']]))) == [['Ann', 'a1@x'], ['Ann', 'a2@x', 'a4@x'], ['Ann', 'a7@x'], ['Bob', 'b2@x', 'b7@x']]


def test_random_14():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x', 'a7@x'], ['Ann', 'a5@x'], ['Bob', 'b4@x', 'b6@x', 'b6@x'], ['Ann', 'a3@x', 'a2@x', 'a6@x'], ['Bob', 'b4@x', 'b1@x'], ['Ann', 'a6@x', 'a4@x', 'a7@x']]))) == [['Ann', 'a2@x', 'a3@x', 'a4@x', 'a6@x', 'a7@x'], ['Ann', 'a5@x'], ['Bob', 'b1@x', 'b4@x', 'b6@x']]


def test_random_15():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x', 'a6@x', 'a3@x'], ['Bob', 'b3@x', 'b4@x'], ['Bob', 'b7@x'], ['Ann', 'a4@x', 'a5@x']]))) == [['Ann', 'a2@x', 'a3@x', 'a6@x'], ['Ann', 'a4@x', 'a5@x'], ['Bob', 'b3@x', 'b4@x'], ['Bob', 'b7@x']]


def test_random_16():
    assert plain(sorted(merge_accounts([['Bob', 'b6@x', 'b4@x'], ['Bob', 'b2@x'], ['Ann', 'a5@x'], ['Bob', 'b2@x'], ['Bob', 'b4@x', 'b3@x'], ['Ann', 'a3@x']]))) == [['Ann', 'a3@x'], ['Ann', 'a5@x'], ['Bob', 'b2@x'], ['Bob', 'b3@x', 'b4@x', 'b6@x']]


def test_random_17():
    assert plain(sorted(merge_accounts([['Bob', 'b5@x'], ['Ann', 'a6@x', 'a2@x'], ['Ann', 'a3@x'], ['Ann', 'a7@x', 'a5@x', 'a2@x'], ['Ann', 'a2@x', 'a2@x', 'a5@x'], ['Bob', 'b5@x']]))) == [['Ann', 'a2@x', 'a5@x', 'a6@x', 'a7@x'], ['Ann', 'a3@x'], ['Bob', 'b5@x']]


def test_random_18():
    assert plain(sorted(merge_accounts([['Ann', 'a1@x', 'a4@x', 'a3@x'], ['Ann', 'a1@x']]))) == [['Ann', 'a1@x', 'a3@x', 'a4@x']]


def test_random_19():
    assert plain(sorted(merge_accounts([['Ann', 'a6@x', 'a7@x', 'a3@x'], ['Ann', 'a7@x'], ['Ann', 'a4@x'], ['Ann', 'a4@x', 'a5@x'], ['Bob', 'b5@x', 'b4@x', 'b1@x']]))) == [['Ann', 'a3@x', 'a6@x', 'a7@x'], ['Ann', 'a4@x', 'a5@x'], ['Bob', 'b1@x', 'b4@x', 'b5@x']]


def test_random_20():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x', 'a1@x', 'a4@x'], ['Bob', 'b1@x', 'b1@x', 'b6@x'], ['Bob', 'b6@x']]))) == [['Ann', 'a1@x', 'a2@x', 'a4@x'], ['Bob', 'b1@x', 'b6@x']]


def test_random_21():
    assert plain(sorted(merge_accounts([['Ann', 'a3@x', 'a6@x'], ['Ann', 'a1@x', 'a6@x']]))) == [['Ann', 'a1@x', 'a3@x', 'a6@x']]


def test_random_22():
    assert plain(sorted(merge_accounts([['Ann', 'a2@x', 'a5@x', 'a5@x'], ['Bob', 'b7@x', 'b5@x'], ['Bob', 'b1@x', 'b2@x'], ['Ann', 'a4@x']]))) == [['Ann', 'a2@x', 'a5@x'], ['Ann', 'a4@x'], ['Bob', 'b1@x', 'b2@x'], ['Bob', 'b5@x', 'b7@x']]


def test_random_23():
    assert plain(sorted(merge_accounts([['Ann', 'a6@x', 'a2@x'], ['Ann', 'a7@x'], ['Ann', 'a7@x', 'a2@x'], ['Ann', 'a2@x'], ['Ann', 'a7@x', 'a5@x', 'a1@x'], ['Ann', 'a3@x', 'a4@x', 'a3@x']]))) == [['Ann', 'a1@x', 'a2@x', 'a5@x', 'a6@x', 'a7@x'], ['Ann', 'a3@x', 'a4@x']]


def test_random_24():
    assert plain(sorted(merge_accounts([['Ann', 'a4@x'], ['Ann', 'a2@x', 'a2@x', 'a4@x']]))) == [['Ann', 'a2@x', 'a4@x']]


def test_random_25():
    assert plain(sorted(merge_accounts([['Ann', 'a3@x'], ['Bob', 'b2@x', 'b6@x', 'b7@x'], ['Bob', 'b4@x']]))) == [['Ann', 'a3@x'], ['Bob', 'b2@x', 'b6@x', 'b7@x'], ['Bob', 'b4@x']]


def test_every_call_starts_fresh():
    assert plain(sorted(merge_accounts([["A", "1@x", "2@x"], ["A", "3@x", "4@x"], ["A", "2@x", "3@x"]]))) == [["A", "1@x", "2@x", "3@x", "4@x"]]
    assert plain(sorted(merge_accounts([['Ann', 'a3@x'], ['Bob', 'b2@x', 'b6@x', 'b7@x'], ['Bob', 'b4@x']]))) == [['Ann', 'a3@x'], ['Bob', 'b2@x', 'b6@x', 'b7@x'], ['Bob', 'b4@x']]
    assert plain(sorted(merge_accounts([["A", "b@x", "a@x", "b@x"]]))) == [["A", "a@x", "b@x"]]
    assert plain(sorted(merge_accounts([['Ann', 'a3@x'], ['Bob', 'b5@x'], ['Ann', 'a5@x']]))) == [['Ann', 'a3@x'], ['Ann', 'a5@x'], ['Bob', 'b5@x']]
    assert plain(merge_accounts([["A", "1@x", "5@x"], ["A", "2@x"], ["A", "3@x"], ["A", "1@x", "2@x", "3@x"], ["A", "4@x", "5@x"]])) == [["A", "1@x", "2@x", "3@x", "4@x", "5@x"]]
    assert plain(sorted(merge_accounts([["A", "1@x", "2@x"], ["A", "3@x", "4@x"], ["A", "2@x", "3@x"]]))) == [["A", "1@x", "2@x", "3@x", "4@x"]]
    assert plain(sorted(merge_accounts([['Ann', 'a3@x'], ['Bob', 'b2@x', 'b6@x', 'b7@x'], ['Bob', 'b4@x']]))) == [['Ann', 'a3@x'], ['Bob', 'b2@x', 'b6@x', 'b7@x'], ['Bob', 'b4@x']]
