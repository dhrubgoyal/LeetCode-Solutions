import bisect
from typing import List

class SparseTable:
    def __init__(self, data):
        self.n = len(data)
        if self.n == 0:
            return
        self.max_log = self.n.bit_length()
        self.table = [[0] * self.max_log for _ in range(self.n)]
        for i in range(self.n):
            self.table[i][0] = data[i]
        for j in range(1, self.max_log):
            for i in range(self.n - (1 << j) + 1):
                self.table[i][j] = max(self.table[i][j-1], self.table[i + (1 << (j-1))][j-1])

    def query(self, L, R):
        if L > R or self.n == 0:
            return 0
        j = (R - L + 1).bit_length() - 1
        return max(self.table[L][j], self.table[R - (1 << j) + 1][j])


class Solution:
    def maxActiveSectionsAfterTrade(self, s: str, queries: List[List[int]]) -> List[int]:
        
        n = len(s)
        total_ones = s.count('1')
        
        # 1. Identify all continuous blocks of '0's
        blocks = []
        i = 0
        while i < n:
            if s[i] == '0':
                start = i
                while i < n and s[i] == '0':
                    i += 1
                end = i - 1
                blocks.append((start, end))
            else:
                i += 1
                
        num_blocks = len(blocks)
        if num_blocks < 2:
            return [total_ones] * len(queries)
            
        # 2. Precompute the combined lengths of every adjacent pair of zero blocks
        pair_sums = []
        for j in range(num_blocks - 1):
            len1 = blocks[j][1] - blocks[j][0] + 1
            len2 = blocks[j+1][1] - blocks[j+1][0] + 1
            pair_sums.append(len1 + len2)
            
        st = SparseTable(pair_sums)
        
        # Extract boundaries for binary search
        block_starts = [b[0] for b in blocks]
        block_ends = [b[1] for b in blocks]
        
        ans = []
        for l, r in queries:
            first_idx = bisect.bisect_left(block_ends, l)
            last_idx = bisect.bisect_right(block_starts, r) - 1
            
            if first_idx >= last_idx or first_idx == num_blocks or last_idx < 0:
                ans.append(total_ones)
                continue
                
            def get_clipped_len(idx):
                b_start, b_end = blocks[idx]
                return max(0, min(b_end, r) - max(b_start, l) + 1)
                
            max_gain = 0
            
            if first_idx + 1 == last_idx:
                max_gain = get_clipped_len(first_idx) + get_clipped_len(last_idx)
            else:
                gain1 = get_clipped_len(first_idx) + get_clipped_len(first_idx + 1)
                gain2 = get_clipped_len(last_idx - 1) + get_clipped_len(last_idx)
                gain3 = st.query(first_idx + 1, last_idx - 2)
                max_gain = max(gain1, gain2, gain3)
                
            ans.append(total_ones + max_gain)
            
        return ans