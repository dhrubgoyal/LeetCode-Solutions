class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = ""
        for i in range(len(s)):
            for l, r in (i,i), (i,i+1):
                while l >=0 and r < len(s) and s[l] == s[r]:
                    res = max(res, s[l:r+1], key=len)
                    l, r = l-1, r+1
        return res