class Solution(object):
    def sumAndMultiply(self, s, queries):
        """
        :type s: str
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        MOD = 10**9 + 7
        n = len(s)
        
        pow10 = [1] * (n + 1)
        for i in range(1, n + 1):
            pow10[i] = (pow10[i - 1] * 10) % MOD
            
        idx = [0] * (n + 1)
        x = [0] * (n + 1)
        total = [0] * (n + 1)
        
        for i in range(n):
            d = ord(s[i]) - ord('0')
            idx[i + 1] = idx[i] + (1 if d else 0)
            x[i + 1] = (x[i] * 10 + d) % MOD if d else x[i]
            total[i + 1] = total[i] + d
            
        ans = []
        for l, r in queries:
            n0 = idx[r + 1] - idx[l]
            sd = total[r + 1] - total[l]
            val = (x[r + 1] - x[l] * pow10[n0]) % MOD
            ans.append((val * sd) % MOD)
            
        return ans