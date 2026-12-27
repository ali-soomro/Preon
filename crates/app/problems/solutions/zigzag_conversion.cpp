// Zigzag Conversion
//
// Write the letters in a zigzag: down to the last row, up again to the first, and so
// on. Then read it row by row. With 3 rows, "PAYPALISHIRING" is written like this:
//
// P...A...H...N
//
// A.P.L.S.I.I.G
//
// Y...I...R....
//
// So the answer is "PAHN" + "APLSIIG" + "YIR".
//
// https://leetcode.com/problems/zigzag-conversion
// Press Cmd+B to run the tests, which are in tests/test_zigzag_conversion.cpp.

#include <algorithm>
#include <climits>
#include <queue>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

string zigzag(string text, int rows) {
    if (rows == 1) return text;
    vector<string> lines(rows);
    int row = 0, step = 1;
    for (char c : text) {
        lines[row] += c;
        if (row == 0) step = 1;
        else if (row == rows - 1) step = -1;
        row += step;
    }
    string answer;
    for (string& line : lines) answer += line;
    return answer;
}
