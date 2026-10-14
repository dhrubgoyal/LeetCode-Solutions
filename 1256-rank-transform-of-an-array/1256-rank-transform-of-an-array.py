class Solution(object):
    def arrayRankTransform(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        unique_sorted_elements = sorted(list(set(arr)))

        rank_map = {}
        current_rank = 1

        for element in unique_sorted_elements:
            rank_map[element] = current_rank
            current_rank += 1

        result = []
        for element in arr:
            result.append(rank_map[element])

        return result