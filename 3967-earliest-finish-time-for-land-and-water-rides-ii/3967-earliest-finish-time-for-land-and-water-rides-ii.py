class Solution(object):
    def earliestFinishTime(self, landStartTime, landDuration, waterStartTime, waterDuration):
        """
        :type landStartTime: List[int]
        :type landDuration: List[int]
        :type waterStartTime: List[int]
        :type waterDuration: List[int]
        :rtype: int
        """
        
        # 1. Find the earliest possible time ANY land ride can finish
        min_land_end = float('inf')
        for i in range(len(landStartTime)):
            end_time = landStartTime[i] + landDuration[i]
            if end_time < min_land_end:
                min_land_end = end_time
                
        # 2. Find the earliest possible time ANY water ride can finish
        min_water_end = float('inf')
        for j in range(len(waterStartTime)):
            end_time = waterStartTime[j] + waterDuration[j]
            if end_time < min_water_end:
                min_water_end = end_time
                
        # 3. Calculate sequence: Land Ride -> Water Ride
        best_land_first = float('inf')
        for j in range(len(waterStartTime)):
            # You start the water ride either at its start time, or when land ride ends (whichever is later)
            start_water = max(min_land_end, waterStartTime[j])
            total_time = start_water + waterDuration[j]
            if total_time < best_land_first:
                best_land_first = total_time
                
        # 4. Calculate sequence: Water Ride -> Land Ride
        best_water_first = float('inf')
        for i in range(len(landStartTime)):
            # You start the land ride either at its start time, or when water ride ends (whichever is later)
            start_land = max(min_water_end, landStartTime[i])
            total_time = start_land + landDuration[i]
            if total_time < best_water_first:
                best_water_first = total_time
                
        # Return the absolute best option between the two sequences
        return min(best_land_first, best_water_first)