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

    vector<int> sorted = a;
    sort(sorted.begin(), sorted.end());

    // logic here
    if (is_sorted(a.begin(), a.end())) {
        cout << "YES \n";
        return;
    }

    for (int i = 0; i < n; i++) {
        // make a condition movable if there exists a j for i s.t. j <= i-x
        bool movable = (i - x >= 0 || i + x < n);
        // if there is no valid j that pairs for a swap and target sorted arr value != curr val -> print NO
        if (!movable && a[i] != sorted[i]) {
            cout << "NO \n";
            return;
        }
    }
    // passes all checks, out: yes
    cout << "YES \n";
}


int main() {
    
    int t;
    cin >> t;

    while (t--) {
        solve();
    }

    return 0;
}

