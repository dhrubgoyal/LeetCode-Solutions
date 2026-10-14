class Solution(object):
    def numberOfSpecialChars(self, word):
        """
        :type word: str
        :rtype: int
        """
        seen_lower = set()
        seen_upper = set ()
        invalid = set()
        for char in word :
            if char.islower():
                seen_lower.add(char)
                if char.upper() in seen_upper:
                    invalid.add(char)
            else:
                seen_upper.add(char)
        special_cnt = 0
        for char in seen_lower:
            if char.upper() in seen_upper and char not in invalid:
                special_cnt +=1
        return special_cnt
