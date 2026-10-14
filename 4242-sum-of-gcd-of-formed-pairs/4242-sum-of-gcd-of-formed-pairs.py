class Solution(object):
    def gcdSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prefixGcd = []
        mx = 0

        for x in nums:
            if x > mx:
                mx = x
            a, b = x, mx
            while b:
                a, b = b, a % b
            prefixGcd.append(a)

        prefixGcd.sort()

        total_sum = 0
        left = 0
        right = len(prefixGcd) - 1

        while left < right:
            a, b = prefixGcd[left], prefixGcd[right]
            while b:
                a, b = b, a % b
            total_sum += a
            left += 1
            right -= 1

        return total_sum