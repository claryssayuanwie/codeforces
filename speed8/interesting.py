def solve():
    # --- input: keep what the problem needs, delete the rest ---
    m, n = map(int, input().split())        # few named numbers:  5 3 
    # replace with logic
    # interesting if all elems left to right & = qi
    constraints = []
    for _ in range(m):
            l, r, q = map(int, input().split())   
            constraints.append((l - 1, r - 1, q - 1))

    arr = [0] * n
    for l, q, r in constraints:
        for i in range(l, r + 1):
            arr[i] = arr[i] | q
    
    def build(arr, node, start, end):
        if start == end:
            tree[node] = arr[start]
            return

        mid = start + (end - start) // 2

        build(arr, 2 * node + 1, start, mid)
        build(arr, 2 * node + 2, mid + 1, end)

        tree[node] = tree[2 * node + 1] and tree[2 * node + 2]


    def query(node, start, end, l, r):
        # No overlap
        if r < start or end < l:
            return float('inf')

        # Complete overlap
        if l <= start and end <= r:
            return tree[node]

        mid = start + (end - start) // 2

        left_and = query(2 * node + 1, start, mid, l, r)
        right_and = query(2 * node + 2, mid + 1, end, l, r)

        return left_and and right_and


    def rangeQuery(arr, queries):

        n = len(arr)
        tree = [0] * (4 * n)

        # Build the segment tree
        build(arr, 0, 0, n - 1)

        ans = []

        # Process each query
        for l, r in queries:
            ans.append(query(0, 0, n - 1, l, r))

        return ans

    


ans = rangeQuery(arr, queries)
print(solve())

# single test case: delete the t loop and just use print(solve())