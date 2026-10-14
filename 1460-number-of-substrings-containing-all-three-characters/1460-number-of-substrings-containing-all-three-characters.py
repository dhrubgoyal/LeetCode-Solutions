class Solution(object):
    def numberOfSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        res = 0
        last = [-1, -1, -1]
        for i, c in enumerate(s):
            last[ord(c) - 97] = i
            res += min(last) + 1
        return res
        