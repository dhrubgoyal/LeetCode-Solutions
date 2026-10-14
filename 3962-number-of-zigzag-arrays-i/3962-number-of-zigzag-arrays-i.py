class Solution(object):
    def zigZagArrays(self, n, l, r):
        """
        :type n: int
        :type l: int
        :type r: int
        :rtype: int
        """
        MOD = 10**9 + 7
        M = r - l + 1
        if n == 1:
            return M % MOD
        
        up = [x for x in range(M)]
        down = [M - 1 - x for x in range(M)]
        
        for _ in range(3, n + 1):
            new_up = [0] * M
            new_down = [0] * M
            
            curr_sum_down = 0
            for x in range(M):
                new_up[x] = curr_sum_down % MOD
                curr_sum_down += down[x]
                
            curr_sum_up = 0
            for x in range(M - 1, -1, -1):
                new_down[x] = curr_sum_up % MOD
                curr_sum_up += up[x]
                
            up = new_up
            down = new_down
            
        return (sum(up) + sum(down)) % MOD