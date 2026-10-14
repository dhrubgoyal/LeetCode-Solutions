class Solution(object):
    def maximumLength(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = Counter(nums)
        ans = 0
        
        if 1 in count:
            c = count[1]
            ans = c if c % 2 != 0 else c - 1
            
        for x in list(count.keys()):
            if x == 1:
                continue
            
            current_len = 0
            curr = x
            while curr in count:
                if count[curr] >= 2:
                    current_len += 2
                    curr = curr * curr
                else:
                    current_len += 1
                    break
            else:
                current_len -= 1
                
            ans = max(ans, current_len)
            
        return max(ans, 1)