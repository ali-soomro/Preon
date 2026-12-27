# Find the Index of the First Occurrence in a String
#
# Return the position where part first appears in the text, or -1 if it doesn't. Write
# the search yourself, without find, index or in.
#
# "sadbutsad" and "sad" -> 0
#
# https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string
# Press Cmd+B to run the tests, which are in tests/test_find_the_index_of_the_first_occurrence_in_a_string.py.


def find_text(t,p):
    lps=[0]*len(p)
    for i in range(1,len(p)):
        j=lps[i-1]
        while j and p[i]!=p[j]: j=lps[j-1]
        lps[i]=j+(p[i]==p[j])
    j=0
    for i,c in enumerate(t):
        if j and c!=p[j]: j=lps[j-1]
        if c==p[j]: j+=1
        if j==len(p): return i-j+1
    return -1
