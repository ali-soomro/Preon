# Substring with Concatenation of All Words
#
# All the words have the same length. Find every position in the text where all of
# them follow each other directly, in any order, each used exactly as often as it's in
# the list. Return the positions in any order. There can be 20,000 words, so counting
# them all again at every position is too slow.
#
# "barfoothefoobarman" with ["foo", "bar"] -> [0, 9], for "barfoo" and "foobar"
#
# https://leetcode.com/problems/substring-with-concatenation-of-all-words
# Press Cmd+B to run the tests, which are in tests/test_substring_with_concatenation_of_all_words.py.


def find_all_words(t,words):
    from collections import Counter
    need=Counter(words); L=len(words[0]); k=len(words); out=[]
    for o in range(L):
        have=Counter(); start=o; cnt=0
        for i in range(o,len(t)-L+1,L):
            w=t[i:i+L]
            if w not in need: have=Counter(); cnt=0; start=i+L; continue
            if have[w]==need[w]: have=Counter(); cnt=0; start=i
            have[w]+=1; cnt+=1
            if cnt==k:
                out.append(start); have[t[start:start+L]]-=1; cnt-=1; start+=L
    return out
