#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<int> inp(n - 1);
    for (auto &x : inp) cin >> x;

    set<int> nums;
    for (int i = 1; i <= n; i++) {
        nums.insert(i);
    }
    for (int x : inp) {
        nums.erase(x);
    }
    cout << *nums.begin() << '\n';
}