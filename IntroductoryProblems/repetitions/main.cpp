#include <bits/stdc++.h>
using namespace std;
int main() {
    char c {};
    char p {};
    cin >> p;
    int best = 1;
    int curr = 1;
    while (cin >> c) {
        if (c == p) {
            curr++;
        } else {
            curr = 1;
        }
        best = max(best, curr);
        p = c;
    }
    cout << best;
}