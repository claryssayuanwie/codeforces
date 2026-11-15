def solve():
    # --- input: keep what the problem needs, delete the rest ---
    n, m = map(int, input().split())        # n is the num of times to do either XOR/OR operations (lvls)
    a = list(map(int, input().split()))
    size = len(a)
    tree = [0] * (4 * size)

    def build(p, l, r, lvl): 
        if l == r:
            tree[p] = a[l] 
            return
        mid = (l + r) // 2
        # build left child
        build(2 * p, l, mid, lvl - 1)         
        # right child
        build(2 * p + 1, mid + 1, r, lvl - 1)     
        # split sections
        left = tree[2 * p]
        right = tree[2 * p + 1] 
        if lvl % 2 == 1: # odd -> OR
            tree[p] = left | right # OR
        else:
            tree[p] = left ^ right


    def update(p, l, r, i, val, lvl):
        if l == r: # replace w new val
            tree[p] = val
            return
        mid = (l + r) // 2
        if i <= mid:
            update(2*p, l, mid, i, val, lvl - 1)
        else:
            update(2*p + 1, mid + 1, r, i, val, lvl - 1)

        left = tree[2 * p]
        right = tree[2 * p + 1]
        if lvl % 2 == 1: # odd -> OR
            tree[p] = left | right # OR
        else:
            tree[p] = left ^ right
        
    
    build(1, 0, size - 1, n)


    for _ in range(m):
        p, b = map(int, input().split())  
        update(1, 0, size - 1, p - 1, b, n)
        print(tree[1]) 
            
            

solve()

# single test case: delete the t loop and just use print(solve())