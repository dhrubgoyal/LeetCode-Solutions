class Solution(object):
    def countMajoritySubarrays(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        n = len(nums)
        bit = [0] * (2 * n + 2)
        
        def update(idx, val):
            while idx < len(bit):
                bit[idx] += val
                idx += idx & (-idx)
                
        def query(idx):
            s = 0
            while idx > 0:
                s += bit[idx]
                idx -= idx & (-idx)
            return s

        ans = 0
        curr = 0
        update(n + 1, 1)
        
        for x in nums:
            if x == target:
                curr += 1
            else:
                curr -= 1
            ans += query(curr + n)
            update(curr + n + 1, 1)
            
        return ans