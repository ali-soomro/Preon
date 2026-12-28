// Tests for word_search.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../word_search.cpp"
#include <cassert>

void test_example() {
    vector<vector<char>> board = {{'A', 'B', 'C', 'E'}, {'S', 'F', 'C', 'S'}, {'A', 'D', 'E', 'E'}};
    assert(exists(board, "ABCCED") == true);
}

void test_turning() {
    vector<vector<char>> board = {{'A', 'B', 'C', 'E'}, {'S', 'F', 'C', 'S'}, {'A', 'D', 'E', 'E'}};
    assert(exists(board, "SEE") == true);
}

void test_cell_only_once() {
    vector<vector<char>> board = {{'A', 'B', 'C', 'E'}, {'S', 'F', 'C', 'S'}, {'A', 'D', 'E', 'E'}};
    assert(exists(board, "ABCB") == false);
}

void test_one_letter() {
    vector<vector<char>> board = {{'A'}};
    assert(exists(board, "A") == true);
}

void test_not_there() {
    vector<vector<char>> board = {{'A', 'B'}, {'C', 'D'}};
    assert(exists(board, "AD") == false);
}

void test_the_long_way_round() {
    vector<vector<char>> board = {{'A', 'A', 'B'}, {'C', 'A', 'A'}};
    assert(exists(board, "CAAAAB") == true);
}

void test_one_too_many() {
    vector<vector<char>> board = {{'A', 'A', 'B'}, {'C', 'A', 'A'}};
    assert(exists(board, "CAAAAAB") == false);
}

void test_not_round_the_edge() {
    vector<vector<char>> board = {{'A', 'B', 'C'}};
    assert(exists(board, "AC") == false);
}

void test_back_after_a_wrong_turn() {
    vector<vector<char>> board = {{'B', 'A', 'B'}, {'A', 'B', 'B'}, {'A', 'A', 'A'}};
    assert(exists(board, "AABAABBA") == true);
}

void test_no_cell_twice() {
    vector<vector<char>> board = {{'A', 'B'}, {'A', 'A'}};
    assert(exists(board, "AAABA") == false);
}

void test_one_other_letter() {
    vector<vector<char>> board = {{'A'}};
    assert(exists(board, "B") == false);
}

void test_word_is_longer_than_the_board() {
    vector<vector<char>> board = {{'A', 'A'}};
    assert(exists(board, "AAA") == false);
}

void test_upwards() {
    vector<vector<char>> board = {{'C'}, {'B'}, {'A'}};
    assert(exists(board, "ABC") == true);
}

void test_to_the_left() {
    vector<vector<char>> board = {{'C', 'B', 'A'}};
    assert(exists(board, "ABC") == true);
}

void test_starts_in_the_last_corner() {
    vector<vector<char>> board = {{'X', 'X'}, {'X', 'Y'}};
    assert(exists(board, "YX") == true);
}

void test_there_and_back() {
    vector<vector<char>> board = {{'A', 'B'}};
    assert(exists(board, "ABA") == false);
}

void test_in_a_spiral() {
    vector<vector<char>> board = {{'A', 'B', 'C'}, {'H', 'I', 'D'}, {'G', 'F', 'E'}};
    assert(exists(board, "ABCDEFGHI") == true);
}

void test_random_1() {
    vector<vector<char>> board = {{'A', 'A', 'A'}, {'A', 'B', 'B'}};
    assert(exists(board, "ABABAAA") == false);
}

void test_random_2() {
    vector<vector<char>> board = {{'B', 'C', 'C', 'B'}, {'A', 'B', 'C', 'C'}, {'B', 'B', 'B', 'C'}, {'B', 'A', 'A', 'C'}};
    assert(exists(board, "ABBBBC") == true);
}

void test_random_3() {
    vector<vector<char>> board = {{'B', 'B', 'A', 'B'}, {'B', 'A', 'B', 'B'}, {'B', 'A', 'B', 'B'}, {'B', 'A', 'A', 'B'}};
    assert(exists(board, "ABBB") == true);
}

void test_random_4() {
    vector<vector<char>> board = {{'A', 'A'}, {'A', 'A'}};
    assert(exists(board, "AAAAC") == false);
}

void test_random_5() {
    vector<vector<char>> board = {{'B', 'B'}, {'B', 'A'}, {'B', 'B'}};
    assert(exists(board, "BBABABB") == false);
}

void test_random_6() {
    vector<vector<char>> board = {{'A', 'B', 'B'}, {'A', 'B', 'A'}, {'A', 'A', 'A'}, {'A', 'B', 'B'}};
    assert(exists(board, "BBA") == true);
}

void test_random_7() {
    vector<vector<char>> board = {{'B', 'A', 'B'}, {'A', 'B', 'B'}, {'A', 'B', 'B'}, {'A', 'B', 'B'}};
    assert(exists(board, "BAABBBBA") == true);
}

void test_random_8() {
    vector<vector<char>> board = {{'A', 'B', 'A'}, {'A', 'C', 'A'}, {'B', 'A', 'B'}};
    assert(exists(board, "BBACA") == false);
}

void test_random_9() {
    vector<vector<char>> board = {{'B', 'B', 'A'}, {'A', 'B', 'B'}, {'A', 'B', 'A'}, {'B', 'A', 'B'}};
    assert(exists(board, "ABBABAB") == true);
}

void test_random_10() {
    vector<vector<char>> board = {{'A', 'B', 'B'}, {'A', 'B', 'A'}, {'A', 'A', 'A'}};
    assert(exists(board, "AABBAABA") == true);
}

void test_random_11() {
    vector<vector<char>> board = {{'A', 'B', 'B', 'A'}, {'B', 'B', 'A', 'A'}};
    assert(exists(board, "BABA") == true);
}

void test_random_12() {
    vector<vector<char>> board = {{'B', 'A', 'A', 'B'}, {'A', 'B', 'B', 'B'}, {'B', 'B', 'B', 'B'}};
    assert(exists(board, "BBBBBABAA") == true);
}

void test_random_13() {
    vector<vector<char>> board = {{'A', 'B'}, {'B', 'A'}, {'C', 'A'}, {'A', 'B'}};
    assert(exists(board, "AABCABA") == false);
}

void test_random_14() {
    vector<vector<char>> board = {{'B', 'A', 'B', 'A'}, {'B', 'B', 'A', 'B'}, {'A', 'B', 'B', 'A'}};
    assert(exists(board, "BABBABBAA") == false);
}

void test_random_15() {
    vector<vector<char>> board = {{'B', 'A', 'A', 'A'}, {'A', 'B', 'C', 'B'}, {'C', 'A', 'B', 'A'}};
    assert(exists(board, "ABAA") == true);
}

void test_random_16() {
    vector<vector<char>> board = {{'A', 'B', 'A', 'A'}, {'A', 'C', 'B', 'B'}};
    assert(exists(board, "CBAA") == true);
}

void test_random_17() {
    vector<vector<char>> board = {{'B', 'A'}, {'C', 'B'}};
    assert(exists(board, "ABCB") == true);
}

void test_random_18() {
    vector<vector<char>> board = {{'B', 'B', 'B'}, {'B', 'B', 'B'}, {'C', 'A', 'A'}};
    assert(exists(board, "AABBCBB") == false);
}

void test_random_19() {
    vector<vector<char>> board = {{'C'}, {'A'}, {'B'}, {'C'}};
    assert(exists(board, "ABC") == true);
}

void test_random_20() {
    vector<vector<char>> board = {{'B', 'B', 'A', 'A'}, {'B', 'A', 'A', 'A'}, {'B', 'A', 'A', 'A'}};
    assert(exists(board, "AAAAA") == true);
}

void test_random_21() {
    vector<vector<char>> board = {{'B', 'B', 'B'}, {'A', 'A', 'A'}, {'A', 'B', 'A'}};
    assert(exists(board, "BBAAABB") == false);
}

void test_random_22() {
    vector<vector<char>> board = {{'B', 'B'}, {'A', 'B'}};
    assert(exists(board, "BABBA") == false);
}

void test_random_23() {
    vector<vector<char>> board = {{'B', 'C', 'B', 'B'}, {'A', 'A', 'C', 'A'}, {'C', 'A', 'A', 'B'}};
    assert(exists(board, "AAACAAB") == false);
}

void test_random_24() {
    vector<vector<char>> board = {{'A', 'B', 'C'}, {'C', 'B', 'B'}, {'A', 'C', 'C'}, {'B', 'B', 'A'}};
    assert(exists(board, "BCBBB") == false);
}

void test_random_25() {
    vector<vector<char>> board = {{'A', 'B', 'B', 'B'}, {'B', 'B', 'A', 'A'}, {'B', 'A', 'A', 'B'}};
    assert(exists(board, "ACABAB") == false);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_turning, test_cell_only_once, test_one_letter,
                               test_not_there, test_the_long_way_round, test_one_too_many,
                               test_not_round_the_edge, test_back_after_a_wrong_turn,
                               test_no_cell_twice, test_one_other_letter,
                               test_word_is_longer_than_the_board, test_upwards, test_to_the_left,
                               test_starts_in_the_last_corner, test_there_and_back, test_in_a_spiral,
                               test_random_1, test_random_2, test_random_3, test_random_4,
                               test_random_5, test_random_6, test_random_7, test_random_8,
                               test_random_9, test_random_10, test_random_11, test_random_12,
                               test_random_13, test_random_14, test_random_15, test_random_16,
                               test_random_17, test_random_18, test_random_19, test_random_20,
                               test_random_21, test_random_22, test_random_23, test_random_24,
                               test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
