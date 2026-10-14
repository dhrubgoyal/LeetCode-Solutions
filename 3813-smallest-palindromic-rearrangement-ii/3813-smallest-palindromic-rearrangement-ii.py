class Solution(object):
    def smallestPalindrome(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        count = collections.Counter(s)
        odd_count = 0
        mid = ""
        for char, freq in count.items():
            if freq % 2 == 1:
                odd_count += 1
                mid = char
        if odd_count > 1:
            return ""
        
        half_freq = {}
        for char, freq in count.items():
            if freq // 2 > 0:
                half_freq[char] = freq // 2
                
        sorted_chars = sorted(half_freq.keys())
        total_elements = sum(half_freq.values())
        
        ways = math.factorial(total_elements)
        for freq in half_freq.values():
            ways //= math.factorial(freq)
            
        if k > ways:
            return ""
            
        first_half = []
        
        for i in range(total_elements):
            remaining_len = total_elements - 1 - i
            for char in sorted_chars:
                if half_freq[char] > 0:
                    current_ways = (ways * half_freq[char]) // (remaining_len + 1)
                    if k <= current_ways:
                        first_half.append(char)
                        half_freq[char] -= 1
                        ways = current_ways
                        break
                    else:
                        k -= current_ways
                        
        first_half_str = "".join(first_half)
        return first_half_str + mid + first_half_str[::-1]