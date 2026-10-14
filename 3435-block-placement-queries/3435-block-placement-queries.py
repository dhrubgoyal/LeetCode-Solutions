import bisect
class Solution(object):
    def getResults(self, queries):
        """
        :type queries: List[List[int]]
        :rtype: List[bool]
        """
        max_x = 0
        for q in queries:
            if q[0] == 1:
                max_x = max(max_x, q[1])
            else:
                max_x = max(max_x, q[1])
        
        sz = max_x + 1
        tree = [0] * (4 * sz)
        
        def update(idx, val, node, start, end):
            if start == end:
                tree[node] = val
                return
            mid = (start + end) // 2
            if idx <= mid:
                update(idx, val, 2 * node, start, mid)
            else:
                update(idx, val, 2 * node + 1, mid + 1, end)
            tree[node] = max(tree[2 * node], tree[2 * node + 1])

        def query(l, r, node, start, end):
            if r < start or l > end:
                return 0
            if l <= start and end <= r:
                return tree[node]
            mid = (start + end) // 2
            p1 = query(l, r, 2 * node, start, mid)
            p2 = query(l, r, 2 * node + 1, mid + 1, end)
            return max(p1, p2)
            
        obstacles = [0, sz]
        results = []
        
        for q in queries:
            if q[0] == 1:
                x = q[1]
                idx = bisect.bisect_left(obstacles, x)
                prev_obs = obstacles[idx - 1]
                next_obs = obstacles[idx]
                
                obstacles.insert(idx, x)
                
                update(x, x - prev_obs, 1, 0, sz - 1)
                if next_obs < sz:
                    update(next_obs, next_obs - x, 1, 0, sz - 1)
                
            elif q[0] == 2:
                x = q[1]
                block_size = q[2]
                
                idx = bisect.bisect_right(obstacles, x)
                prev_obs = obstacles[idx - 1]
                
                max_gap = query(0, prev_obs, 1, 0, sz - 1)
                max_gap = max(max_gap, x - prev_obs)
                
                results.append(max_gap >= block_size)
                
        return results