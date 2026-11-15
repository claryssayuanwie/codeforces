def solve():
    # --- input: keep what the problem needs, delete the rest ---
    s = list(input())                           
    q = int(input())   
    n = len(s)
    tree = [0] * (4*n)

    def build(p, l, r):
        if l == r: # single char
            tree[p] = 1 << (ord(s[l]) - ord('a')) # convert char into a bit
            return
        mid = (l + r) // 2
        # build left child
        build(2 * p, l, mid)         
        # right child
        build(2 * p + 1, mid + 1, r)     
        # split sections
        left = tree[2 * p]
        right = tree[2 * p + 1] 
        tree[p] = left | right # union, combine both sets (only unique chars)

    def update(p, l, r, i, val):
        if l == r:
            tree[p] = 1 << (ord(val) - ord('a'))
            return
        mid = (l + r) // 2
        if i <= mid:
            update(2*p, l, mid, i, val)
        else:
            update(2*p + 1, mid + 1, r, i, val)

        left = tree[2 * p]
        right = tree[2 * p + 1]
        tree[p] = left | right

    def query_tree(p, l, r, ql, qr):
        if ql <= l and r <= qr: #segment fully covered
            return tree[p]
        mid = (l + r) // 2
        ans = 0 # no bits
        # search left
        if ql <= mid:
            ans |= query_tree(2*p, l, mid, ql, qr)
        if qr > mid: # search right
            ans |= query_tree(2*p + 1, mid + 1, r, ql, qr)
        return ans
    
    build(1, 0, n-1)


    for _ in range(q):
        query = input().split()
        if query[0] == '1':
            # update 1 pos c
            pos = int(query[1]) - 1
            val = query[2]
            update(1, 0, n-1, pos, val)
        else:
            # 2 l r - count # unique elems in lr incl lr
            l = int(query[1]) - 1
            r = int(query[2]) - 1 # 0 index for tree, count up to r-1 bc 0-indexed
            res = query_tree(1, 0, n-1, l, r)
            print(res.bit_count())
            
            

solve()

# single test case: delete the t loop and just use print(solve())