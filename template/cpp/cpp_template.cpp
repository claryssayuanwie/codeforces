// #include <bits/stdc++.h> // includes most standard c++ libs
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; // cout cin cerr stuff

void solve() {
    // --- input: keep what the problem needs, delete the rest ---

    int n;
    cin >> n;                     // one number:         5

    int k;
    cin >> n >> k;                // few named numbers:  5 3

    vector<int> a(n);
    for (int i = 0; i < n; i++) {
        cin >> a[i];               // list of numbers:    1 2 3 4 5, creates a vector w/ n elems
    }

    string s;
    cin >> s;                     // a string:           abcde

    // replace with logic
    int ans = 0;

    return ans;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    while (t--) {
        cout << solve() << '\n';
    }

    return 0;
}

// single test case:
// delete the t loop and just do:
// cout << solve() << '\n';