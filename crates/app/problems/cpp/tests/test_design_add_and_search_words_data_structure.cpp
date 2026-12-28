// Tests for design_add_and_search_words_data_structure.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../design_add_and_search_words_data_structure.cpp"
#include <cassert>

void test_example() {
    WordBook book;
    for (string word : vector<string>{"bad", "dad", "mad"}) {
        book.add(word);
    }
    assert(book.search("pad") == false);
    assert(book.search("bad") == true);
    assert(book.search(".ad") == true);
    assert(book.search("b..") == true);
}

void test_empty_book() {
    WordBook book;
    assert(book.search("a") == false);
    assert(book.search(".") == false);
}

void test_only_whole_words() {
    WordBook book;
    book.add("apple");
    assert(book.search("app") == false);
    assert(book.search("....") == false);
    assert(book.search("apple.") == false);
    assert(book.search(".....") == true);
}

void test_dot_in_the_middle() {
    WordBook book;
    book.add("cat");
    book.add("cot");
    assert(book.search("c.t") == true);
    assert(book.search("c.p") == false);
    assert(book.search(".o.") == true);
}

void test_trying_other_ways() {
    WordBook book;
    book.add("ab");
    book.add("cd");
    assert(book.search(".d") == true);
    assert(book.search("a.") == true);
    assert(book.search("ad") == false);
}

void test_a_word_inside_another() {
    WordBook book;
    book.add("a");
    book.add("ab");
    assert(book.search("a") == true);
    assert(book.search("..") == true);
    assert(book.search("...") == false);
}

void test_many_words() {
    WordBook book;
    // 100'000 words such as "abcdea", which stands for 012340.
    auto word = [](int number) {
        string letters = to_string(1'000'000 + number).substr(1);
        for (char& c : letters) c += 'a' - '0';
        return letters;
    };
    for (int i = 0; i < 100'000; i++) book.add(word(i));
    for (int i = 100'000; i < 200'000; i++) {
        assert(book.search(word(i)) == false);
        assert(book.search(word(i).substr(0, 5) + ".") == false);
    }
}

void test_asking_two_books_the_same() {
    WordBook book;
    WordBook other;
    book.add("zoo");
    assert(book.search("z..") == true);
    assert(other.search("z..") == false);
}

void test_same_word_twice() {
    WordBook book;
    book.add("to");
    book.add("to");
    assert(book.search("to") == true);
    assert(book.search("t") == false);
}

void test_dots_at_both_ends() {
    WordBook book;
    book.add("stone");
    assert(book.search(".ton.") == true);
    assert(book.search(".tan.") == false);
}

void test_only_the_last_way_fits() {
    WordBook book;
    book.add("aax");
    book.add("bbx");
    book.add("ccy");
    assert(book.search("..y") == true);
    assert(book.search("..z") == false);
    assert(book.search(".by") == false);
}

void test_added_later() {
    WordBook book;
    book.add("one");
    assert(book.search("t..") == false);
    book.add("two");
    assert(book.search("t..") == true);
    assert(book.search("o..") == true);
}

void test_random_1() {
    WordBook book;
    book.add("cbc");
    book.add("c");
    assert(book.search(".") == true);
    assert(book.search(".") == true);
    book.add("a");
    book.add("cc");
    assert(book.search(".") == true);
}

void test_random_2() {
    WordBook book;
    book.add("bc");
    assert(book.search(".c") == true);
    book.add("cba");
    assert(book.search("bc") == true);
    assert(book.search(".ac") == false);
    assert(book.search("c..") == true);
    book.add("a");
    book.add("bc");
    assert(book.search("..") == true);
}

void test_random_3() {
    WordBook book;
    book.add("ab");
    assert(book.search("ab") == true);
    book.add("bcbc");
    assert(book.search("...c") == true);
    assert(book.search("....") == true);
    book.add("cabc");
    assert(book.search("bb.") == false);
    book.add("a");
    assert(book.search("bc.c") == true);
    assert(book.search("a") == true);
}

void test_random_4() {
    WordBook book;
    book.add("bbba");
    assert(book.search("...") == false);
    assert(book.search("aa.") == false);
    assert(book.search("....") == true);
    assert(book.search(".bba") == true);
    assert(book.search(".c.") == false);
    assert(book.search("...a") == true);
    assert(book.search("bbb.") == true);
    assert(book.search("b") == false);
    assert(book.search(".bba") == true);
    assert(book.search("bbba") == true);
}

void test_random_5() {
    WordBook book;
    book.add("a");
    assert(book.search("a") == true);
    assert(book.search("..c") == false);
    book.add("baba");
    assert(book.search("b...") == true);
    assert(book.search("bab.") == true);
    assert(book.search("b...") == true);
    assert(book.search("bab.") == true);
    book.add("cbb");
    assert(book.search("cbb") == true);
}

void test_random_6() {
    WordBook book;
    book.add("cbba");
    book.add("aaab");
    book.add("bb");
    book.add("a");
    book.add("b");
    book.add("acaa");
    book.add("bbcc");
    assert(book.search("..c") == false);
    assert(book.search("a.") == false);
    assert(book.search("a") == true);
}

void test_random_7() {
    WordBook book;
    book.add("cba");
    book.add("ba");
    assert(book.search("..") == true);
    book.add("bccc");
    book.add("aaab");
    assert(book.search(".a") == true);
    assert(book.search(".aab") == true);
    assert(book.search(".a..") == true);
}

void test_random_8() {
    WordBook book;
    book.add("cbaa");
    book.add("c");
    book.add("bccb");
    book.add("abb");
    assert(book.search(".ba") == false);
    assert(book.search("cb..") == true);
    assert(book.search(".bb") == true);
    assert(book.search("c") == true);
}

void test_random_9() {
    WordBook book;
    book.add("abba");
    book.add("cbab");
    assert(book.search("a...") == true);
    assert(book.search("cbab") == true);
    assert(book.search(".b.b") == true);
    book.add("bcaa");
    book.add("bbb");
    book.add("aa");
    assert(book.search("..b") == true);
}

void test_random_10() {
    WordBook book;
    book.add("ba");
    book.add("aba");
    assert(book.search("...") == true);
    assert(book.search("b.a.") == false);
    assert(book.search("b.") == true);
    assert(book.search("a..b") == false);
    book.add("b");
    book.add("cba");
    assert(book.search(".a") == true);
    book.add("aa");
    assert(book.search(".a") == true);
    assert(book.search("caaa") == false);
}

void test_random_11() {
    WordBook book;
    book.add("ccc");
    book.add("c");
    book.add("aba");
    book.add("cc");
    book.add("a");
    book.add("bacb");
    assert(book.search("b..c") == false);
    assert(book.search("ab.") == true);
}

void test_random_12() {
    WordBook book;
    book.add("cc");
    book.add("a");
    assert(book.search("cc") == true);
    book.add("bacc");
    book.add("ca");
    book.add("bac");
    assert(book.search(".aa") == false);
    assert(book.search("ba.") == true);
    assert(book.search("cc") == true);
    assert(book.search("bac") == true);
}

void test_two_of_them_share_nothing() {
    WordBook book;
    book.add("cbc");
    book.add("c");
    assert(book.search(".") == true);
    WordBook other_book;
    other_book.add("bbba");
    assert(other_book.search("...") == false);
    assert(other_book.search("aa.") == false);
    assert(other_book.search("....") == true);
    assert(other_book.search(".bba") == true);
    assert(other_book.search(".c.") == false);
    assert(other_book.search("...a") == true);
    assert(other_book.search("bbb.") == true);
    assert(other_book.search("b") == false);
    assert(other_book.search(".bba") == true);
    assert(other_book.search("bbba") == true);
    assert(book.search(".") == true);
    book.add("a");
    book.add("cc");
    assert(book.search(".") == true);
}
