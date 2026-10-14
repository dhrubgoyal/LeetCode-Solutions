class Solution(object):
    def countCompleteComponents(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: int
        """
        g = [{i} for i in range(n)]
        for u, v in edges:
            g[u].add(v)
            g[v].add(u)
        
        seen = set()
        ans = 0
        
        for i in range(n):
            if i not in seen:
                comp = set()
                q = [i]
                for u in q:
                    if u not in comp:
                        comp.add(u)
                        q.extend(g[u])
                
                seen.update(comp)
                if all(g[u] == comp for u in comp):
                    ans += 1
                    
        return ans