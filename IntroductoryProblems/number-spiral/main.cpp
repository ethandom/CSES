#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    long long row;
    long long col;
    long long res;
    for (int i = 0; i < n; i++) {
        res = 0;
        cin >> row;
        cin >> col;
        if (row > col) {
            if (row % 2 == 0) {
                res = row * row;
                res -= col - 1;
            } else {
                res = (row - 1) * (row - 1) + 1;
                res += col - 1;
            }
        } else if (row < col) {
            if (col % 2 == 0) {
                res = (col - 1) * (col - 1) + 1;
                res += row - 1;
            } else {
                res = col * col;
                res -= row - 1;
            }
        } else {
            res = (col * col) - col + 1;
        }
        cout << res << '\n';
    }
}