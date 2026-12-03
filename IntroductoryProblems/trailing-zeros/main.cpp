#include <bits/stdc++.h>
using namespace std;
int main() {
    int n;
    cin >> n;
    int zeros = 0;
    for (int i = 13; i > 0; --i) {
        int mults = n / pow(5,i);
        zeros += mults;
    }
    cout << zeros;
}