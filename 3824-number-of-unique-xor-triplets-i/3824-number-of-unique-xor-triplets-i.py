class Solution(object):
    def uniqueXorTriplets(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        # Base cases for small arrays
        if n <= 2:
            return n
        
        # Total bits needed to represent n
        bit_length = n.bit_length()
        
        # Return the next power of 2
        return 1 << bit_length