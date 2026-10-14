class Solution(object):
    def gcdValues(self, nums, queries):
        """
        :type nums: List[int]
        :type queries: List[int]
        :rtype: List[int]
        """
        mx = max(nums)
        cnt = Counter(nums)
        cnt_g = [0] * (mx + 1)
        
        for i in range(mx, 0, -1):
            v = sum(cnt[j] for j in range(i, mx + 1, i))
            cnt_g[i] = v * (v - 1) // 2 - sum(cnt_g[j] for j in range(2 * i, mx + 1, i))
            
        pref = []
        curr = 0
        for x in cnt_g:
            curr += x
            pref.append(curr)
            
        return [bisect.bisect_right(pref, q) for q in queries]