# Tests for text_justification.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from text_justification import justify


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(justify(["This", "is", "an", "example", "of", "text", "justification."], 16)) == ["This    is    an", "example  of text", "justification.  "]


def test_one_word_on_a_line():
    assert plain(justify(["What", "must", "be", "acknowledgment", "shall", "be"], 16)) == ["What   must   be", "acknowledgment  ", "shall be        "]


def test_one_word():
    assert plain(justify(["a"], 3)) == ["a  "]


def test_fits_exactly():
    assert plain(justify(["ab", "cd"], 5)) == ["ab cd"]


def test_extra_space_goes_left():
    assert plain(justify(["a", "b", "c", "d"], 6)) == ["a  b c", "d     "]


def test_each_word_fills_a_line():
    assert plain(justify(["abc", "def"], 3)) == ["abc", "def"]


def test_two_extra_spaces():
    assert plain(justify(["a", "b", "c", "d", "efghij"], 9)) == ["a  b  c d", "efghij   "]


def test_the_last_line_is_full():
    assert plain(justify(["ab", "cd", "ef", "gh"], 5)) == ["ab cd", "ef gh"]


def test_all_on_one_line():
    assert plain(justify(["a", "b", "c"], 9)) == ["a b c    "]


def test_only_one_word_fits():
    assert plain(justify(["one", "three", "two"], 6)) == ["one   ", "three ", "two   "]


def test_one_space_too_few():
    assert plain(justify(["ab", "cd"], 4)) == ["ab  ", "cd  "]


def test_three_gaps_and_two_extra():
    assert plain(justify(["a", "b", "c", "d", "longword"], 9)) == ["a  b  c d", "longword "]


def test_one_letter_wide():
    assert plain(justify(["a", "b"], 1)) == ["a", "b"]


def test_a_long_sentence():
    assert plain(justify(["Science", "is", "what", "we", "understand", "well", "enough", "to", "explain"], 20)) == ["Science  is  what we", "understand      well", "enough to explain   "]


def test_random_1():
    assert plain(justify(['bunqc', 'xnb', 'jzc', 'nyiqyzm', 'yrlw'], 9)) == ['bunqc xnb', 'jzc      ', 'nyiqyzm  ', 'yrlw     ']


def test_random_2():
    assert plain(justify(['rpft', 'x'], 9)) == ['rpft x   ']


def test_random_3():
    assert plain(justify(['a', 'rbf', 'xq'], 12)) == ['a rbf xq    ']


def test_random_4():
    assert plain(justify(['srtw', 'x', 'qtdo', 'nl', 'skboqa', 'lrtjs', 'z', 'sitw'], 13)) == ['srtw  x  qtdo', 'nl     skboqa', 'lrtjs z sitw ']


def test_random_5():
    assert plain(justify(['fggwtdl', 'mmbge', 'oynlx', 'jk', 'zhwoykz', 'yncs', 'txweat', 'gvlxftj'], 15)) == ['fggwtdl   mmbge', 'oynlx        jk', 'zhwoykz    yncs', 'txweat gvlxftj ']


def test_random_6():
    assert plain(justify(['ygw', 'nqpeidm', 'tqcknmg', 'gauthy', 'puelmyn', 'y'], 9)) == ['ygw      ', 'nqpeidm  ', 'tqcknmg  ', 'gauthy   ', 'puelmyn y']


def test_random_7():
    assert plain(justify(['t', 'rvrpxvx'], 8)) == ['t       ', 'rvrpxvx ']


def test_random_8():
    assert plain(justify(['i', 'vivmewh', 'imtabaa', 'cb', 'mzqg'], 10)) == ['i  vivmewh', 'imtabaa cb', 'mzqg      ']


def test_random_9():
    assert plain(justify(['vk', 'ykqmhon'], 10)) == ['vk ykqmhon']


def test_random_10():
    assert plain(justify(['tsgt', 'rhbzrd', 'zq', 'e', 'usfz', 'orgaau'], 13)) == ['tsgt   rhbzrd', 'zq   e   usfz', 'orgaau       ']


def test_random_11():
    assert plain(justify(['mfo', 'msofg', 'dbsiab', 'frmxe', 'ncllgis', 'qzovxqg', 'ufo'], 12)) == ['mfo    msofg', 'dbsiab frmxe', 'ncllgis     ', 'qzovxqg ufo ']


def test_random_12():
    assert plain(justify(['yt', 'vzfdwp'], 10)) == ['yt vzfdwp ']


def test_random_13():
    assert plain(justify(['yqsubkg', 'exhs', 'evlpomz', 'xzoqvn'], 16)) == ['yqsubkg     exhs', 'evlpomz xzoqvn  ']


def test_random_14():
    assert plain(justify(['kwkkzj', 'ljsh', 'rke', 'bzovye', 'h', 'igfjmel'], 13)) == ['kwkkzj   ljsh', 'rke  bzovye h', 'igfjmel      ']


def test_random_15():
    assert plain(justify(['nrhomm', 'xne', 'fgis', 'r', 'nj', 'fkjwzlp'], 13)) == ['nrhomm    xne', 'fgis   r   nj', 'fkjwzlp      ']


def test_random_16():
    assert plain(justify(['gn', 'nj', 'lx', 'gm'], 14)) == ['gn nj lx gm   ']


def test_random_17():
    assert plain(justify(['klhq', 'mukm'], 15)) == ['klhq mukm      ']


def test_random_18():
    assert plain(justify(['tq', 'iak', 'iws', 'khleoan', 'j', 'ffdrc'], 15)) == ['tq    iak   iws', 'khleoan j ffdrc']


def test_random_19():
    assert plain(justify(['g', 'm'], 2)) == ['g ', 'm ']


def test_random_20():
    assert plain(justify(['oxw', 'qp', 'tgn', 'mre', 'n', 'xemnuy', 'kcovz'], 11)) == ['oxw  qp tgn', 'mre       n', 'xemnuy     ', 'kcovz      ']


def test_random_21():
    assert plain(justify(['vod', 's', 'krr', 'xnq'], 9)) == ['vod s krr', 'xnq      ']


def test_random_22():
    assert plain(justify(['f', 'iwgu', 'oszl', 'qilj', 'tfmi'], 5)) == ['f    ', 'iwgu ', 'oszl ', 'qilj ', 'tfmi ']


def test_random_23():
    assert plain(justify(['aunfl', 'rptp', 'e', 'qr', 'cj'], 9)) == ['aunfl    ', 'rptp e qr', 'cj       ']


def test_random_24():
    assert plain(justify(['n', 'b', 'yki', 'ub', 'tcl', 'bfbw', 'o'], 6)) == ['n    b', 'yki ub', 'tcl   ', 'bfbw o']


def test_random_25():
    assert plain(justify(['dwekml', 'exisa'], 9)) == ['dwekml   ', 'exisa    ']


def test_every_call_starts_fresh():
    tests = [test_example, test_one_word_on_a_line, test_one_word, test_fits_exactly,
             test_extra_space_goes_left, test_each_word_fills_a_line, test_two_extra_spaces,
             test_the_last_line_is_full, test_all_on_one_line, test_only_one_word_fits,
             test_one_space_too_few, test_three_gaps_and_two_extra, test_one_letter_wide,
             test_a_long_sentence, test_random_1, test_random_2, test_random_3, test_random_4,
             test_random_5, test_random_6, test_random_7, test_random_8, test_random_9, test_random_10,
             test_random_11, test_random_12, test_random_13, test_random_14, test_random_15,
             test_random_16, test_random_17, test_random_18, test_random_19, test_random_20,
             test_random_21, test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
