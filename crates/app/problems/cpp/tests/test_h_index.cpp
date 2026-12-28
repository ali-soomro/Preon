// Tests for h_index.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../h_index.cpp"
#include <cassert>

void test_example() {
    vector<int> citations = {3, 0, 6, 1, 5};
    assert(h_index(citations) == 3);
}

void test_mostly_ones() {
    vector<int> citations = {1, 3, 1};
    assert(h_index(citations) == 1);
}

void test_never_cited() {
    vector<int> citations = {0, 0};
    assert(h_index(citations) == 0);
}

void test_one_famous_paper() {
    vector<int> citations = {100};
    assert(h_index(citations) == 1);
}

void test_exactly_enough() {
    vector<int> citations = {4, 4, 4, 4};
    assert(h_index(citations) == 4);
}

void test_more_papers_than_citations() {
    vector<int> citations = {2, 2, 2, 2, 2};
    assert(h_index(citations) == 2);
}

void test_two_papers() {
    vector<int> citations = {11, 15};
    assert(h_index(citations) == 2);
}

void test_one_paper_never_cited() {
    vector<int> citations = {0};
    assert(h_index(citations) == 0);
}

void test_all_very_famous() {
    vector<int> citations = {90, 80, 70};
    assert(h_index(citations) == 3);
}

void test_cited_once_each() {
    vector<int> citations = {1, 1};
    assert(h_index(citations) == 1);
}

void test_half_never_cited() {
    vector<int> citations = {5, 0, 5, 0, 5};
    assert(h_index(citations) == 3);
}

void test_falling() {
    vector<int> citations = {10, 8, 5, 4, 3};
    assert(h_index(citations) == 4);
}

void test_the_fourth_isnt_enough() {
    vector<int> citations = {25, 8, 5, 3, 3};
    assert(h_index(citations) == 3);
}

void test_already_in_order() {
    vector<int> citations = {0, 1, 3, 5, 6};
    assert(h_index(citations) == 3);
}

void test_random_1() {
    vector<int> citations = {4, 0, 1, 4, 3, 1, 4, 3, 0, 2};
    assert(h_index(citations) == 3);
}

void test_random_2() {
    vector<int> citations = {5, 4, 2, 0, 2, 7, 0, 0, 4, 4};
    assert(h_index(citations) == 4);
}

void test_random_3() {
    vector<int> citations = {9, 5, 8};
    assert(h_index(citations) == 3);
}

void test_random_4() {
    vector<int> citations = {2, 9, 4, 3, 7, 6, 1, 1, 3, 3};
    assert(h_index(citations) == 4);
}

void test_random_5() {
    vector<int> citations = {7, 6, 6};
    assert(h_index(citations) == 3);
}

void test_random_6() {
    vector<int> citations = {4, 1, 3};
    assert(h_index(citations) == 2);
}

void test_random_7() {
    vector<int> citations = {4, 4, 2, 2};
    assert(h_index(citations) == 2);
}

void test_random_8() {
    vector<int> citations = {7, 3, 3, 2};
    assert(h_index(citations) == 3);
}

void test_random_9() {
    vector<int> citations = {7, 1, 1, 10, 0, 5, 1, 4, 5, 1};
    assert(h_index(citations) == 4);
}

void test_random_10() {
    vector<int> citations = {0, 10, 1, 4, 2, 10};
    assert(h_index(citations) == 3);
}

void test_random_11() {
    vector<int> citations = {3, 2};
    assert(h_index(citations) == 2);
}

void test_random_12() {
    vector<int> citations = {3, 1, 0, 3, 0, 0};
    assert(h_index(citations) == 2);
}

void test_random_13() {
    vector<int> citations = {1, 1, 1};
    assert(h_index(citations) == 1);
}

void test_random_14() {
    vector<int> citations = {5};
    assert(h_index(citations) == 1);
}

void test_random_15() {
    vector<int> citations = {2, 5, 3, 2, 0, 0, 1, 1};
    assert(h_index(citations) == 2);
}

void test_random_16() {
    vector<int> citations = {1, 3, 7, 3, 7, 7, 5, 5, 1};
    assert(h_index(citations) == 5);
}

void test_random_17() {
    vector<int> citations = {4, 4, 7, 3, 6, 1, 3, 5, 4, 1};
    assert(h_index(citations) == 4);
}

void test_random_18() {
    vector<int> citations = {8, 8, 4, 7, 0, 4, 6, 2, 8, 5};
    assert(h_index(citations) == 5);
}

void test_random_19() {
    vector<int> citations = {2, 2, 3, 7, 6, 7, 6, 6, 2, 5};
    assert(h_index(citations) == 5);
}

void test_random_20() {
    vector<int> citations = {0, 1};
    assert(h_index(citations) == 1);
}

void test_random_21() {
    vector<int> citations = {8, 5, 1, 1, 4, 8};
    assert(h_index(citations) == 4);
}

void test_random_22() {
    vector<int> citations = {1, 3, 6, 0, 6, 7, 6, 6, 6};
    assert(h_index(citations) == 6);
}

void test_random_23() {
    vector<int> citations = {0, 5};
    assert(h_index(citations) == 1);
}

void test_random_24() {
    vector<int> citations = {2, 5, 1, 5, 6, 0, 5, 0, 2, 6};
    assert(h_index(citations) == 5);
}

void test_random_25() {
    vector<int> citations = {1, 1, 5, 6, 6, 7, 7};
    assert(h_index(citations) == 5);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_mostly_ones, test_never_cited, test_one_famous_paper,
                               test_exactly_enough, test_more_papers_than_citations, test_two_papers,
                               test_one_paper_never_cited, test_all_very_famous, test_cited_once_each,
                               test_half_never_cited, test_falling, test_the_fourth_isnt_enough,
                               test_already_in_order, test_random_1, test_random_2, test_random_3,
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
