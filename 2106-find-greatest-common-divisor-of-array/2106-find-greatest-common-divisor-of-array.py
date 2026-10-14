class Solution(object):
    def findGCD(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        smallest = nums[0]
        largest = nums[0]

        for num in nums:
            if num < smallest:
                smallest = num
            if num > largest:
                largest = num

        a = smallest
        b = largest
        while b > 0:
            a, b = b, a % b

        return a