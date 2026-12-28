// Tests for n_queens_ii.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../n_queens_ii.cpp"
#include <cassert>

void test_example() {
    assert(count_queens(4) == 2);
}

void test_one() {
    assert(count_queens(1) == 1);
}

void test_no_way() {
    assert(count_queens(3) == 0);
}

void test_five() {
    assert(count_queens(5) == 10);
}

void test_six() {
    assert(count_queens(6) == 4);
}

void test_normal_board() {
    assert(count_queens(8) == 92);
}

void test_two() {
    assert(count_queens(2) == 0);
}

void test_seven() {
    assert(count_queens(7) == 40);
}

void test_nine() {
    assert(count_queens(9) == 352);
}

void test_one_after_the_other() {
    assert(count_queens(4) == 2);
    assert(count_queens(1) == 1);
    assert(count_queens(5) == 10);
    assert(count_queens(2) == 0);
    assert(count_queens(4) == 2);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one, test_no_way, test_five, test_six,
                               test_normal_board, test_two, test_seven, test_nine,
                               test_one_after_the_other};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
