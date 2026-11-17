
def solve():
    n = int(input())
    a = list(map(int, input().split()))

    tree = [0] * (4 * n)

    # 1. BUILD
    def build(p, l, r):
        if l == r:
            tree[p] = a[l]
            return

        mid = (l + r) // 2

        build(2*p, l, mid)
        build(2*p+1, mid+1, r)

        tree[p] = tree[2*p] + tree[2*p+1]

    # 2. UPDATE
    def update(p, l, r, idx, val):
        if l == r:
            tree[p] = val
            return

        mid = (l + r) // 2

        if idx <= mid:
            update(2*p, l, mid, idx, val)
        else:
            update(2*p+1, mid+1, r, idx, val)

        tree[p] = tree[2*p] + tree[2*p+1]

    # 3. QUERY
    def query(p, l, r, ql, qr):
        if ql <= l and r <= qr:
            return tree[p]

        mid = (l + r) // 2
        ans = 0

        if ql <= mid:
            ans += query(2*p, l, mid, ql, qr)

        if qr > mid:
            ans += query(2*p+1, mid+1, r, ql, qr)

        return ans

    # Initialize
    build(1, 0, n-1)

    # Example:
    # update(1, 0, n-1, idx, val)
    # print(query(1, 0, n-1, ql, qr))
