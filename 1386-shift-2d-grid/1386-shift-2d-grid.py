class Solution(object):
    def shiftGrid(self, grid, k):
        """
        :type grid: List[List[int]]
        :type k: int
        :rtype: List[List[int]]
        """
        m, n = len(grid), len(grid[0])
        total = m * n
        k = k % total

        flat = [grid[i][j] for i in range(m) for j in range(n)]

        flat = flat[-k:] + flat[:-k]

        ans = []
        for i in range(0, total, n):
            ans.append(flat[i : i + n])

        return ans