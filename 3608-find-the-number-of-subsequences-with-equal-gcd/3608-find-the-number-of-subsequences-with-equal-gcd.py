class Solution(object):
    def subsequencePairCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        def get_gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        MOD = 10**9 + 7
        max_num = max(nums)
        dp = [[0] * (max_num + 1) for _ in range(max_num + 1)]
        dp[0][0] = 1
        
        for num in nums:
            next_dp = [row[:] for row in dp]
            for x in range(max_num + 1):
                for y in range(max_num + 1):
                    if dp[x][y]:
                        nx = get_gcd(x, num)
                        next_dp[nx][y] = (next_dp[nx][y] + dp[x][y]) % MOD
                        ny = get_gcd(y, num)
                        next_dp[x][ny] = (next_dp[x][ny] + dp[x][y]) % MOD
            dp = next_dp
            
        return sum(dp[g][g] for g in range(1, max_num + 1)) % MOD