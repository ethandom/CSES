#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    cin >> n;
    int mod = pow(10, 9) + 7;
    int res = 1;
    for (int i = 0; i < n; ++i) {
        if (res >= mod) {
            res %= mod;
        }
        res *= 2;
    }
    res %= mod;
    cout << res;
}