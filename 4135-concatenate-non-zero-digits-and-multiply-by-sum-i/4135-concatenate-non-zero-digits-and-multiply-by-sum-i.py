class Solution(object):
    def sumAndMultiply(self, n):
        """
        :type n: int
        :rtype: int
        """
        digits = [c for c in str(n) if c != '0']
        if not digits:
            return 0
        x = int("".join(digits))
        s = sum(int(c) for c in digits)
        return x * s