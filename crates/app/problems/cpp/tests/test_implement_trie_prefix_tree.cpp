// Tests for implement_trie_prefix_tree.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../implement_trie_prefix_tree.cpp"
#include <cassert>

void test_example() {
    Trie trie;
    trie.insert("apple");
    assert(trie.search("apple") == true);
    assert(trie.search("app") == false);
    assert(trie.starts_with("app") == true);
    trie.insert("app");
    assert(trie.search("app") == true);
}

void test_nothing_added() {
    Trie trie;
    assert(trie.search("a") == false);
    assert(trie.starts_with("a") == false);
}

void test_longer_than_the_word() {
    Trie trie;
    trie.insert("car");
    assert(trie.search("cart") == false);
    assert(trie.starts_with("cart") == false);
}

void test_several_words() {
    Trie trie;
    for (string word : vector<string>{"tea", "ten", "to"}) {
        trie.insert(word);
    }
    assert(trie.search("tea") == true);
    assert(trie.search("te") == false);
    assert(trie.search("ten") == true);
    assert(trie.search("to") == true);
    assert(trie.search("t") == false);
}

void test_one_inside_another() {
    Trie trie;
    for (string word : vector<string>{"apple", "app", "apply"}) {
        trie.insert(word);
    }
    assert(trie.search("apple") == true);
    assert(trie.search("app") == true);
    assert(trie.starts_with("apple") == true);
}

void test_letters_of_another_one() {
    Trie trie;
    Trie other;
    other.insert("zoo");
    assert(trie.starts_with("z") == false);
    assert(trie.search("zoo") == false);
    assert(other.starts_with("z") == true);
}

void test_same_word_twice() {
    Trie trie;
    trie.insert("to");
    trie.insert("to");
    assert(trie.search("to") == true);
    assert(trie.search("t") == false);
}

void test_other_first_letter() {
    Trie trie;
    trie.insert("cat");
    assert(trie.starts_with("a") == false);
    assert(trie.search("at") == false);
}

void test_random_1() {
    Trie trie;
    trie.insert("a");
    assert(trie.starts_with("a") == true);
    assert(trie.search("a") == true);
    assert(trie.starts_with("a") == true);
    trie.insert("aba");
    assert(trie.starts_with("a") == true);
    trie.insert("bbb");
    assert(trie.search("a") == true);
    trie.insert("bb");
    trie.insert("bb");
}

void test_random_2() {
    Trie trie;
    trie.insert("ab");
    assert(trie.search("ab") == true);
    assert(trie.search("a") == false);
    assert(trie.starts_with("ab") == true);
    trie.insert("abb");
    assert(trie.starts_with("abb") == true);
    trie.insert("aba");
    trie.insert("bab");
    assert(trie.search("ab") == true);
    assert(trie.starts_with("aba") == true);
    trie.insert("a");
    trie.insert("aab");
}

void test_random_3() {
    Trie trie;
    trie.insert("aab");
    assert(trie.search("ab") == false);
    assert(trie.starts_with("aa") == true);
    assert(trie.search("aab") == true);
    assert(trie.starts_with("ab") == false);
    assert(trie.starts_with("aa") == true);
    assert(trie.starts_with("aab") == true);
    trie.insert("a");
    assert(trie.search("a") == true);
    trie.insert("abba");
    assert(trie.search("bbb") == false);
    assert(trie.starts_with("a") == true);
}

void test_random_4() {
    Trie trie;
    trie.insert("ab");
    trie.insert("ab");
    assert(trie.search("a") == false);
    trie.insert("bb");
    assert(trie.starts_with("ab") == true);
    trie.insert("ab");
    trie.insert("bba");
    assert(trie.starts_with("bb") == true);
}

void test_random_5() {
    Trie trie;
    trie.insert("ba");
    trie.insert("b");
    trie.insert("aaa");
    trie.insert("aaa");
    trie.insert("b");
    trie.insert("aa");
    assert(trie.starts_with("a") == true);
    trie.insert("abb");
}

void test_random_6() {
    Trie trie;
    trie.insert("babb");
    trie.insert("abab");
    assert(trie.search("aba") == false);
    trie.insert("a");
    assert(trie.starts_with("bab") == true);
    trie.insert("baa");
    assert(trie.search("aaa") == false);
    trie.insert("ba");
    assert(trie.search("ba") == true);
    assert(trie.search("bab") == false);
    trie.insert("baaa");
}

void test_random_7() {
    Trie trie;
    trie.insert("a");
    trie.insert("b");
    trie.insert("abba");
    trie.insert("ab");
    assert(trie.search("aaa") == false);
    assert(trie.search("ab") == true);
    trie.insert("a");
    trie.insert("abb");
}

void test_random_8() {
    Trie trie;
    trie.insert("aaba");
    assert(trie.starts_with("aa") == true);
    assert(trie.search("aaba") == true);
    assert(trie.search("aa") == false);
    assert(trie.search("bab") == false);
    assert(trie.starts_with("aa") == true);
    trie.insert("b");
    assert(trie.search("aa") == false);
    trie.insert("ba");
    assert(trie.search("aa") == false);
    assert(trie.search("aa") == false);
    assert(trie.starts_with("ba") == true);
    assert(trie.starts_with("baaa") == false);
}

void test_random_9() {
    Trie trie;
    trie.insert("aaab");
    assert(trie.search("aaab") == true);
    assert(trie.search("aaa") == false);
    trie.insert("bb");
    assert(trie.search("aaa") == false);
    assert(trie.search("bb") == true);
    assert(trie.starts_with("bb") == true);
    assert(trie.search("ab") == false);
    assert(trie.search("bb") == true);
    assert(trie.search("bb") == true);
    trie.insert("aa");
    assert(trie.starts_with("aaab") == true);
}

void test_random_10() {
    Trie trie;
    trie.insert("bbba");
    assert(trie.starts_with("bb") == true);
    trie.insert("baaa");
    assert(trie.search("baaa") == true);
    assert(trie.starts_with("b") == true);
    trie.insert("a");
    assert(trie.starts_with("a") == true);
    assert(trie.search("b") == false);
    trie.insert("abb");
    assert(trie.search("bbb") == false);
}

void test_random_11() {
    Trie trie;
    trie.insert("a");
    assert(trie.starts_with("babb") == false);
    trie.insert("b");
    assert(trie.search("a") == true);
    trie.insert("baa");
    assert(trie.search("baba") == false);
    assert(trie.search("bbbb") == false);
    assert(trie.search("ab") == false);
    assert(trie.search("bbb") == false);
    assert(trie.search("a") == true);
}

void test_random_12() {
    Trie trie;
    trie.insert("babb");
    assert(trie.search("bab") == false);
    assert(trie.search("b") == false);
    assert(trie.search("bb") == false);
    assert(trie.search("abaa") == false);
    assert(trie.search("b") == false);
    trie.insert("bbba");
    trie.insert("b");
    assert(trie.starts_with("bb") == true);
    assert(trie.starts_with("abaa") == false);
}

void test_two_of_them_share_nothing() {
    Trie trie;
    trie.insert("a");
    assert(trie.starts_with("a") == true);
    assert(trie.search("a") == true);
    assert(trie.starts_with("a") == true);
    trie.insert("aba");
    Trie other_trie;
    other_trie.insert("ab");
    other_trie.insert("ab");
    assert(other_trie.search("a") == false);
    other_trie.insert("bb");
    assert(other_trie.starts_with("ab") == true);
    other_trie.insert("ab");
    other_trie.insert("bba");
    assert(other_trie.starts_with("bb") == true);
    assert(trie.starts_with("a") == true);
    trie.insert("bbb");
    assert(trie.search("a") == true);
    trie.insert("bb");
    trie.insert("bb");
}
