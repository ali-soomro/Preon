// Tests for text_justification.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../text_justification.cpp"
#include <cassert>

void test_example() {
    vector<string> words = {"This", "is", "an", "example", "of", "text", "justification."};
    assert(justify(words, 16) == vector<string>{"This    is    an", "example  of text", "justification.  "});
}

void test_one_word_on_a_line() {
    vector<string> words = {"What", "must", "be", "acknowledgment", "shall", "be"};
    assert(justify(words, 16) == vector<string>{"What   must   be", "acknowledgment  ", "shall be        "});
}

void test_one_word() {
    vector<string> words = {"a"};
    assert(justify(words, 3) == vector<string>{"a  "});
}

void test_fits_exactly() {
    vector<string> words = {"ab", "cd"};
    assert(justify(words, 5) == vector<string>{"ab cd"});
}

void test_extra_space_goes_left() {
    vector<string> words = {"a", "b", "c", "d"};
    assert(justify(words, 6) == vector<string>{"a  b c", "d     "});
}

void test_each_word_fills_a_line() {
    vector<string> words = {"abc", "def"};
    assert(justify(words, 3) == vector<string>{"abc", "def"});
}

void test_two_extra_spaces() {
    vector<string> words = {"a", "b", "c", "d", "efghij"};
    assert(justify(words, 9) == vector<string>{"a  b  c d", "efghij   "});
}

void test_the_last_line_is_full() {
    vector<string> words = {"ab", "cd", "ef", "gh"};
    assert(justify(words, 5) == vector<string>{"ab cd", "ef gh"});
}

void test_all_on_one_line() {
    vector<string> words = {"a", "b", "c"};
    assert(justify(words, 9) == vector<string>{"a b c    "});
}

void test_only_one_word_fits() {
    vector<string> words = {"one", "three", "two"};
    assert(justify(words, 6) == vector<string>{"one   ", "three ", "two   "});
}

void test_one_space_too_few() {
    vector<string> words = {"ab", "cd"};
    assert(justify(words, 4) == vector<string>{"ab  ", "cd  "});
}

void test_three_gaps_and_two_extra() {
    vector<string> words = {"a", "b", "c", "d", "longword"};
    assert(justify(words, 9) == vector<string>{"a  b  c d", "longword "});
}

void test_one_letter_wide() {
    vector<string> words = {"a", "b"};
    assert(justify(words, 1) == vector<string>{"a", "b"});
}

void test_a_long_sentence() {
    vector<string> words = {"Science", "is", "what", "we", "understand", "well", "enough", "to", "explain"};
    assert(justify(words, 20) == vector<string>{"Science  is  what we", "understand      well", "enough to explain   "});
}

void test_random_1() {
    vector<string> words = {"bunqc", "xnb", "jzc", "nyiqyzm", "yrlw"};
    assert(justify(words, 9) == vector<string>{"bunqc xnb", "jzc      ", "nyiqyzm  ", "yrlw     "});
}

void test_random_2() {
    vector<string> words = {"rpft", "x"};
    assert(justify(words, 9) == vector<string>{"rpft x   "});
}

void test_random_3() {
    vector<string> words = {"a", "rbf", "xq"};
    assert(justify(words, 12) == vector<string>{"a rbf xq    "});
}

void test_random_4() {
    vector<string> words = {"srtw", "x", "qtdo", "nl", "skboqa", "lrtjs", "z", "sitw"};
    assert(justify(words, 13) == vector<string>{"srtw  x  qtdo", "nl     skboqa", "lrtjs z sitw "});
}

void test_random_5() {
    vector<string> words = {"fggwtdl", "mmbge", "oynlx", "jk", "zhwoykz", "yncs", "txweat", "gvlxftj"};
    assert(justify(words, 15) == vector<string>{"fggwtdl   mmbge", "oynlx        jk", "zhwoykz    yncs", "txweat gvlxftj "});
}

void test_random_6() {
    vector<string> words = {"ygw", "nqpeidm", "tqcknmg", "gauthy", "puelmyn", "y"};
    assert(justify(words, 9) == vector<string>{"ygw      ", "nqpeidm  ", "tqcknmg  ", "gauthy   ", "puelmyn y"});
}

void test_random_7() {
    vector<string> words = {"t", "rvrpxvx"};
    assert(justify(words, 8) == vector<string>{"t       ", "rvrpxvx "});
}

void test_random_8() {
    vector<string> words = {"i", "vivmewh", "imtabaa", "cb", "mzqg"};
    assert(justify(words, 10) == vector<string>{"i  vivmewh", "imtabaa cb", "mzqg      "});
}

void test_random_9() {
    vector<string> words = {"vk", "ykqmhon"};
    assert(justify(words, 10) == vector<string>{"vk ykqmhon"});
}

void test_random_10() {
    vector<string> words = {"tsgt", "rhbzrd", "zq", "e", "usfz", "orgaau"};
    assert(justify(words, 13) == vector<string>{"tsgt   rhbzrd", "zq   e   usfz", "orgaau       "});
}

void test_random_11() {
    vector<string> words = {"mfo", "msofg", "dbsiab", "frmxe", "ncllgis", "qzovxqg", "ufo"};
    assert(justify(words, 12) == vector<string>{"mfo    msofg", "dbsiab frmxe", "ncllgis     ", "qzovxqg ufo "});
}

void test_random_12() {
    vector<string> words = {"yt", "vzfdwp"};
    assert(justify(words, 10) == vector<string>{"yt vzfdwp "});
}

void test_random_13() {
    vector<string> words = {"yqsubkg", "exhs", "evlpomz", "xzoqvn"};
    assert(justify(words, 16) == vector<string>{"yqsubkg     exhs", "evlpomz xzoqvn  "});
}

void test_random_14() {
    vector<string> words = {"kwkkzj", "ljsh", "rke", "bzovye", "h", "igfjmel"};
    assert(justify(words, 13) == vector<string>{"kwkkzj   ljsh", "rke  bzovye h", "igfjmel      "});
}

void test_random_15() {
    vector<string> words = {"nrhomm", "xne", "fgis", "r", "nj", "fkjwzlp"};
    assert(justify(words, 13) == vector<string>{"nrhomm    xne", "fgis   r   nj", "fkjwzlp      "});
}

void test_random_16() {
    vector<string> words = {"gn", "nj", "lx", "gm"};
    assert(justify(words, 14) == vector<string>{"gn nj lx gm   "});
}

void test_random_17() {
    vector<string> words = {"klhq", "mukm"};
    assert(justify(words, 15) == vector<string>{"klhq mukm      "});
}

void test_random_18() {
    vector<string> words = {"tq", "iak", "iws", "khleoan", "j", "ffdrc"};
    assert(justify(words, 15) == vector<string>{"tq    iak   iws", "khleoan j ffdrc"});
}

void test_random_19() {
    vector<string> words = {"g", "m"};
    assert(justify(words, 2) == vector<string>{"g ", "m "});
}

void test_random_20() {
    vector<string> words = {"oxw", "qp", "tgn", "mre", "n", "xemnuy", "kcovz"};
    assert(justify(words, 11) == vector<string>{"oxw  qp tgn", "mre       n", "xemnuy     ", "kcovz      "});
}

void test_random_21() {
    vector<string> words = {"vod", "s", "krr", "xnq"};
    assert(justify(words, 9) == vector<string>{"vod s krr", "xnq      "});
}

void test_random_22() {
    vector<string> words = {"f", "iwgu", "oszl", "qilj", "tfmi"};
    assert(justify(words, 5) == vector<string>{"f    ", "iwgu ", "oszl ", "qilj ", "tfmi "});
}

void test_random_23() {
    vector<string> words = {"aunfl", "rptp", "e", "qr", "cj"};
    assert(justify(words, 9) == vector<string>{"aunfl    ", "rptp e qr", "cj       "});
}

void test_random_24() {
    vector<string> words = {"n", "b", "yki", "ub", "tcl", "bfbw", "o"};
    assert(justify(words, 6) == vector<string>{"n    b", "yki ub", "tcl   ", "bfbw o"});
}

void test_random_25() {
    vector<string> words = {"dwekml", "exisa"};
    assert(justify(words, 9) == vector<string>{"dwekml   ", "exisa    "});
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_word_on_a_line, test_one_word, test_fits_exactly,
                               test_extra_space_goes_left, test_each_word_fills_a_line,
                               test_two_extra_spaces, test_the_last_line_is_full, test_all_on_one_line,
                               test_only_one_word_fits, test_one_space_too_few,
                               test_three_gaps_and_two_extra, test_one_letter_wide,
                               test_a_long_sentence, test_random_1, test_random_2, test_random_3,
                               test_random_4, test_random_5, test_random_6, test_random_7,
                               test_random_8, test_random_9, test_random_10, test_random_11,
                               test_random_12, test_random_13, test_random_14, test_random_15,
                               test_random_16, test_random_17, test_random_18, test_random_19,
                               test_random_20, test_random_21, test_random_22, test_random_23,
                               test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
