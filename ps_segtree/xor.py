
def solve():
    n = int(input())
    a = list(map(int, input().split()))
    m = int(input())

    tree = [[0] * 20 for _ in range(4 * n)]
    lazy = [0] * (4 * n)

    # Combine children's bit counts
    def pushup(p):
        for b in range(20):
            tree[p][b] = tree[2*p][b] + tree[2*p+1][b]

    # Build segment tree
    def build(p, l, r):
        if l == r:
            for b in range(20):
                tree[p][b] = (a[l] >> b) & 1
            return

        mid = (l + r) // 2
        build(2*p, l, mid)
        build(2*p+1, mid+1, r)
        pushup(p)

    # Pass pending XOR updates to children
    def pushdown(p, l, r):
        if lazy[p] == 0:
            return

        mid = (l + r) // 2

        for b in range(20):
            if lazy[p] & (1 << b):
                tree[2*p][b] = (mid-l+1) - tree[2*p][b]
                tree[2*p+1][b] = (r-mid) - tree[2*p+1][b]

        lazy[2*p] ^= lazy[p]
        lazy[2*p+1] ^= lazy[p]
        lazy[p] = 0

    # XOR update over a range
    def update(p, l, r, ql, qr, x):
        if ql <= l and r <= qr:
            for b in range(20):
                if x & (1 << b):
                    tree[p][b] = (r-l+1) - tree[p][b]

            lazy[p] ^= x
            return

        pushdown(p, l, r)

        mid = (l + r) // 2

        if ql <= mid:
            update(2*p, l, mid, ql, qr, x)

        if qr > mid:
            update(2*p+1, mid+1, r, ql, qr, x)

        pushup(p)

    # Range sum query
    def query(p, l, r, ql, qr):
        if ql <= l and r <= qr:
            ans = 0

            for b in range(20):
                ans += tree[p][b] * (1 << b)

            return ans

        pushdown(p, l, r)

        mid = (l + r) // 2
        ans = 0

        if ql <= mid:
            ans += query(2*p, l, mid, ql, qr)

        if qr > mid:
            ans += query(2*p+1, mid+1, r, ql, qr)

        return ans

    # Build initial tree
    build(1, 0, n-1)

    # Process operations
    for _ in range(m):
        op = list(map(int, input().split()))

        if op[0] == 1:
            l = op[1]
            r = op[2]

            print(query(1, 0, n-1, l-1, r-1))

        else:
            l = op[1]
            r = op[2]
            x = op[3]

            update(1, 0, n-1, l-1, r-1, x)


solve()
