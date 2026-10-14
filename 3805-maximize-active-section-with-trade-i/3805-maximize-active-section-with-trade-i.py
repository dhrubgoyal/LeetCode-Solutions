class Solution(object):
    def maxActiveSectionsAfterTrade(self, s):
        """
        :type s: str
        :rtype: int
        """
        zeros = []
        count = 0
        for char in s:
            if char == '0':
                count += 1
            else:
                if count > 0:
                    zeros.append(count)
                    count = 0
        if count > 0:
            zeros.append(count)
        
        max_merge = 0
        for i in range(len(zeros) - 1):
            max_merge = max(max_merge, zeros[i] + zeros[i + 1])
            
        return s.count('1') + max_merge