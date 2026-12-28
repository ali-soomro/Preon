// Tests for edit_distance.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../edit_distance.cpp"
#include <cassert>

void test_example() {
    assert(fewest_edits("horse", "ros") == 3);
}

void test_longer() {
    assert(fewest_edits("intention", "execution") == 5);
}

void test_from_nothing() {
    assert(fewest_edits("", "abc") == 3);
}

void test_to_nothing() {
    assert(fewest_edits("ab", "") == 2);
}

void test_the_same() {
    assert(fewest_edits("same", "same") == 0);
}

void test_one_replaced() {
    assert(fewest_edits("a", "b") == 1);
}

void test_one_missing_at_the_start() {
    assert(fewest_edits("abcdef", "bcdef") == 1);
}

void test_swapped_letters() {
    assert(fewest_edits("ab", "ba") == 2);
}

void test_long_texts() {
    assert(fewest_edits("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb") == 100);
}

void test_both_empty() {
    assert(fewest_edits("", "") == 0);
}

void test_one_missing_at_the_end() {
    assert(fewest_edits("abcdef", "abcde") == 1);
}

void test_one_missing_in_the_middle() {
    assert(fewest_edits("abcdef", "abdef") == 1);
}

void test_nothing_in_common() {
    assert(fewest_edits("abc", "xyzw") == 4);
}

void test_moved_by_one() {
    assert(fewest_edits("abcde", "eabcd") == 2);
}

void test_capitals_differ() {
    assert(fewest_edits("a", "A") == 1);
}

void test_random_1() {
    assert(fewest_edits("bcdb", "abcdb") == 1);
}

void test_random_2() {
    assert(fewest_edits("caa", "bda") == 2);
}

void test_random_3() {
    assert(fewest_edits("cdbd", "cdbbad") == 2);
}

void test_random_4() {
    assert(fewest_edits("cbacdab", "cbcdab") == 1);
}

void test_random_5() {
    assert(fewest_edits("aacbc", "dacbbc") == 2);
}

void test_random_6() {
    assert(fewest_edits("da", "ba") == 1);
}

void test_random_7() {
    assert(fewest_edits("cadad", "cdadc") == 2);
}

void test_random_8() {
    assert(fewest_edits("dbcb", "db") == 2);
}

void test_random_9() {
    assert(fewest_edits("addcbd", "addbcbd") == 1);
}

void test_random_10() {
    assert(fewest_edits("cbcaca", "dcac") == 3);
}

void test_random_11() {
    assert(fewest_edits("aaaaddb", "aaaaddb") == 0);
}

void test_random_12() {
    assert(fewest_edits("adba", "adbba") == 1);
}

void test_random_13() {
    assert(fewest_edits("addbbba", "addbbba") == 0);
}

void test_random_14() {
    assert(fewest_edits("aba", "aba") == 0);
}

void test_random_15() {
    assert(fewest_edits("cdb", "dddc") == 3);
}

void test_random_16() {
    assert(fewest_edits("b", "b") == 0);
}

void test_random_17() {
    assert(fewest_edits("dacbba", "ccbb") == 3);
}

void test_random_18() {
    assert(fewest_edits("bcabcba", "babdbc") == 3);
}

void test_random_19() {
    assert(fewest_edits("cbbba", "cadbca") == 3);
}

void test_random_20() {
    assert(fewest_edits("acc", "acc") == 0);
}

void test_random_21() {
    assert(fewest_edits("bbcbadc", "bbdacd") == 4);
}

void test_random_22() {
    assert(fewest_edits("cbbdad", "bcbb") == 4);
}

void test_random_23() {
    assert(fewest_edits("addaac", "da") == 4);
}

void test_random_24() {
    assert(fewest_edits("ccdacc", "dacdacddc") == 4);
}

void test_random_25() {
    assert(fewest_edits("ddbcb", "adaddab") == 4);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_longer, test_from_nothing, test_to_nothing,
                               test_the_same, test_one_replaced, test_one_missing_at_the_start,
                               test_swapped_letters, test_both_empty, test_one_missing_at_the_end,
                               test_one_missing_in_the_middle, test_nothing_in_common,
                               test_moved_by_one, test_capitals_differ, test_random_1, test_random_2,
                               test_random_3, test_random_4, test_random_5, test_random_6,
                               test_random_7, test_random_8, test_random_9, test_random_10,
                               test_random_11, test_random_12, test_random_13, test_random_14,
                               test_random_15, test_random_16, test_random_17, test_random_18,
                               test_random_19, test_random_20, test_random_21, test_random_22,
                               test_random_23, test_random_24, test_random_25};
    const int count = sizeof(preon_tests) / sizeof(preon_tests[0]);
    for (int i = 0; i < count; i++) preon_tests[i]();
    for (int i = count; i--;) preon_tests[i]();
}
