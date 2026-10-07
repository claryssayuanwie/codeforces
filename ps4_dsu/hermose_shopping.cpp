// #include <bits/stdc++.h> // includes most standard c++ libs
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; // cout cin cerr stuff

void solve() {
    int n, x;
    cin >> n >> x;                    

    vector<int> a(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];              
    }

    // logic here



}

int main() {
    
    int t;
    cin >> t;

    while (t--) {
        solve();
    }

    return 0;
}

// single test case:
// delete the t loop and just do:
// cout << solve() << '\n';