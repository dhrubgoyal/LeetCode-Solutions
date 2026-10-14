class Solution(object):
    def findMaxPathScore(self, edges, online, k):
        """
        :type edges: List[List[int]]
        :type online: List[bool]
        :type k: int
        :rtype: int
        """
        n = len(online)
        valid_edges = []
        for u, v, cost in edges:
            if (u == 0 or online[u]) and (v == n - 1 or online[v]):
                valid_edges.append((u, v, cost))

        def can_reach(min_cost_limit):
            adj = [[] for _ in range(n)]
            for u, v, cost in valid_edges:
                if cost >= min_cost_limit:
                    adj[u].append((v, cost))

            memo = {}

            def dfs(u):
                if u == n - 1:
                    return 0
                if u in memo:
                    return memo[u]
                
                min_total_cost = float('inf')
                for v, cost in adj[u]:
                    min_total_cost = min(min_total_cost, cost + dfs(v))
                    
                memo[u] = min_total_cost
                return min_total_cost

            return dfs(0) <= k

        costs = sorted(list(set(cost for _, _, cost in edges)))
        low, high = 0, len(costs) - 1
        ans = -1

        while low <= high:
            mid = (low + high) // 2
            if can_reach(costs[mid]):
                ans = costs[mid]
                low = mid + 1
            else:
                high = mid - 1

        return ans