#include <bits/stdc++.h> 
#include <iostream>
#include <vector>
#include <string>

using namespace std; 

int solve() {

    int n, s;
    cin >> n >> s;                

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
    cout << solve() << '\n';
}

// single test case:
// delete the t loop and just do:
// cout << solve() << '\n';