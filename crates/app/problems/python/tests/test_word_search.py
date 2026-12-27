# Tests for word_search.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from word_search import exists


def cells(rows):
    return [list(row) for row in rows]


def test_example():
    assert exists(cells(["ABCE", "SFCS", "ADEE"]), "ABCCED") == True


def test_turning():
    assert exists(cells(["ABCE", "SFCS", "ADEE"]), "SEE") == True


def test_cell_only_once():
    assert exists(cells(["ABCE", "SFCS", "ADEE"]), "ABCB") == False


def test_one_letter():
    assert exists(cells(["A"]), "A") == True


def test_not_there():
    assert exists(cells(["AB", "CD"]), "AD") == False


def test_the_long_way_round():
    assert exists(cells(["AAB", "CAA"]), "CAAAAB") == True


def test_one_too_many():
    assert exists(cells(["AAB", "CAA"]), "CAAAAAB") == False


def test_not_round_the_edge():
    assert exists(cells(["ABC"]), "AC") == False


def test_back_after_a_wrong_turn():
    assert exists(cells(["BAB", "ABB", "AAA"]), "AABAABBA") == True


def test_no_cell_twice():
    assert exists(cells(["AB", "AA"]), "AAABA") == False


def test_one_other_letter():
    assert exists(cells(["A"]), "B") == False


def test_word_is_longer_than_the_board():
    assert exists(cells(["AA"]), "AAA") == False


def test_upwards():
    assert exists(cells(["C", "B", "A"]), "ABC") == True


def test_to_the_left():
    assert exists(cells(["CBA"]), "ABC") == True


def test_starts_in_the_last_corner():
    assert exists(cells(["XX", "XY"]), "YX") == True


def test_there_and_back():
    assert exists(cells(["AB"]), "ABA") == False


def test_in_a_spiral():
    assert exists(cells(["ABC", "HID", "GFE"]), "ABCDEFGHI") == True


def test_random_1():
    assert exists(cells(['AAA', 'ABB']), 'ABABAAA') == False


def test_random_2():
    assert exists(cells(['BCCB', 'ABCC', 'BBBC', 'BAAC']), 'ABBBBC') == True


def test_random_3():
    assert exists(cells(['BBAB', 'BABB', 'BABB', 'BAAB']), 'ABBB') == True


def test_random_4():
    assert exists(cells(['AA', 'AA']), 'AAAAC') == False


def test_random_5():
    assert exists(cells(['BB', 'BA', 'BB']), 'BBABABB') == False


def test_random_6():
    assert exists(cells(['ABB', 'ABA', 'AAA', 'ABB']), 'BBA') == True


def test_random_7():
    assert exists(cells(['BAB', 'ABB', 'ABB', 'ABB']), 'BAABBBBA') == True


def test_random_8():
    assert exists(cells(['ABA', 'ACA', 'BAB']), 'BBACA') == False


def test_random_9():
    assert exists(cells(['BBA', 'ABB', 'ABA', 'BAB']), 'ABBABAB') == True


def test_random_10():
    assert exists(cells(['ABB', 'ABA', 'AAA']), 'AABBAABA') == True


def test_random_11():
    assert exists(cells(['ABBA', 'BBAA']), 'BABA') == True


def test_random_12():
    assert exists(cells(['BAAB', 'ABBB', 'BBBB']), 'BBBBBABAA') == True


def test_random_13():
    assert exists(cells(['AB', 'BA', 'CA', 'AB']), 'AABCABA') == False


def test_random_14():
    assert exists(cells(['BABA', 'BBAB', 'ABBA']), 'BABBABBAA') == False


def test_random_15():
    assert exists(cells(['BAAA', 'ABCB', 'CABA']), 'ABAA') == True


def test_random_16():
    assert exists(cells(['ABAA', 'ACBB']), 'CBAA') == True


def test_random_17():
    assert exists(cells(['BA', 'CB']), 'ABCB') == True


def test_random_18():
    assert exists(cells(['BBB', 'BBB', 'CAA']), 'AABBCBB') == False


def test_random_19():
    assert exists(cells(['C', 'A', 'B', 'C']), 'ABC') == True


def test_random_20():
    assert exists(cells(['BBAA', 'BAAA', 'BAAA']), 'AAAAA') == True


def test_random_21():
    assert exists(cells(['BBB', 'AAA', 'ABA']), 'BBAAABB') == False


def test_random_22():
    assert exists(cells(['BB', 'AB']), 'BABBA') == False


def test_random_23():
    assert exists(cells(['BCBB', 'AACA', 'CAAB']), 'AAACAAB') == False


def test_random_24():
    assert exists(cells(['ABC', 'CBB', 'ACC', 'BBA']), 'BCBBB') == False


def test_random_25():
    assert exists(cells(['ABBB', 'BBAA', 'BAAB']), 'ACABAB') == False


def test_every_call_starts_fresh():
    tests = [test_example, test_turning, test_cell_only_once, test_one_letter, test_not_there,
             test_the_long_way_round, test_one_too_many, test_not_round_the_edge,
             test_back_after_a_wrong_turn, test_no_cell_twice, test_one_other_letter,
             test_word_is_longer_than_the_board, test_upwards, test_to_the_left,
             test_starts_in_the_last_corner, test_there_and_back, test_in_a_spiral, test_random_1,
             test_random_2, test_random_3, test_random_4, test_random_5, test_random_6, test_random_7,
             test_random_8, test_random_9, test_random_10, test_random_11, test_random_12,
             test_random_13, test_random_14, test_random_15, test_random_16, test_random_17,
             test_random_18, test_random_19, test_random_20, test_random_21, test_random_22,
             test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
