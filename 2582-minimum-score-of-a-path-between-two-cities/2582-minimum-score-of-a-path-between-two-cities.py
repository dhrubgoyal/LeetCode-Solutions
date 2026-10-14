class Solution(object):
    def minScore(self, n, roads):
        """
        :type n: int
        :type roads: List[List[int]]
        :rtype: int
        """
        graph = defaultdict(list)
        for u, v, w in roads:
            graph[u].append((v, w))
            graph[v].append((u, w))

        ans = float("inf")
        visited = set([1])
        queue = deque([1])

        while queue:
            node = queue.popleft()
            for neighbor, weight in graph[node]:
                ans = min(ans, weight)
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return ans