class Solution(object):
    def smallestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        half_len = len(s) // 2
        sorted_half = "".join(sorted(s[:half_len]))
        middle = s[half_len] if len(s) % 2 != 0 else ""
        return sorted_half + middle + sorted_half[::-1]