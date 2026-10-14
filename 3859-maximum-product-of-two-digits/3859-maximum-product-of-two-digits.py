class Solution(object):
    def maxProduct(self, n):
        """
        :type n: int
        :rtype: int
        """
        first_max = 0
        second_max = 0

        for char in str(n):
            digit = int(char)
            if digit > first_max:
                second_max = first_max
                first_max = digit
            elif digit > second_max:
                second_max = digit

        return first_max * second_max