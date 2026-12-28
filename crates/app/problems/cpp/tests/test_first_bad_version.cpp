// Tests for first_bad_version.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../first_bad_version.cpp"
#include <cassert>

void test_example() {
    assert(first_bad(5, [](int version) { return version >= 4; }) == 4);
}

void test_only_one() {
    assert(first_bad(1, [](int version) { return true; }) == 1);
}

void test_all_bad() {
    assert(first_bad(10, [](int version) { return version >= 1; }) == 1);
}

void test_only_the_last() {
    assert(first_bad(10, [](int version) { return version >= 10; }) == 10);
}

void test_few_questions() {
    int asked = 0;
    auto is_bad = [&](int version) {
        asked++;
        return version >= 1'702'766;
    };
    assert(first_bad(2'000'000, is_bad) == 1'702'766);
    assert(asked < 60);
}

void test_every_place() {
    for (int n = 1; n < 20; n++)
        for (int bad = 1; bad <= n; bad++)
            assert(first_bad(n, [=](int version) { return version >= bad; }) == bad);
}

void test_very_many() {
    assert(first_bad(2147483647, [](int version) { return version >= 2000000000; }) == 2000000000);
}

void test_two_versions() {
    assert(first_bad(2, [](int version) { return version >= 2; }) == 2);
}

void test_random_1() {
    assert(first_bad(7, [](int version) { return version >= 4; }) == 4);
}

void test_random_2() {
    assert(first_bad(275, [](int version) { return version >= 213; }) == 213);
}

void test_random_3() {
    assert(first_bad(159, [](int version) { return version >= 64; }) == 64);
}

void test_random_4() {
    assert(first_bad(134, [](int version) { return version >= 84; }) == 84);
}

void test_random_5() {
    assert(first_bad(181, [](int version) { return version >= 147; }) == 147);
}

void test_random_6() {
    assert(first_bad(168, [](int version) { return version >= 118; }) == 118);
}

void test_random_7() {
    assert(first_bad(159, [](int version) { return version >= 6; }) == 6);
}

void test_random_8() {
    assert(first_bad(118, [](int version) { return version >= 68; }) == 68);
}

void test_random_9() {
    assert(first_bad(56, [](int version) { return version >= 33; }) == 33);
}

void test_random_10() {
    assert(first_bad(85, [](int version) { return version >= 30; }) == 30);
}

void test_random_11() {
    assert(first_bad(40, [](int version) { return version >= 38; }) == 38);
}

void test_random_12() {
    assert(first_bad(128, [](int version) { return version >= 124; }) == 124);
}

void test_random_13() {
    assert(first_bad(277, [](int version) { return version >= 165; }) == 165);
}

void test_random_14() {
    assert(first_bad(179, [](int version) { return version >= 51; }) == 51);
}

void test_random_15() {
    assert(first_bad(89, [](int version) { return version >= 49; }) == 49);
}

void test_random_16() {
    assert(first_bad(137, [](int version) { return version >= 17; }) == 17);
}

void test_random_17() {
    assert(first_bad(40, [](int version) { return version >= 32; }) == 32);
}

void test_random_18() {
    assert(first_bad(271, [](int version) { return version >= 32; }) == 32);
}

void test_random_19() {
    assert(first_bad(93, [](int version) { return version >= 80; }) == 80);
}

void test_random_20() {
    assert(first_bad(199, [](int version) { return version >= 130; }) == 130);
}

void test_random_21() {
    assert(first_bad(167, [](int version) { return version >= 124; }) == 124);
}

void test_random_22() {
    assert(first_bad(201, [](int version) { return version >= 178; }) == 178);
}

void test_random_23() {
    assert(first_bad(200, [](int version) { return version >= 43; }) == 43);
}

void test_random_24() {
    assert(first_bad(122, [](int version) { return version >= 93; }) == 93);
}

void test_random_25() {
    assert(first_bad(246, [](int version) { return version >= 143; }) == 143);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_only_one, test_all_bad, test_only_the_last,
                               test_two_versions, test_random_1, test_random_2, test_random_3,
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
