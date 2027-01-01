class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        def dfs(r,c, m, n, cache={}):
            if r == m or c==n:
                return 0
            if (r,c) in cache:
                return cache[(r,c)]
            if r == m-1 and c == n-1:
                return 1

            cache[(r,c)]= dfs(r+1, c, m,n, cache) + dfs(r, c+1, m,n, cache)
            return cache[(r,c)]
        return dfs(0,0,m,n)


        