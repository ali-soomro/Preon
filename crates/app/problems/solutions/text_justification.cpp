// Text Justification
//
// Lay out the words in lines of exactly the given width. Put as many words as fit on
// each line, with at least one space between them. Then spread out the spaces so that
// the line is full. If they don't divide evenly, the gaps on the left get one more.
//
// The last line, and any line with only one word, isn't spread out: use single spaces,
// and fill the end with spaces. Return the lines.
//
// https://leetcode.com/problems/text-justification
// Press Cmd+B to run the tests, which are in tests/test_text_justification.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

vector<string> justify(vector<string>& words, int width) {
    vector<string> lines;
    int count = words.size();
    for (int from = 0; from < count;) {
        int to = from, letters = 0;
        // Each word after the first one needs a space too.
        while (to < count && letters + words[to].size() + (to - from) <= width) letters += words[to++].size();
        int gaps = to - from - 1, room = width - letters;
        string line = words[from];
        for (int i = 0; i < gaps; i++) {
            int spaces = to == count ? 1 : room / gaps + (i < room % gaps);
            line += string(spaces, ' ') + words[from + 1 + i];
        }
        line.resize(width, ' ');
        lines.push_back(line);
        from = to;
    }
    return lines;
}
