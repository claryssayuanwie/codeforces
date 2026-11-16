#include <bits/stdc++.h>
using namespace std;
#include <iostream>
#include <vector>
#include <tuple>


int n, m;
vector<int> tree, lazy, a;

void push(int p) {
    if (lazy[p] != 0) {
        tree[2*p] |= lazy[p];
        tree[2*p+1] |= lazy[p];

        lazy[2*p] |= lazy[p];
        lazy[2*p+1] |= lazy[p];

        lazy[p] = 0;
    }
}

void update(int p, int l, int r, int ql, int qr, int val) {
    if (ql <= l && r <= qr) {
        tree[p] |= val;
        lazy[p] |= val;
        return;
    }

    push(p);

    int mid = (l + r) / 2;

    if (ql <= mid) {
        update(2*p, l, mid, ql, qr, val);
    }

    if (qr > mid) {
        update(2*p+1, mid+1, r, ql, qr, val);
    }

    tree[p] = tree[2*p] & tree[2*p+1];
}

int query_tree(int p, int l, int r, int ql, int qr) {
    if (ql <= l && r <= qr) {
        return tree[p];
    }

    push(p);

    int mid = (l + r) / 2;
    int ans = (1 << 30) - 1;

    if (ql <= mid) {
        ans &= query_tree(2*p, l, mid, ql, qr);
    }

    if (qr > mid) {
        ans &= query_tree(2*p+1, mid+1, r, ql, qr);
    }

    return ans;
}

void collect(int p, int l, int r) {
    if (l == r) {
        a[l] = tree[p];
        return;
    }

    push(p);

    int mid = (l + r) / 2;
    collect(2*p, l, mid);
    collect(2*p+1, mid+1, r);
}

void solve() {
    cin >> n >> m;

    tree.assign(4*n, 0);
    lazy.assign(4*n, 0);
    a.assign(n, 0);

    vector<tuple<int, int, int>> constraints;

    for (int i = 0; i < m; i++) {
        int l, r, q;
        cin >> l >> r >> q;

        constraints.push_back({l, r, q});
        update(1, 0, n-1, l-1, r-1, q);
    }

    collect(1, 0, n-1);

    
    for (auto [l, r, q] : constraints) {
        int ans = query_tree(1, 0, n-1, l-1, r-1);

        if (ans != q) {
            cout << "NO\n";
            return;
        }
    }

    cout << "YES\n";
    for (int x : a) {
        cout << x << " ";
    }
    cout << "\n";
}

int main() {
    solve();
    return 0;
}
