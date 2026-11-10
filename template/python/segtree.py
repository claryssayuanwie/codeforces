class LCA:
    def __init__(self, adj, root=0):
        n = len(adj)
        self.adj = adj                  # adj[u] = neighbors of node u
        self.depth = [0] * n            # Distance from root
        self.first = [-1] * n           # First position in Euler tour
        self.euler = []                 # DFS walk, including returns

        self.dfs(root, -1, 0)           # Start at root; no parent

        m = len(self.euler)
        self.t = [0] * (4 * m)          # Segment tree stores node IDs
        self.build(1, 0, m - 1)

    def dfs(self, u, parent, depth):
        self.depth[u] = depth
        self.first[u] = len(self.euler) # Record first appearance
        self.euler.append(u)           # Record entering u

        for v in self.adj[u]:
            if v != parent:            # Avoid going back to parent
                self.dfs(v, u, depth + 1)
                self.euler.append(u)   # Record returning to u

    def shallower(self, u, v):
        if u == -1:                    # No result on this side
            return v
        if v == -1:
            return u

        # Return node ID with smaller depth
        return u if self.depth[u] < self.depth[v] else v

    def build(self, node, b, e):
        if b == e:                     # One Euler-tour position
            self.t[node] = self.euler[b]
        else:
            mid = (b + e) // 2
            self.build(node * 2, b, mid)
            self.build(node * 2 + 1, mid + 1, e)

            # Store the shallower node from the two children
            self.t[node] = self.shallower(
                self.t[node * 2],
                self.t[node * 2 + 1]
            )

    def query(self, node, b, e, l, r):
        if b > r or e < l:             # No overlap
            return -1

        if l <= b and e <= r:          # Entire range is inside query
            return self.t[node]

        mid = (b + e) // 2
        left = self.query(node * 2, b, mid, l, r)
        right = self.query(node * 2 + 1, mid + 1, e, l, r)

        return self.shallower(left, right)

    def lca(self, u, v):
        l = self.first[u]              # First appearance of u
        r = self.first[v]              # First appearance of v

        if l > r:                     # Put endpoints in order
            l, r = r, l

        # Shallowest node between these positions is the LCA
        return self.query(1, 0, len(self.euler) - 1, l, r)

    def distance(self, u, v):
        ancestor = self.lca(u, v)
        return self.depth[u] + self.depth[v] - 2 * self.depth[ancestor]