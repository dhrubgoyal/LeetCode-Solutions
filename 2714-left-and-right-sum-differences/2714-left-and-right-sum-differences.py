class Solution(object):
    def leftRightDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        total_sum = sum(nums)
        left_sum = 0
        answer = []
    
        for x in nums:
            # right_sum is total - left_sum - current_element
            right_sum = total_sum - left_sum - x
            answer.append(abs(left_sum - right_sum))
            # Update left_sum for the next index
            left_sum += x
        return answer