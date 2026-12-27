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


def justify(words, width):
    lines, line = [], []
    for word in words:
        if sum(map(len, line)) + len(line) + len(word) > width:
            room, gaps = width - sum(map(len, line)), len(line) - 1
            if gaps: lines.append("".join(w + " " * (room // gaps + (gaps - 1 - i < room % gaps)) for i, w in enumerate(line[:-1])) + line[-1])
            else: lines.append(line[0].ljust(width))
            line = []
        line.append(word)
    return lines + [" ".join(line).ljust(width)]
