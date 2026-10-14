class Solution(object):
    def maxTotalValue(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        if n == 0 or k == 0:
            return 0
            
        # 1. Precompute log table for O(1) Sparse Table lookups
        log_table = [0] * (n + 1)
        for i in range(2, n + 1):
            log_table[i] = log_table[i // 2] + 1
            
        K_max = log_table[n] + 1
        st_max = [[0] * K_max for _ in range(n)]
        st_min = [[0] * K_max for _ in range(n)]
        
        # 2. Initialize Sparse Tables
        for i in range(n):
            st_max[i][0] = nums[i]
            st_min[i][0] = nums[i]
            
        for j in range(1, K_max):
            for i in range(n - (1 << j) + 1):
                st_max[i][j] = max(st_max[i][j-1], st_max[i + (1 << (j-1))][j-1])
                st_min[i][j] = min(st_min[i][j-1], st_min[i + (1 << (j-1))][j-1])
                
        # O(1) Range Value Query function
        def get_val(l, r):
            if l > r:
                return 0
            j = log_table[r - l + 1]
            mx = max(st_max[l][j], st_max[r - (1 << j) + 1][j])
            mn = min(st_min[l][j], st_min[r - (1 << j) + 1][j])
            return mx - mn

        # 3. Max-heap initialized with the largest possible values for each starting index L
        heap = []
        for l in range(n):
            val = get_val(l, n - 1)
            heapq.heappush(heap, (-val, l, n - 1))
            
        # 4. Extract the top-k highest values
        total_value = 0
        for _ in range(k):
            if not heap:
                break
            val, l, r = heapq.heappop(heap)
            total_value += (-val)
            
            # If the subarray can be shrunk from the right, push the next best candidate
            if r > l:
                next_r = r - 1
                next_val = get_val(l, next_r)
                heapq.heappush(heap, (-next_val, l, next_r))
                
        return total_value