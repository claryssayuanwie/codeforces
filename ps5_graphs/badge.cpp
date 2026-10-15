// #include <bits/stdc++.h> // includes most standard c++ libs
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std; // cout cin cerr stuff

void dfs(int node, vector<int> &p, vector<bool> &visited) {
    visited[node] = true;
    int neighbor = p[node];
    if (visited[neighbor]) {
        cout << neighbor << " ";
        return;
    } else {
        dfs(neighbor, p, visited);
    }
}

int main() {

    int n;
    cin >> n;

    vector<int> p(n + 1);
    for (int i = 1; i < n + 1; i++) {
        cin >> p[i];               
    }

    for (int s = 1; s < n + 1; s++ ) {
        vector<bool> visited(n + 1, false);
        dfs(s, p, visited);
    }

    return 0;
}

