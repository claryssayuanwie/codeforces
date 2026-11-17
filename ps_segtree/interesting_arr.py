def solve():
    n, m = map(int, input().split())

    tree = [0] * (4 * n)
    lazy = [0] * (4 * n)
    a = [0] * n

    
    def push(p):
        if lazy[p] != 0:
            # Apply pending OR to children
            tree[2*p] |= lazy[p]
            tree[2*p+1] |= lazy[p]

            lazy[2*p] |= lazy[p]
            lazy[2*p+1] |= lazy[p]

            lazy[p] = 0

    def update(p, l, r, ql, qr, val):
        
        if ql <= l and r <= qr:
            tree[p] |= val
            lazy[p] |= val
            return

        push(p)

        mid = (l + r) // 2

        if ql <= mid:
            update(2*p, l, mid, ql, qr, val)

        if qr > mid:
            update(2*p+1, mid+1, r, ql, qr, val)

        tree[p] = tree[2*p] & tree[2*p+1]

    def query_tree(p, l, r, ql, qr):
        if ql <= l and r <= qr:
            return tree[p]

        push(p)

        mid = (l + r) // 2
        ans = (1 << 30) - 1 

        if ql <= mid:
            ans &= query_tree(2*p, l, mid, ql, qr)

        if qr > mid:
            ans &= query_tree(2*p+1, mid+1, r, ql, qr)

        return ans

    def collect(p, l, r):
        
        if l == r:
            a[l] = tree[p]
            return

        push(p)

        mid = (l + r) // 2
        collect(2*p, l, mid)
        collect(2*p+1, mid+1, r)


    # Read constraints and call update()
    constraints = []
    for _ in range(m):
        l, r, q = map(int, input().split())
        constraints.append((l, r, q))
        update(1, 0, n - 1, l - 1, r - 1, q)
    # Call collect() to get the final array
    collect(1, 0, n - 1)
    # Verify constraints using query_tree()
    for l, r, q in constraints:
        ans = query_tree(1, 0, n - 1, l - 1, r - 1)
        if ans != q:
            print('NO')
            return
    print('YES')
    print(*a)


solve()