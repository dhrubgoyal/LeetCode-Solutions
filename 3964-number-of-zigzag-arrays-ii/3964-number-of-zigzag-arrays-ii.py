class Solution(object):
    def zigZagArrays(self, n, l, r):
        """
        :type n: int
        :type l: int
        :type r: int
        :rtype: int
        """
        MOD = 10**9 + 7
        m = r - l + 1
        if n == 1:
            return m
        
        size = 2 * m
        T = [[0] * size for _ in range(size)]
        
        for row in range(m):
            for col in range(m, size):
                if row > col - m:
                    T[row][col] = 1
                    
        for row in range(m, size):
            for col in range(m):
                if row - m < col:
                    T[row][col] = 1

        def multiply(A, B):
            C = [[0] * size for _ in range(size)]
            for i in range(size):
                for k in range(size):
                    if A[i][k] == 0:
                        continue
                    for j in range(size):
                        C[i][j] = (C[i][j] + A[i][k] * B[k][j]) % MOD
            return C

        def power(A, p):
            res = [[0] * size for _ in range(size)]
            for i in range(size):
                res[i][i] = 1
            base = A
            while p > 0:
                if p % 2 == 1:
                    res = multiply(res, base)
                base = multiply(base, base)
                p //= 2
            return res

        T_pow = power(T, n - 1)
        
        total = 0
        for i in range(size):
            row_sum = 0
            for j in range(size):
                row_sum = (row_sum + T_pow[i][j]) % MOD
            total = (total + row_sum) % MOD
            
        return total