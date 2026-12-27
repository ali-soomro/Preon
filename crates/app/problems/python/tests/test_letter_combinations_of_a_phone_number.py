# Tests for letter_combinations_of_a_phone_number.py. Press Cmd+B in either file to run them.
# You can add your own at the end. They're kept when these change.

from letter_combinations_of_a_phone_number import combinations


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert sorted(combinations("23")) == ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]


def test_none():
    assert plain(combinations("")) == []


def test_one_digit():
    assert sorted(combinations("2")) == ["a", "b", "c"]


def test_four_letters():
    assert sorted(combinations("9")) == ["w", "x", "y", "z"]


def test_longer():
    assert len(set(combinations("7979"))) == 256


def test_every_key():
    assert sorted("".join(sorted(combinations(d))) for d in "2345678") == ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv"]


def test_each_only_once():
    assert sorted(combinations("797")) == sorted(a + b + c for a in "pqrs" for b in "wxyz" for c in "pqrs")


def test_same_digit_twice():
    assert sorted(combinations("22")) == ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"]


def test_order_of_the_digits_matters():
    assert sorted(combinations("32")) == ["da", "db", "dc", "ea", "eb", "ec", "fa", "fb", "fc"]


def test_seven_has_four_letters():
    assert sorted(combinations("7")) == ["p", "q", "r", "s"]


def test_eight_has_three_letters():
    assert sorted(combinations("8")) == ["t", "u", "v"]


def test_random_1():
    assert sorted(combinations('776')) == ['ppm', 'ppn', 'ppo', 'pqm', 'pqn', 'pqo', 'prm', 'prn', 'pro', 'psm', 'psn', 'pso', 'qpm', 'qpn', 'qpo', 'qqm', 'qqn', 'qqo', 'qrm', 'qrn', 'qro', 'qsm', 'qsn', 'qso', 'rpm', 'rpn', 'rpo', 'rqm', 'rqn', 'rqo', 'rrm', 'rrn', 'rro', 'rsm', 'rsn', 'rso', 'spm', 'spn', 'spo', 'sqm', 'sqn', 'sqo', 'srm', 'srn', 'sro', 'ssm', 'ssn', 'sso']


def test_random_2():
    assert sorted(combinations('63')) == ['md', 'me', 'mf', 'nd', 'ne', 'nf', 'od', 'oe', 'of']


def test_random_3():
    assert sorted(combinations('72')) == ['pa', 'pb', 'pc', 'qa', 'qb', 'qc', 'ra', 'rb', 'rc', 'sa', 'sb', 'sc']


def test_random_4():
    assert sorted(combinations('462')) == ['gma', 'gmb', 'gmc', 'gna', 'gnb', 'gnc', 'goa', 'gob', 'goc', 'hma', 'hmb', 'hmc', 'hna', 'hnb', 'hnc', 'hoa', 'hob', 'hoc', 'ima', 'imb', 'imc', 'ina', 'inb', 'inc', 'ioa', 'iob', 'ioc']


def test_random_5():
    assert sorted(combinations('97')) == ['wp', 'wq', 'wr', 'ws', 'xp', 'xq', 'xr', 'xs', 'yp', 'yq', 'yr', 'ys', 'zp', 'zq', 'zr', 'zs']


def test_random_6():
    assert sorted(combinations('734')) == ['pdg', 'pdh', 'pdi', 'peg', 'peh', 'pei', 'pfg', 'pfh', 'pfi', 'qdg', 'qdh', 'qdi', 'qeg', 'qeh', 'qei', 'qfg', 'qfh', 'qfi', 'rdg', 'rdh', 'rdi', 'reg', 'reh', 'rei', 'rfg', 'rfh', 'rfi', 'sdg', 'sdh', 'sdi', 'seg', 'seh', 'sei', 'sfg', 'sfh', 'sfi']


def test_random_7():
    assert sorted(combinations('58')) == ['jt', 'ju', 'jv', 'kt', 'ku', 'kv', 'lt', 'lu', 'lv']


def test_random_8():
    assert sorted(combinations('62')) == ['ma', 'mb', 'mc', 'na', 'nb', 'nc', 'oa', 'ob', 'oc']


def test_random_9():
    assert sorted(combinations('837')) == ['tdp', 'tdq', 'tdr', 'tds', 'tep', 'teq', 'ter', 'tes', 'tfp', 'tfq', 'tfr', 'tfs', 'udp', 'udq', 'udr', 'uds', 'uep', 'ueq', 'uer', 'ues', 'ufp', 'ufq', 'ufr', 'ufs', 'vdp', 'vdq', 'vdr', 'vds', 'vep', 'veq', 'ver', 'ves', 'vfp', 'vfq', 'vfr', 'vfs']


def test_random_10():
    assert sorted(combinations('885')) == ['ttj', 'ttk', 'ttl', 'tuj', 'tuk', 'tul', 'tvj', 'tvk', 'tvl', 'utj', 'utk', 'utl', 'uuj', 'uuk', 'uul', 'uvj', 'uvk', 'uvl', 'vtj', 'vtk', 'vtl', 'vuj', 'vuk', 'vul', 'vvj', 'vvk', 'vvl']


def test_random_11():
    assert sorted(combinations('55')) == ['jj', 'jk', 'jl', 'kj', 'kk', 'kl', 'lj', 'lk', 'll']


def test_random_12():
    assert sorted(combinations('56')) == ['jm', 'jn', 'jo', 'km', 'kn', 'ko', 'lm', 'ln', 'lo']


def test_random_13():
    assert sorted(combinations('46')) == ['gm', 'gn', 'go', 'hm', 'hn', 'ho', 'im', 'in', 'io']


def test_random_14():
    assert sorted(combinations('34')) == ['dg', 'dh', 'di', 'eg', 'eh', 'ei', 'fg', 'fh', 'fi']


def test_random_15():
    assert sorted(combinations('69')) == ['mw', 'mx', 'my', 'mz', 'nw', 'nx', 'ny', 'nz', 'ow', 'ox', 'oy', 'oz']


def test_random_16():
    assert sorted(combinations('74')) == ['pg', 'ph', 'pi', 'qg', 'qh', 'qi', 'rg', 'rh', 'ri', 'sg', 'sh', 'si']


def test_random_17():
    assert sorted(combinations('236')) == ['adm', 'adn', 'ado', 'aem', 'aen', 'aeo', 'afm', 'afn', 'afo', 'bdm', 'bdn', 'bdo', 'bem', 'ben', 'beo', 'bfm', 'bfn', 'bfo', 'cdm', 'cdn', 'cdo', 'cem', 'cen', 'ceo', 'cfm', 'cfn', 'cfo']


def test_random_18():
    assert sorted(combinations('787')) == ['ptp', 'ptq', 'ptr', 'pts', 'pup', 'puq', 'pur', 'pus', 'pvp', 'pvq', 'pvr', 'pvs', 'qtp', 'qtq', 'qtr', 'qts', 'qup', 'quq', 'qur', 'qus', 'qvp', 'qvq', 'qvr', 'qvs', 'rtp', 'rtq', 'rtr', 'rts', 'rup', 'ruq', 'rur', 'rus', 'rvp', 'rvq', 'rvr', 'rvs', 'stp', 'stq', 'str', 'sts', 'sup', 'suq', 'sur', 'sus', 'svp', 'svq', 'svr', 'svs']


def test_random_19():
    assert sorted(combinations('593')) == ['jwd', 'jwe', 'jwf', 'jxd', 'jxe', 'jxf', 'jyd', 'jye', 'jyf', 'jzd', 'jze', 'jzf', 'kwd', 'kwe', 'kwf', 'kxd', 'kxe', 'kxf', 'kyd', 'kye', 'kyf', 'kzd', 'kze', 'kzf', 'lwd', 'lwe', 'lwf', 'lxd', 'lxe', 'lxf', 'lyd', 'lye', 'lyf', 'lzd', 'lze', 'lzf']


def test_random_20():
    assert sorted(combinations('749')) == ['pgw', 'pgx', 'pgy', 'pgz', 'phw', 'phx', 'phy', 'phz', 'piw', 'pix', 'piy', 'piz', 'qgw', 'qgx', 'qgy', 'qgz', 'qhw', 'qhx', 'qhy', 'qhz', 'qiw', 'qix', 'qiy', 'qiz', 'rgw', 'rgx', 'rgy', 'rgz', 'rhw', 'rhx', 'rhy', 'rhz', 'riw', 'rix', 'riy', 'riz', 'sgw', 'sgx', 'sgy', 'sgz', 'shw', 'shx', 'shy', 'shz', 'siw', 'six', 'siy', 'siz']


def test_random_21():
    assert sorted(combinations('355')) == ['djj', 'djk', 'djl', 'dkj', 'dkk', 'dkl', 'dlj', 'dlk', 'dll', 'ejj', 'ejk', 'ejl', 'ekj', 'ekk', 'ekl', 'elj', 'elk', 'ell', 'fjj', 'fjk', 'fjl', 'fkj', 'fkk', 'fkl', 'flj', 'flk', 'fll']


def test_random_22():
    assert sorted(combinations('328')) == ['dat', 'dau', 'dav', 'dbt', 'dbu', 'dbv', 'dct', 'dcu', 'dcv', 'eat', 'eau', 'eav', 'ebt', 'ebu', 'ebv', 'ect', 'ecu', 'ecv', 'fat', 'fau', 'fav', 'fbt', 'fbu', 'fbv', 'fct', 'fcu', 'fcv']


def test_random_23():
    assert sorted(combinations('565')) == ['jmj', 'jmk', 'jml', 'jnj', 'jnk', 'jnl', 'joj', 'jok', 'jol', 'kmj', 'kmk', 'kml', 'knj', 'knk', 'knl', 'koj', 'kok', 'kol', 'lmj', 'lmk', 'lml', 'lnj', 'lnk', 'lnl', 'loj', 'lok', 'lol']


def test_random_24():
    assert sorted(combinations('65')) == ['mj', 'mk', 'ml', 'nj', 'nk', 'nl', 'oj', 'ok', 'ol']


def test_random_25():
    assert sorted(combinations('567')) == ['jmp', 'jmq', 'jmr', 'jms', 'jnp', 'jnq', 'jnr', 'jns', 'jop', 'joq', 'jor', 'jos', 'kmp', 'kmq', 'kmr', 'kms', 'knp', 'knq', 'knr', 'kns', 'kop', 'koq', 'kor', 'kos', 'lmp', 'lmq', 'lmr', 'lms', 'lnp', 'lnq', 'lnr', 'lns', 'lop', 'loq', 'lor', 'los']


def test_every_call_starts_fresh():
    tests = [test_example, test_none, test_one_digit, test_four_letters, test_each_only_once,
             test_same_digit_twice, test_order_of_the_digits_matters, test_seven_has_four_letters,
             test_eight_has_three_letters, test_random_2, test_random_3, test_random_5, test_random_7,
             test_random_8, test_random_11, test_random_12, test_random_13, test_random_14,
             test_random_15, test_random_16, test_random_24]
    # All in one go. An answer that still remembers something from another call fails here.
    for test in tests + tests[::-1]:
        test()
