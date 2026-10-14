class Solution(object):
    def totalWaviness(self, num1, num2):
        """
        :type num1: int
        :type num2: int
        :rtype: int
        """
        def solve(n):
            if n < 100:
                return 0
            s = str(n)
            memo = {}
            
            def dfs(idx, pre1, pre2, is_less, is_started):
                if idx == len(s):
                    return 0, 1  # returns (total_waviness, count_of_numbers)
                
                state = (idx, pre1, pre2, is_less, is_started)
                if state in memo:
                    return memo[state]
                
                limit = 9 if is_less else int(s[idx])
                ans_wv = 0
                ans_cnt = 0
                
                for d in range(limit + 1):
                    next_less = is_less or (d < limit)
                    
                    if not is_started and d == 0:
                        # Skip leading zeros
                        wv, cnt = dfs(idx + 1, -1, -1, next_less, False)
                        ans_wv += wv
                        ans_cnt += cnt
                    else:
                        # Check if pre1 forms a peak or a valley
                        contrib = 0
                        if is_started and pre1 != -1 and pre2 != -1:
                            if (pre1 > pre2 and pre1 > d) or (pre1 < pre2 and pre1 < d):
                                contrib = 1
                        
                        wv, cnt = dfs(idx + 1, d, pre1, next_less, True)
                        ans_wv += wv + contrib * cnt
                        ans_cnt += cnt
                        
                memo[state] = (ans_wv, ans_cnt)
                return ans_wv, ans_cnt
                
            return dfs(0, -1, -1, False, False)[0]
            
        return solve(num2) - solve(num1 - 1)