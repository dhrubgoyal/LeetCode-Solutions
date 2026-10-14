class Solution(object):
    def pathExistenceQueries(self, n, nums, maxDiff, queries):
        """
        :type n: int
        :type nums: List[int]
        :type maxDiff: int
        :type queries: List[List[int]]
        :rtype: List[int]
        """
        A = sorted((x, i) for i, x in enumerate(nums))
        P = {idx: i for i, (_, idx) in enumerate(A)}
        
        # st[i][j] stores the index reached after 2^j jumps from index i
        st = [[bisect_right(A, (x + maxDiff, n)) - 1] + [0] * 17 for x, _ in A]
        
        for j in range(1, 18):
            for i in range(n):
                st[i][j] = st[st[i][j - 1]][j - 1]
                
        ans = []
        for u, v in queries:
            if u == v:
                ans.append(0)
                continue
                
            a, b = P[u], P[v]
            if a > b: 
                a, b = b, a
                
            steps = 0
            for j in range(17, -1, -1):
                if st[a][j] < b:
                    a = st[a][j]
                    steps += 1 << j
                    
            ans.append(steps + 1 if st[a][0] >= b else -1)
            
        return ans