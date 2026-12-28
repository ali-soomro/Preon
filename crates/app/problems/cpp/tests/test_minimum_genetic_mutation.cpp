// Tests for minimum_genetic_mutation.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../minimum_genetic_mutation.cpp"
#include <cassert>

void test_example() {
    vector<string> bank = {"AACCGGTA", "AACCGCTA", "AAACGGTA"};
    assert(fewest_changes("AACCGGTT", "AAACGGTA", bank) == 2);
}

void test_one_change() {
    vector<string> bank = {"AACCGGTA"};
    assert(fewest_changes("AACCGGTT", "AACCGGTA", bank) == 1);
}

void test_end_not_in_the_bank() {
    vector<string> bank = {};
    assert(fewest_changes("AACCGGTT", "AACCGGTA", bank) == -1);
}

void test_missing_step() {
    vector<string> bank = {"AACCCCCC"};
    assert(fewest_changes("AAAAACCC", "AACCCCCC", bank) == -1);
}

void test_three_changes() {
    vector<string> bank = {"AAAACCCC", "AAACCCCC", "AACCCCCC"};
    assert(fewest_changes("AAAAACCC", "AACCCCCC", bank) == 3);
}

void test_the_long_way_round() {
    vector<string> bank = {"GAAAAAAA", "GCAAAAAA", "CCAAAAAA"};
    assert(fewest_changes("AAAAAAAA", "CCAAAAAA", bank) == 3);
}

void test_two_ways() {
    vector<string> bank = {"GAAAAAAA", "GCAAAAAA", "CAAAAAAA", "CCAAAAAA"};
    assert(fewest_changes("AAAAAAAA", "CCAAAAAA", bank) == 2);
}

void test_close_but_not_in_the_bank() {
    vector<string> bank = {"AAAAAAAG", "AAAAAAAT"};
    assert(fewest_changes("AAAAAAAA", "AAAAAAAC", bank) == -1);
}

void test_same_place_twice() {
    vector<string> bank = {"GAAAAAAA", "GAAAAAAC", "CAAAAAAC"};
    assert(fewest_changes("AAAAAAAA", "CAAAAAAC", bank) == 3);
}

void test_start_is_in_the_bank() {
    vector<string> bank = {"AAAAAAAA", "AAAAAAAC", "AAAAAACC"};
    assert(fewest_changes("AAAAAAAA", "AAAAAACC", bank) == 2);
}

void test_dead_end_first() {
    vector<string> bank = {"CAAAAAAA", "CCAAAAAA", "AAAAAAAT", "AAAAAATT"};
    assert(fewest_changes("AAAAAAAA", "AAAAAATT", bank) == 2);
}

void test_every_letter() {
    vector<string> bank = {"CAAAAAAA", "CCAAAAAA", "CCCAAAAA", "CCCCAAAA", "CCCCCAAA", "CCCCCCAA", "CCCCCCCA", "CCCCCCCC"};
    assert(fewest_changes("AAAAAAAA", "CCCCCCCC", bank) == 8);
}

void test_random_1() {
    vector<string> bank = {"ATGAGATG", "TTGAGATC", "TTTAGATC", "ATGAGATC"};
    assert(fewest_changes("ATGAGCTG", "TTTAGATC", bank) == 4);
}

void test_random_2() {
    vector<string> bank = {"ATTAGGGC", "ACTAGGGC", "GTTAGGGC", "GCTAGGGC"};
    assert(fewest_changes("TCTAGGGC", "ATTAGGGC", bank) == 2);
}

void test_random_3() {
    vector<string> bank = {"CTCGTATA", "CTCTTTTA", "GTCTTTTA", "CTCTTATA", "CTAGTATA"};
    assert(fewest_changes("TTAGTATA", "GTCTTTTA", bank) == 5);
}

void test_random_4() {
    vector<string> bank = {"ACGGGTTC", "ACGGATTC"};
    assert(fewest_changes("ACGGGTTG", "ACGGAATC", bank) == -1);
}

void test_random_5() {
    vector<string> bank = {"ACACGAGC", "ACTCGGGG", "ACACGTGC", "ACTCGGGC", "AGTCGGGG", "ACACGGGC"};
    assert(fewest_changes("AAACGAGC", "AGTCGGGG", bank) == 5);
}

void test_random_6() {
    vector<string> bank = {"GCACGCGC", "GGAAGCGG"};
    assert(fewest_changes("GCAAGCGC", "GGAAGCGG", bank) == -1);
}

void test_random_7() {
    vector<string> bank = {"ATTAGGTC"};
    assert(fewest_changes("ACTAGGTC", "ATTAGGTC", bank) == 1);
}

void test_random_8() {
    vector<string> bank = {"ATTCACAT", "GTGTTCTG", "GTGCACAT", "GTGCACTG", "GTGCACAG", "ATGCACAT"};
    assert(fewest_changes("GTGTACTG", "ATTCACAT", bank) == 5);
}

void test_random_9() {
    vector<string> bank = {"TCGATATG", "TGGATATG", "TCGAAATA", "TCGAAATG", "TCTAAATA", "CCTAAATA"};
    assert(fewest_changes("ACTAAATA", "TCGATATG", bank) == 4);
}

void test_random_10() {
    vector<string> bank = {"TCGGCCAA", "TCGGGCAA", "TCAGCCAA", "TCGGCCCA"};
    assert(fewest_changes("TCGGGCAG", "TCGGCCCA", bank) == 3);
}

void test_random_11() {
    vector<string> bank = {"GGACAAAT", "GGTCAAGT", "GGACAATT", "GGTCAATT"};
    assert(fewest_changes("GGTCAACT", "GGACAAAT", bank) == 3);
}

void test_random_12() {
    vector<string> bank = {"ATTCAGCG", "ATTCACCG"};
    assert(fewest_changes("ATTCCGCG", "ATTCACCG", bank) == 2);
}

void test_random_13() {
    vector<string> bank = {"TACTATGT", "CAGTATGC", "AAGTATGC", "AACTATGC", "CAGTATGT", "TACTATGC"};
    assert(fewest_changes("TACTCTGC", "CAGTATGT", bank) == 5);
}

void test_random_14() {
    vector<string> bank = {"ATTTACAC", "ATTTACCC", "ATGTACAC"};
    assert(fewest_changes("ATGTAAAC", "ATTTACCC", bank) == 3);
}

void test_random_15() {
    vector<string> bank = {"GCTTGGCG", "GGTTAGCG", "GTTTGGCG", "GGTTGGCG", "GATTGGCG"};
    assert(fewest_changes("CCTTGGCG", "GATTGGCG", bank) == 2);
}

void test_random_16() {
    vector<string> bank = {"TTCTGTTA", "TTCTATTA", "TTCTCTTA"};
    assert(fewest_changes("TGCTGTTA", "TTCTCTTA", bank) == 2);
}

void test_random_17() {
    vector<string> bank = {"TGCCACCA", "TGTCTCGA", "TGTCACCA", "TGTCCCCA", "TGTTTCGA", "TGTCACGA"};
    assert(fewest_changes("TGTATCGA", "TGTCCCCA", bank) == 4);
}

void test_random_18() {
    vector<string> bank = {"TAAGCGCC", "TAAGGGCC", "TAAGTGCC", "TAAGGTCC", "TAAGCTCC"};
    assert(fewest_changes("CAAGCTCC", "TAAGGGCC", bank) == 3);
}

void test_random_19() {
    vector<string> bank = {"AACCATGT", "GTCCAGGA", "ATCCAGGT", "ATCCAGGA", "AACCAGGT"};
    assert(fewest_changes("AACCACGT", "ATCCAGGA", bank) == 3);
}

void test_random_20() {
    vector<string> bank = {"ACCCCGCC", "TCCCCGCC"};
    assert(fewest_changes("ACCCCGTC", "ACCCCGCC", bank) == 1);
}

void test_random_21() {
    vector<string> bank = {"CGGCTAAC", "ATTTTAAA", "CGATTAAC", "CGGTTAAC", "CGTTTAAC", "CGTTTAAA"};
    assert(fewest_changes("CTTTTAAA", "CGGCTAAC", bank) == 4);
}

void test_random_22() {
    vector<string> bank = {"AGATATAC"};
    assert(fewest_changes("GGATATAC", "AGATATAC", bank) == 1);
}

void test_random_23() {
    vector<string> bank = {};
    assert(fewest_changes("CACGTGGA", "CACGTGGG", bank) == -1);
}

void test_random_24() {
    vector<string> bank = {"CCTACTAC", "CCCACTAC", "CCCGATAC", "CCCAATAC", "CCGACTAC"};
    assert(fewest_changes("CAGACTAC", "CCCGATAC", bank) == 4);
}

void test_random_25() {
    vector<string> bank = {"TCTTAACC", "TAATAAGC", "TAATAACC", "TAATAACA", "TAATCACC", "TAATCACA"};
    assert(fewest_changes("TATTAACC", "TAATCACC", bank) == 2);
}

void test_every_call_starts_fresh() {
    // All in one go. An answer that still remembers something from another call fails here.
    void (*preon_tests[])() = {test_example, test_one_change, test_end_not_in_the_bank,
                               test_missing_step, test_three_changes, test_the_long_way_round,
                               test_two_ways, test_close_but_not_in_the_bank, test_same_place_twice,
                               test_start_is_in_the_bank, test_dead_end_first, test_every_letter,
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
