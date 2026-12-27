// Tests for word_search_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../word_search_ii.cpp"
#include <cassert>

namespace preon_test {

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<vector<char>> board = {{'o', 'a', 'a', 'n'}, {'e', 't', 'a', 'e'}, {'i', 'h', 'k', 'r'}, {'i', 'f', 'l', 'v'}};
    vector<string> words = {"oath", "pea", "eat", "rain"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"eat", "oath"});
}

void test_same_cell_twice() {
    vector<vector<char>> board = {{'a', 'b'}, {'c', 'd'}};
    vector<string> words = {"aba", "abdb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{});
}

void test_one_cell() {
    vector<vector<char>> board = {{'a'}};
    vector<string> words = {"a", "aa"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"a"});
}

void test_one_inside_another() {
    vector<vector<char>> board = {{'a', 'b', 'c'}};
    vector<string> words = {"abc", "a", "ab", "ac"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"a", "ab", "abc"});
}

void test_backwards() {
    vector<vector<char>> board = {{'a', 'b', 'c'}};
    vector<string> words = {"cba"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"cba"});
}

void test_not_diagonally() {
    vector<vector<char>> board = {{'a', 'b'}, {'c', 'd'}};
    vector<string> words = {"ad", "bd"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bd"});
}

void test_found_in_two_places() {
    vector<vector<char>> board = {{'a', 'b', 'a'}};
    vector<string> words = {"ab"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"ab"});
}

void test_back_after_a_dead_end() {
    vector<vector<char>> board = {{'c', 'a', 'c'}, {'b', 'c', 'c'}};
    vector<string> words = {"acccb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"acccb"});
}

void test_one_column() {
    vector<vector<char>> board = {{'a'}, {'b'}, {'c'}};
    vector<string> words = {"abc", "cb", "ac"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"abc", "cb"});
}

void test_all_the_way_round() {
    vector<vector<char>> board = {{'a', 'b'}, {'d', 'c'}};
    vector<string> words = {"abcd", "dcba", "abcda"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"abcd", "dcba"});
}

void test_two_words_share_a_cell() {
    vector<vector<char>> board = {{'c', 'a', 't'}, {'x', 'o', 'x'}};
    vector<string> words = {"cat", "tac", "ao"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"ao", "cat", "tac"});
}

void test_same_start_other_ends() {
    vector<vector<char>> board = {{'c', 'a', 'r'}, {'x', 't', 'x'}};
    vector<string> words = {"car", "cat", "can"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"car", "cat"});
}

void test_not_enough_of_a_letter() {
    vector<vector<char>> board = {{'a', 'a'}, {'a', 'a'}};
    vector<string> words = {"aaaa", "aaaaa"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"aaaa"});
}

void test_not_over_the_edge() {
    vector<vector<char>> board = {{'a', 'b', 'c'}, {'d', 'e', 'f'}};
    vector<string> words = {"cd", "fa", "cf"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"cf"});
}

void test_random_1() {
    vector<vector<char>> board = {{'c', 'b', 'c', 'b'}, {'c', 'b', 'b', 'a'}, {'c', 'b', 'd', 'a'}, {'b', 'c', 'c', 'a'}};
    vector<string> words = {"cd", "cdbbb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"cd", "cdbbb"});
}

void test_random_2() {
    vector<vector<char>> board = {{'c', 'd', 'c', 'a'}, {'d', 'c', 'b', 'd'}};
    vector<string> words = {"cbcdcd", "dcdcdc"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"cbcdcd"});
}

void test_random_3() {
    vector<vector<char>> board = {{'a', 'a', 'c', 'b'}, {'a', 'b', 'c', 'c'}};
    vector<string> words = {"bcc", "cda", "bcccb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bcc"});
}

void test_random_4() {
    vector<vector<char>> board = {{'b', 'a', 'a'}, {'b', 'b', 'b'}};
    vector<string> words = {"abda", "abbbaa", "ba", "bb", "dabb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"ba", "bb"});
}

void test_random_5() {
    vector<vector<char>> board = {{'a', 'a'}, {'a', 'a'}, {'b', 'b'}, {'b', 'a'}};
    vector<string> words = {"aaaaaa", "babaaa"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"babaaa"});
}

void test_random_6() {
    vector<vector<char>> board = {{'a'}, {'a'}, {'a'}, {'b'}};
    vector<string> words = {"aaaaaa", "abd", "ac", "aaa"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"aaa"});
}

void test_random_7() {
    vector<vector<char>> board = {{'b', 'b', 'b'}, {'b', 'b', 'b'}};
    vector<string> words = {"bbbbbb", "cbb", "bbbc", "bbb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bbb", "bbbbbb"});
}

void test_random_8() {
    vector<vector<char>> board = {{'d', 'b'}, {'c', 'd'}, {'c', 'b'}};
    vector<string> words = {"dbbd", "dbdbd", "bdbd"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bdbd"});
}

void test_random_9() {
    vector<vector<char>> board = {{'b', 'a', 'a', 'b'}, {'c', 'a', 'b', 'c'}, {'b', 'c', 'c', 'c'}};
    vector<string> words = {"aabcb", "bcb", "ab"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"aabcb", "ab", "bcb"});
}

void test_random_10() {
    vector<vector<char>> board = {{'c', 'a', 'a', 'a'}};
    vector<string> words = {"caaaaa", "ca", "ddaa", "aa"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"aa", "ca"});
}

void test_random_11() {
    vector<vector<char>> board = {{'a', 'b'}, {'a', 'b'}};
    vector<string> words = {"abb", "dbb", "abbb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"abb"});
}

void test_random_12() {
    vector<vector<char>> board = {{'d', 'c', 'd', 'c'}, {'b', 'b', 'a', 'd'}, {'a', 'a', 'a', 'd'}};
    vector<string> words = {"dcdaba", "aba"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"aba", "dcdaba"});
}

void test_random_13() {
    vector<vector<char>> board = {{'d', 'b', 'c', 'd'}, {'b', 'c', 'c', 'b'}, {'c', 'c', 'a', 'b'}};
    vector<string> words = {"bbacc", "ccc", "bc", "bcb", "ccccb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bbacc", "bc", "bcb", "ccc", "ccccb"});
}

void test_random_14() {
    vector<vector<char>> board = {{'a'}, {'a'}, {'c'}};
    vector<string> words = {"cda", "caaac", "aba", "ccad"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{});
}

void test_random_15() {
    vector<vector<char>> board = {{'c', 'b'}, {'b', 'a'}, {'c', 'b'}};
    vector<string> words = {"bcb", "abc", "abcba", "dabc"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"abc", "bcb"});
}

void test_random_16() {
    vector<vector<char>> board = {{'b'}, {'b'}, {'b'}, {'a'}};
    vector<string> words = {"bbb", "abc", "dab", "bbbbbb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bbb"});
}

void test_random_17() {
    vector<vector<char>> board = {{'b', 'b'}, {'b', 'a'}, {'b', 'a'}};
    vector<string> words = {"abb", "bad", "ca", "bbad", "bbbb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"abb", "bbbb"});
}

void test_random_18() {
    vector<vector<char>> board = {{'a', 'b', 'a', 'a'}, {'b', 'b', 'a', 'b'}, {'b', 'a', 'a', 'b'}};
    vector<string> words = {"cad", "aacb", "abb", "bbbba", "bbba"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"abb", "bbba", "bbbba"});
}

void test_random_19() {
    vector<vector<char>> board = {{'b', 'c'}, {'b', 'c'}};
    vector<string> words = {"ccbcb", "bbcbcc", "ccbc", "cbcbcb", "bbcbb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{});
}

void test_random_20() {
    vector<vector<char>> board = {{'a', 'b'}, {'c', 'b'}, {'a', 'b'}};
    vector<string> words = {"bbbc", "cc", "dcc", "abbcbc"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{});
}

void test_random_21() {
    vector<vector<char>> board = {{'a', 'c', 'c', 'b'}, {'b', 'b', 'a', 'b'}};
    vector<string> words = {"ccabbb", "cccc", "dba", "bbab"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bbab"});
}

void test_random_22() {
    vector<vector<char>> board = {{'b', 'b', 'a'}, {'a', 'a', 'a'}, {'b', 'c', 'b'}};
    vector<string> words = {"bcb", "abba", "abbba"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"abba", "bcb"});
}

void test_random_23() {
    vector<vector<char>> board = {{'b', 'b', 'd', 'b'}, {'d', 'b', 'c', 'b'}, {'b', 'b', 'b', 'd'}, {'d', 'c', 'b', 'd'}};
    vector<string> words = {"dd", "bbcbb", "add", "bdbdb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"bbcbb", "dd"});
}

void test_random_24() {
    vector<vector<char>> board = {{'b', 'a', 'b'}, {'a', 'a', 'b'}};
    vector<string> words = {"ba", "cd"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"ba"});
}

void test_random_25() {
    vector<vector<char>> board = {{'a', 'a'}, {'a', 'b'}, {'a', 'b'}, {'b', 'b'}};
    vector<string> words = {"aab", "abba", "bab", "bbaaa", "babb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{"aab", "abba", "bab", "babb", "bbaaa"});
}

void test_every_call_starts_fresh() {
    vector<vector<char>> board = {{'a', 'b'}, {'c', 'd'}};
    vector<string> words = {"aba", "abdb"};
    assert(preon_test::sorted(find_words(board, words)) == vector<string>{});
    vector<vector<char>> board2 = {{'a', 'a'}, {'a', 'b'}, {'a', 'b'}, {'b', 'b'}};
    vector<string> words2 = {"aab", "abba", "bab", "bbaaa", "babb"};
    assert(preon_test::sorted(find_words(board2, words2)) == vector<string>{"aab", "abba", "bab", "babb", "bbaaa"});
    vector<vector<char>> board3 = {{'a'}};
    vector<string> words3 = {"a", "aa"};
    assert(preon_test::sorted(find_words(board3, words3)) == vector<string>{"a"});
    vector<vector<char>> board4 = {{'d', 'b', 'c', 'd'}, {'b', 'c', 'c', 'b'}, {'c', 'c', 'a', 'b'}};
    vector<string> words4 = {"bbacc", "ccc", "bc", "bcb", "ccccb"};
    assert(preon_test::sorted(find_words(board4, words4)) == vector<string>{"bbacc", "bc", "bcb", "ccc", "ccccb"});
    vector<vector<char>> board5 = {{'a', 'b', 'c'}};
    vector<string> words5 = {"cba"};
    assert(preon_test::sorted(find_words(board5, words5)) == vector<string>{"cba"});
    vector<vector<char>> board6 = {{'a', 'b'}, {'c', 'd'}};
    vector<string> words6 = {"aba", "abdb"};
    assert(preon_test::sorted(find_words(board6, words6)) == vector<string>{});
    vector<vector<char>> board7 = {{'a', 'a'}, {'a', 'b'}, {'a', 'b'}, {'b', 'b'}};
    vector<string> words7 = {"aab", "abba", "bab", "bbaaa", "babb"};
    assert(preon_test::sorted(find_words(board7, words7)) == vector<string>{"aab", "abba", "bab", "babb", "bbaaa"});
}
