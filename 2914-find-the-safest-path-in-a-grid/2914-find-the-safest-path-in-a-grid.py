class Solution(object):
    def maximumSafenessFactor(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n = len(grid)
        dist = [[-1] * n for _ in range(n)]
        q = deque((r, c) for r in range(n) for c in range(n) if grid[r][c] == 1)

        for r, c in q:
            dist[r][c] = 0

        while q:
            r, c = q.popleft()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))

        pq = [(-dist[0][0], 0, 0)]
        seen = {(0, 0)}

        while pq:
            d, r, c = heapq.heappop(pq)
            if r == n - 1 and c == n - 1:
                return -d

            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    heapq.heappush(pq, (-min(-d, dist[nr][nc]), nr, nc))

        return 0