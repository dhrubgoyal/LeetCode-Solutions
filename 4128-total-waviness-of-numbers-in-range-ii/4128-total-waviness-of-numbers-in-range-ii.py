
class Solution(object):
    def totalWaviness(self, num1, num2):
        """
        :type num1: int
        :type num2: int
        :rtype: int
        """
        def count_up_to(N):
            if N < 100: 
                return 0
            
            s = str(N)
            length = len(s)
            
            # Manual memoization dictionaries to replace lru_cache
            dp_memo = {}
            suffix_memo = {}
            
            def dp(index, prev_prev, prev, tight, is_leading):
                if index == length:
                    return 0
                
                # Check if state is already computed
                state = (index, prev_prev, prev, tight, is_leading)
                if state in dp_memo:
                    return dp_memo[state]
                
                limit = int(s[index]) if tight else 9
                total_waviness = 0
                
                for digit in range(limit + 1):
                    next_tight = tight and (digit == limit)
                    
                    if is_leading:
                        if digit == 0:
                            total_waviness += dp(index + 1, -1, -1, next_tight, True)
                        else:
                            total_waviness += dp(index + 1, -1, digit, next_tight, False)
                    else:
                        waviness_contribution = 0
                        if prev_prev != -1:
                            if prev > prev_prev and prev > digit:   # Peak
                                waviness_contribution = 1
                            elif prev < prev_prev and prev < digit: # Valley
                                waviness_contribution = 1
                        
                        if waviness_contribution:
                            total_waviness += count_suffixes(index + 1, next_tight)
                        
                        total_waviness += dp(index + 1, prev, digit, next_tight, False)
                        
                dp_memo[state] = total_waviness
                return total_waviness

            def count_suffixes(index, tight):
                if index == length:
                    return 1
                
                state = (index, tight)
                if state in suffix_memo:
                    return suffix_memo[state]
                
                limit = int(s[index]) if tight else 9
                combinations = 0
                for digit in range(limit + 1):
                    combinations += count_suffixes(index + 1, tight and (digit == limit))
                
                suffix_memo[state] = combinations
                return combinations

            return dp(0, -1, -1, True, True)

        return count_up_to(num2) - count_up_to(num1 - 1)