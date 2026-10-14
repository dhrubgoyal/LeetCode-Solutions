class Solution(object):
    def earliestFinishTime(self, landStartTime, landDuration, waterStartTime, waterDuration):
        """
        :type landStartTime: List[int]
        :type landDuration: List[int]
        :type waterStartTime: List[int]
        :type waterDuration: List[int]
        :rtype: int
        """
        def get_min_time(start1, dur1, start2, dur2):
            min_first_end = min(s + d for s, d in zip(start1, dur1))
            return min(max(min_first_end, s) + d for s, d in zip(start2, dur2))
        
        order1 = get_min_time(landStartTime, landDuration, waterStartTime, waterDuration)
        order2 = get_min_time(waterStartTime, waterDuration, landStartTime, landDuration)
        
        return min(order1, order2)