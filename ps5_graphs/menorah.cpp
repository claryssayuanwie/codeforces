// #include <bits/stdc++.h> // includes most standard c++ libs
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; // cout cin cerr stuff

void solve() {

    int n; // num of candles
    cin >> n;                     

    string a, b;
    cin >> a >> b;  
    // m for matches 
    int m = 0, lit_a = 0, matching_ones = 0; 
    
    if (a == b) {
        cout << 0 << '\n';
        return;
    }

    if (a.find('1') == string::npos) {
        cout << -1 << '\n';
        return;
    }

    for (int i = 0; i < n; i++) {
        if (a[i] == '1') lit_a++;
    }

    for (int i = 0; i < n; i++) {
        if (a[i] == b[i]) {
            m++;
            if (a[i] == '1') matching_ones++;
        }
    }
    int x = n - m; // mismatches
    int ans = -1;
    // try odd op - use matches
    // if matches are odd, we need odd matching 1s, even matching 0s
    if (m % 2 == 1 && matching_ones == (m + 1) / 2) {
        ans = m;
    }
    // even op - mismatches
    // if mismatches are even, number of ones at mismatched positions must only be half of the misplaced elems
    if (x % 2 == 0 && lit_a - matching_ones == x / 2) {
        // note: check if x < ans = m, when m is odd is valid too
        if (ans == -1 || x < ans) {
            ans = x; 
        }
    }
    cout << ans << '\n';

}

int main() {

    int t;
    cin >> t;

    while (t--) {
        solve();
    }

    return 0;
}

