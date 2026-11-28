#include <bits/stdc++.h>
using namespace std;

int main() {
    int n;
    cin >> n;
    long long attacks;
    long long perms;
    for (long i = 1; i <= n; i++) {
        if (i == 1) {
            cout << 0 << "\n";
        } else if (i == 2) {
            cout << 6 << "\n";
        } else {
            perms = (i * i) * (i * i - 1) / 2; // n^2 choose 2
            attacks = (i - 1) * (i - 2) * 4; // ways to attack on an n x n board
            cout << perms - attacks << "\n";
        }
    }
}