#include <bits/stdc++.h>
using namespace std;
int main() {
   int n;
   cin >> n;
   long long largest = 0;
   long long sum = 0;
   long long curr;
   while (cin >> curr) {
      if (curr > largest) {
         largest = curr;
      } else {
         sum += largest - curr;
      }
   }
   cout << sum;
}