class Solution(object):
    def assignEdgeWeights(self, edges, queries):
        """
        :type edges: List[List[int]]
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        n = len(edges) + 1
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        depth = [0] * (n + 1)
        LOG = (n).bit_length() + 1
        up = [[0] * LOG for _ in range(n + 1)]
        
        stack = [1]
        visited = [False] * (n + 1)
        visited[1] = True
        
        # Iterative DFS to avoid recursion depth issues
        order = []
        parent = [0] * (n + 1)
        stack = [1]
        while stack:
            u = stack.pop()
            order.append(u)
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    stack.append(v)
                    
        for u in order:
            up[u][0] = parent[u] if parent[u] != 0 else u
            for j in range(1, LOG):
                up[u][j] = up[up[u][j-1]][j-1]
                
        def get_lca(u, v):
            if depth[u] < depth[v]:
                u, v = v, u
            diff = depth[u] - depth[v]
            for j in range(LOG):
                if (diff >> j) & 1:
                    u = up[u][j]
            if u == v:
                return u
            for j in range(LOG - 1, -1, -1):
                if up[u][j] != up[v][j]:
                    u = up[u][j]
                    v = up[v][j]
            return up[u][0]

        MOD = 10**9 + 7
        ans = []
        for u, v in queries:
            if u == v:
                ans.append(0)
            else:
                lca = get_lca(u, v)
                L = depth[u] + depth[v] - 2 * depth[lca]
                ans.append(pow(2, L - 1, MOD))
        return ans