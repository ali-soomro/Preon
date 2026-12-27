# Text Justification
#
# Lay out the words in lines of exactly the given width. Put as many words as fit on
# each line, with at least one space between them. Then spread out the spaces so that
# the line is full. If they don't divide evenly, the gaps on the left get one more.
#
# The last line, and any line with only one word, isn't spread out: use single spaces,
# and fill the end with spaces. Return the lines.
#
# https://leetcode.com/problems/text-justification
# Press Cmd+B to run the tests, which are in tests/test_text_justification.py.


def justify(words,width):
    lines=[[]]
    for w in words:
        if lines[-1] and len(" ".join(lines[-1]+[w]))>width: lines.append([])
        lines[-1].append(w)
    out=[]
    for l in lines[:-1]:
        if len(l)==1: out.append(l[0].ljust(width)); continue
        q,r=divmod(width-sum(map(len,l)),len(l)-1)
        out.append(l[0]+" "*r+" "*q+(" "*q).join(l[1:]))
    return out+[" ".join(lines[-1]).ljust(width)]
