class Solution(object):
    def uniqueXorTriplets(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        u = list(set(nums))
        p = {x ^ y for i, x in enumerate(u) for y in u[i:]}
        return len({s ^ x for s in p for x in u})