// Tests for accounts_merge.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../accounts_merge.cpp"
#include <cassert>

namespace preon_test {

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    vector<vector<string>> accounts = {{"John", "john1@x", "john2@x"}, {"John", "john1@x", "john3@x"}, {"Mary", "mary@x"}, {"John", "other@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"John", "john1@x", "john2@x", "john3@x"}, {"John", "other@x"}, {"Mary", "mary@x"}});
}

void test_nothing_shared() {
    vector<vector<string>> accounts = {{"A", "a@x"}, {"B", "b@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"A", "a@x"}, {"B", "b@x"}});
}

void test_by_way_of_another() {
    vector<vector<string>> accounts = {{"A", "1@x", "2@x"}, {"A", "3@x", "4@x"}, {"A", "2@x", "3@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"A", "1@x", "2@x", "3@x", "4@x"}});
}

void test_same_address_twice() {
    vector<vector<string>> accounts = {{"A", "b@x", "a@x", "b@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"A", "a@x", "b@x"}});
}

void test_one_joins_several() {
    vector<vector<string>> accounts = {{"A", "1@x", "5@x"}, {"A", "2@x"}, {"A", "3@x"}, {"A", "1@x", "2@x", "3@x"}, {"A", "4@x", "5@x"}};
    assert(merge_accounts(accounts) == vector<vector<string>>{{"A", "1@x", "2@x", "3@x", "4@x", "5@x"}});
}

void test_one_account() {
    vector<vector<string>> accounts = {{"A", "z@x", "b@x"}};
    assert(merge_accounts(accounts) == vector<vector<string>>{{"A", "b@x", "z@x"}});
}

void test_exactly_the_same() {
    vector<vector<string>> accounts = {{"A", "a@x", "b@x"}, {"A", "b@x", "a@x"}};
    assert(merge_accounts(accounts) == vector<vector<string>>{{"A", "a@x", "b@x"}});
}

void test_same_name_two_people() {
    vector<vector<string>> accounts = {{"A", "2@x"}, {"A", "1@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"A", "1@x"}, {"A", "2@x"}});
}

void test_a_chain() {
    vector<vector<string>> accounts = {{"A", "1@x", "2@x"}, {"A", "2@x", "3@x"}, {"A", "3@x", "4@x"}, {"A", "4@x", "5@x"}};
    assert(merge_accounts(accounts) == vector<vector<string>>{{"A", "1@x", "2@x", "3@x", "4@x", "5@x"}});
}

void test_name_looks_like_an_address() {
    vector<vector<string>> accounts = {{"a@x", "b@x"}, {"c", "a@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"a@x", "b@x"}, {"c", "a@x"}});
}

void test_random_1() {
    vector<vector<string>> accounts = {{"Bob", "b5@x", "b7@x", "b2@x"}, {"Bob", "b4@x"}, {"Ann", "a2@x", "a6@x", "a7@x"}, {"Bob", "b3@x", "b4@x"}, {"Ann", "a2@x", "a5@x"}, {"Ann", "a4@x", "a6@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x", "a4@x", "a5@x", "a6@x", "a7@x"}, {"Bob", "b2@x", "b5@x", "b7@x"}, {"Bob", "b3@x", "b4@x"}});
}

void test_random_2() {
    vector<vector<string>> accounts = {{"Bob", "b2@x"}, {"Ann", "a7@x", "a6@x"}, {"Ann", "a5@x", "a7@x", "a4@x"}, {"Bob", "b2@x", "b6@x", "b5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a4@x", "a5@x", "a6@x", "a7@x"}, {"Bob", "b2@x", "b5@x", "b6@x"}});
}

void test_random_3() {
    vector<vector<string>> accounts = {{"Ann", "a1@x"}, {"Ann", "a6@x", "a3@x"}, {"Ann", "a3@x", "a4@x"}, {"Bob", "b6@x", "b6@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x"}, {"Ann", "a3@x", "a4@x", "a6@x"}, {"Bob", "b6@x"}});
}

void test_random_4() {
    vector<vector<string>> accounts = {{"Ann", "a3@x", "a4@x"}, {"Ann", "a6@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a3@x", "a4@x"}, {"Ann", "a6@x"}});
}

void test_random_5() {
    vector<vector<string>> accounts = {{"Ann", "a2@x", "a3@x", "a1@x"}, {"Ann", "a3@x"}, {"Ann", "a6@x", "a5@x", "a3@x"}, {"Ann", "a1@x", "a1@x"}, {"Ann", "a3@x", "a5@x", "a3@x"}, {"Bob", "b6@x", "b2@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x", "a2@x", "a3@x", "a5@x", "a6@x"}, {"Bob", "b2@x", "b6@x"}});
}

void test_random_6() {
    vector<vector<string>> accounts = {{"Ann", "a2@x", "a7@x"}, {"Ann", "a2@x", "a4@x", "a7@x"}, {"Ann", "a1@x", "a7@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x", "a2@x", "a4@x", "a7@x"}});
}

void test_random_7() {
    vector<vector<string>> accounts = {{"Ann", "a3@x"}, {"Bob", "b5@x"}, {"Ann", "a5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a3@x"}, {"Ann", "a5@x"}, {"Bob", "b5@x"}});
}

void test_random_8() {
    vector<vector<string>> accounts = {{"Ann", "a2@x"}, {"Ann", "a2@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x"}});
}

void test_random_9() {
    vector<vector<string>> accounts = {{"Ann", "a2@x"}, {"Ann", "a2@x", "a7@x", "a3@x"}, {"Bob", "b5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x", "a3@x", "a7@x"}, {"Bob", "b5@x"}});
}

void test_random_10() {
    vector<vector<string>> accounts = {{"Ann", "a1@x", "a1@x"}, {"Ann", "a6@x", "a6@x"}, {"Ann", "a4@x"}, {"Bob", "b5@x", "b7@x", "b4@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x"}, {"Ann", "a4@x"}, {"Ann", "a6@x"}, {"Bob", "b4@x", "b5@x", "b7@x"}});
}

void test_random_11() {
    vector<vector<string>> accounts = {{"Ann", "a4@x", "a5@x"}, {"Ann", "a5@x"}, {"Ann", "a7@x", "a2@x", "a7@x"}, {"Ann", "a1@x"}, {"Ann", "a3@x", "a7@x"}, {"Bob", "b1@x", "b5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x"}, {"Ann", "a2@x", "a3@x", "a7@x"}, {"Ann", "a4@x", "a5@x"}, {"Bob", "b1@x", "b5@x"}});
}

void test_random_12() {
    vector<vector<string>> accounts = {{"Bob", "b6@x", "b5@x"}, {"Bob", "b2@x", "b6@x"}, {"Ann", "a2@x"}, {"Bob", "b6@x", "b1@x", "b5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x"}, {"Bob", "b1@x", "b2@x", "b5@x", "b6@x"}});
}

void test_random_13() {
    vector<vector<string>> accounts = {{"Ann", "a1@x", "a1@x"}, {"Ann", "a2@x", "a4@x"}, {"Bob", "b7@x", "b2@x"}, {"Ann", "a4@x"}, {"Ann", "a7@x", "a7@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x"}, {"Ann", "a2@x", "a4@x"}, {"Ann", "a7@x"}, {"Bob", "b2@x", "b7@x"}});
}

void test_random_14() {
    vector<vector<string>> accounts = {{"Ann", "a2@x", "a7@x"}, {"Ann", "a5@x"}, {"Bob", "b4@x", "b6@x", "b6@x"}, {"Ann", "a3@x", "a2@x", "a6@x"}, {"Bob", "b4@x", "b1@x"}, {"Ann", "a6@x", "a4@x", "a7@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x", "a3@x", "a4@x", "a6@x", "a7@x"}, {"Ann", "a5@x"}, {"Bob", "b1@x", "b4@x", "b6@x"}});
}

void test_random_15() {
    vector<vector<string>> accounts = {{"Ann", "a2@x", "a6@x", "a3@x"}, {"Bob", "b3@x", "b4@x"}, {"Bob", "b7@x"}, {"Ann", "a4@x", "a5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x", "a3@x", "a6@x"}, {"Ann", "a4@x", "a5@x"}, {"Bob", "b3@x", "b4@x"}, {"Bob", "b7@x"}});
}

void test_random_16() {
    vector<vector<string>> accounts = {{"Bob", "b6@x", "b4@x"}, {"Bob", "b2@x"}, {"Ann", "a5@x"}, {"Bob", "b2@x"}, {"Bob", "b4@x", "b3@x"}, {"Ann", "a3@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a3@x"}, {"Ann", "a5@x"}, {"Bob", "b2@x"}, {"Bob", "b3@x", "b4@x", "b6@x"}});
}

void test_random_17() {
    vector<vector<string>> accounts = {{"Bob", "b5@x"}, {"Ann", "a6@x", "a2@x"}, {"Ann", "a3@x"}, {"Ann", "a7@x", "a5@x", "a2@x"}, {"Ann", "a2@x", "a2@x", "a5@x"}, {"Bob", "b5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x", "a5@x", "a6@x", "a7@x"}, {"Ann", "a3@x"}, {"Bob", "b5@x"}});
}

void test_random_18() {
    vector<vector<string>> accounts = {{"Ann", "a1@x", "a4@x", "a3@x"}, {"Ann", "a1@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x", "a3@x", "a4@x"}});
}

void test_random_19() {
    vector<vector<string>> accounts = {{"Ann", "a6@x", "a7@x", "a3@x"}, {"Ann", "a7@x"}, {"Ann", "a4@x"}, {"Ann", "a4@x", "a5@x"}, {"Bob", "b5@x", "b4@x", "b1@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a3@x", "a6@x", "a7@x"}, {"Ann", "a4@x", "a5@x"}, {"Bob", "b1@x", "b4@x", "b5@x"}});
}

void test_random_20() {
    vector<vector<string>> accounts = {{"Ann", "a2@x", "a1@x", "a4@x"}, {"Bob", "b1@x", "b1@x", "b6@x"}, {"Bob", "b6@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x", "a2@x", "a4@x"}, {"Bob", "b1@x", "b6@x"}});
}

void test_random_21() {
    vector<vector<string>> accounts = {{"Ann", "a3@x", "a6@x"}, {"Ann", "a1@x", "a6@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x", "a3@x", "a6@x"}});
}

void test_random_22() {
    vector<vector<string>> accounts = {{"Ann", "a2@x", "a5@x", "a5@x"}, {"Bob", "b7@x", "b5@x"}, {"Bob", "b1@x", "b2@x"}, {"Ann", "a4@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x", "a5@x"}, {"Ann", "a4@x"}, {"Bob", "b1@x", "b2@x"}, {"Bob", "b5@x", "b7@x"}});
}

void test_random_23() {
    vector<vector<string>> accounts = {{"Ann", "a6@x", "a2@x"}, {"Ann", "a7@x"}, {"Ann", "a7@x", "a2@x"}, {"Ann", "a2@x"}, {"Ann", "a7@x", "a5@x", "a1@x"}, {"Ann", "a3@x", "a4@x", "a3@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a1@x", "a2@x", "a5@x", "a6@x", "a7@x"}, {"Ann", "a3@x", "a4@x"}});
}

void test_random_24() {
    vector<vector<string>> accounts = {{"Ann", "a4@x"}, {"Ann", "a2@x", "a2@x", "a4@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a2@x", "a4@x"}});
}

void test_random_25() {
    vector<vector<string>> accounts = {{"Ann", "a3@x"}, {"Bob", "b2@x", "b6@x", "b7@x"}, {"Bob", "b4@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"Ann", "a3@x"}, {"Bob", "b2@x", "b6@x", "b7@x"}, {"Bob", "b4@x"}});
}

void test_every_call_starts_fresh() {
    vector<vector<string>> accounts = {{"A", "1@x", "2@x"}, {"A", "3@x", "4@x"}, {"A", "2@x", "3@x"}};
    assert(preon_test::sorted(merge_accounts(accounts)) == vector<vector<string>>{{"A", "1@x", "2@x", "3@x", "4@x"}});
    vector<vector<string>> accounts2 = {{"Ann", "a3@x"}, {"Bob", "b2@x", "b6@x", "b7@x"}, {"Bob", "b4@x"}};
    assert(preon_test::sorted(merge_accounts(accounts2)) == vector<vector<string>>{{"Ann", "a3@x"}, {"Bob", "b2@x", "b6@x", "b7@x"}, {"Bob", "b4@x"}});
    vector<vector<string>> accounts3 = {{"A", "b@x", "a@x", "b@x"}};
    assert(preon_test::sorted(merge_accounts(accounts3)) == vector<vector<string>>{{"A", "a@x", "b@x"}});
    vector<vector<string>> accounts4 = {{"Ann", "a3@x"}, {"Bob", "b5@x"}, {"Ann", "a5@x"}};
    assert(preon_test::sorted(merge_accounts(accounts4)) == vector<vector<string>>{{"Ann", "a3@x"}, {"Ann", "a5@x"}, {"Bob", "b5@x"}});
    vector<vector<string>> accounts5 = {{"A", "1@x", "5@x"}, {"A", "2@x"}, {"A", "3@x"}, {"A", "1@x", "2@x", "3@x"}, {"A", "4@x", "5@x"}};
    assert(merge_accounts(accounts5) == vector<vector<string>>{{"A", "1@x", "2@x", "3@x", "4@x", "5@x"}});
    vector<vector<string>> accounts6 = {{"A", "1@x", "2@x"}, {"A", "3@x", "4@x"}, {"A", "2@x", "3@x"}};
    assert(preon_test::sorted(merge_accounts(accounts6)) == vector<vector<string>>{{"A", "1@x", "2@x", "3@x", "4@x"}});
    vector<vector<string>> accounts7 = {{"Ann", "a3@x"}, {"Bob", "b2@x", "b6@x", "b7@x"}, {"Bob", "b4@x"}};
    assert(preon_test::sorted(merge_accounts(accounts7)) == vector<vector<string>>{{"Ann", "a3@x"}, {"Bob", "b2@x", "b6@x", "b7@x"}, {"Bob", "b4@x"}});
}
