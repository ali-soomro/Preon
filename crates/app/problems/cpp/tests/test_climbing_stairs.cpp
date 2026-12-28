// Tests for climbing_stairs.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../climbing_stairs.cpp"
#include <cassert>

void test_example() {
    assert(ways(3) == 3);
}

void test_one_step() {
    assert(ways(1) == 1);
}

void test_two_steps() {
    assert(ways(2) == 2);
}

void test_five_steps() {
    assert(ways(5) == 8);
}

void test_many_steps() {
    // 45 would fit in an int too, but not the number after it.
    for (int i = 0; i < 20; i++) assert(ways(44) == 1'134'903'170);
}

void test_four_steps() {
    assert(ways(4) == 5);
}

void test_ten_steps() {
    assert(ways(10) == 89);
}

void test_random_1() {
    assert(ways(17) == 2584);
}

void test_random_2() {
    assert(ways(32) == 3524578);
}

void test_random_3() {
    assert(ways(22) == 28657);
}

void test_random_4() {
    assert(ways(8) == 34);
}

void test_random_5() {
    assert(ways(43) == 701408733);
}

void test_random_6() {
    assert(ways(11) == 144);
}

void test_random_7() {
    assert(ways(28) == 514229);
}

void test_random_8() {
    assert(ways(19) == 6765);
}

void test_random_9() {
    assert(ways(26) == 196418);
}

void test_random_10() {
    assert(ways(30) == 1346269);
}

void test_random_11() {
    assert(ways(15) == 987);
}

void test_random_12() {
    assert(ways(34) == 9227465);
}

void test_random_13() {
    assert(ways(6) == 13);
}

void test_random_14() {
    assert(ways(18) == 4181);
}

void test_random_15() {
    assert(ways(39) == 102334155);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_step, test_two_steps, test_five_steps,
                               test_four_steps, test_ten_steps, test_random_1, test_random_2,
                               test_random_3, test_random_4, test_random_5, test_random_6,
                               test_random_7, test_random_8, test_random_9, test_random_10,
                               test_random_11, test_random_12, test_random_13, test_random_14,
                               test_random_15};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
