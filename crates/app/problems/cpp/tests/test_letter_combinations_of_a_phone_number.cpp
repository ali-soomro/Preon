// Tests for letter_combinations_of_a_phone_number.cpp. Press Cmd+B in either file to run them.
// You can add your own at the end. They're kept when these change.

#include "../letter_combinations_of_a_phone_number.cpp"
#include <cassert>

namespace preon_test {

template <class T> T sorted(T items) {
    sort(items.begin(), items.end());
    return items;
}

}  // namespace preon_test

void test_example() {
    assert(preon_test::sorted(combinations("23")) == vector<string>{"ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"});
}

void test_none() {
    assert(combinations("") == vector<string>{});
}

void test_one_digit() {
    assert(preon_test::sorted(combinations("2")) == vector<string>{"a", "b", "c"});
}

void test_four_letters() {
    assert(preon_test::sorted(combinations("9")) == vector<string>{"w", "x", "y", "z"});
}

void test_longer() {
    auto found = preon_test::sorted(combinations("7979"));
    assert(found.size() == 256);
    assert(unique(found.begin(), found.end()) == found.end());
}

void test_every_key() {
    vector<string> letters = {"abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv"};
    for (int i = 0; i < 7; i++) {
        string all;
        for (string& letter : preon_test::sorted(combinations(to_string(i + 2)))) all += letter;
        assert(all == letters[i]);
    }
}

void test_each_only_once() {
    assert(preon_test::sorted(combinations("797")) == vector<string>{"pwp", "pwq", "pwr", "pws", "pxp", "pxq", "pxr", "pxs", "pyp", "pyq", "pyr", "pys", "pzp", "pzq", "pzr", "pzs", "qwp", "qwq", "qwr", "qws", "qxp", "qxq", "qxr", "qxs", "qyp", "qyq", "qyr", "qys", "qzp", "qzq", "qzr", "qzs", "rwp", "rwq", "rwr", "rws", "rxp", "rxq", "rxr", "rxs", "ryp", "ryq", "ryr", "rys", "rzp", "rzq", "rzr", "rzs", "swp", "swq", "swr", "sws", "sxp", "sxq", "sxr", "sxs", "syp", "syq", "syr", "sys", "szp", "szq", "szr", "szs"});
}

void test_same_digit_twice() {
    assert(preon_test::sorted(combinations("22")) == vector<string>{"aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"});
}

void test_order_of_the_digits_matters() {
    assert(preon_test::sorted(combinations("32")) == vector<string>{"da", "db", "dc", "ea", "eb", "ec", "fa", "fb", "fc"});
}

void test_seven_has_four_letters() {
    assert(preon_test::sorted(combinations("7")) == vector<string>{"p", "q", "r", "s"});
}

void test_eight_has_three_letters() {
    assert(preon_test::sorted(combinations("8")) == vector<string>{"t", "u", "v"});
}

void test_random_1() {
    assert(preon_test::sorted(combinations("776")) == vector<string>{"ppm", "ppn", "ppo", "pqm", "pqn", "pqo", "prm", "prn", "pro", "psm", "psn", "pso", "qpm", "qpn", "qpo", "qqm", "qqn", "qqo", "qrm", "qrn", "qro", "qsm", "qsn", "qso", "rpm", "rpn", "rpo", "rqm", "rqn", "rqo", "rrm", "rrn", "rro", "rsm", "rsn", "rso", "spm", "spn", "spo", "sqm", "sqn", "sqo", "srm", "srn", "sro", "ssm", "ssn", "sso"});
}

void test_random_2() {
    assert(preon_test::sorted(combinations("63")) == vector<string>{"md", "me", "mf", "nd", "ne", "nf", "od", "oe", "of"});
}

void test_random_3() {
    assert(preon_test::sorted(combinations("72")) == vector<string>{"pa", "pb", "pc", "qa", "qb", "qc", "ra", "rb", "rc", "sa", "sb", "sc"});
}

void test_random_4() {
    assert(preon_test::sorted(combinations("462")) == vector<string>{"gma", "gmb", "gmc", "gna", "gnb", "gnc", "goa", "gob", "goc", "hma", "hmb", "hmc", "hna", "hnb", "hnc", "hoa", "hob", "hoc", "ima", "imb", "imc", "ina", "inb", "inc", "ioa", "iob", "ioc"});
}

void test_random_5() {
    assert(preon_test::sorted(combinations("97")) == vector<string>{"wp", "wq", "wr", "ws", "xp", "xq", "xr", "xs", "yp", "yq", "yr", "ys", "zp", "zq", "zr", "zs"});
}

void test_random_6() {
    assert(preon_test::sorted(combinations("734")) == vector<string>{"pdg", "pdh", "pdi", "peg", "peh", "pei", "pfg", "pfh", "pfi", "qdg", "qdh", "qdi", "qeg", "qeh", "qei", "qfg", "qfh", "qfi", "rdg", "rdh", "rdi", "reg", "reh", "rei", "rfg", "rfh", "rfi", "sdg", "sdh", "sdi", "seg", "seh", "sei", "sfg", "sfh", "sfi"});
}

void test_random_7() {
    assert(preon_test::sorted(combinations("58")) == vector<string>{"jt", "ju", "jv", "kt", "ku", "kv", "lt", "lu", "lv"});
}

void test_random_8() {
    assert(preon_test::sorted(combinations("62")) == vector<string>{"ma", "mb", "mc", "na", "nb", "nc", "oa", "ob", "oc"});
}

void test_random_9() {
    assert(preon_test::sorted(combinations("837")) == vector<string>{"tdp", "tdq", "tdr", "tds", "tep", "teq", "ter", "tes", "tfp", "tfq", "tfr", "tfs", "udp", "udq", "udr", "uds", "uep", "ueq", "uer", "ues", "ufp", "ufq", "ufr", "ufs", "vdp", "vdq", "vdr", "vds", "vep", "veq", "ver", "ves", "vfp", "vfq", "vfr", "vfs"});
}

void test_random_10() {
    assert(preon_test::sorted(combinations("885")) == vector<string>{"ttj", "ttk", "ttl", "tuj", "tuk", "tul", "tvj", "tvk", "tvl", "utj", "utk", "utl", "uuj", "uuk", "uul", "uvj", "uvk", "uvl", "vtj", "vtk", "vtl", "vuj", "vuk", "vul", "vvj", "vvk", "vvl"});
}

void test_random_11() {
    assert(preon_test::sorted(combinations("55")) == vector<string>{"jj", "jk", "jl", "kj", "kk", "kl", "lj", "lk", "ll"});
}

void test_random_12() {
    assert(preon_test::sorted(combinations("56")) == vector<string>{"jm", "jn", "jo", "km", "kn", "ko", "lm", "ln", "lo"});
}

void test_random_13() {
    assert(preon_test::sorted(combinations("46")) == vector<string>{"gm", "gn", "go", "hm", "hn", "ho", "im", "in", "io"});
}

void test_random_14() {
    assert(preon_test::sorted(combinations("34")) == vector<string>{"dg", "dh", "di", "eg", "eh", "ei", "fg", "fh", "fi"});
}

void test_random_15() {
    assert(preon_test::sorted(combinations("69")) == vector<string>{"mw", "mx", "my", "mz", "nw", "nx", "ny", "nz", "ow", "ox", "oy", "oz"});
}

void test_random_16() {
    assert(preon_test::sorted(combinations("74")) == vector<string>{"pg", "ph", "pi", "qg", "qh", "qi", "rg", "rh", "ri", "sg", "sh", "si"});
}

void test_random_17() {
    assert(preon_test::sorted(combinations("236")) == vector<string>{"adm", "adn", "ado", "aem", "aen", "aeo", "afm", "afn", "afo", "bdm", "bdn", "bdo", "bem", "ben", "beo", "bfm", "bfn", "bfo", "cdm", "cdn", "cdo", "cem", "cen", "ceo", "cfm", "cfn", "cfo"});
}

void test_random_18() {
    assert(preon_test::sorted(combinations("787")) == vector<string>{"ptp", "ptq", "ptr", "pts", "pup", "puq", "pur", "pus", "pvp", "pvq", "pvr", "pvs", "qtp", "qtq", "qtr", "qts", "qup", "quq", "qur", "qus", "qvp", "qvq", "qvr", "qvs", "rtp", "rtq", "rtr", "rts", "rup", "ruq", "rur", "rus", "rvp", "rvq", "rvr", "rvs", "stp", "stq", "str", "sts", "sup", "suq", "sur", "sus", "svp", "svq", "svr", "svs"});
}

void test_random_19() {
    assert(preon_test::sorted(combinations("593")) == vector<string>{"jwd", "jwe", "jwf", "jxd", "jxe", "jxf", "jyd", "jye", "jyf", "jzd", "jze", "jzf", "kwd", "kwe", "kwf", "kxd", "kxe", "kxf", "kyd", "kye", "kyf", "kzd", "kze", "kzf", "lwd", "lwe", "lwf", "lxd", "lxe", "lxf", "lyd", "lye", "lyf", "lzd", "lze", "lzf"});
}

void test_random_20() {
    assert(preon_test::sorted(combinations("749")) == vector<string>{"pgw", "pgx", "pgy", "pgz", "phw", "phx", "phy", "phz", "piw", "pix", "piy", "piz", "qgw", "qgx", "qgy", "qgz", "qhw", "qhx", "qhy", "qhz", "qiw", "qix", "qiy", "qiz", "rgw", "rgx", "rgy", "rgz", "rhw", "rhx", "rhy", "rhz", "riw", "rix", "riy", "riz", "sgw", "sgx", "sgy", "sgz", "shw", "shx", "shy", "shz", "siw", "six", "siy", "siz"});
}

void test_random_21() {
    assert(preon_test::sorted(combinations("355")) == vector<string>{"djj", "djk", "djl", "dkj", "dkk", "dkl", "dlj", "dlk", "dll", "ejj", "ejk", "ejl", "ekj", "ekk", "ekl", "elj", "elk", "ell", "fjj", "fjk", "fjl", "fkj", "fkk", "fkl", "flj", "flk", "fll"});
}

void test_random_22() {
    assert(preon_test::sorted(combinations("328")) == vector<string>{"dat", "dau", "dav", "dbt", "dbu", "dbv", "dct", "dcu", "dcv", "eat", "eau", "eav", "ebt", "ebu", "ebv", "ect", "ecu", "ecv", "fat", "fau", "fav", "fbt", "fbu", "fbv", "fct", "fcu", "fcv"});
}

void test_random_23() {
    assert(preon_test::sorted(combinations("565")) == vector<string>{"jmj", "jmk", "jml", "jnj", "jnk", "jnl", "joj", "jok", "jol", "kmj", "kmk", "kml", "knj", "knk", "knl", "koj", "kok", "kol", "lmj", "lmk", "lml", "lnj", "lnk", "lnl", "loj", "lok", "lol"});
}

void test_random_24() {
    assert(preon_test::sorted(combinations("65")) == vector<string>{"mj", "mk", "ml", "nj", "nk", "nl", "oj", "ok", "ol"});
}

void test_random_25() {
    assert(preon_test::sorted(combinations("567")) == vector<string>{"jmp", "jmq", "jmr", "jms", "jnp", "jnq", "jnr", "jns", "jop", "joq", "jor", "jos", "kmp", "kmq", "kmr", "kms", "knp", "knq", "knr", "kns", "kop", "koq", "kor", "kos", "lmp", "lmq", "lmr", "lms", "lnp", "lnq", "lnr", "lns", "lop", "loq", "lor", "los"});
}

void test_every_call_starts_fresh() {
    assert(combinations("") == vector<string>{});
    assert(preon_test::sorted(combinations("797")) == vector<string>{"pwp", "pwq", "pwr", "pws", "pxp", "pxq", "pxr", "pxs", "pyp", "pyq", "pyr", "pys", "pzp", "pzq", "pzr", "pzs", "qwp", "qwq", "qwr", "qws", "qxp", "qxq", "qxr", "qxs", "qyp", "qyq", "qyr", "qys", "qzp", "qzq", "qzr", "qzs", "rwp", "rwq", "rwr", "rws", "rxp", "rxq", "rxr", "rxs", "ryp", "ryq", "ryr", "rys", "rzp", "rzq", "rzr", "rzs", "swp", "swq", "swr", "sws", "sxp", "sxq", "sxr", "sxs", "syp", "syq", "syr", "sys", "szp", "szq", "szr", "szs"});
    assert(preon_test::sorted(combinations("2")) == vector<string>{"a", "b", "c"});
    assert(preon_test::sorted(combinations("97")) == vector<string>{"wp", "wq", "wr", "ws", "xp", "xq", "xr", "xs", "yp", "yq", "yr", "ys", "zp", "zq", "zr", "zs"});
    assert(preon_test::sorted(combinations("8")) == vector<string>{"t", "u", "v"});
    assert(combinations("") == vector<string>{});
    assert(preon_test::sorted(combinations("797")) == vector<string>{"pwp", "pwq", "pwr", "pws", "pxp", "pxq", "pxr", "pxs", "pyp", "pyq", "pyr", "pys", "pzp", "pzq", "pzr", "pzs", "qwp", "qwq", "qwr", "qws", "qxp", "qxq", "qxr", "qxs", "qyp", "qyq", "qyr", "qys", "qzp", "qzq", "qzr", "qzs", "rwp", "rwq", "rwr", "rws", "rxp", "rxq", "rxr", "rxs", "ryp", "ryq", "ryr", "rys", "rzp", "rzq", "rzr", "rzs", "swp", "swq", "swr", "sws", "sxp", "sxq", "sxr", "sxs", "syp", "syq", "syr", "sys", "szp", "szq", "szr", "szs"});
}
