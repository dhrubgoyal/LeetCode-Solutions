class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        pv, sv = 1, 0
        for char in str(n):
            dig = int(char)
            pv *= dig
            sv += dig
        return pv-sv