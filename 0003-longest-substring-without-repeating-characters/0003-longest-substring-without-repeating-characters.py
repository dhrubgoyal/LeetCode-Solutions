class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        window, max_ln = "",0
        for char in s :
            window = window[window.find(char) + 1:] + char
            max_ln = max(max_ln, len(window))
        return max_ln