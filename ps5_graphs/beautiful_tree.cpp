// #include <bits/stdc++.h> // includes most standard c++ libs
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; // cout cin cerr stuff

int dc(int l, int r, vector<int> &p){
    // base case: one leaf
    if (l == r) {
        return 0;
    }

    // divide: find midpt
    int mid = (l + r) / 2;

    // conquer: solve both halves
    int a = dc(1, mid, p); // find min # swaps needed to arrange 1 to m in ascending ord
    int b = dc(mid + 1, r, p);

    // combine - check if order is right
    

}

void solve() {

    int m;
    cin >> m;                    

    vector<int> p(m);
    for (int i = 0; i < m; i++) {
        cin >> p[i];               
    }

    // replace with logic

    return;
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