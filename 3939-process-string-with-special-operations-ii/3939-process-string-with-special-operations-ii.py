class Solution(object):
    def processStr(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        lengths = []
        curr_len = 0
        
        for c in s:
            if c.isalpha():
                curr_len += 1
            elif c == '*':
                curr_len = max(0, curr_len - 1)
            elif c == '#':
                curr_len *= 2
            lengths.append(curr_len)
            
        if k < 0 or k >= curr_len:
            return '.'
            
        idx = k
        for i in range(len(s) - 1, -1, -1):
            c = s[i]
            prev_len = lengths[i-1] if i > 0 else 0
            
            if c.isalpha():
                if idx == prev_len:
                    return c
            elif c == '#':
                if idx >= prev_len:
                    idx %= prev_len
            elif c == '%':
                if prev_len > 0:
                    idx = prev_len - 1 - idx
                    
        return '.'