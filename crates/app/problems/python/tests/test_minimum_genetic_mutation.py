# Tests for minimum_genetic_mutation.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from minimum_genetic_mutation import fewest_changes


def test_example():
    assert fewest_changes("AACCGGTT", "AAACGGTA", ["AACCGGTA", "AACCGCTA", "AAACGGTA"]) == 2


def test_one_change():
    assert fewest_changes("AACCGGTT", "AACCGGTA", ["AACCGGTA"]) == 1


def test_end_not_in_the_bank():
    assert fewest_changes("AACCGGTT", "AACCGGTA", []) == -1


def test_missing_step():
    assert fewest_changes("AAAAACCC", "AACCCCCC", ["AACCCCCC"]) == -1


def test_three_changes():
    assert fewest_changes("AAAAACCC", "AACCCCCC", ["AAAACCCC", "AAACCCCC", "AACCCCCC"]) == 3


def test_the_long_way_round():
    assert fewest_changes("AAAAAAAA", "CCAAAAAA", ["GAAAAAAA", "GCAAAAAA", "CCAAAAAA"]) == 3


def test_two_ways():
    assert fewest_changes("AAAAAAAA", "CCAAAAAA", ["GAAAAAAA", "GCAAAAAA", "CAAAAAAA", "CCAAAAAA"]) == 2


def test_close_but_not_in_the_bank():
    assert fewest_changes("AAAAAAAA", "AAAAAAAC", ["AAAAAAAG", "AAAAAAAT"]) == -1


def test_same_place_twice():
    assert fewest_changes("AAAAAAAA", "CAAAAAAC", ["GAAAAAAA", "GAAAAAAC", "CAAAAAAC"]) == 3


def test_start_is_in_the_bank():
    assert fewest_changes("AAAAAAAA", "AAAAAACC", ["AAAAAAAA", "AAAAAAAC", "AAAAAACC"]) == 2


def test_dead_end_first():
    assert fewest_changes("AAAAAAAA", "AAAAAATT", ["CAAAAAAA", "CCAAAAAA", "AAAAAAAT", "AAAAAATT"]) == 2


def test_every_letter():
    assert fewest_changes("AAAAAAAA", "CCCCCCCC", ["C" * i + "A" * (8 - i) for i in range(1, 9)]) == 8


def test_random_1():
    assert fewest_changes('ATGAGCTG', 'TTTAGATC', ['ATGAGATG', 'TTGAGATC', 'TTTAGATC', 'ATGAGATC']) == 4


def test_random_2():
    assert fewest_changes('TCTAGGGC', 'ATTAGGGC', ['ATTAGGGC', 'ACTAGGGC', 'GTTAGGGC', 'GCTAGGGC']) == 2


def test_random_3():
    assert fewest_changes('TTAGTATA', 'GTCTTTTA', ['CTCGTATA', 'CTCTTTTA', 'GTCTTTTA', 'CTCTTATA', 'CTAGTATA']) == 5


def test_random_4():
    assert fewest_changes('ACGGGTTG', 'ACGGAATC', ['ACGGGTTC', 'ACGGATTC']) == -1


def test_random_5():
    assert fewest_changes('AAACGAGC', 'AGTCGGGG', ['ACACGAGC', 'ACTCGGGG', 'ACACGTGC', 'ACTCGGGC', 'AGTCGGGG', 'ACACGGGC']) == 5


def test_random_6():
    assert fewest_changes('GCAAGCGC', 'GGAAGCGG', ['GCACGCGC', 'GGAAGCGG']) == -1


def test_random_7():
    assert fewest_changes('ACTAGGTC', 'ATTAGGTC', ['ATTAGGTC']) == 1


def test_random_8():
    assert fewest_changes('GTGTACTG', 'ATTCACAT', ['ATTCACAT', 'GTGTTCTG', 'GTGCACAT', 'GTGCACTG', 'GTGCACAG', 'ATGCACAT']) == 5


def test_random_9():
    assert fewest_changes('ACTAAATA', 'TCGATATG', ['TCGATATG', 'TGGATATG', 'TCGAAATA', 'TCGAAATG', 'TCTAAATA', 'CCTAAATA']) == 4


def test_random_10():
    assert fewest_changes('TCGGGCAG', 'TCGGCCCA', ['TCGGCCAA', 'TCGGGCAA', 'TCAGCCAA', 'TCGGCCCA']) == 3


def test_random_11():
    assert fewest_changes('GGTCAACT', 'GGACAAAT', ['GGACAAAT', 'GGTCAAGT', 'GGACAATT', 'GGTCAATT']) == 3


def test_random_12():
    assert fewest_changes('ATTCCGCG', 'ATTCACCG', ['ATTCAGCG', 'ATTCACCG']) == 2


def test_random_13():
    assert fewest_changes('TACTCTGC', 'CAGTATGT', ['TACTATGT', 'CAGTATGC', 'AAGTATGC', 'AACTATGC', 'CAGTATGT', 'TACTATGC']) == 5


def test_random_14():
    assert fewest_changes('ATGTAAAC', 'ATTTACCC', ['ATTTACAC', 'ATTTACCC', 'ATGTACAC']) == 3


def test_random_15():
    assert fewest_changes('CCTTGGCG', 'GATTGGCG', ['GCTTGGCG', 'GGTTAGCG', 'GTTTGGCG', 'GGTTGGCG', 'GATTGGCG']) == 2


def test_random_16():
    assert fewest_changes('TGCTGTTA', 'TTCTCTTA', ['TTCTGTTA', 'TTCTATTA', 'TTCTCTTA']) == 2


def test_random_17():
    assert fewest_changes('TGTATCGA', 'TGTCCCCA', ['TGCCACCA', 'TGTCTCGA', 'TGTCACCA', 'TGTCCCCA', 'TGTTTCGA', 'TGTCACGA']) == 4


def test_random_18():
    assert fewest_changes('CAAGCTCC', 'TAAGGGCC', ['TAAGCGCC', 'TAAGGGCC', 'TAAGTGCC', 'TAAGGTCC', 'TAAGCTCC']) == 3


def test_random_19():
    assert fewest_changes('AACCACGT', 'ATCCAGGA', ['AACCATGT', 'GTCCAGGA', 'ATCCAGGT', 'ATCCAGGA', 'AACCAGGT']) == 3


def test_random_20():
    assert fewest_changes('ACCCCGTC', 'ACCCCGCC', ['ACCCCGCC', 'TCCCCGCC']) == 1


def test_random_21():
    assert fewest_changes('CTTTTAAA', 'CGGCTAAC', ['CGGCTAAC', 'ATTTTAAA', 'CGATTAAC', 'CGGTTAAC', 'CGTTTAAC', 'CGTTTAAA']) == 4


def test_random_22():
    assert fewest_changes('GGATATAC', 'AGATATAC', ['AGATATAC']) == 1


def test_random_23():
    assert fewest_changes('CACGTGGA', 'CACGTGGG', []) == -1


def test_random_24():
    assert fewest_changes('CAGACTAC', 'CCCGATAC', ['CCTACTAC', 'CCCACTAC', 'CCCGATAC', 'CCCAATAC', 'CCGACTAC']) == 4


def test_random_25():
    assert fewest_changes('TATTAACC', 'TAATCACC', ['TCTTAACC', 'TAATAAGC', 'TAATAACC', 'TAATAACA', 'TAATCACC', 'TAATCACA']) == 2


def test_every_call_starts_fresh():
    tests = [test_example, test_one_change, test_end_not_in_the_bank, test_missing_step,
             test_three_changes, test_the_long_way_round, test_two_ways, test_close_but_not_in_the_bank,
             test_same_place_twice, test_start_is_in_the_bank, test_dead_end_first, test_every_letter,
             test_random_1, test_random_2, test_random_3, test_random_4, test_random_5, test_random_6,
             test_random_7, test_random_8, test_random_9, test_random_10, test_random_11,
             test_random_12, test_random_13, test_random_14, test_random_15, test_random_16,
             test_random_17, test_random_18, test_random_19, test_random_20, test_random_21,
             test_random_22, test_random_23, test_random_24, test_random_25]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
