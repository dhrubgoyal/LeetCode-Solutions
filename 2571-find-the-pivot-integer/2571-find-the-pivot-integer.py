class Solution(object):
    def pivotInteger(self, n):
        """
        :type n: int
        :rtype: int
        """
        total_sum = n*(n+1)//2
        import math
        x = int(math.sqrt(total_sum))
        if x*x == total_sum:
            return x
        return -1