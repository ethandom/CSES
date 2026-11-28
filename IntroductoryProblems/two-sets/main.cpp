#include <bits/stdc++.h>
using namespace std;
int main() {
    long n;
    cin >> n;
    long total = (n * (n + 1) / 2);
    if (total % 2 != 0) {
        cout << "NO\n";
    } else {
        long aSum = 0;
        int aSize = 0;
        vector<int> a(n);
        vector<int> b(n);
        auto itA = a.begin();
        auto itB = b.begin();
        for (int i = n; i > 0; i--) {
            if (aSum + i <= total / 2) {
                aSum += i;
                aSize++;
                *itA = i;
                ++itA;
            } else {
                *itB = i;
                ++itB;
            }
        }
        cout << "YES\n";
        cout << aSize << "\n";
        itA = a.begin();
        itB = b.begin();
        for (int i = 0; i < aSize; i++) {
            cout << *itA << " ";
            ++itA;
        }
        cout << "\n" << n - aSize << "\n";
        for (int i = 0; i < n - aSize; i++) {
            cout << *itB << " ";
            ++itB;
        }
    }
}