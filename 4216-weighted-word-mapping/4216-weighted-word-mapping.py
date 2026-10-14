class Solution(object):
    def mapWordWeights(self, words, weights):
        """
        :type words: List[str]
        :type weights: List[int]
        :rtype: str
        """
        res = []
        for word in words:
            total_weight = sum(weights[ord(char) - 97] for char in word)
            mapped_char = chr(122 - (total_weight % 26))
            res.append(mapped_char)
        return "".join(res)